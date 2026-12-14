"""runinfo: how each Windows program runs, from F7 Wine's process.start and process.env events
(patch 0025, build 7029 on), and from the fex.config and fex.app events of the one-off build 7015.

The events here are made up for the tests; none comes from a real phone or account."""

import json
import unittest

import helpers  # noqa: F401  (puts kit/ on sys.path)

from f7kit import runinfo, winediag

INTERMEDIATE = ('{ "Config": { "Multiblock": "1", "X87ReducedPrecision": "1", "TSOEnabled": "1", '
                '"VectorTSOEnabled": "0", "MemcpySetTSOEnabled": "0", "HalfBarrierTSOEnabled": "1" } }')
PERFORMANCE = INTERMEDIATE.replace('"TSOEnabled": "1"', '"TSOEnabled": "0"').replace(
    '"HalfBarrierTSOEnabled": "1"', '"HalfBarrierTSOEnabled": "0"')
STRICT_APP = ('{ "Config": { "Multiblock": "0", "X87ReducedPrecision": "0", "TSOEnabled": "1", '
              '"VectorTSOEnabled": "1", "MemcpySetTSOEnabled": "1", "HalfBarrierTSOEnabled": "1" } }')
GAME_VARS = {"TU_DEBUG": "noconform,nolrz", "WRAPPER_VK_VERSION": "1.3.284", "WINEESYNC": "1",
             "DXVK_CONFIG": '""'}


def event(ev, pid, exe, **members):
    out = {"t": "2026-12-14T10:00:00.100Z", "pid": pid, "tid": pid + 4, "exe": exe, "src": "kernelbase", "ev": ev}
    out.update(members)
    return out


def process(pid, exe, arch="x86_64", main_cfg=INTERMEDIATE, env="", app_cfg=None, variables=None, vmd=(0, 0),
            image=None):
    out = [event("process.start", pid, exe, pe_arch=arch, machine="0x8664" if arch != "arm64" else "0xaa64",
                 image=image or f"A:\\{exe}", f7=15, vmd_access=vmd[0], vmd_ranges=vmd[1]),
           event("fex.config", pid, exe, dir="Z:\\home\\xuser\\.fex-emu\\", main=main_cfg is not None,
                 main_cfg=main_cfg or "", env=env)]
    if app_cfg is not None:
        out.append(event("fex.app", pid, exe, app_file=f"{exe}.json", app_cfg=app_cfg))
    if variables is not None:
        out.append(event("process.env", pid, exe, vars=variables))
    return out


class LayersTest(unittest.TestCase):
    def test_later_layers_win(self):
        fex = runinfo.effective_fex("Game.exe", INTERMEDIATE, STRICT_APP, "FEX_MULTIBLOCK=1;FEX_SMCCHECKS=full")
        self.assertEqual(fex["TSOEnabled"], {"value": "1", "from": "Game.exe.json"})
        self.assertEqual(fex["VectorTSOEnabled"]["value"], "1")
        self.assertEqual(fex["Multiblock"], {"value": "1", "from": "a FEX_ variable"})
        self.assertEqual(fex["SMCChecks"], {"value": "full", "from": "a FEX_ variable"})
        self.assertEqual(fex["VolatileMetadata"], {"value": "1", "from": "FEX's default"})

    def test_config_json_alone(self):
        fex = runinfo.effective_fex("Game.exe", PERFORMANCE)
        self.assertEqual(fex["TSOEnabled"], {"value": "0", "from": "Config.json"})
        self.assertEqual(fex["X87ReducedPrecision"]["value"], "1")

    def test_app_overrides_block_takes_the_first_match(self):
        text = json.dumps({"Config": {"TSOEnabled": "0"},
                           "AppOverrides": {"Launch*.exe": {"TSOEnabled": "1"}, "*": {"Multiblock": "0"}}})
        self.assertEqual(runinfo.parse_config_text(text, "Launcher.exe")[0], {"TSOEnabled": "1"})
        self.assertEqual(runinfo.parse_config_text(text, "Game.exe")[0], {"TSOEnabled": "0", "Multiblock": "0"})

    def test_a_text_cut_short_is_still_read(self):
        options, whole = runinfo.parse_config_text(INTERMEDIATE[:70], "Game.exe")
        self.assertFalse(whole)
        self.assertEqual(options, {"Multiblock": "1", "X87ReducedPrecision": "1"})

    def test_unknown_variables_keep_their_names(self):
        self.assertEqual(runinfo.parse_env_text("FEX_TSOENABLED=1;FEX_APP_CONFIG=C:\\x.json;HOME=/x"),
                         {"TSOEnabled": "1", "FEX_APP_CONFIG": "C:\\x.json"})


class ProgramsTest(unittest.TestCase):
    def test_one_entry_per_process_with_its_layers(self):
        events = (process(10, "explorer.exe", arch="arm64ec", image="C:\\windows\\explorer.exe")
                  + process(20, "RockstarService.exe", app_cfg=STRICT_APP)
                  + process(30, "GTA5.exe", variables=GAME_VARS))
        progs = runinfo.programs(events)
        self.assertEqual([p["exe"] for p in progs], ["explorer.exe", "RockstarService.exe", "GTA5.exe"])
        self.assertEqual(progs[1]["fex"]["Multiblock"], {"value": "0", "from": "RockstarService.exe.json"})
        self.assertIsNone(progs[0]["vars"])
        self.assertEqual(progs[2]["vars"]["TU_DEBUG"], "noconform,nolrz")

    def test_events_from_an_older_build_give_nothing(self):
        old = [event("process.start", 5, "GTA5.exe", machine="0x8664", image="A:\\GTA5.exe", f7=14)]
        self.assertEqual(runinfo.programs(old), [])
        self.assertEqual(runinfo.findings(old), [])


class NotesTest(unittest.TestCase):
    def notes(self, **kw):
        return runinfo.notes(runinfo.programs(process(30, "GTA5.exe", **kw))[0])

    def text(self, **kw):
        return " | ".join(t for _lv, t in self.notes(**kw))

    def test_the_default_preset_raises_no_warning(self):
        lines = self.notes(variables=GAME_VARS)
        self.assertEqual([lv for lv, _ in lines if lv == "warn"], [])
        text = " | ".join(t for _lv, t in lines)
        self.assertIn("TSO on (Config.json), half barrier 1, vector 0, memcpy 0", text)
        self.assertIn("LRZ is off", text)
        self.assertIn("no present-mode variable", text)
        self.assertIn("no volatile metadata", text)

    def test_tso_off_is_a_warning_and_names_its_device(self):
        lines = self.notes(main_cfg=PERFORMANCE, variables={})
        warn = [t for lv, t in lines if lv == "warn"]
        self.assertEqual(len(warn), 1)
        self.assertIn("TSO off (Config.json)", warn[0])
        self.assertIn("Xiaomi 17T Pro", warn[0])
        self.assertIn("half-barrier", warn[0])

    def test_risky_fex_values(self):
        text = self.text(env="FEX_MULTIBLOCK=0;FEX_SMCCHECKS=0;FEX_ENABLECODECACHINGWIP=1", variables={})
        self.assertIn("Multiblock off (a FEX_ variable)", text)
        self.assertIn("SMCChecks none (a FEX_ variable)", text)
        self.assertIn("code-map capture is on", text)

    def test_a_variable_that_overrides_the_program_file(self):
        text = self.text(app_cfg=STRICT_APP, env="FEX_TSOENABLED=0", variables={})
        self.assertIn("GTA5.exe.json sets TSOEnabled, but FEX_ variables set them too and win", text)
        self.assertIn("TSO off (a FEX_ variable)", text)
        self.assertIn("FEX reads GTA5.exe.json", self.text(app_cfg=STRICT_APP, variables={}))

    def test_volatile_metadata(self):
        self.assertIn("volatile metadata (120 instructions, 4 ranges)", self.text(vmd=(120, 4), variables={}))
        off = self.notes(vmd=(120, 4), env="FEX_VOLATILEMETADATA=0", variables={})
        self.assertIn("warn", [lv for lv, _ in off])

    def test_run_variables(self):
        text = self.text(variables={
            "TU_DEBUG": "noconform", "MESA_VK_WSI_PRESENT_MODE": "fifo", "VKD3D_FRAME_RATE": "30",
            "WINEFSYNC": "1", "PROTON_NO_NTSYNC": "1", "WRAPPER_VMEM_MAX_SIZE": "4096",
            "DXVK_CONFIG": "dxgi.maxDeviceMemory=4096;dxgi.maxSharedMemory=1536",
            "VKD3D_CONFIG": "no_upload_hvv", "VKD3D_SWAPCHAIN_PRESENT_MODE": "FIFO"})
        for part in ("TU_DEBUG=noconform: LRZ is on", "present mode variable: fifo", "VKD3D_FRAME_RATE=30 reached",
                     "WINEFSYNC=1 does nothing", "ntsync is off", "Max Device Memory 4096 MB",
                     "dxgi.maxDeviceMemory=4096", "no_upload_hvv", "VKD3D_SWAPCHAIN_PRESENT_MODE=FIFO"):
            self.assertIn(part, text)

    def test_native_code_gets_no_fex_notes(self):
        lines = self.notes(arch="arm64ec", main_cfg=PERFORMANCE, variables={})
        self.assertNotIn("TSO", " | ".join(t for _lv, t in lines))


class FindingsTest(unittest.TestCase):
    def test_findings_and_the_sync_line(self):
        events = (process(10, "explorer.exe", arch="arm64ec", image="C:\\windows\\explorer.exe")
                  + process(30, "GTA5.exe", variables=GAME_VARS)
                  + process(31, "GTA5.exe", variables=GAME_VARS))
        logcat = "I ProcessOutput: ntsync: no usable /dev/ntsync, using userspace ntsync."
        found = runinfo.findings(events, [logcat])
        titles = [f["title"] for f in found]
        self.assertEqual(titles[0], "How GTA5.exe[30] runs: x64 code, all of it translated by FEX")
        self.assertEqual(sum(t.startswith("How GTA5.exe") for t in titles), 1)  # the same set-up is told once
        self.assertIn("Programs by code type: 1 arm64ec, 2 x86_64", titles)
        self.assertIn("Wine synchronises through userspace ntsync", titles)

    def test_sync_modes(self):
        self.assertEqual(runinfo.sync_mode(["ntsync: up and running."]), "kernel ntsync (/dev/ntsync)")
        self.assertEqual(runinfo.sync_mode(["wineserver: using server-side synchronization."]),
                         "the wineserver (no ntsync)")
        self.assertIsNone(runinfo.sync_mode(["nothing here"]))

    def test_analyze_carries_them(self):
        lines = "\n".join(json.dumps(e) for e in process(30, "GTA5.exe", main_cfg=PERFORMANCE, variables=GAME_VARS))
        rep = winediag.analyze([("wine-events.log", "events", lines)])
        hit = [f for f in rep["findings"] if f["title"].startswith("How GTA5.exe")]
        self.assertEqual(len(hit), 1)
        self.assertEqual(hit[0]["level"], "warn")
        report = winediag.format_report(rep)
        self.assertIn("TSO off (Config.json)", report)
        self.assertIn("pe_arch=x86_64", report)



class ForkStackTest(unittest.TestCase):
    """F7 Wine 7029: the FEX variables are fields of process.start, and there is no fex.config."""

    def start(self, **fex):
        fields = dict(fex_tso="1", fex_vtso="unset", fex_multiblock="1", fex_smc="unset", fex_x87="1",
                      fex_app_file="none")
        fields.update(fex)
        return [event("process.start", 300, "GTA5_Enhanced.exe", pe_arch="x86_64", machine="0x8664",
                      image="A:\\GTA5_Enhanced.exe", f7=25, vmd_access=50, vmd_ranges=9, **fields),
                event("process.env", 300, "GTA5_Enhanced.exe", vars={"TU_DEBUG": "noconform", "WINEESYNC": "1"})]

    def test_fields_of_process_start_become_the_fex_settings(self):
        p = runinfo.programs(self.start())[0]
        self.assertEqual(p["fex"]["TSOEnabled"], {"value": "1", "from": "a FEX_ variable"})
        self.assertEqual(p["fex"]["X87ReducedPrecision"]["value"], "1")
        # not set by a variable: the log cannot say whether Config.json or FEX's default decides
        self.assertEqual(p["fex"]["SMCChecks"]["from"], runinfo.NOT_IN_LOG)
        self.assertEqual(p["app_file"], "")
        text = " ".join(t for _level, t in runinfo.notes(p))
        self.assertIn("volatile metadata (50 instructions, 9 ranges)", text)
        self.assertIn("TSO on (a FEX_ variable)", text)
        self.assertIn("LRZ is on", text)
        self.assertNotIn("no Config.json", text)

    def test_tso_off_and_a_per_program_file_are_said(self):
        p = runinfo.programs(self.start(fex_tso="0", fex_app_file="found"))[0]
        notes = runinfo.notes(p)
        self.assertTrue(any(level == "warn" and "TSO off" in t for level, t in notes))
        self.assertTrue(any("AppConfig/GTA5_Enhanced.exe.json" in t for _level, t in notes))


if __name__ == "__main__":
    unittest.main()
