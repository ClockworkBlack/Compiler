# The core as software: the system object, threads, the scheduler, save states

> **Project:** Dolphin · **Pin:** `44f6a703cbf2` (3 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#dolphin)
> **Read this when:** a game hangs at start or stop; a crash or race involves the UI, CPU or video thread; you need to call into the core from a front end or from Android; you need to know which setting moves host pacing (speed limit, frame timing, audio buffer); a save state fails to load; before you add a member that must survive a save state.
> **Read first:** [01](01-tree-build-contributing.md#3-the-zone-table-which-library-is-on-which-side) for the zones. [05](05-videocommon.md#4-threads-queues-and-where-the-cpu-waits) covers the video thread and its queue; this file does not repeat it.
> **Covers:** `Source/Core/Core/Core.cpp`, `Core.h`, `System.cpp`, `System.h`, `BootManager.cpp`, `CoreTiming.cpp`, `CoreTiming.h`, `CPUThreadConfigCallback.cpp`, `State.cpp`, `State.h`, `Host.h`, `Source/Core/Core/HW/CPU.cpp`, `Source/Core/Core/HW/CPU.h`, `Source/Core/Core/HW/HW.cpp`, `Source/Core/Common/ChunkFile.h`, the headers named in §11, `Source/Core/AudioCommon/Mixer.cpp` and `AudioCommon.cpp` (configuration only), the host loop in `Source/Android/jni/MainAndroid.cpp`, and `git log` of these files from January 2025 to the pin.

## 1. The model in one screen

Zone: the thread structure, locks, queues, the scheduler's data structures, the throttle, the save-state container and the host interface are **host-side**. Which events exist, when they fire, how many cycles anything takes, and what each `DoState()` stores are **emulated behaviour**.

```
UI / host thread ── BootManager::BootCore() ── Core::Init() ──► "Emuthread - Starting"
  (Qt main thread;        sets layers,            s_state = Starting     │ HW::Init, audio, DSP, video init
   on Android the         System::Initialize()                           │ dual core: spawns "Video thread" (RunGpuLoop)
   thread that called                                                    ▼ CBoot::BootUp, then becomes
   NativeLibrary.Run)                                    "CPU thread" (dual core) / "CPU-GPU thread" (single core)
                                                              CPUManager::Run() → PowerPC run loop → CoreTiming::Advance()
Other threads reach CPU state only by: CPUThreadGuard / RunOnCPUThread (pause, then act) · CoreTiming FromThread::NON_CPU queue
CPU thread reaches the host only by: QueueHostJob() → Host_Message(WMUserJobDispatch) → HostDispatchJobs() on the host thread
```

- **One object owns the emulated machine:** `Core::System`, a function-local static reached through `System::GetInstance()`, "Intermediate instance accessor until global state is eliminated" (`System.h`).
- **Five core states:** `Core::State` is `Uninitialized`, `Paused`, `Running`, `Stopping`, `Starting`. `Paused` is never stored: it is `Running` plus `CPUManager::IsStepping()` (`Core.cpp`, `s_state`).
- **The thread that boots becomes the CPU thread.** `EmuThread()` initialises everything, spawns the video thread in dual core, and then runs the CPU loop itself (since `6416b0a6`, Oct 2025 [log]).
- **Pausing is the universal lock.** To touch emulated state from another thread, pause the CPU thread and take its role (`CPUThreadGuard`), or queue a job for it (`RunOnCPUThread()`).
- **Config callbacks may run on any thread.** Code that must react on the CPU thread registers with `CPUThreadConfigCallback`, which runs at once when the change is made on the CPU thread and otherwise defers to the CPU thread's next check.
- **The scheduler is a min-heap of named events** (`CoreTimingManager`); its throttle is the host-side speed limiter.
- **A save state is one linear buffer** written and read by the same `DoState(PointerWrap&)` calls, LZ4-compressed, versioned by one number, `STATE_VERSION` (192 at the pin).

## 2. Map

| File | What lives there | Zone | Start reading at |
|---|---|---|---|
| `Source/Core/Core/System.h`, `System.cpp` | `Core::System`: owns every manager; boot-time flags | Host-side | `System::Initialize()` |
| `Source/Core/Core/BootManager.cpp` | Settings applied at boot; calls `Core::Init()`; restores settings after | Host-side (the region and device adjustments it makes are emulated behaviour) | `BootManager::BootCore()`, `BootManager::RestoreConfig()` |
| `Source/Core/Core/Core.cpp`, `Core.h` | Core state machine, emulation thread, video thread start, pause-and-lock, host jobs, frame step | Host-side | `Core::Init()`, `EmuThread()`, `CPUThreadGuard` |
| `Source/Core/Core/HW/CPU.cpp`, `Source/Core/Core/HW/CPU.h` | `CPU::CPUManager`: the CPU thread's run loop, stepping, pause-and-lock, CPU-thread jobs | Host-side threading around emulated execution | `CPUManager::Run()`, `CPUManager::PauseAndLock()` |
| `Source/Core/Core/HW/HW.cpp` | Init, shutdown and `DoState` order of the emulated devices | Emulated behaviour (the order is the contract) | `HW::Init()`, `HW::DoState()` |
| `Source/Core/Core/CoreTiming.cpp`, `CoreTiming.h` | The scheduler and the throttle | Mixed (§8, §9) | `CoreTimingManager::Advance()`, `Throttle()` |
| `Source/Core/Core/CPUThreadConfigCallback.cpp` | Config callbacks guaranteed to run on the CPU thread | Host-side | `CheckForConfigChanges()` |
| `Source/Core/Core/State.cpp`, `State.h`, `Source/Core/Common/ChunkFile.h` | Save-state files, slots, undo; `PointerWrap` | Host-side container; contents emulated | `State::SaveAs()`, `State::LoadAs()`, `class PointerWrap` |
| `Source/Core/Core/Host.h` | Functions every front end must implement | Host-side | `Host_Message()` |
| `Source/Core/AudioCommon/` | Sound streams and the mixer | Host-side | `Mixer::MixerFifo::Mix()` |

## 3. `Core::System` and what it owns

Zone: host-side.

- `Core::System` (`Source/Core/Core/System.h`) is non-copyable and non-movable, with a private constructor; its members live in a private `struct System::Impl` (`System.cpp`). Accessors return references to the managers: `GetCPU()`, `GetCoreTiming()`, `GetPowerPC()`, `GetJitInterface()`, `GetMemory()`, `GetMMU()`, `GetFifo()`, `GetCommandProcessor()`, `GetDSP()`, `GetDVDInterface()`, `GetDVDThread()`, `GetVideoInterface()`, `GetSystemTimers()`, `GetMovie()`, `GetFifoPlayer()`, `GetFifoRecorder()`, `GetPerfMetrics()`, `GetVideoEvents()`, `GetCustomResourceManager()`, and the rest of the emulated devices. `GetIOS()` returns a pointer, null when no Wii kernel exists.
- **Boot-time flags are copied once.** `System::Initialize()` reads `MAIN_CPU_THREAD`, `MAIN_MMU`, `MAIN_PAUSE_ON_PANIC` and the simulated memory size into members; `IsDualCoreMode()` returns the copy. `BootManager::BootCore()` calls it after the game's settings layers are in place. So changing Dolphin.ini `Core/CPUThread` while a game runs has no effect until the next boot [inferred from the copy].
- `PerformanceMetrics` moved into `System` in `f9c3f06f` (14 Mar 2026), to avoid "the static initialization order fiasco between Core and VideoCommon" [log]. The video subsystem's own singletons (`g_gfx`, `g_vertex_manager`, …) are still globals ([05](05-videocommon.md#1-the-model-in-one-screen)).
- Many call sites still use `Core::System::GetInstance()` directly; new code receives a `System&` where a caller has one (for example `Core::Init(Core::System&, ...)`). `56ed7817` (Nov 2025) fixed "a bug caused by static usage of Core::System::GetInstance()" [log].

## 4. Start, run, pause, stop: the state machine

Zone: host-side.

### 4.1 Boot sequence

1. **Host thread: `BootManager::BootCore()`** (`Source/Core/Core/BootManager.cpp`). `SConfig::SetPathsAndGameMetadata()` identifies the game (and loads its game INI layers, [08](08-config-and-game-inis.md#6-how-game-ini-files-reach-the-config-system)); NetPlay adds its layer; region, device and speed settings are forced into the `CurrentRun` layer with `Config::SetCurrent()`; `system.Initialize()`; `Core::UpdateWantDeterminism(system, true)`; SYSCONF control passes to the guest; then `Core::Init()`, wrapping the boot in `BootParameters::IPL` when the IPL is to be loaded.
2. **Host thread: `Core::Init()`** (`Source/Core/Core/Core.cpp`). Under `s_core_mutex`: refuse with "Emu Thread already running" unless the state is `Uninitialized` (then join the old thread); drain host jobs; `VideoBackendBase::PopulateBackendInfo(wsi)` ("in case a GameINI overrides the video backend setting"); `g_video_backend->PrepareWindow()` on this thread; set `Starting`; start `EmuThread()`.
3. **Emulation thread: `EmuThread()`.** Named "Emuthread - Starting", it calls `DeclareAsCPUThread()` at once. In order: `CPUThreadConfigCallback::CheckForConfigChanges()`; controller window and pad configs; movie; `AudioCommon::InitSoundStream()`; `HW::Init()`; `GetInitializedVideoGuard()` (in dual core this spawns "Video thread", which initialises the back end and enters `FifoManager::RunGpuLoop()`; the emulation thread waits on a `std::promise` for the result); DSP emulator; `CPU::Break()`; interpreter mode for booting; `CBoot::BootUp()` under a `CPUThreadGuard`; `FifoManager::Prepare()`; JIT or interpreter per `MAIN_CPU_CORE`; then `CpuThread()` or `FifoPlayerThread()` (for a `.dff` FIFO log).
4. **Same thread: `CpuThread()`.** Renames itself "CPU thread" (dual core) or "CPU-GPU thread" (single core); resets performance metrics; installs the fault handler (`EMM::InstallExceptionHandler()`) when supported; loads a boot save state if one was given; moves `Starting` to `Running` with a compare-exchange, so a concurrent `Stop()` is not overwritten; starts the GDB stub if configured (not in RetroAchievements hardcore mode); `CPUSetInitialExecutionState()` (paused when `bBootToPause`, and always paused when the GDB stub was started); then `CPUManager::Run()`.

Each step that needs undoing on failure or shut-down holds a `Common::ScopeGuard` (`flag_guard`, `sd_folder_sync_guard`, `movie_guard`, `audio_guard`, `hw_guard`, `video_guard`, `wiifs_guard`), so shut-down runs in exactly the reverse order of start-up, and a failure part-way unwinds only what was started. `hw_guard` calls `BootManager::RestoreConfig()`: "The config must be restored only after the whole HW has shut down".

### 4.2 Pause, resume, frame step

- `Core::SetState()` takes `s_core_mutex` and does nothing unless the stored state is `Running` ("State cannot be controlled until the CPU Thread is operational"). `Paused` calls `CPUManager::SetStepping(true)`, pauses Wii Remotes and resets rumble; RetroAchievements may refuse the pause (`CanPause()`) unless `override_achievement_restrictions`. `GetState()` reports `Paused` at once, "even before anything has stopped".
- `CPUManager::SetStepping(true)`, called from another thread, waits until the CPU thread is idle; called on the CPU thread it does not wait (`9f0a5c2a`, Nov 2025 [log]). Both paths then stop the "adjacent systems": `RunAdjacentSystems(false)` sets `FifoManager::EmulatorState(false)` and stops the sound stream.
- `CPUManager::Break()` sets stepping **without** waiting for the CPU thread, for use by emulated-system code that the CPU thread may be blocked on ("should not be used by the Host").
- `Core::DoFrameStep()` (host thread; refused in hardcore mode): if paused, runs until `Callback_NewField()` sees that `Callback_FramePresented()` presented a new frame, then `Break()`s. `Callback_NewField()` waits for the video thread's queue to empty first ("This hurts the performance a little").

### 4.3 Stop and shut-down

1. `Core::Stop()` (any thread not started by the core): under `s_core_mutex`, return if already `Stopping` or `Uninitialized`, else store `Stopping`; notify; close the RetroAchievements game; dispatch host jobs; `FifoManager::EmulatorState(false)`; `CPUManager::Stop()`, which stores `CPU::State::PowerDown` ("a priority state which will stick permanently") and waits for the CPU thread to go idle.
2. The CPU loop exits; `CpuThread()` removes the fault handler and the GDB stub; the scope guards of `EmuThread()` unwind (video thread exit and join, `HW::Shutdown()`, settings restored, audio, movie); `flag_guard` stores `Uninitialized` and notifies.
3. The host calls `Core::Shutdown()` to join the emulation thread "as late as possible" (the comment cites DXGI needing the UI thread to process messages), then dispatches leftover host jobs.

A stop that arrives while the core is still booting: `CPUManager::Init()` sets `Stepping` only if `Core::GetState()` is not `Stopping`; before `0436c9f6` (3 Nov 2026) it overwrote the `PowerDown` that `Stop()` had stored, and Dolphin hung [log].

## 5. Threads at run time

Zone: host-side. Names are as `Common::SetCurrentThreadName()` sets them; a debugger or `top -H` shows them.

| Thread | Created by | Runs | When it exists |
|---|---|---|---|
| Host or UI thread | The front end (Qt main thread; on Android the Java thread that calls `NativeLibrary.Run`, which loops in `Run()` in `MainAndroid.cpp` on `s_update_main_frame_event` and `Core::HostDispatchJobs()`) | UI, `BootCore()`, `Stop()`, `Shutdown()`, host jobs | Always |
| "Emuthread - Starting", then "CPU thread" or "CPU-GPU thread" | `Core::Init()` | Boot, then `CPUManager::Run()`; in single core also video (`RunGpuOnCpu()`) | While a game runs |
| "FIFO player thread" / "FIFO-GPU thread" | Same, for a `.dff` boot | `FifoPlayerThread()` | FIFO playback |
| "Video thread" | `GetInitializedVideoGuard()` | Back end and `RunGpuLoop()` ([05](05-videocommon.md#41-threading-modes)) | Dual core only |
| "VK submission thread" | Vulkan back end | Queue submission ([06](06-vulkan-backend.md)) | Vulkan with its threaded submission on |
| "AsyncShaderCompiler Worker" | `AsyncShaderCompiler.cpp` | Shader and pipeline compiles | Per `ShaderCompilerThreads` ([05](05-videocommon.md#8-shaders-and-pipelines)) |
| "DSP thread" | `DSPLLE.cpp` | The low-level DSP emulator | DSP LLE with `MAIN_DSP_THREAD` |
| "DVD thread" | `DVDThread.cpp` (`m_dvd_thread.Reset()`) | Disc reads | While a game runs |
| "Savestate Worker" | `State::Init()` | Compression and file writes (§10) | While a game runs |
| "Play Time Tracker" | `CPUManager::Run()` | Play-time accounting every 30 s | `General/EnablePlayTimeTracking` (default true) |
| Sound stream thread | The audio back end (cubeb, OpenSL ES, WASAPI handler, "Audio thread - openal") | `Mixer::MixerFifo::Mix()` ("Executed from sound stream thread") | While audio runs |
| Others | — | "HotkeyScheduler" (Qt and Android), "resource-worker" (custom assets), "FrameDumping", controller and network threads | As features are used |

**Dual core and single core as thread structure.** Dolphin.ini `Core/CPUThread` (`MAIN_CPU_THREAD`) picks whether a separate video thread exists. Its default is true on Android only ("the performance boost is really needed", `DEFAULT_CPU_THREAD` in `Source/Core/Core/Config/MainSettings.cpp`), false elsewhere. In single core, video requests run synchronously on the CPU thread (`AsyncRequests` passthrough). The settings that change how the two threads synchronise are named in [05](05-videocommon.md#43-where-the-cpu-or-the-video-thread-waits): `Core/SyncGPU`, `SyncGpuMaxDistance`, `SyncGpuMinDistance`, `SyncGpuOverclock`, `Core/GPUDeterminismMode`, `Core/SyncOnSkipIdle`. What those settings do to emulated timing is emulated behaviour and is not described here.

**The DSP thread setting is rewritten at boot.** `EmuThread()` calls `Config::SetBaseOrCurrent(Config::MAIN_DSP_THREAD, ...)` with `cpu_info.num_cores > 4` on hosts with HTT, else `> 2`. It does so on every boot that gets that far: after `GetInitializedVideoGuard()` has started the video back end and just before the DSP emulator's `Initialize()` reads the value (a boot whose video start fails returns before it). `DSPLLE.cpp` also calls `SetBaseOrCurrent(Config::MAIN_DSP_THREAD, false)` at run time when the LLE thread is turned off (on request or when `Core::WantsDeterminism()`). `SetBaseOrCurrent()` writes the **Base** layer when Base is the active layer for that key, so the value lands in the user's Dolphin.ini at the next save; a game INI or command-line value makes it write `CurrentRun` instead (`Source/Core/Common/Config/Config.h`). The user's own choice of `DSP/DSPThread` is therefore overwritten on every boot [inferred from the two].

## 6. Touching state from another thread

Zone: host-side.

| Mechanism | Where | Blocks the caller? | Use it for |
|---|---|---|---|
| `Core::CPUThreadGuard` | `Core.h` | Yes: pauses the CPU thread and makes the caller "temporarily" the CPU thread; does nothing on the CPU thread | Reading or writing emulated memory, PowerPC state, CoreTiming from the host or a tool. Functions taking `const CPUThreadGuard&` may run only on the CPU thread; a `CPUThreadGuard*` parameter means "has a fallback" when null |
| `Core::RunOnCPUThread()` | `Core.cpp` | It does not wait for the job to run (since `201aa659`, 3 Feb 2026 [log]), but it does block briefly: it calls `PauseAndLock()`, which takes `s_core_mutex` and waits for the CPU thread to go idle, then queues the job and unpauses. Runs the function at once if called on the CPU thread or if the core is not running | Work that must run on the CPU thread itself: `State::SaveAs()` and `LoadAs()` use it |
| `CPUManager::AddCPUThreadJob()` | `Source/Core/Core/HW/CPU.cpp` | No | The queue behind `RunOnCPUThread()`; jobs run in `ExecutePendingJobs()` at the top of the run loop and while stepping |
| `Core::QueueHostJob()` | `Core.cpp` | No | The CPU or any thread asking the host thread to act (`Host_Message(HostMessageID::WMUserJobDispatch)` wakes it). Jobs from one thread run in order; there is "no global order guarantee across threads"; jobs not marked `run_during_stop` are dropped while stopping |
| `CPUThreadConfigCallback::AddConfigChangedCallback()` | `CPUThreadConfigCallback.cpp` | No | Reacting to a setting change on the CPU thread: `Config::OnConfigChanged()` may run on any thread, so this sets a flag that `CheckForConfigChanges()` consumes from `CPUManager::Run()` and `CoreTimingManager::Advance()` |
| `Core::AddOnStateChangedCallback()` | `Core.cpp` | No | UI reacting to `Core::State`; returns a `Common::EventHook` that unregisters when destroyed (`a97627e7` [log]) |
| `CoreTiming` with `FromThread::NON_CPU` | `CoreTiming.cpp` | No | Scheduling an event from another thread (§8) |

**How `PauseAndLock()` works** (`Core.cpp`, static): take `s_core_mutex` (a recursive mutex); if running, `CPUManager::PauseAndLock()` (takes `m_stepping_lock`, sets `m_state_paused_and_locked`, stores `Stepping`, waits for `m_state_cpu_thread_active` to clear, and declares the caller the CPU thread), then the DSP emulator's `PauseAndLock()`, then `FifoManager::PauseAndLock()`. The order is fixed: audio and video "after CPU, because CPU thread can wait for" them. `RestoreStateAndUnlock()` releases in the other order, CPU last, "because CPU::RestoreStateAndUnlock contains the synchronization mechanism that prevents CPU::Break from racing". A `Break()` that arrives while paused-and-locked is remembered in `m_state_system_request_stepping` and wins over `unpause_on_unlock`.

**Lock order inside `CPUManager`:** `m_stepping_lock` before `m_state_change_lock`, always ("guaranteed to deadlock because of the order inversion", `Source/Core/Core/HW/CPU.h`).

**What may not be called from where.** `CPUManager::PauseAndLock()` "Cannot be used recursively. Cannot be used by System threads as it will deadlock" (`Source/Core/Core/HW/CPU.h`). Since `458bb05a` (May 2025) any thread may use `CPUThreadGuard`, but "Some functions still can't be called from the CPU thread (or threads the CPU thread might block on, like the GPU thread)" [log]: a video-thread caller that takes a `CPUThreadGuard` can deadlock against a CPU thread that waits for the video thread [inferred].

**Thread identity** is two `thread_local` booleans, `tls_is_cpu_thread` and `tls_is_gpu_thread`, set by `DeclareAsCPUThread()` and `DeclareAsGPUThread()`. A comment in `CPUManager::PauseAndLock()` (`Source/Core/Core/HW/CPU.cpp`) notes "It would make more sense for Core::DeclareAsCPUThread() to keep a depth counter instead of being a boolean". There is no host-thread identity any more (`068947e2`, "The core no longer cares which thread is the host thread" [log]).

## 7. Determinism as a host switch

Zone: host-side switch; what it changes inside the emulation is emulated behaviour.

`Core::UpdateWantDeterminism()` sets `s_wants_determinism` to "movie active or NetPlay running"; "this value is not itself configurable". On a change it tells IOS and the FIFO manager and clears the JIT cache ("some parts of the JIT depend on want_determinism, e.g. use of FMA"). Code that would make a run depend on host timing checks `Core::WantsDeterminism()`: `CoreTimingManager::ScheduleEvent()` logs "This is likely to cause a desync" for an off-thread event while it is set, and `GetVISkip()` returns false.

## 8. CoreTiming as software

Zone: the data structures and API are host-side; every registered event, its period and its callback are emulated behaviour.

- **Units and slices.** "Time is measured in main CPU clock cycles" (`CoreTiming.h`). The CPU executes in slices of at most `MAX_SLICE_LENGTH` (20000) cycles (`CoreTiming.cpp`); the PowerPC state's `downcount` counts down within a slice, scaled by the overclock factor (`CyclesToDowncount()`, `DowncountToCycles()`).
- **Registration.** `RegisterEvent(name, callback)` returns an `EventType*`. Names must be unique, and the assert says "Events should only be registered during Init to avoid breaking save states". `TimedCallback` is a `Common::MoveOnlyFunction<void(Core::System&, u64 userdata, s64 cyclesLate)>` (`670a5df7`, Mar 2026 [log]). There are 41 `RegisterEvent()` calls in `Source/Core/` at the pin (40 outside `CoreTiming.cpp`, plus its own `_lost_event`); `Source/Core/Core/HW/SystemTimers.cpp` holds "the main part of Dolphin's usage".
- **The queue.** `m_event_queue` is a `std::vector<Event>` kept as a min-heap with `std::ranges::push_heap` and `pop_heap`, not `std::priority_queue`, "because we need to be able to serialize, unserialize and erase arbitrary events". Ties are broken by `fifo_order`, the order of insertion.
- **Scheduling from the CPU thread:** `ScheduleEvent(cycles_into_future, type, userdata, FromThread::CPU)` pushes `GetTicks() + cycles_into_future`; if called outside `Advance()` it shortens the current slice (`ForceExceptionCheck()`). Scheduling from a callback "will not update the downcount until the Advance() completes".
- **From another thread:** `FromThread::NON_CPU` pushes into `m_ts_queue` (a `Common::SPSCQueue` guarded on the write side by `m_ts_write_lock`) with the relative time; `MoveEvents()` adds `global_timer` when it moves them in at the next `Advance()`. Before `c597c703` (Jun 2025) the other thread read `global_timer` itself, a race [log]. `FromThread::ANY` decides at run time; `FromThread::CPU` and `NON_CPU` assert that the caller is on that thread.
- **`Advance()`** "must be called at the beginning of dispatcher loops": it runs `CPUThreadConfigCallback::CheckForConfigChanges()`, moves cross-thread events in, adds the executed cycles to `global_timer`, latches the overclock factor, pops and calls every due event (with `cyclesLate`), sets the next slice length to the time to the next event (at most 20000), and checks external exceptions. `GetTicks()` is valid only on the CPU thread ("if you are calling it any other thread, you are doing something evil").
- **`Idle()`** skips the rest of the slice and counts the skipped cycles in `m_idled_cycles`; with `Core/SyncOnSkipIdle` (default true) it first calls `FifoManager::FlushGpu()`.
- **`userdata` "MAY NOT CONTAIN POINTERS"**: it is saved in save states.
- **Save state.** `CoreTimingManager::DoState()` saves the globals, then each queued event's time, order, userdata and type *name*; on load an unknown name becomes the `_lost_event` type with the warning "Lost event from savestate", and the heap is rebuilt because its layout "is implementation defined".
- **Clock changes.** `AdjustEventQueueTimes()` rescales queued event times and the throttle reference when the emulated clock rate changes.

## 9. The throttle, the speed limit and audio: host pacing

Zone: host-side, except where it says the decision is emulated.

**The throttle** is `CoreTimingManager::Throttle(target_cycle)`, called from `Source/Core/Core/HW/VideoInterface.cpp` and the Bluetooth code (`BTEmu.cpp`, `BTReal.cpp`); when and how often it is called is emulated behaviour. What it does is host-side:

1. With `Core/RushFramePresentation` on, it returns early if it already throttled since the last present (`m_throttled_after_presentation`, reset by `after_present_event`) and the target is less than half of `Core/AudioBufferSize` ahead (`m_max_throttle_skip_time`).
2. With the speed unlimited (`EmulationSpeed` 0, so `m_throttle_adj_clock_per_sec` is 0, or the throttle hotkey held: `Core::GetIsThrottlerTempDisabled()`), it resets the reference and returns.
3. Otherwise it converts `target_cycle` to a host time from a reference cycle and time, moved forward by whole seconds "to avoid drifting from cumulative rounding errors". If the target is more than `Core/MaxFallback` ms in the past and `Core/CorrectTimeDrift` is off, it moves the reference forward ("relaxing timings"), so a slow host does not race to catch up later.
4. `UpdateVISkip()` marks VI skipping when the target lags by more than half of min(`TimingVariance`, `MaxFallback`); `GetVISkip()` also needs GFX `Hacks/VISkip` and no determinism.
5. `SleepUntil()` sleeps with `Common::PrecisionTimer` when `Core/PrecisionFrameTiming` is on, else `std::this_thread::sleep_until`; on the CPU thread the sleep is counted in `PerformanceMetrics::CountThrottleSleep()`. `Presenter` uses the same `SleepUntil()` from the video thread ([05](05-videocommon.md#14-presentation)).

Pausing resets the throttle (a state-changed callback calls `ResetThrottle()`), so resuming does not try to catch up. A save-state load also resets it.

| Setting (Dolphin.ini `[Core]`) | `Config::Info` | Default | Read in |
|---|---|---|---|
| `EmulationSpeed` | `MAIN_EMULATION_SPEED` | 1.0 (0 = unlimited) | `RefreshConfig()` → `UpdateSpeedLimit()`; `Mixer::RefreshConfig()`. In hardcore mode a value between 0 and 1 is reset to 1.0 |
| `MaxFallback` | `MAIN_MAX_FALLBACK` | 100 (ms) | `RefreshConfig()` |
| `TimingVariance` | `MAIN_TIMING_VARIANCE` | 40 (ms) | `RefreshConfig()` |
| `CorrectTimeDrift` | `MAIN_CORRECT_TIME_DRIFT` | false | `RefreshConfig()` |
| `RushFramePresentation` | `MAIN_RUSH_FRAME_PRESENTATION` | false (added by `16260040`, Oct 2025 [log]) | `RefreshConfig()` |
| `SmoothEarlyPresentation` | `MAIN_SMOOTH_EARLY_PRESENTATION` | false | `Present.cpp` ([05](05-videocommon.md#14-presentation)) |
| `PrecisionFrameTiming` | `MAIN_PRECISION_FRAME_TIMING` | **false on Android** ("concern of increased power usage while on battery", "not yet exposed in the UI on Android"), true elsewhere | `RefreshConfig()` |
| `AudioBufferSize` | `MAIN_AUDIO_BUFFER_SIZE` | 80 (ms) | Throttle skip limit; `Mixer::MixerFifo::Mix()` (granule queue of 4 to `MAX_GRANULE_QUEUE_SIZE`) |
| `AudioFillGaps` | `MAIN_AUDIO_FILL_GAPS` | true | `Mix()`: when the queue empties while running, replays from half a queue back instead of going silent |
| `AudioPreservePitch` | `MAIN_AUDIO_PRESERVE_PITCH` | false (`b1020186`, Jan 2026 [log]) | `Mix()`: when false and the speed is not 1.0, the input rate is multiplied by the speed |
| `OverclockEnable`, `Overclock`, `VIOverclockEnable`, `VIOverclock` | `MAIN_OVERCLOCK_ENABLE` … | false, 1.0, false, 1.0 | `RefreshConfig()`: the product is the overclock factor. This changes emulated timing: emulated behaviour |

The default audio back end on Android is OpenSL ES (`GetDefaultSoundBackend()` in `Source/Core/AudioCommon/AudioCommon.cpp`).

## 10. Save states as a software mechanism

Zone: the file format, threads, slots and versioning are host-side. What any `DoState()` saves, and in what order, is emulated behaviour.

### 10.1 PointerWrap

`class PointerWrap` (`Source/Core/Common/ChunkFile.h`), "Extremely simple serialization framework", with "Zero backwards/forwards compatibility": one function per object, `DoState(PointerWrap& p)`, runs in one of four modes, `Mode::Read`, `Write`, `Measure`, `Verify`.

- `p.Do(x)` copies trivially copyable values (pointers are rejected at compile time since `2ba9af9e`, Feb 2026 [log]); there are overloads for `std::vector`, `std::map`, `std::set`, `std::list`, `std::deque`, strings, `std::optional`, `std::atomic`, `Common::Flag`, and `bool` (always stored as 8 bits).
- `DoArray()`, `DoPointer(x, base, count)` (stores an offset, rejects one out of range on load), `DoEachElement()`, `DoExternal()`.
- `DoMarker("Name")` writes a cookie (0x42 by default); on load a wrong cookie raises "Aborting savestate load..." and switches to `Measure` mode.
- **Failure is a mode switch, not an exception.** Reading or writing past the end, a bad pointer offset or a bad marker sets `Measure`. `LoadFromBuffer()` returns `p.IsReadMode()`, so any failure surfaces after the whole pass, and `LoadAsFromCore()` then calls `UndoLoadState()` "since we could be in an inconsistent state now".

### 10.2 The order of the top-level pass

`DoState()` in `Source/Core/Core/State.cpp`: Wii-or-GameCube flag; memory sizes (a mismatch aborts with "Memory size mismatch!"); `Movie` ("must be done before the video backend"); `g_video_backend->DoState()` ("Begin with video backend, so that it gets a chance to clear its caches", although `Movie` comes before it); `CoreTiming` ("before restoring Hardware"); `HW::DoState()` (the device order is in `Source/Core/Core/HW/HW.cpp`); `PowerPC`; Wii Remotes on Wii; Gecko; RetroAchievements. Each step except the last (RetroAchievements) ends with a `DoMarker()`.

### 10.3 Saving and loading

1. `State::SaveAs()` captures a shared lock on `s_state_saves_in_progress` and calls `Core::RunOnCPUThread()`; on the CPU thread `SaveAsFromCore()` serialises into a buffer sized 110% of the last state ("will often avoid the 'Measure' step"; if too small, `SaveToBuffer()` measures and retries), then hands it to the "Savestate Worker" (`Common::WorkQueueThreadSP`, single producer: "Only the CPU thread manipulates this worker").
2. The worker (`CompressAndDumpState()`) writes a temporary file, the headers and LZ4 data; moves any existing file to `lastState.sav` (the "undo save" backup); saves or deletes the movie's `.dtm`; renames the temporary file into place.
3. `State::LoadAs()` refuses while NetPlay runs ("disabled in Netplay to prevent desyncs") or in hardcore mode; then on the CPU thread `LoadAsFromCore()` waits for pending writes (`WaitForCompletion()`), saves the current state into `s_undo_load_buffer` for "undo load", reads and validates the file, and calls `LoadFromBuffer()`.
4. `ValidateHeaders()` rejects a state from another game (the 6-character game id) and any `STATE_VERSION` other than the current one: there is no migration. States from before version 43 are named by Dolphin version through `s_old_versions`; old LZO-compressed states are still read (bounded since `f662e858`, Nov 2026 [log]).

- **Files:** `<user>/StateSaves/<GameID>.s01` … `.s10` (`MakeStateFilename()`, `NUM_STATES` = 10, slots 1-based), plus `lastState.sav` and `undo.dtm`.
- **Versioning:** `STATE_VERSION` is 192 at the pin, "Last changed in PR 14646". It was 175 in release 2512, 177 in 2603, 191 in 2606 and 192 in 2609 (read from `State.cpp` at each tag) [log]. So a state saved with 2609 loads in a build from the pin, and a state from 2606 does not.
- `UICommon::AddFlushUnsavedDataCallback()` makes "flush unsaved data" wait for pending state writes.

## 11. `Source/Core/Common/`: what a contributor uses

Zone: host-side (the emitters are host code generators used only by the JITs).

| Need | Use | Header |
|---|---|---|
| Log | `ERROR_LOG_FMT(type, ...)`, `WARN_LOG_FMT`, `NOTICE_LOG_FMT`, `INFO_LOG_FMT`, `DEBUG_LOG_FMT` with fmt syntax; levels `LNOTICE` 1 … `LDEBUG` 5. `MAX_EFFECTIVE_LOGLEVEL` is `LDEBUG` only with `_DEBUG` or `DEBUGFAST` (CMake `FASTLOG`), else `LINFO`: **debug logs are compiled out** of release and RelWithDebInfo builds, including the Android app | `Source/Core/Common/Logging/Log.h`, `LogManager.h` |
| Assert | `ASSERT(cond)`, `ASSERT_MSG(type, cond, fmt, ...)` show a panic dialog "Ignore and continue?" and `Crash()` on no; `DEBUG_ASSERT()` and `DEBUG_ASSERT_MSG()` vanish when debug logging is compiled out | `Source/Core/Common/Assert.h` |
| Tell the user | `PanicAlertFmt()`, `PanicAlertFmtT()` (translatable), `SuccessAlertFmt()`, `AskYesNoFmt()`; on screen `OSD::AddMessage()` and `Core::DisplayMessage()` | `Source/Core/Common/MsgHandler.h` |
| Settings | `Config::Info<T>`, `Config::Get()`, `Config::SetBase()`, `SetCurrent()`, `SetBaseOrCurrent()`, layers | `Source/Core/Common/Config/Config.h` ([08](08-config-and-game-inis.md)) |
| Threads | `Common::SetCurrentThreadName()`, `Common::Event`, `Common::Flag`, `Common::WaitableFlag`, `Common::BlockingLoop`, `Common::SPSCQueue`, `Common::WaitableSPSCQueue`, `Common::WorkQueueThread` / `WorkQueueThreadSP` / `AsyncWorkThread`, `Common::TransferableSharedMutex`, `Common::HookableEvent` with `Common::EventHook` | `Source/Core/Common/Thread.h`, `Event.h`, `Flag.h`, `WaitableFlag.h`, `BlockingLoop.h`, `SPSCQueue.h`, `WorkQueueThread.h`, `TransferableSharedMutex.h`, `HookableEvent.h` |
| Lifetime | `Common::ScopeGuard` (with `Dismiss()`), `Common::MoveOnlyFunction` | `Source/Core/Common/ScopeGuard.h`, `Source/Core/Common/Functional.h` |
| Timing | `Common::PrecisionTimer`, `Common::SteadyAwakeClock` | `Source/Core/Common/Timer.h` |
| Memory | `Common::MemArena` (shared-memory views for the emulated address space; `MemArenaAndroid.cpp` uses `ASharedMemory_create` when present, else ashmem), `Common::UniqueBuffer` | `Source/Core/Common/MemArena.h`, `Source/Core/Common/Buffer.h` |
| Files and strings | `File::GetUserPath()`, `File::IOFile`, `File::Exists()`, `File::Rename()`; `IniFile`; `StringUtil.h` helpers | `Source/Core/Common/FileUtil.h`, `Source/Core/Common/IOFile.h`, `Source/Core/Common/IniFile.h`, `Source/Core/Common/StringUtil.h` |
| Serialise | `PointerWrap` (§10) | `Source/Core/Common/ChunkFile.h` |
| Generate code | `Arm64Gen::ARM64XEmitter`, the x86-64 emitter: [03](03-jit-infrastructure.md), [04](04-jitarm64.md) | `Source/Core/Common/Arm64Emitter.h`, `Source/Core/Common/x64Emitter.h` |

## 12. The emulated-behaviour directories: a map only

Zone: **emulated behaviour**, all of it. An AI reads these to diagnose and writes no change.

| Directory | What the code there is |
|---|---|
| `Source/Core/Core/HW/` | Emulated devices and memory: `Memmap.cpp`, `MMIO.cpp`, `SystemTimers.cpp`, `VideoInterface.cpp`, `AudioInterface.cpp`, `ProcessorInterface.cpp`, `GPFifo.cpp`, `DSP.cpp`, `Source/Core/Core/HW/DSPHLE/`, `Source/Core/Core/HW/DSPLLE/`, `Source/Core/Core/HW/DVD/`, `Source/Core/Core/HW/EXI/`, `Source/Core/Core/HW/SI/`, `Source/Core/Core/HW/GCMemcard/`, `Source/Core/Core/HW/WiimoteEmu/`, `Source/Core/Core/HW/WiimoteReal/`, `Source/Core/Core/HW/Triforce/`, and `CPU.cpp` (whose threading is described in §4 and §6) |
| `Source/Core/Core/IOS/` | The Wii system software as emulated: devices, file system, ES, networking, USB |
| `Source/Core/Core/PowerPC/` | Interpreter, cached interpreter, JIT64, JitArm64, MMU, caches, analyst, symbol database, GDB stub; the JITs are in [03](03-jit-infrastructure.md) and [04](04-jitarm64.md) |
| `Source/Core/Core/DSP/` | The low-level DSP core, interpreter, JIT, assembler |
| `Source/Core/Core/HLE/` | High-level replacements for game functions |
| `Source/Core/Core/Boot/` | Booting discs, DOL, ELF, WAD; the emulated BS2 |

## 13. The host interface

Zone: host-side.

`Source/Core/Core/Host.h`: "Host is an abstract interface for communicating things back to the host. The emulator core is treated as a library". Each front end defines the free functions: `Host_Message()`, `Host_UpdateTitle()`, `Host_UpdateDisasmDialog()`, `Host_PPCSymbolsChanged()`, `Host_PPCBreakpointsChanged()`, `Host_JitCacheInvalidation()`, `Host_JitProfileDataWiped()`, `Host_RequestRenderWindowSize()`, `Host_RendererHasFocus()`, `Host_RendererHasFullFocus()`, `Host_RendererIsFullscreen()`, `Host_UIBlocksControllerState()`, `Host_TASInputHasFocus()`, `Host_YieldToUI()`, `Host_TitleChanged()`, `Host_GetPreferredLocales()`, the Discord functions and `Host_CreateGBAHost()`.

| Front end | File | `Host_Message(WMUserJobDispatch)` | `WMUserStop` |
|---|---|---|---|
| Qt | `Source/Core/DolphinQt/Host.cpp` | Wakes the Qt event dispatcher; `Main.cpp` runs `Core::HostDispatchJobs()` when the loop is about to block | Emits `RequestStop` |
| NoGUI | `Source/Core/DolphinNoGUI/MainNoGUI.cpp` and the `Platform*.cpp` loops | Each platform loop calls `HostDispatchJobs()` | — |
| Android | `Source/Android/jni/MainAndroid.cpp` | Sets `s_update_main_frame_event`; the `Run()` loop waits on it and dispatches | Queues `Core::Stop` as a host job |
| Tool, tests, DSP tool | `Source/Core/DolphinTool/ToolHeadlessPlatform.cpp`, `Source/UnitTests/StubHost.cpp`, `Source/DSPTool/StubHost.cpp` (built with `DSPTOOL`) | Stubs | — |

A new `Host_` function must be added to all six, or one target fails to link.

## Invariants

- **I1. Only the CPU thread touches emulated state, unless the toucher holds the CPU thread's role.** Enforced by `CPUThreadGuard` and `CPUManager::PauseAndLock()`; assumed by `CoreTimingManager::GetTicks()` and `ScheduleEvent()` (asserts). Broken: torn reads of PowerPC or memory state, JIT cache corruption.
- **I2. `PauseAndLock()` order is CPU, DSP, FIFO; unlock is DSP, then CPU** (`Core.cpp`). Broken: deadlock, because the CPU thread can wait for audio and video.
- **I3. `m_stepping_lock` is taken before `m_state_change_lock`** (`Source/Core/Core/HW/CPU.h`). Broken: deadlock.
- **I4. Code that blocks the CPU thread must not wait for the CPU thread.** The video thread cannot use `CPUThreadGuard` safely (`458bb05a` [log]: "threads the CPU thread might block on, like the GPU thread"); the DSP thread falls under the same words, since `PauseAndLock()` says the CPU thread can wait for audio [inferred]. Broken: deadlock at pause or save state.
- **I5. Core events are registered during init, with unique names, and carry no pointers in `userdata`** (`RegisterEvent()` assert, `CoreTiming.h` comment). Broken: "Lost event from savestate", or a crash after load.
- **I6. Every `DoState()` reads exactly what it writes, in the same order, and a change bumps `STATE_VERSION`** (`State.cpp` comment "Don't forget to increase this"). Broken: marker mismatch on load, or silently wrong state.
- **I7. Boot-time settings are copied into `System` once** (`System::Initialize()`). Broken expectation: a live change of dual core or MMU does nothing until the next boot.
- **I8. `Core::Stop()` is final.** `PowerDown` "cannot be stopped"; `CPUManager::Init()` must not overwrite it (`0436c9f6` [log]). Broken: a hang when a game is stopped while booting.
- **I9. Settings changed for one run go into the `CurrentRun` layer and are cleared by `BootManager::RestoreConfig()`.** Broken: a per-boot adjustment leaks into the user's settings (§5 shows one that does, by design: `DSP/DSPThread`).

## Pitfalls

- **P1. Blocking `RunOnCPUThread()`.** It had a `wait_for_completion` flag with a static completion flag that raced between callers (`2d9f317f`, Nov 2025), and was then made always non-blocking (`201aa659`, Feb 2026) [log]. A caller that needs the result must arrange its own wait, as `State.cpp` does with the save-task lock.
- **P2. Scheduling from another thread with CPU-thread time.** Reading `global_timer` off the CPU thread raced with `Advance()` (`c597c703`) [log]. Pass relative times with `FromThread::NON_CPU`.
- **P3. Overwriting a stop during boot** (`0436c9f6`) [log].
- **P4. Moving a value and then using it.** `LoadAsFromCore()` used a moved-from filename; "This use-after-move error inhibits the use of savestates during the Dolphin TAS Movie creation process" (`5797b943`, Jun 2026) [log].
- **P5. Trusting save-state contents.** Legacy LZO headers controlled both the input length and the output buffer size (`f662e858`); restored FIFO pointers were unchecked (`f5438ce0`, [05](05-videocommon.md#pitfalls)); the NAND part of states was rewritten after a path-traversal report (`d35fe1b7`, merged as `79322e77`) [log]. Validate every offset and length read in `DoState()`.
- **P6. Serialising a pointer.** `PointerWrap::Do()` with a pointer compiled before `2ba9af9e` [log]; use `DoPointer()` with a base.
- **P7. Static initialisation across libraries.** `PerformanceMetrics` as a global raced with VideoCommon's statics (`f9c3f06f`) [log]. Put new per-run objects in `Core::System`.
- **P8. Expecting debug logs or `DEBUG_ASSERT` in an Android build.** RelWithDebInfo without `FASTLOG` compiles them out (§11).
- **P9. Stale comments at the pin** [inferred]: the `BootManager.cpp` header still describes the call sequence from "DolphinWX: FrameTools.cpp StartGame"; `PauseAndLock()` still cites `s_efbAccessRequested`, which no longer exists.

## How to change it

Zone: §3–§7, §9's host mechanics, §10's container and §13 are host-side work an AI may help with, disclosed. New core events, `DoState()` contents and anything in §12 are emulated behaviour and out of bounds ([00-ai-rules](../00-ai-rules.md#dolphin)).

- **Call into the core from a front end or Android.** From the host thread, wrap emulated-state access in `Core::CPUThreadGuard guard(system);` and pass `guard` to functions that take one; for work that must run on the CPU thread, `Core::RunOnCPUThread(system, [...] { ... })`. Never hold the guard across UI waits.
- **React to a setting on the CPU thread.** Register with `CPUThreadConfigCallback::AddConfigChangedCallback()` in the owner's `Init()`, store the ID, remove it in `Shutdown()` (as `CoreTimingManager::Init()` and `Shutdown()` do).
- **Add a host thread.** Name it with `Common::SetCurrentThreadName()`; for a queue, prefer `Common::WorkQueueThread` (or the single-producer `WorkQueueThreadSP` when one thread feeds it), started in an `Init()` and stopped in a `Shutdown()` that `EmuThread()`'s scope guards reach.
- **Add a member that must survive a save state** (the member itself is emulated behaviour; the mechanics are these): add a `p.Do(...)` call for it to the owner's `DoState()` at a fixed place, add a `DoMarker()` if it starts a new block, and bump `STATE_VERSION` with the pull-request number in its comment, in the same commit (`82a31712` shows the shape: the `DoState()` change and the bump from 191 to 192 together) [log]. Test save, load, and load of an old state (it must be refused cleanly).
- **Add a `Host_` function:** declare it in `Host.h`, implement it in the six files of §13.

## How to check

- **Unit tests:** `Source/UnitTests/Core/CoreTimingTest.cpp` covers scheduling, cross-thread events, slice shortening and clock changes; build and run the `unittests` target ([01](01-tree-build-contributing.md#how-to-check)).
- **Thread names** in a debugger, or `adb shell top -H -p <pid>` on Android, show which of §5's threads are busy.
- **Logs** (log type CONSOLE, BOOT): "Starting core = … mode", "CPU Thread separate = Yes/No" at boot; "Stop [Main Thread] ---- Shutting down ----", "Wait for Video Loop to exit ...", "GPU thread stopped.", "---- Shutdown complete ----" at stop. A stop that hangs stops after the last line printed.
- **Pacing:** "Core can not keep up with timings! [relaxing timings by … us]" (DEBUG level, so only with `FASTLOG` or a debug build); the frame-time and speed overlays ([05](05-videocommon.md#15-performance-metrics-and-statistics)).
- **Save states:** the on-screen messages quoted in §10 name the failing check; "Error: After "X", found … instead of save marker" names the block that read too much or too little.
- **Determinism:** "Want determinism <- true/false" (NOTICE, COMMON) when a movie or NetPlay starts or ends.

## In flux at the pin

- The thread structure was reworked in Oct 2025 – Feb 2026: `6416b0a6` (emulation thread becomes the CPU thread), `700abd68` (AsyncRequests passthrough at start), `9f0a5c2a`, `201aa659` [log].
- `Core::System` is still being made the owner of former globals (`f9c3f06f`, Mar 2026; `2aba2319` the same day only moved `System.h` to forward declarations) [log].
- `STATE_VERSION` moves often (§10.3).

## Terms

- **CPU thread:** the thread that runs `CPUManager::Run()`; in single core it also runs video ("CPU-GPU thread").
- **Host thread:** the front end's UI thread, or on Android the thread in `Run()`; the core no longer tracks it.
- **Stepping:** `CPU::State::Stepping`, the CPU thread idle and waiting; shown to the user as Paused.
- **Pause-and-lock:** pausing the CPU (and audio and video) and taking the CPU thread's role.
- **Host job:** a function queued with `QueueHostJob()` for the host thread.
- **Slice:** the cycles between two `CoreTiming::Advance()` calls, at most `MAX_SLICE_LENGTH`.
- **Throttle:** `CoreTimingManager::Throttle()`, the sleep that holds emulation to the speed limit.
- **Layer:** one source of settings in the config system ([08](08-config-and-game-inis.md#4-layers-and-their-precedence)).

## Not covered

- The emulated devices, the JIT and interpreter internals, IOS, the DSP emulators, and what any core event does: emulated behaviour, named only.
- `Movie.cpp`, NetPlay (`NetPlayClient.cpp`, `NetPlayServer.cpp`), `AchievementManager.cpp`, `MemoryWatcher.cpp` and the GDB stub, beyond the calls named.
- `FifoManager` and `AsyncRequests`: [05](05-videocommon.md#4-threads-queues-and-where-the-cpu-waits).
- the MemArena*.cpp files in `Source/Core/Common/` and `MemTools.cpp` (fault handling) beyond their names: [03](03-jit-infrastructure.md).
- The desktop front ends' threads beyond host-job dispatch. Android's Java side: [07](07-android-app.md).
- Nothing here was measured on the Fold 7.
