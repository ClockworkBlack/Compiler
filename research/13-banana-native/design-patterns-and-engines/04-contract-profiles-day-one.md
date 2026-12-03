# 04 · Control contract, profile schema, day-one strategy

> Part of the [design-patterns study](README.md) in [report 13](../README.md). Read its status box first: where this file and [STATE.md](../../STATE.md) disagree, STATE.md wins. Nothing here is built yet: it is a design sketch.

## Contract `f7.launch@1`

Carried as intent extras on an explicit component, all under the prefix `f7.`:

```
f7.contract=1 (int)            f7.title=<id> (string)
f7.profile=<name>              f7.driver=system|<adrenotools zip name>
f7.cap=20|24|30|40|60|120 (int) f7.screen=inner|cover
f7.status_uri=<content URI or file path>  f7.session=<uuid>
```

- Unknown keys are ignored. `f7.contract` is bumped only on an incompatible change.
- *Repository note:* `f7.cap` lists every value any engine might take. Each engine must refuse or round what it cannot hold: Ocarina's real caps are 60, 30 and 20 only, and GameNative F7's caps are divisors of 120 Hz.

## Status `f7.status@1`

JSONL that the engine writes once per second to its own `files/f7/status-<session>.jsonl`, pulled by the shell over adb:

```
{"t":…,"fps":…,"ft_p50":…,"ft_p99":…,"late_per_min":…,"thermal_status":…,"headroom":…,"gpu_mhz":…,"batt_c":…,"charging":…}
```

- **Security:** a broadcast alternative works only between the owner-signed builds, using a `signature`-level permission. That is the real advantage of signing every F7 build with one key [inferred].
- **What already implements parts of it:** the Banana Native F7 patches log battery temperature and charging state, and set the cap and floor. GameNative F7 does caps and headroom stepping. `kit/` has the late-frame floor test and the heat log.

## Profile schema (one manifest → engine-native files)

```yaml
compiler/manifest@3:
  title: nfl-street-reborn
  route: gamecube-dolphin
  targets: {fps: 60, late_per_min_max: 2}
  engines:
    dolphin:   {gameid: "<from Properties>", ini: {"Video_Settings": {...}}}
    banana:    {titleid: 0400486024DEC000, version: "2.0", settings: {...}, env: {DM_...: ...}}
    gamenative:{app_id: 271590, container: {fps_limiter: 30, driver: "..."}}
    port:      {cvars_json: {...}}
  provenance: {status: provisional|measured, label: "[F7]", date: ...}
```

*Repository note:* the kit's current schema is `compiler/manifest@2` (one file per game in `kit/manifests/`, with `paths`, `settings_in_app`, `frame_pacing`, `targets` and `results`). This sketch would be its next version.

## Day-one strategy

1. Start from a generic default per engine.
2. Run the ladder: native port → Banana Native F7 → GameNative F7 → stream. (*Repository note:* the kit already routes by content type first; see the status box.)
3. Match crash signatures (log-digest regex → known fix).
4. Profiles start `provisional` and become `measured` only after a cool-start, unplugged run.
5. The release watcher also tracks Banana Native's per-game README and the Peanuts Native/Hokkaido releases, since profiles flow between them (87 Peanuts profiles were imported into Banana Native) [doc].

## Update management

- Pin each engine's signing-certificate SHA-256 in the manifest, and refuse an update whose certificate changed. That would have flagged the 30 Nov Banana Native key change automatically.
- Verify the APK's SHA-256.
- Install through `PackageInstaller` sessions. Unattended updates (`USER_ACTION_NOT_REQUIRED`) came with Android 12, and update ownership with Android 14 [doc, platform].
- Sign F7 builds with an APK Signature Scheme v3.1 lineage (`apksigner rotate`), so a future key change is a rotation, not a reinstall [doc, platform].
- Obtainium is the prior art for source-pinned updating [lead].
