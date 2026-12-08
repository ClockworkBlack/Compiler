"""Command line: python3 kit/f7.py <command> [options]. Run with -h for the list."""

from __future__ import annotations

import argparse
from pathlib import Path
import datetime
import json
import os
import random
import re
import sys
import time
from typing import Dict, List, Optional

from . import (__version__, bench, chain, chainindex, fold, inbox, plan, prep, classify, doctor, gnrun, heat, heatlog, importer, ladder,
               library, log,
               manifest, maps,
               nfl, recall, routes, sources, stats, thermal, verify, watch, winediag)
from .adb import Adb, AdbError, quote
from .manifest import ManifestError

EXIT_OK, EXIT_ERROR, EXIT_USAGE, EXIT_DEVICE, EXIT_FAIL, EXIT_INTERRUPTED = 0, 1, 2, 3, 4, 130


def _adb(args) -> Adb:
    return Adb(serial=args.serial, adb_path=args.adb)


def _print_json(obj) -> None:
    print(json.dumps(obj, indent=2, default=str))


def _ask(args, prompt: str) -> str:
    if getattr(args, "yes", False):
        return ""
    if not sys.stdin.isatty():
        raise ManifestError(f"needs an answer ({prompt.strip()}) but input is not a terminal: use --yes")
    return input(prompt)


# ── commands ─────────────────────────────────────────────────────────────────

def cmd_doctor(args) -> int:
    s = log.get()
    rep = doctor.run(_adb(args))
    print(doctor.render(rep))
    out = args.out or s.path("doctor.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(rep, fh, indent=2)
    s.artifact("device report", out)
    print(f"\nDevice report: {out}  (use it with: f7 plan --device {out})")
    return EXIT_OK


def cmd_classify(args) -> int:
    s = log.get()
    results = []
    for p in args.paths:
        if not os.path.exists(p):
            s.error(f"{p}: no such file or folder")
            continue
        with s.action("classify", path=p) as res:
            c = classify.classify_path(p)
            res.update(kind=c.get("kind"), arch=c.get("arch"), platforms=c.get("platforms"))
        results.append(c)
        if not args.json:
            print(f"{p}: {c.get('kind')} {c.get('os') or ''} {c.get('arch') or ''}".rstrip())
            for k in ("machine", "subsystem", "hybrid", "interp", "page_16k_ready", "abis", "game_id", "title",
                      "game_code", "format", "platforms", "note", "error"):
                if c.get(k) not in (None, [], ""):
                    print(f"  {k}: {c[k]}")
            for mp in c.get("main_programs", [])[:12]:
                print(f"  program: {mp['name']} [{mp['kind']} {mp.get('os') or ''} {mp.get('arch') or ''}]")
    if args.json:
        _print_json(results)
    return EXIT_OK if results else EXIT_USAGE


def _project(pid: Optional[str]) -> Dict:
    if not pid:
        return {}
    for p in watch.load_projects():
        if p["id"] == pid or p["repo"].lower() == pid.lower():
            return p
    raise ManifestError(f"no tracked project '{pid}' in kit/watch/projects.json")


def cmd_plan(args) -> int:
    s = log.get()
    items: List[Dict] = []
    release: Dict = {}
    if args.path:
        for p in args.path:
            items.append(classify.classify_path(p))
    if args.assets:
        items += [classify.classify_name(n.strip()) for n in args.assets.split(",") if n.strip()]
    if args.release_json:
        with open(args.release_json, encoding="utf-8") as fh:
            release = json.load(fh)
        assets = release.get("assets", [])
        items += [a if "kind" in a else classify.classify_name(a["name"]) for a in assets]
    if not items:
        raise ManifestError("give --path, --assets or --release-json")
    proj = _project(args.project)
    paths = routes.select(items, family=proj.get("family") or args.family,
                          has_source=proj.get("source", True) if proj else args.source)
    if proj.get("android_port"):
        paths = routes.add_android_port(paths, _project(proj["android_port"])["repo"])
    dev = doctor.load(args.device)
    notes = []
    if dev:
        if (dev.get("ram_gb") or 16) < 14:
            notes.append("12 GB phone: the Switch 2 runner needs its RAM saver settings")
        if dev.get("page_size") == 16384:
            notes.append("16 KB pages: APKs must have 16 KB-aligned libraries")
        if (dev.get("sdk") or 0) >= 37:
            notes.append("Android 17: prefer a GameNative build with PR #2520 (the safe choice; FPS 06); never pick Vortek")
    draft = {
        "schema": manifest.SCHEMA,
        "id": args.id or re.sub(r"[^a-z0-9]+", "-", (proj.get("id") or release.get("project") or "new-release").lower()),
        "title": args.title or proj.get("name") or proj.get("repo") or release.get("name") or "New release",
        "status": "draft",
        "upstream": {"repo": proj.get("repo"), "family": proj.get("family")} if proj else None,
        "release": {"tag": release.get("tag"), "published": release.get("published"), "url": release.get("url")} if release else None,
        "assets": [{k: i.get(k) for k in ("name", "kind", "os", "arch") if i.get(k) is not None} for i in items],
        "paths": [dict(p, status=p["status"]) for p in paths],
        "device_notes": notes,
        "results": [],
    }
    best = next((p for p in paths if p["status"] in ("ready", "experimental")), paths[0])
    tmpl = manifest.load("template:" + best["template"])
    tpath = tmpl["paths"][0]
    print(f"Plan for {draft['title']}:\n")
    for p in paths:
        mark = "->" if p is best else "  "
        print(f" {mark} rank {p['rank']} [{p['status']}] {p['title']}" + (f"  ({', '.join(p['assets'])})" if p['assets'] else ""))
        for n in p["notes"]:
            print(f"        - {n}")
    for n in notes:
        print(f"  ! {n}")
    print(f"\nDay one with '{best['title']}' (template {best['template']}):")
    for step in tpath.get("settings_in_app", []):
        print(f"  - {step}")
    if tmpl.get("ab_tests"):
        print("\nThen measure, one change at a time (f7 ab):")
        for t in tmpl["ab_tests"]:
            print(f"  - {t['id']}: {t['question']}")
    draft["paths_template"] = best["template"]
    out = args.write or s.path("plan.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(draft, fh, indent=2)
    s.artifact("manifest draft", out)
    print(f"\nManifest draft: {out}  (add launch details, then: f7 validate {out})")
    return EXIT_OK


def cmd_manifests(args) -> int:
    for mid in manifest.all_ids():
        m = manifest.load(mid)
        p = (m.get("paths") or [{}])[0]
        print(f"{mid:34} {m.get('title')}  [{p.get('backend')}, {p.get('status')}]")
    return EXIT_OK


def cmd_validate(args) -> int:
    s = log.get()
    ids = args.ids or manifest.all_ids()
    bad = 0
    for mid in ids:
        probs = manifest.validate(manifest.load(mid))
        s.record("validate", manifest=mid, problems=probs)
        if probs:
            bad += 1
            print(f"FAIL {mid}")
            for pr in probs:
                print(f"     - {pr}")
        else:
            print(f"OK   {mid}")
    return EXIT_USAGE if bad else EXIT_OK


BACKEND_TEMPLATES = {"gamenative": "gamenative-x64", "android": "native-apk", "dolphin": "gamecube-dolphin",
                     "banana-native": "switch2-runner", "moonlight": "stream"}


def _target(ref: str, rank: Optional[int] = None):
    """A manifest id or path, or a library id (a game you imported or registered), as (manifest, path).
    The library's launch values (your store copy, custom-game id, package, file) go on top."""
    s = log.get()
    entry = None
    try:
        m = manifest.load(ref)
        entry = library.for_manifest(m["id"])
    except ManifestError:
        entry = library.get(ref)
        if not entry:
            raise
        tmpl = manifest.load("template:" + BACKEND_TEMPLATES.get(entry.get("backend"), "gamenative-x64"))
        m = dict(tmpl, id=ref, title=entry.get("title") or ref, template=False)
        if entry.get("manifest"):
            try:
                m = manifest.load(entry["manifest"])
            except ManifestError:
                s.warn(f"library entry {ref} names manifest {entry['manifest']}, which does not exist: using a template")
    path = dict(manifest.pick_path(m, rank))
    if entry:
        path["launch"] = library.resolve_launch(path.get("launch", {}), entry)
        s.record("launch.library", ref=ref, launch=path["launch"])
    return m, path


def _arm(m: Dict, args) -> Optional[Dict]:
    if not getattr(args, "ab", None):
        return None
    test = manifest.find_test(m, args.ab)
    return test[args.arm]


def _launch(adb: Adb, m: Dict, path: Dict, arm: Optional[Dict], dry: bool, gn_package: str) -> None:
    s = log.get()
    args_list, desc = manifest.launch_args(m, path, arm, gn_package)
    line = manifest.shell_line(args_list)
    s.info(f"Launch: {desc}")
    s.record("launch.command", manifest=m.get("id"), line=line, arm=(arm or {}).get("label"))
    if dry:
        print(f"adb shell {quote(line)}")
        return
    adb.ensure_device()
    out = adb.shell(line, check=True, label="launch")
    s.debug(out.strip())
    if re.search(r"Error|Exception|not started|No activities found", out):
        s.raw("launch-output", out)
        raise AdbError(f"the launch was refused: {out.strip()[:300]}")


def cmd_launch(args) -> int:
    m, path = _target(args.manifest, args.rank)
    _launch(_adb(args), m, path, _arm(m, args), args.dry_run, args.gn_package)
    return EXIT_OK


def manifest_floor(m: Optional[Dict]) -> Optional[float]:
    """The floor a manifest's `targets` block names, when it names one: `sustained_fps` (GTA V's 30). A block that
    splits by scene (Ocarina's light 30, outdoor 20) names none: give --floor for the scene measured."""
    t = (m or {}).get("targets") or {}
    v = t.get("sustained_fps")
    return float(v) if isinstance(v, (int, float)) and v > 0 else None


def _bench_from_args(args, adb: Adb, label: str, out_dir: str, m: Optional[Dict] = None,
                     path: Optional[Dict] = None, arm_label: Optional[str] = None,
                     extra_meta: Optional[Dict] = None) -> Dict:
    pkg = args.package
    target = args.target
    refresh = args.refresh
    floor = getattr(args, "floor", None)
    meta = dict({"manifest": m.get("id") if m else None, "variant": arm_label}, **(extra_meta or {}))
    if m and path:
        pkg = pkg or manifest.bench_package(m, path)
        fp = path.get("frame_pacing", {})
        target = target or fp.get("user_cap")
        refresh = refresh or fp.get("refresh_hz")
        floor = floor or manifest_floor(m)
    if floor:
        meta["floor_fps"] = floor
    if not pkg:
        raise ManifestError("give --package or --manifest")
    b = bench.Bench(adb, pkg, out_dir, minutes=args.minutes, label=label, target_fps=target,
                    refresh_hz=refresh or 120.0, layer=args.layer, sample_s=args.sample_s, progress_s=args.progress_s,
                    logcat=not args.no_logcat, meta=meta)
    return b.run()


def cmd_bench(args) -> int:
    s = log.get()
    adb = _adb(args)
    adb.ensure_device()
    m = path = None
    arm = None
    if args.manifest:
        m, path = _target(args.manifest, args.rank)
        arm = _arm(m, args)
    if args.cool_to:
        _cool_down(adb, args.cool_to, args.cool_max_min)
    if args.launch:
        if not m:
            raise ManifestError("--launch needs --manifest")
        _launch(adb, m, path, arm, False, args.gn_package)
        if args.settle_s:
            s.info(f"waiting {args.settle_s} s for the game to reach the scene")
            time.sleep(args.settle_s)
        else:
            _ask(args, "Get to the test scene, then press Enter to start measuring... ")
    label = args.label or (f"{m['id']}-{arm['label']}" if m and arm else (m["id"] if m else args.package))
    out_dir = s.path("bench", re.sub(r"[^A-Za-z0-9._-]+", "_", label))
    sm = _bench_from_args(args, adb, label, out_dir, m, path, arm["label"] if arm else None)
    print()
    with open(os.path.join(out_dir, "summary.md"), encoding="utf-8") as fh:
        print(fh.read())
    print(f"Run folder: {out_dir}")
    return EXIT_FAIL if (args.strict and (sm.get("floor") or {}).get("result") not in ("strict", "practical")) else EXIT_OK


def cmd_report(args) -> int:
    """A bench run folder: its summary again. A file: GameNative's exported run file (Export last run metrics)."""
    if os.path.isfile(args.run_dir):
        try:
            run = gnrun.parse(_read_text(args.run_dir))
        except gnrun.RunFileError as e:
            raise ManifestError(f"{args.run_dir}: {e}") from e
        rep = gnrun.analyze(run, args.target)
        log.get().record("report.gamenative", file=os.path.basename(args.run_dir), verdict=rep["verdict"],
                         fields=rep["fields"])
        if args.json:
            _print_json(rep)
        else:
            print(gnrun.format_report(rep, os.path.basename(args.run_dir)), end="")
        return EXIT_FAIL if rep["verdict"] == "hot" else EXIT_OK
    if not os.path.isdir(args.run_dir):
        raise ManifestError(f"{args.run_dir}: no such run folder or file")
    sm = bench.summarise_dir(args.run_dir)
    print(bench.render_md(sm))
    return EXIT_OK


def _load_summaries(dirs: List[str]) -> List[Dict]:
    out = []
    for d in dirs:
        p = os.path.join(d, "summary.json")
        if not os.path.isfile(p):
            raise ManifestError(f"{d}: no summary.json (run 'f7 report {d}' first)")
        with open(p, encoding="utf-8") as fh:
            out.append(json.load(fh))
    return out


def arm_steps(dirs: Dict[str, List[str]]) -> Dict[str, List[Dict]]:
    """Each arm's runs' frame step-downs, read now from the app's log in each run folder (bench.frame_steps), so a
    Share log copied in after the run counts (FPS 07, section 3, gap 7). Each folder is read once."""
    return {arm: [bench.frame_steps(d) for d in ds] for arm, ds in dirs.items()}


def steps_lines(steps: Dict[str, List[Dict]], numbers: Optional[Dict[str, List[int]]] = None) -> List[str]:
    """One line an arm: each run's step-downs and minutes to the first. numbers: each run's place in the whole
    order (ab's run numbers); without it, runs count from 1 within the arm."""
    return [f"- Frame step-downs, {arm.upper()}: "
            + "; ".join(f"run {n}: {bench.format_frame_steps(fs)}"
                        for n, fs in zip((numbers or {}).get(arm) or range(1, len(fss) + 1), fss))
            for arm, fss in steps.items()]


def cmd_compare(args) -> int:
    a, b = _load_summaries(args.a), _load_summaries(args.b)
    for metric in stats.AB_METRICS:
        r = stats.compare(a, b, metric)
        print(f"{metric:20} A {r.get('a_median')}  B {r.get('b_median')}  diff {r.get('diff_pct')}%  -> {r['decision']}")
    for line in steps_lines(arm_steps({"a": args.a, "b": args.b})):
        print(line)
    log.get().record("compare", a=args.a, b=args.b)
    return EXIT_OK


def _cool_down(adb: Adb, to_c: float, max_min: float,
               then: str = "starting anyway (runs will not be equal)") -> Optional[float]:
    s = log.get()
    t_end = time.time() + max_min * 60
    while True:
        th = thermal.parse_thermalservice(adb.shell("dumpsys thermalservice", label="cooldown.thermal"))
        bat = thermal.parse_battery(adb.shell("dumpsys battery", label="cooldown.battery"))
        t = th.get("skin_max") or bat.get("temp_c")
        s.record("cooldown", skin_c=th.get("skin_max"), battery_c=bat.get("temp_c"))
        if t is None:
            s.warn("no skin or battery temperature to wait on: skipping the cool-down")
            return None
        if t <= to_c:
            s.info(f"phone at {t:.1f} C: starting")
            return t
        if time.time() > t_end:
            s.warn(f"still at {t:.1f} C after {max_min:g} min: {then}")
            return t
        s.info(f"cooling: {t:.1f} C, waiting for {to_c:g} C (leave the phone screen-off on a table)")
        time.sleep(30)


class StartRefused(Exception):
    """A counted run was not started: the phone failed the start check (f7 ab, f7 repeat)."""


def _start_gate(adb: Adb, args, what: str) -> Dict:
    """The start check before each counted run of f7 ab and f7 repeat (fix queue item 14 of the audit of 3 Dec 2026):
    after --cool-to's wait, if any, wait up to --cool-max-min for heat check's rules (thermal status 0, headroom 0.55,
    battery, clock caps) and no charging, then start. A phone still warm, or charging, is not started anyway: with
    --start-check stop (the default) the series stops here; with void the run goes ahead marked VOID and is left out
    of the decision; off skips the check. Memory and swap are reported, not gated: a restart did not empty the swap
    on the Fold 7."""
    mode = getattr(args, "start_check", "stop")
    if mode == "off":
        return {"void": None, "start": None}
    s = log.get()
    if getattr(args, "cool_to", 0):
        _cool_down(adb, args.cool_to, args.cool_max_min, then="the start check decides")
    s.info(f"{what}: start check (up to {args.cool_max_min:g} min)")
    res = heat.wait(adb, args.cool_max_min, headroom_ok=heatlog.START_TEST_HEADROOM, battery_ok_c=heat.BATTERY_OK_C)
    r, v = res["reading"], res["verdict"]
    start = {"checked": True, "minutes_waited": res["minutes"]}
    for key in ("thermal_status", "headroom", "battery_c", "power", "charge_status", "cpu_caps", "gpu_cap_mhz",
                "gpu_heat_level", "screen_brightness", "adaptive_brightness", "siop_level", "mem_available_mib",
                "swap_used_mib"):
        if r.get(key) is not None:
            start[key] = r[key]
    reasons: List[str] = []
    if r.get("status_override"):
        reasons.append("the thermal status is overridden (adb shell cmd thermalservice reset)")
    elif not v["read"]:
        reasons.append("no full reading came back from the phone")
    elif not v["cool"]:
        reasons += v["wait"]
    reasons += v.get("power_fix") or []
    for item in v["fix"]:
        if item not in reasons and not item.startswith("The thermal status is overridden"):
            s.warn(f"{what}: {item}")
    if not reasons:
        s.info(f"{what}: the start check passed")
        return {"void": None, "start": start}
    why = " ".join(reasons)
    start["failed"] = why
    if mode == "void":
        s.warn(f"{what}: the start check failed after {res['minutes']:g} min: {why} The run goes ahead marked VOID "
               "and does not count.")
        return {"void": why, "start": start}
    raise StartRefused(f"{what} was not started: the start check failed after {res['minutes']:g} min: {why} Let the "
                       "phone cool with the game closed (screen off, unfolded, unplugged) and run the command again; "
                       "--start-check void measures it anyway as a run that does not count.")


def ab_order(runs: int, shuffle: bool = False, rng: Optional[random.Random] = None) -> List[str]:
    """The order of an A/B's runs: A B B A, continued as the Thue-Morse sequence (A B B A B A A B for four an arm), so
    each pair holds one run of each arm and, in every block of four, a steady drift in the phone (heat, battery, swap)
    falls on both arms alike (chain L7.41, L20.41). shuffle: the same runs in a random order."""
    order = ["b" if bin(i).count("1") % 2 else "a" for i in range(2 * runs)]
    if shuffle:
        (rng or random).shuffle(order)
    return order


def cmd_ab(args) -> int:
    s = log.get()
    m, path = _target(args.manifest, args.rank)
    test = manifest.find_test(m, args.test)
    adb = _adb(args)
    adb.ensure_device()
    order = ab_order(args.runs, args.shuffle)
    s.info(f"A/B '{test['id']}' on {m['id']}: {args.runs} run(s) per arm, {args.minutes:g} min each, order {''.join(order).upper()}")
    s.info(f"Question: {test['question']}")
    for arm_key in ("a", "b"):
        arm = test[arm_key]
        if arm.get("in_app"):
            s.info(f"Arm {arm_key.upper()} ({arm['label']}) is set in the app: {arm['in_app']}")
    runs: Dict[str, List[Dict]] = {"a": [], "b": []}
    dirs: Dict[str, List[str]] = {"a": [], "b": []}
    numbers: Dict[str, List[int]] = {"a": [], "b": []}
    voided: List[str] = []
    stopped = None
    for i, key in enumerate(order, 1):
        arm = test[key]
        s.info(f"--- run {i}/{len(order)}: arm {key.upper()} ({arm['label']})")
        try:
            gate = _start_gate(adb, args, f"Run {i} (arm {key.upper()})")
        except StartRefused as e:
            stopped = str(e)
            s.error(stopped)
            break
        if arm.get("in_app"):
            _ask(args, f"Set arm {key.upper()} in the app: {arm['in_app']}. Press Enter when done... ")
        if args.force_stop and path.get("backend") == "gamenative":
            adb.shell(f"am force-stop {quote(args.gn_package)}", label="ab.force_stop")
        if not args.no_launch:
            try:
                _launch(adb, m, path, arm, False, args.gn_package)
            except ManifestError as e:
                s.warn(f"no scripted launch ({e}): start the game by hand")
        if args.settle_s:
            time.sleep(args.settle_s)
        else:
            _ask(args, "Get to the test scene, then press Enter to start measuring... ")
        label = f"{test['id']}-{key}{i}-{arm['label']}"
        out_dir = s.path("ab", test["id"], re.sub(r"[^A-Za-z0-9._-]+", "_", label))
        extra = {"start_check": gate["start"], "start_void": gate["void"]} if gate["start"] else None
        sm = _bench_from_args(args, adb, label, out_dir, m, path, arm["label"], **({"extra_meta": extra} if extra else {}))
        if gate["void"]:
            voided.append(f"run {i} (arm {key.upper()}): {gate['void']}")
        else:
            runs[key].append(sm)
            dirs[key].append(out_dir)
            numbers[key].append(i)
        f = sm["frames"]
        s.info(f"run {i}: median {f.get('median_fps')} fps, 1% low {f.get('low1_fps')}, "
               f"stdev {f.get('frametime_stdev_ms')} ms, verdict {'PASS' if sm['verdict']['pass'] else 'FAIL'}"
               + (" (VOID: started warm, not counted)" if gate["void"] else ""))
        if i < len(order):
            _ask(args, "Exit the game completely (so the next launch applies its settings), then press Enter... ")
    lines = [f"# A/B {test['id']} on {m['id']}", "", test["question"], "",
             f"A = {test['a']['label']}, B = {test['b']['label']}; {args.runs} run(s) each, {args.minutes:g} min.", ""]
    if stopped:
        lines += [f"**Stopped:** {stopped}", ""]
    if voided:
        lines += ["Left out, started warm (VOID): " + "; ".join(voided), ""]
    lines += [f"Counted runs: A {len(runs['a'])}, B {len(runs['b'])}.", ""]
    results = {}
    for arm in ("a", "b"):
        verdicts = [(r.get("floor") or {}).get("result", "void") for r in runs[arm]]
        lines.append(f"- Floor verdicts, {arm.upper()}: " + ", ".join(verdicts))
    steps = arm_steps(dirs)
    lines += steps_lines(steps, numbers)
    if any(fs["app_log"] is None for fss in steps.values() for fs in fss):
        lines.append("- For the step-downs (Banana Native games), copy each run's Share log (the game's menu) into its "
                     "run folder, then run 'f7 compare --a A-FOLDERS --b B-FOLDERS'.")
    for metric in stats.AB_METRICS:
        r = stats.compare(runs["a"], runs["b"], metric)
        results[metric] = r
        lines.append(f"- {metric}: A {r.get('a_median')} vs B {r.get('b_median')} ({r.get('diff_pct')}%) -> {r['decision']}")
    if test.get("note"):
        lines += ["", f"Note: {test['note']}"]
    md = "\n".join(lines) + "\n"
    out = s.path("ab", test["id"], "ab-summary.md")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(md)
    with open(s.path("ab", test["id"], "ab-summary.json"), "w", encoding="utf-8") as fh:
        json.dump({"test": test, "results": results, "frame_steps": steps, "void": voided, "stopped": stopped}, fh,
                  indent=2, default=str)
    print("\n" + md)
    s.artifact("A/B summary", out)
    return EXIT_FAIL if stopped else EXIT_OK


def cmd_repeat(args) -> int:
    """Runs one unchanged setup several times and checks the runs agree (report 11's harness acceptance test)."""
    s = log.get()
    m = path = arm = None
    if args.manifest:
        m, path = _target(args.manifest, args.rank)
        arm = _arm(m, args)
    elif not args.package:
        raise ManifestError("give --package or --manifest")
    if args.runs < 2:
        raise ManifestError("--runs must be at least 2")
    adb = _adb(args)
    adb.ensure_device()
    name = args.label or (m["id"] if m else args.package)
    name = re.sub(r"[^A-Za-z0-9._-]+", "_", name)
    s.info(f"Repeatability check on {name}: {args.runs} identical runs of {args.minutes:g} min, "
           f"tolerance {args.tolerance:g}%")
    s.info("Use the same scene, settings and connection for every run: wireless debugging, unplugged (a USB cable charges the phone and adds heat).")
    runs: List[Dict] = []
    starts: List[Optional[Dict]] = []
    voided: List[str] = []
    stopped = None
    for i in range(1, args.runs + 1):
        s.info(f"--- run {i}/{args.runs}")
        try:
            gate = _start_gate(adb, args, f"Run {i}")
        except StartRefused as e:
            stopped = str(e)
            s.error(stopped)
            break
        starts.append(gate["start"])
        if m and not args.no_launch:
            try:
                _launch(adb, m, path, arm, False, args.gn_package)
            except ManifestError as e:
                s.warn(f"no scripted launch ({e}): start the game by hand")
        if args.settle_s:
            time.sleep(args.settle_s)
        else:
            _ask(args, "Get to the test scene, then press Enter to start measuring... ")
        out_dir = s.path("repeat", name, f"run{i}")
        extra = {"start_check": gate["start"], "start_void": gate["void"]} if gate["start"] else None
        sm = _bench_from_args(args, adb, f"{name}-run{i}", out_dir, m, path, arm["label"] if arm else None,
                              **({"extra_meta": extra} if extra else {}))
        if gate["void"]:
            voided.append(f"run {i}: {gate['void']}")
        else:
            runs.append(sm)
        f = sm["frames"]
        s.info(f"run {i}: median {f.get('median_fps')} fps, 1% low {f.get('low1_fps')}, "
               f"skin {sm['thermal'].get('skin_start_c')} -> {sm['thermal'].get('skin_end_c')} C"
               + (" (VOID: started warm, not counted)" if gate["void"] else ""))
        if i < args.runs:
            _ask(args, "Exit the game completely, then press Enter... ")
    r = stats.repeatability(runs, args.tolerance)
    r["starts"] = starts
    r["void"] = voided
    r["stopped"] = stopped
    lines = [f"# Repeatability: {name}", "",
             f"{len(runs)} counted runs of {args.minutes:g} min, tolerance {args.tolerance:g}%.", ""]
    if stopped:
        lines += [f"**Stopped:** {stopped}", ""]
    if voided:
        lines += ["Left out, started warm (VOID): " + "; ".join(voided), ""]
    for metric, v in r["metrics"].items():
        lines.append(f"- {metric}: {v['values']} -> spread {v['spread_pct']}% "
                     f"{'PASS' if v['pass'] else 'FAIL'}")
    if r["runs_with_crash_or_kill"]:
        lines.append(f"- {r['runs_with_crash_or_kill']} run(s) crashed or were killed")
    checked = [st for st in starts if st]
    if checked:
        lines.append("- starts: " + "; ".join(
            f"thermal {st.get('thermal_status', '?')}, headroom "
            + (f"{st['headroom']:.2f}" if st.get("headroom") is not None else "?")
            + (f", battery {st['battery_c']:.1f} C" if st.get("battery_c") is not None else "") for st in checked))
    lines += ["", f"**{'PASS' if r['pass'] else 'FAIL'}**: {r['decision']}"]
    md = "\n".join(lines) + "\n"
    out = s.path("repeat", name, "repeat-summary.md")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(md)
    with open(s.path("repeat", name, "repeat-summary.json"), "w", encoding="utf-8") as fh:
        json.dump(r, fh, indent=2, default=str)
    print("\n" + md)
    s.artifact("repeatability summary", out)
    return EXIT_FAIL if (stopped or (args.strict and not r["pass"])) else EXIT_OK


def cmd_ladder(args) -> int:
    if args.action == "show":
        print(f"cap {args.cap} at {args.refresh} Hz -> F7 build ladder {ladder.ladder_for(args.cap, args.refresh)}; "
              f"official GameNative ladder {ladder.ladder_for(args.cap, 0)}")
        return EXIT_OK
    trace = ladder.trace_from_run(args.run_dir)
    r = ladder.replay(trace, args.cap, args.refresh)
    print(f"ladder {r['ladder']}; final cap {r['final_cap']}; seconds at each cap {r['seconds_at_cap']}")
    for c in r["changes"]:
        print(f"  t={c['t']:5d}s {c['action']:9} {c['from']}->{c['to']}  ({c['reason']}, fps {c['fps']:.0f}, "
              f"headroom {c['headroom']})")
    print("(open-loop replay with headroom estimated from skin temperature: a guide, not a measurement)")
    return EXIT_OK


def cmd_watch(args) -> int:
    s = log.get()
    projects = watch.load_projects()
    if args.project:
        projects = [p for p in projects if p["id"] in args.project]
    rep = watch.run(projects, since_hours=args.since_hours, state_path=args.state, token=os.environ.get("GITHUB_TOKEN"),
                    include_prereleases=not args.no_prereleases)
    md = watch.render_md(rep)
    if args.md:
        with open(args.md, "w", encoding="utf-8") as fh:
            fh.write(md)
    if args.json:
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump(rep, fh, indent=2)
    with open(s.path("watch.md"), "w", encoding="utf-8") as fh:
        fh.write(md)
    print(md)
    return EXIT_OK


def cmd_nfl(args) -> int:
    if args.action == "check":
        info = nfl.check_image(args.image)
        _print_json(info)
        return EXIT_OK if info.get("ok") else EXIT_FAIL
    if args.action == "prepare":
        res = nfl.prepare(args.image, args.textures, args.out, args.scale)
        print(f"Prepared {res['out']}: {res['ini']}" + (f", {res['textures']['files']} texture files" if res.get("textures") else ""))
        print(f"Steps: {res['readme']}")
        return EXIT_OK
    res = nfl.push(_adb(args), args.out)
    _print_json(res)
    return EXIT_OK if all(v.get("ok") for v in res.values()) else EXIT_DEVICE


def cmd_sources(args) -> int:
    for src in sources.SOURCES:
        print(f"{src['id']:10} {src['title']}  [{src['backend']}]")
        print(f"           install: {src['install']}")
        print(f"           launch:  {src['launch']}")
    print("\nThe kit never makes dumps or handles keys or firmware: bring files you made from games you own.")
    return EXIT_OK


def cmd_import(args) -> int:
    s = log.get()
    path = args.path
    if args.extract and os.path.isfile(path) and not zipfile_is_apk(path):
        path = importer.extract(path)
        s.info(f"extracted to {path}")
    p = importer.plan(path, name=args.name, game_id=args.id, manifest_id=args.manifest, force=args.force)
    size = p.get("bytes") or 0
    print(f"{p.get('name')}: {p['kind']}" + (f" ({p['dump_kind']})" if p.get("dump_kind") else "")
          + f", {size / 1e9:.2f} GB in {p.get('files', 1)} file(s)")
    print(f"  source: {p.get('source')}; runs in: {p.get('backend')}; goes to: {p.get('remote', '(adb install)')}")
    if p.get("steam_appid"):
        print(f"  Steam app {p['steam_appid']} (from the Steam library's appmanifest)")
    for a in p.get("advice", []):
        print(f"  - {a}")
    for w in p.get("warnings", []):
        s.warn(w)
    if p.get("exe_unique"):
        print(f"  program: {p['exe_unique']}")
    elif p.get("exe_candidates"):
        print("  programs found (best guess first): " + ", ".join(c["exe"] for c in p["exe_candidates"][:4]))
    if p.get("blocked"):
        raise ManifestError(p["blocked"])
    if args.dry_run:
        print("\nDry run: nothing was copied. These steps would follow:")
        for st in importer.steps_for(p):
            print(f"  - {st}")
        return EXIT_OK
    res = importer.execute(_adb(args), p, args.verify)
    v = res.get("verify") or {}
    print(f"\nOn the phone and verified ({v.get('level', 'install')})." + (f" GameNative id {res['gamenative_id']}." if res.get("gamenative_id") else ""))
    print("Next:")
    for st in res["steps"]:
        print(f"  - {st}")
    print(f"Saved in your library ({res['library']}) as '{p['id']}'.")
    return EXIT_OK


def zipfile_is_apk(path: str) -> bool:
    return path.lower().endswith((".apk", ".apks", ".xapk", ".apkm"))


def cmd_library(args) -> int:
    s = log.get()
    if args.action == "list":
        rows = library.entries()
        if not rows:
            print(f"Library is empty ({library.path()}). Add games with 'f7 import' or 'f7 library set'.")
        for e in rows:
            ln = e.get("launch") or {}
            how = (f"{ln.get('game_source')} {ln.get('app_id')}" if ln.get("app_id") else
                   ln.get("package") or ln.get("file") or ln.get("exe") or "-")
            print(f"{e['id']:28} {str(e.get('source')):10} {str(e.get('backend')):14} {how}  {e.get('title') or ''}")
        return EXIT_OK
    if args.action == "show":
        e = library.get(args.game)
        if not e:
            raise ManifestError(f"'{args.game}' is not in the library")
        _print_json(e)
        return EXIT_OK
    if args.action == "remove":
        print("removed" if library.remove(args.game) else "not in the library")
        return EXIT_OK
    if args.action == "shortcuts":
        adb = _adb(args)
        adb.ensure_device()
        dump = adb.shell("dumpsys shortcut", timeout=60, label="library.shortcuts")
        s.raw("dumpsys-shortcut", dump)
        found = library.parse_shortcuts(dump)
        if not found:
            print("No GameNative shortcuts with ids found. In GameNative, add a home-screen shortcut for each game "
                  "(the game's page > shortcut), then run this again. Some Android versions hide shortcut extras; "
                  "then use 'f7 library set' with the Steam id or an imported game's id.")
            return EXIT_OK
        for f in found:
            gid = library.slug(f.get("label") or f"{f['game_source']}-{f['app_id']}")
            print(f"{gid:28} {f['game_source']} {f['app_id']}  {f.get('label') or ''}")
            if args.save:
                library.put(gid, {"title": f.get("label"), "source": (f["game_source"] or "").lower(), "backend": "gamenative",
                                  "launch": {"game_source": f["game_source"], "app_id": f["app_id"]}})
        if args.save:
            print(f"saved to {library.path()}")
        return EXIT_OK
    # set
    launch = {"game_source": args.game_source, "app_id": args.app_id, "exe": args.exe, "package": args.package,
              "file": args.file}
    if args.game_source and args.game_source not in manifest.GAME_SOURCES:
        raise ManifestError(f"--game-source must be one of {sorted(manifest.GAME_SOURCES)}")
    entry = {"title": args.title, "source": args.source, "backend": args.backend, "manifest": args.manifest,
             "launch": {k: v for k, v in launch.items() if v is not None} or None}
    e = library.put(args.game, entry)
    _print_json(e)
    return EXIT_OK


def cmd_logs(args) -> int:
    sessions = log.list_sessions(args.log_dir)
    for meta in sessions[-args.last:]:
        c = meta.get("counts", {})
        print(f"{meta.get('id')}  {meta.get('status', 'running?'):12} {meta.get('seconds', '?')} s  "
              f"actions {c.get('actions', '?')} failed {c.get('failed_actions', '?')} warnings {c.get('warnings', '?')} "
              f"errors {c.get('errors', '?')}  {meta.get('dir')}")
    if not sessions:
        print(f"no sessions under {args.log_dir or log.default_root()}")
    return EXIT_OK


def cmd_bundle(args) -> int:
    s = log.get()
    sessions = [m for m in log.list_sessions(args.log_dir) if m.get("id") != s.id]
    if args.sessions:
        dirs = [d if os.path.isdir(d) else os.path.join(args.log_dir or log.default_root(), d) for d in args.sessions]
    else:
        dirs = [m["dir"] for m in sessions[-args.last:]]
    dirs = [d for d in dirs if os.path.isdir(d)]
    if not dirs:
        raise ManifestError("no sessions to bundle")
    out = args.out or os.path.join(os.getcwd(), f"f7-logs-{time.strftime('%Y%m%d-%H%M%S')}.zip")
    log.bundle(dirs, out, do_redact=not args.no_redact)
    print(f"Bundle: {out} ({len(dirs)} session(s), {'redacted' if not args.no_redact else 'NOT redacted'})")
    return EXIT_OK


def cmd_winediag(args) -> int:
    if args.action == "analyze":
        if not args.paths:
            raise ManifestError("winediag analyze needs files, folders or zip files to read")
        rep = winediag.analyze(winediag.read_inputs(args.paths))
        text = winediag.format_report(rep)
        if args.json:
            _print_json({"findings": rep["findings"], "events": rep["events"], "inputs": rep["inputs"]})
        else:
            print(text, end="")
        if args.out:
            with open(args.out, "w", encoding="utf-8") as fh:
                fh.write(text)
        return EXIT_OK
    adb = _adb(args)
    if args.action == "collect":
        out = args.out or os.path.join(os.getcwd(), f"wine-diag-{time.strftime('%Y%m%d-%H%M%S')}")
        res = winediag.collect(adb, out, gn_package=args.gn_package, extra_dirs=args.remote_dir)
        with open(res["report"], encoding="utf-8") as fh:
            print(fh.read(), end="")
        if args.zip:
            print(f"Zip: {winediag.zip_folder(out, out.rstrip(os.sep) + '.zip')}")
        print(f"Folder: {out} ({len(res['files'])} files, redacted; read them before sharing)")
        return EXIT_OK
    # watch
    adb.ensure_device()
    proc = adb.popen(["logcat", "-v", "time"] + ([] if args.from_start else ["-T", "1"]) + ["-s", "ProcessOutput"])
    keep = open(args.save, "a", encoding="utf-8") if args.save else None
    print("Showing F7 events and Wine errors from GameNative (Ctrl+C to stop)...", flush=True)
    try:
        winediag.watch_lines(iter(proc.stdout.readline, ""), sys.stdout, keep)
    finally:
        proc.terminate()
        if keep:
            keep.close()
    return EXIT_OK


def cmd_chain(args) -> int:
    """The chain of thought (chain/): look lines up, trace a conclusion to its evidence, see what rests on a line."""
    c = chain.Chain(args.dir) if args.dir else chain.Chain()
    width = 0 if args.full else args.width
    terms = list(args.terms)

    def ids() -> List[str]:
        found = [i for t in terms for i in chain.ids_in(t.upper())]
        if not found:
            raise ManifestError(f"chain {args.action} needs a line ID such as C8.4 (find one with: chain find <words>)")
        moved = chain.moved_lines(c.root or c.folder.parent) if any(i not in c.rows for i in found) else {}
        out: List[str] = []
        for i in found:
            if i in c.rows:
                out += [i] if i not in out else []
            elif moved.get(i, {}).get("new"):
                # a line of a retired link: name the line it became and show that one
                print(f"{i} is now {', '.join(moved[i]['new'])} (moved {moved[i]['date']}; {chain.RENUMBERED})",
                      file=sys.stderr)
                out += [n for n in moved[i]["new"] if n in c.rows and n not in out]
            else:
                raise ManifestError(f"{i} is not a line of the chain (find one with: chain find <words>)")
        return out

    def link_numbers() -> List[int]:
        numbers = [int(x) for x in terms if x.isdigit()]
        for n in numbers:
            if n not in c.links:
                raise ManifestError(f"there is no link {n} (chain list shows them)")
        return numbers

    if args.action == "list":
        print(chain.render_list(c))
    elif args.action == "link":
        numbers = link_numbers()
        if not numbers:
            raise ManifestError("chain link needs a link number, e.g. chain link 5")
        print("\n\n".join(chain.render_link(c, n, width) for n in numbers))
    elif args.action == "show":
        staged = [t.upper() for t in terms if prep.STAGED_ID.match(t.upper())]
        went = fold.folded_map(c.root or c.folder.parent) if staged else {}
        for i in [i for i in staged if i in went and not any(s.id == i for s in c.staged())]:
            print(f"{i} was folded into the chain as {went[i]} (chain-inbox/FOLDED.tsv)")
            terms = [went[i] if t.upper() == i else t for t in terms]
            staged.remove(i)
        unknown = [i for i in staged if not any(s.id == i for s in c.staged())]
        if unknown:
            raise ManifestError(f"{', '.join(unknown)}: not staged in chain-inbox/ (find one with: chain find <words>)")
        terms = [t for t in terms if not prep.STAGED_ID.match(t.upper())]
        parts = ([chain.render_show(c, ids())] if terms or not staged else []) + \
                ([chain.render_show_staged(c, staged)] if staged else [])
        print("\n\n".join(parts))
    elif args.action == "read":
        staged = [t.upper() for t in terms if prep.STAGED_ID.match(t.upper())]
        unknown = [i for i in staged if not any(s.id == i for s in c.staged())]
        if unknown:
            raise ManifestError(f"{', '.join(unknown)}: not staged in chain-inbox/ (find one with: chain find <words>)")
        terms = [t for t in terms if not prep.STAGED_ID.match(t.upper())]
        parts = ([chain.render_read(c, i, limit=args.lines) for i in ids()] if terms or not staged else []) + \
                ([chain.render_read_staged(c, staged, limit=args.lines)] if staged else [])
        print("\n\n".join(parts))
    elif args.action == "trace":
        print("\n\n".join(chain.render_trace(c, i, depth=args.depth, width=width, assumed=args.assumed)
                          for i in ids()))
    elif args.action == "uses":
        print("\n\n".join(chain.render_uses(c, i, direct=args.direct, width=width) for i in ids()))
    elif args.action == "sources":
        if not terms:
            raise ManifestError("chain sources needs a file, e.g. chain sources research/adreno-830/README.md [4.1]")
        print(chain.render_sources(c, terms[0], terms[1] if len(terms) > 1 else "", width))
    elif args.action == "gaps":
        print(chain.render_gaps(c, width))
    elif args.action == "depth":
        print(chain.render_depth(c))
    elif args.action in ("find", "settings", "builds"):
        kinds = {"settings": "S", "builds": "B"}.get(args.action, args.kind)
        found = c.search(terms, kinds=kinds, link=args.link, label=args.label, standing=args.standing,
                         exact=args.exact, inbox=not args.no_inbox and args.action == "find")
        if args.state:
            found.rows = [r for r in found.rows if r.state_cell.lower().lstrip("* ").startswith(args.state.lower())]
        if args.json:
            rows = found.rows if args.limit <= 0 else found.rows[:args.limit]
            _print_json({"every_word": found.every_word, "searched": found.notes(),
                         "lines": [dict(r.as_dict(), score=round(found.scores.get(r.id, 0.0), 3)) for r in rows],
                         "staged": [s.as_dict() for s in found.staged]})
        else:
            print(chain.render_found(found, width, limit=args.limit))
    elif args.action == "recall":
        result = recall.run(c, k=args.k)
        if args.json:
            _print_json(result)
        else:
            print(recall.render(result))
        return 0 if result["ranked"]["missed_required"] == 0 else 1
    elif args.action == "verify":
        results = verify.run(network=args.refs, only=[t.upper() for t in terms] or None)
        if args.json:
            _print_json({"checks": results})
        else:
            print(verify.render(results))
        return 1 if any(r["status"] == "fail" for r in results) else 0
    elif args.action == "open":
        print(chain.render_open(c, width, needs=args.needs, by_impact=args.impact))
    elif args.action == "weak":
        found = chain.weak(c)
        for r, why in found:
            print(f"{chain.one_line(r, width)}\n    {why}")
        print(f"\n{len(found)} standing conclusion(s), setting(s) or build(s) with a weak footing.")
    elif args.action == "next":
        for n in link_numbers() or sorted(c.links):
            print(f"link {n}: " + " ".join(c.next_free(n).values()))
    elif args.action == "export":
        print(chain.export(c))
    elif args.action == "index":
        ix = chainindex.Index(c)
        if terms:
            want = terms[0].strip("/")
            hit = [(f, deep) for f, deep in chainindex.folders(ix.root)
                   if str(f.relative_to(ix.root)).replace("\\", "/") == want]
            if not hit:
                raise ManifestError(f"{want} has no chain index (chain index lists the folders)")
            print(ix.render(*hit[0]))
            return 0
        if args.write:
            for name in ix.write():
                print(f"wrote {name}")
        print(chainindex.render_totals(ix))
        stale = ix.stale()
        if stale:
            print("\nOut of date (run: chain index --write): " + ", ".join(stale))
            return 1
        print("\nEvery CHAIN-INDEX.md is current.")
    elif args.action == "fold":
        root = c.root or c.folder.parent
        files = [Path(t) for t in terms]
        if not files:
            raise ManifestError("chain fold FILE.jsonl ...: name the decision files (chain-inbox/README.md, the protocol)")
        try:
            res = fold.fold(root, files, args.date or datetime.date.today().isoformat(), write=args.write)
        except (ValueError, KeyError) as e:
            raise ManifestError(f"chain fold: {e}")
        for p_ in res.problems:
            print(f"problem: {p_}")
        for sid, why in res.holds:
            print(f"held back: {sid}: {why}")
        print(("written: " if args.write else "would write (add --write): ") + res.summary())
        if args.write:
            print("Now: chain check (it names lines that still rest on a replaced line), chain index --write, "
                  "chain prep, chain inbox --write, chain plan --write, the tests.")
        return 1 if res.problems else 0
    elif args.action == "page":
        numbers = link_numbers()
        if args.write and not numbers:
            changed = c.sync_pages()
            print("\n".join(f"rewrote the Pages table of chain/{n}" for n in changed) or "Every Pages table is current.")
            return 0
        if args.write:
            if len(numbers) != 1:
                raise ManifestError("chain page --write opens one link's next page: name one link (chain page 5 --write)")
            try:
                name = c.write_page(numbers[0])
            except ValueError as e:
                raise ManifestError(str(e))
            print(f"wrote chain/{name} and its row in chain/{c.links[numbers[0]].file}'s Pages table\n"
                  f"Now: chain check, chain index --write, chain plan --write.")
            return 0
        room = {r["file"]: r for r in c.room()}
        for n in numbers or sorted(c.links):
            link = c.links[n]
            print(f"link {n}: {link.title.split(':', 1)[-1].strip()}")
            for name in link.pages:
                r = room[name]
                room_left = (f"{r['free']:,} free" if r["free"] >= 0 else
                             f"full, {-r['free']:,} of its {chain.LINK_RESERVE:,}-byte reserve used by marks and edits")
                print(f"  page {r['page']}  chain/{name}  {r['bytes']:,} of {r['budget']:,} bytes, {room_left}  "
                      f"{c.holds(name)}")
            last = link.pages[-1]
            if len(link.pages) > 1 and not c.page_rows(last):
                print(f"  next lines go on page {room[last]['page']} (it has none yet)")
            else:
                print(f"  --write would open chain/{chain.next_page_name(last)}")
    elif args.action == "plan":
        root = c.root or c.folder.parent
        only = int(terms[0]) if terms else 0
        if args.write:
            print(f"wrote {plan.write_plan(root, c)}")
        else:
            print(plan.render_plan(plan.plan(root, c), c, only), end="")
    elif args.action in ("prep", "audit"):
        root = c.root or c.folder.parent
        if args.action == "prep":
            for name in prep.stage_pool(root, c):
                print(f"wrote {name}")
        result = prep.write_audit(root, c)
        bad = [l for l in result["staged"] if not l["ok"]]
        files = result.get("files", [])
        print(f"audit: {len(result['staged'])} staged lines, {len(bad)} fail; whole files: {len(files)} line(s) with "
              f"a possible personal detail (chain-inbox/AUDIT.md)")
        if result.get("checks"):
            counts = {k: sum(1 for r in result["checks"] if r["status"] == k) for k in ("pass", "fail", "skip")}
            print(f"evidence checks (chain verify, no network): {counts['pass']} pass, {counts['fail']} fail, "
                  f"{counts['skip']} skipped" + "".join(f"\n  {r['id']} fails: {r['detail']}"
                                                         for r in result["checks"] if r["status"] == "fail"))
        for l in bad:
            print(f"  {l['id']} {l['where']}: {'; '.join(l['problems'])}")
        for f in files:
            print(f"  {f['where']}: {f['what']}: {f['text']}")
        return 1 if (bad or files) and args.action == "audit" else 0
    elif args.action == "queue":
        ix = chainindex.Index(c)
        if not terms:
            print(chainindex.render_queue_totals(ix))
            return 0
        want = terms[0].strip("/")
        hit = [(f, deep) for f, deep in chainindex.folders(ix.root) if chainindex.posix(f.relative_to(ix.root)) == want]
        if not hit:
            raise ManifestError(f"{want} has no chain queue (chain queue lists the folders)")
        for q in ix.queue(*hit[0]):
            if args.status and not q["status"].startswith(args.status):
                continue
            if args.link and int(args.link) not in q["links"]:
                continue
            labels = " ".join(f"{k}x{v}" for k, v in q["labels"].items()) or "no label"
            print(f"{q['file']}:{q['line']}  {q['section']}\n    {q['status']}; links {q['links'] or '-'}; "
                  f"{q['words']} words, {q['lines_with_figures']} lines with figures; {labels}")
    elif args.action == "inbox":
        ib = inbox.Inbox(chain=c)
        if args.coverage:
            ix = chainindex.Index(c)
            left = [q for f, deep in chainindex.folders(ix.root) for q in ix.queue(f, deep)
                    if q["status"] == chainindex.READY]
            for q in left:
                print(f"{q['file']}:{q['line']}  {q['section']}  (links {q['links'] or '-'})")
            print(f"\n{len(left)} ready section(s) not staged yet.")
            return EXIT_FAIL if left else EXIT_OK
        if args.json:
            print(ib.render_export(), end="")
            return EXIT_OK
        found = ib.problems(terms if args.check else ())
        if args.check:
            bad = 0
            for name, problems in found.items():
                for line in problems:
                    print(f"{name}: {line}")
                bad += len(problems)
            print(f"{len(found)} slice file(s); " + (f"{bad} problem(s)." if bad else "every one is in form."))
            return EXIT_FAIL if bad else EXIT_OK
        if args.write and ib.write():
            print(f"wrote {inbox.INBOX}/{inbox.STAGED_NAME}")
        print(inbox.render_totals(ib, found))
        if ib.stale():
            print(f"\n{inbox.INBOX}/{inbox.STAGED_NAME} is out of date (run: chain inbox --write)")
            return EXIT_FAIL
        print(f"\n{inbox.INBOX}/{inbox.STAGED_NAME} is current.")
    elif args.action == "check":
        problems = c.check()
        for line in problems:
            print(line)
        total = ", ".join(f"{n} {chain.KINDS[k]}" for k, n in
                          ((k, sum(r.kind == k for r in c.rows.values())) for k in chain.LETTERS) if n)
        print(f"{len(c.links)} links; {total}. " + (f"{len(problems)} problem(s)." if problems else "The chain holds."))
        return EXIT_FAIL if problems else EXIT_OK
    return EXIT_OK


def cmd_heat(args) -> int:
    """Heat: judge a runner's log, check that the phone is cool enough to start, or wait until it is."""
    s = log.get()
    if args.action == "log":
        if not args.paths:
            raise ManifestError("heat log needs one or more Banana Native log files (the game's Share log)")
        worst, texts, reports, bad = "cool", [], [], []
        for path in args.paths:
            try:
                with open(path, "rb") as fh:
                    raw = fh.read()
            except OSError as e:               # a folder, a missing file, a file that may not be read
                bad.append(f"{path}: cannot be read as a log ({e.strerror or e})")
                continue
            # a log saved as UTF-16 or UTF-32 (some editors and share targets): decoded by its byte-order mark
            parsed = heatlog.parse(heatlog.decode(raw))
            if not parsed["runner_log"]:       # not one "[nxlaunch]" or "[dm]" line: some other file
                bad.append(f"{path}: this does not look like a Banana Native log (it has no [nxlaunch] and no [dm] "
                           "line). Use the file from the game's Share log.")
                continue
            rep = heatlog.analyze(parsed)
            s.record("heat.log", file=os.path.basename(path), verdict=rep["verdict"], windows=rep["windows"])
            text = heatlog.format_report(rep, os.path.basename(path))
            if args.table and parsed["pace"]:
                text += "\n" + heatlog.format_table(parsed)
            texts.append(text)
            reports.append({"file": path, "report": rep, "pace": parsed["pace"]})
            worst = max(worst, rep["verdict"], key=("no-data", "cool", "warm", "hot").index)
        if getattr(args, "bench", None):           # FPS 07 gap 9: the floor half of the same session
            spath = os.path.join(args.bench, "summary.json")
            try:
                with open(spath, encoding="utf-8") as fh:
                    bsum = json.load(fh)
            except (OSError, ValueError) as e:
                raise ManifestError(f"--bench {args.bench}: no readable summary.json ({e})")
            texts.append(heatlog.format_floor(bsum, os.path.basename(os.path.normpath(args.bench))))
            for r in reports:
                r["floor"] = bsum.get("floor")
        if args.json:
            _print_json(reports)
        else:
            print("\n".join(texts), end="")
        if args.out:
            with open(args.out, "w", encoding="utf-8") as fh:
                fh.write("\n".join(texts))
        if bad:                                # the other files' reports are printed first
            raise ManifestError("; ".join(bad))
        return EXIT_FAIL if worst == "hot" else EXIT_OK
    adb = _adb(args)
    adb.ensure_device()
    extra = {}
    if args.action == "wait":
        # with --json the progress lines go to stderr, so stdout holds the JSON alone
        res = heat.wait(adb, args.max_min, headroom_ok=args.headroom, battery_ok_c=args.battery_c,
                        progress=(lambda m: print(m, file=sys.stderr)) if args.json else None)
        reading, verdict = res["reading"], res["verdict"]
        extra = {"minutes": res["minutes"], "curve": res["curve"]}
        if res["timed_out"] and not verdict["read"]:
            s.warn(f"no thermal reading from the phone after {args.max_min:g} min")
        elif res["timed_out"]:
            s.warn(("clocks still capped" if verdict["clocks_only"] else "still warm") + f" after {args.max_min:g} min")
        elif verdict["cool"]:
            msg = f"cool after {res['minutes']:g} min"
            print(msg, file=sys.stderr) if args.json else s.info(msg)      # (stdout holds the JSON alone)
        else:
            s.warn("stopped waiting: the thermal status is overridden, so it will not change by cooling")
    else:
        reading = heat.read(adb)
        verdict = heat.judge(reading, args.headroom, args.battery_c)
    sdir = getattr(s, "dir", None)
    prev = heat.previous_gpu_stats(os.path.dirname(sdir) if sdir else log.default_root(), sdir)
    shares = heat.step_shares(prev["gpu_stats"], reading.get("gpu_stats") or {}) if prev else None
    s.record("heat.check", reading=reading, ready=verdict["ready"])
    if shares:
        extra["step_shares"] = {"since": prev["t"], "per_cent": shares}
        s.record("heat.step_shares", since=prev["t"], per_cent=shares)
    if args.json:
        _print_json(dict({"reading": reading, "verdict": verdict}, **extra))
    else:
        print(heat.render(reading, verdict), end="")
        if shares:
            print(heat.render_shares(shares, prev["t"]), end="")
    if verdict.get("empty"):                   # nothing came back: the connection, as heat wait reports it
        return EXIT_DEVICE
    return EXIT_OK if verdict["ready"] else EXIT_FAIL


def _read_text(path: str) -> str:
    with open(path, "rb") as fh:
        raw = fh.read()
    # a log saved as UTF-16 or UTF-32 (some editors and share targets): decoded by its byte-order mark
    enc = next((e for bom, e in ((b"\xff\xfe\x00\x00", "utf-32"), (b"\x00\x00\xfe\xff", "utf-32"),
                                  (b"\xff\xfe", "utf-16"), (b"\xfe\xff", "utf-16")) if raw.startswith(bom)), "utf-8")
    return raw.decode(enc, errors="replace")


def cmd_maps(args) -> int:
    """Memory maps: how close a Banana Native log came to the limit, or what the phone's limit is."""
    s = log.get()
    if args.action == "log":
        if not args.paths:
            raise ManifestError("maps log needs one or more Banana Native log files (the game's Share log)")
        reports, texts, bad, worst = [], [], [], "no-data"
        for path in args.paths:
            try:
                text = _read_text(path)
            except OSError as e:
                bad.append(f"{path}: cannot be read as a log ({e.strerror or e})")
                continue
            rep = maps.analyze(maps.parse(text), limit=args.limit)
            s.record("maps.log", file=os.path.basename(path), verdict=rep["verdict"],
                     peak=(rep.get("peak") or {}).get("real"))
            texts.append(maps.format_report(rep, os.path.basename(path)))
            reports.append({"file": path, "report": rep})
            worst = max(worst, rep["verdict"], key=("no-data", "ok", "watch", "danger").index)
        if args.json:
            _print_json(reports)
        else:
            print("\n".join(texts), end="")
        if bad:
            raise ManifestError("; ".join(bad))
        return EXIT_FAIL if worst == "danger" else EXIT_OK
    adb = _adb(args)
    adb.ensure_device()
    sysctl = maps.judge_sysctl(adb.shell("cat /proc/sys/vm/max_map_count 2>&1", label="maps.sysctl"))
    probe = None
    if args.probe:
        if not os.path.isfile(args.probe):
            raise ManifestError(f"{args.probe}: no such file (build it as kit/tools/maplimit/README.md says)")
        adb.push(args.probe, maps.PROBE_REMOTE)
        adb.shell(f"chmod 755 {quote(maps.PROBE_REMOTE)}", label="maps.chmod")
    have = adb.shell(f"[ -x {quote(maps.PROBE_REMOTE)} ] && echo yes || echo no", label="maps.have").strip()
    if have.endswith("yes"):
        out = adb.shell(f"{quote(maps.PROBE_REMOTE)} 2>&1", timeout=120, label="maps.probe")
        s.raw("maps-probe", out)
        probe = maps.parse_probe(out)
    s.record("maps.limit", sysctl=sysctl, probe=probe)
    if args.json:
        _print_json({"sysctl": sysctl, "probe": probe})
    else:
        print(maps.describe_limit(sysctl, probe))
        if probe and probe.get("kernel"):
            print(f"kernel {probe['kernel']}, pages of {probe.get('page_size')} bytes"
                  + (f"; a new map still fits {probe['mmap_after_refusal']} time(s) after a split is refused"
                     if probe.get("mmap_after_refusal") is not None else ""))
        if not probe:
            print("To measure it: build f7-maplimit (kit/tools/maplimit/README.md), then run "
                  "'python3 kit/f7.py maps limit --probe f7-maplimit'.")
    return EXIT_OK if (sysctl["read"] or (probe and probe["ok"])) else EXIT_FAIL


# ── parser ───────────────────────────────────────────────────────────────────

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="f7", description="Fold7 Runtime Kit: classify, route, launch and measure games "
                                "on a Galaxy Z Fold 7 without root.")
    p.add_argument("--version", action="version", version=f"f7 {__version__}")
    p.add_argument("-v", "--verbose", action="store_true", help="show every step and keep every raw output")
    p.add_argument("-q", "--quiet", action="store_true", help="only warnings and errors on screen")
    p.add_argument("--serial", help="adb serial when several devices are connected")
    p.add_argument("--adb", help="path to adb")
    p.add_argument("--log-dir", help=f"where session logs go (default {log.default_root()}, or $F7_LOG_DIR)")
    p.add_argument("--no-log", action="store_true", help="do not write a session log")
    p.add_argument("--gn-package", default="app.gamenative", help="GameNative's package name")
    sub = p.add_subparsers(dest="cmd")

    d = sub.add_parser("doctor", help="read the phone's baseline and list what will get in the way")
    d.add_argument("--out", help="also write the report here")
    d.set_defaults(func=cmd_doctor)

    c = sub.add_parser("classify", help="identify files, archives or folders by their headers")
    c.add_argument("paths", nargs="+")
    c.add_argument("--json", action="store_true")
    c.set_defaults(func=cmd_classify)

    pl = sub.add_parser("plan", help="pick the best way to run a release and draft its manifest")
    pl.add_argument("--path", action="append", help="downloaded file, archive or folder (repeatable)")
    pl.add_argument("--assets", help="comma-separated asset file names, before downloading")
    pl.add_argument("--release-json", help="one entry from 'f7 watch --json'")
    pl.add_argument("--project", help="tracked project id or owner/repo (kit/watch/projects.json)")
    pl.add_argument("--family", help="toolchain family if not a tracked project (e.g. n64recomp, switch2-recomp)")
    pl.add_argument("--source", action="store_true", help="source code is public")
    pl.add_argument("--device", help="doctor.json from 'f7 doctor'")
    pl.add_argument("--id")
    pl.add_argument("--title")
    pl.add_argument("--write", help="where to write the manifest draft")
    pl.set_defaults(func=cmd_plan)

    ml = sub.add_parser("manifests", help="list the kit's game manifests and templates")
    ml.set_defaults(func=cmd_manifests)
    v = sub.add_parser("validate", help="check manifests for problems")
    v.add_argument("ids", nargs="*")
    v.set_defaults(func=cmd_validate)

    la = sub.add_parser("launch", help="start a game the way its manifest says")
    la.add_argument("manifest")
    la.add_argument("--rank", type=int)
    la.add_argument("--ab", help="A/B test id, to launch one arm")
    la.add_argument("--arm", choices=("a", "b"), default="a")
    la.add_argument("--dry-run", action="store_true", help="print the adb command only")
    la.set_defaults(func=cmd_launch)

    def bench_opts(x):
        x.add_argument("--minutes", type=float, default=float(stats.FLOOR_MIN_MINUTES + 1),
                       help="minutes to measure (default %(default)g: minute 1 is not judged, and a floor verdict needs 20 judged minutes; chain D7.14, L7.19)")
        x.add_argument("--target", type=float, help="target fps (default: the manifest's cap)")
        x.add_argument("--floor", type=float,
                       help="the fps the floor verdict judges (default: the manifest's targets.sustained_fps, else the "
                            "target): e.g. --floor 20 for Ocarina outdoors at a 30 cap")
        x.add_argument("--refresh", type=float, help="display refresh rate (default 120)")
        x.add_argument("--layer", help="SurfaceFlinger layer name, if auto-detection picks the wrong one")
        x.add_argument("--sample-s", type=float, default=5.0,
                       help="seconds to wait between device samples (default 5), on top of each sample's own adb "
                            "time. GPU busy holds only the last completed 1-s window, so 5 shows at most one second "
                            "in five of it; 1 shows far more")
        x.add_argument("--progress-s", type=float, default=30.0)
        x.add_argument("--no-logcat", action="store_true")
        x.add_argument("--settle-s", type=float, help="wait this long after launch instead of asking")
        x.add_argument("--yes", action="store_true", help="never ask (use with --settle-s)")
        x.add_argument("--rank", type=int)

    b = sub.add_parser("bench", help="measure a running game: frames, heat, clocks, power and log events")
    b.add_argument("--package")
    b.add_argument("--manifest")
    b.add_argument("--ab")
    b.add_argument("--arm", choices=("a", "b"), default="a")
    b.add_argument("--launch", action="store_true", help="launch the manifest's game first")
    b.add_argument("--label")
    b.add_argument("--strict", action="store_true", help="exit 4 unless the floor verdict is strict or practical (a void run exits 4 too)")
    b.add_argument("--cool-to", type=float, default=0.0,
                   help="wait until skin/battery is at or below this (C) before measuring; 0 = no wait")
    b.add_argument("--cool-max-min", type=float, default=15.0)
    bench_opts(b)
    b.set_defaults(func=cmd_bench)

    def start_opts(x):
        x.add_argument("--start-check", choices=("stop", "void", "off"), default="stop",
                       help="before each run, heat check's start rules (thermal status 0, headroom 0.55, battery, clock "
                            "caps, not charging), waiting up to --cool-max-min: stop (default) ends the series at a "
                            "run that would start warm; void runs it but leaves it out of the decision; off skips it")
        x.add_argument("--cool-to", type=float, default=31.5,
                       help="first wait until skin/battery is at or below this (C; default %(default)s, headroom 0.55 on "
                            "the Fold 7: chain C5.29), then the start check decides; 0 = no such wait")
        x.add_argument("--cool-max-min", type=float, default=15.0, help="how long each wait may take (minutes)")

    rp = sub.add_parser("repeat", help="run one unchanged setup several times and check the runs agree within 5%%")
    rp.add_argument("--package")
    rp.add_argument("--manifest")
    rp.add_argument("--ab", help="A/B test id, to repeat one arm")
    rp.add_argument("--arm", choices=("a", "b"), default="a")
    rp.add_argument("--runs", type=int, default=2)
    rp.add_argument("--tolerance", type=float, default=5.0, help="largest allowed spread between runs, in percent")
    start_opts(rp)
    rp.add_argument("--no-launch", action="store_true", help="you start the game yourself")
    rp.add_argument("--label")
    rp.add_argument("--strict", action="store_true", help="exit 4 when the runs do not agree")
    bench_opts(rp)
    rp.set_defaults(func=cmd_repeat)

    r = sub.add_parser("report", help="recompute a run folder's summary, or read GameNative's exported run file")
    r.add_argument("run_dir", help="a bench run folder, or the JSON (or CSV) from GameNative's Export last run metrics")
    r.add_argument("--target", type=float, help="run file: the target fps (default: the file's FPS limiter)")
    r.add_argument("--json", action="store_true", help="run file: print the findings as JSON")
    r.set_defaults(func=cmd_report)

    cp = sub.add_parser("compare", help="compare runs: --a DIR... --b DIR...",
                        description="Compares two arms' run folders, metric by metric, then gives each run's frame "
                                    "step-downs and the minutes to its first, from the game's Share log copied into "
                                    "its run folder ('no app log' where there is none).")
    cp.add_argument("--a", nargs="+", required=True)
    cp.add_argument("--b", nargs="+", required=True)
    cp.set_defaults(func=cmd_compare)

    ab = sub.add_parser("ab", help="run a manifest's A/B test: runs in the order A B B A, then a decision",
                        description="Runs a manifest's A/B test, then a decision. The arms run in the order A B B A, "
                                    "continued A B B A B A A B for four an arm (each pair holds both arms, and a "
                                    "steady drift falls on both alike: chain L7.41); --shuffle runs them in a random "
                                    "order instead. Its summary gives each run's frame step-downs and the minutes "
                                    "to its first, from the game's Share log in the run folder ('no app log' where "
                                    "there is none: copy the logs in, then run 'f7 compare').")
    ab.add_argument("manifest")
    ab.add_argument("test")
    ab.add_argument("--runs", type=int, default=stats.MIN_RUNS_FOR_WINNER,
                    help="runs per arm (default %(default)s: fewer names no winner, report 13)")
    ab.add_argument("--shuffle", action="store_true", help="a random order instead of A B B A (A B B A B A A B for four an arm)")
    start_opts(ab)
    ab.add_argument("--force-stop", action="store_true", help="force-stop GameNative before each launch")
    ab.add_argument("--no-launch", action="store_true", help="you start the game yourself")
    ab.add_argument("--package")
    ab.add_argument("--label")
    bench_opts(ab)
    ab.set_defaults(func=cmd_ab)

    ld = sub.add_parser("ladder", help="show a cap ladder, or replay a run through the patched cap logic")
    ld.add_argument("action", choices=("show", "simulate"))
    ld.add_argument("run_dir", nargs="?")
    ld.add_argument("--cap", type=int, default=40)
    ld.add_argument("--refresh", type=int, default=120)
    ld.set_defaults(func=cmd_ladder)

    w = sub.add_parser("watch", help="check tracked projects for new releases and triage them")
    w.add_argument("--since-hours", type=float, default=48.0)
    w.add_argument("--state", help="state file, so each release is reported once")
    w.add_argument("--project", action="append")
    w.add_argument("--no-prereleases", action="store_true")
    w.add_argument("--md")
    w.add_argument("--json")
    w.set_defaults(func=cmd_watch)

    n = sub.add_parser("nfl", help="NFL Street Reborn for Dolphin: check, prepare, push")
    n.add_argument("action", choices=("check", "prepare", "push"))
    n.add_argument("--image")
    n.add_argument("--textures", help="Reborn's GN7E69 texture folder")
    n.add_argument("--out", default="nfl-dolphin")
    n.add_argument("--scale", type=int, default=2, help="internal resolution multiplier")
    n.set_defaults(func=cmd_nfl)

    so = sub.add_parser("sources", help="every kind of game you own that the kit can bring to the phone, and how")
    so.set_defaults(func=cmd_sources)

    im = sub.add_parser("import", help="put a game you own on the phone: a PC game folder, a copied Steam install, an "
                                       "APK, or your own disc image, ROM or dump")
    im.add_argument("path")
    im.add_argument("--name", help="name on the phone (copied Steam installs keep their folder name)")
    im.add_argument("--id", help="id in your library (default: from the name)")
    im.add_argument("--manifest", help="the kit manifest it belongs to (e.g. gtav-legacy)")
    im.add_argument("--extract", action="store_true", help="unpack a zip or tar archive on the PC first")
    im.add_argument("--force", action="store_true", help="copy a store-locked folder anyway")
    im.add_argument("--verify", choices=("none", "quick", "full"), default="quick",
                    help="quick: file count and size (single files also get SHA-256); full: also SHA-256 of the largest files")
    im.add_argument("--dry-run", action="store_true", help="show the plan and copy nothing")
    im.set_defaults(func=cmd_import)

    li = sub.add_parser("library", help="your own games and how each one launches (stored on this PC only)")
    li.add_argument("action", choices=("list", "show", "set", "remove", "shortcuts"))
    li.add_argument("game", nargs="?", help="library id")
    li.add_argument("--title")
    li.add_argument("--source", help="where your copy came from: steam, epic, gog, amazon, ea, ubisoft, pc-folder, ...")
    li.add_argument("--backend", choices=sorted(BACKEND_TEMPLATES))
    li.add_argument("--manifest")
    li.add_argument("--game-source", help="GameNative store name: STEAM, EPIC, GOG, AMAZON, EA, UBISOFT, CUSTOM_GAME")
    li.add_argument("--app-id", type=int)
    li.add_argument("--exe", help="the executable path GameNative shows for the game (launch by exe)")
    li.add_argument("--package", help="Android package name (native ports, runners)")
    li.add_argument("--file", help="file path on the phone (disc images)")
    li.add_argument("--save", action="store_true", help="with 'shortcuts': add what was found to the library")
    li.set_defaults(func=cmd_library)

    lg = sub.add_parser("logs", help="list recent session logs")
    lg.add_argument("--last", type=int, default=15)
    lg.set_defaults(func=cmd_logs)

    ht = sub.add_parser("heat", help="heat: judge a Banana Native log, check the phone is cool enough to start, or "
                                     "wait until it is")
    ht.add_argument("action", choices=["log", "check", "wait"])
    ht.add_argument("paths", nargs="*", help="log: Banana Native log files (the game's Share log)")
    ht.add_argument("--table", action="store_true", help="log: also print every pace line as a Markdown table row")
    ht.add_argument("--bench", help="log: an 'f7 bench' run folder of the same session: prints its floor verdict and "
                                    "late frames per minute beside the heat verdict (FPS report 07, gap 9)")
    ht.add_argument("--json", action="store_true", help="print the result as JSON")
    ht.add_argument("--out", help="log: also write the report to this file")
    ht.add_argument("--max-min", type=float, default=30.0, help="wait: give up after this many minutes")
    ht.add_argument("--headroom", type=float, default=heatlog.START_TEST_HEADROOM,
                    help="check, wait: the thermal headroom that counts as cool (default %(default)s; 1.0 is "
                         "where severe throttling starts and 0.1 is 3 degrees)")
    ht.add_argument("--battery-c", type=float, default=heat.BATTERY_OK_C,
                    help="check, wait: the battery temperature that counts as cool (default %(default)s)")
    ht.set_defaults(func=cmd_heat)

    ch = sub.add_parser("chain", help="the chain of thought (chain/): look a line up, trace a conclusion to its "
                                      "evidence, see what rests on a line, search, check")
    ch.add_argument("action", nargs="?", default="list",
                    choices=["list", "link", "show", "read", "trace", "uses", "sources", "find", "open", "settings",
                             "builds", "weak", "gaps", "depth", "check", "next", "export", "index", "queue",
                             "inbox", "prep", "audit", "plan", "page", "recall", "verify", "fold"],
                    help="list: every link and its question. link N: one link's lines. show ID...: a line in full. "
                         "read ID: only the report sections its Source cites. trace ID: the line and everything it "
                         "rests on, down to the data (--assumed: only what it assumes). uses ID: everything that "
                         "rests on a line, and the pages outside the chain that restate it (what to redo when it "
                         "changes). sources FILE [SECTION]: the lines that cite a file. find WORDS...: the lines that "
                         "hold every word in any of its forms (stem, British or American spelling, parts, synonyms), "
                         "best first, standing lines first, then the lines staged in chain-inbox/ (--exact: every word "
                         "as written, in ID order). recall: how well find reaches the lines the exam needed "
                         "(chain/exam/grading/recall.json). verify [CHECK...]: check lines against their evidence itself, not "
                         "the reports (the phone's logs and thermal dumps, the probe's result, the kit's code, the "
                         "patch folders; --refs: the build refs on GitHub too); exit status 1 on a failure. "
                         "open: the open items (--needs, --impact). settings, builds: what can be "
                         "changed, what could be built. weak: conclusions with nothing measured on a Fold 7 under "
                         "them. gaps: what nothing tests, proves or uses yet. depth: where each link's data comes "
                         "from. check: is the structure sound. next [LINK]: the next free IDs. export: all of it "
                         "as JSON. index [FOLDER]: the CHAIN-INDEX.md of each research folder (every file "
                         "and section against the chain lines that cite it; --write writes them again). queue [FOLDER]: "
                         "the sections no chain line cites: ready, staged or needing a label. inbox: the lines "
                         "staged in chain-inbox/ (--check [FILE]: their form; --write: chain-inbox/STAGED.json; "
                         "--json; --coverage: ready sections not staged yet). prep: stage the pool, rewrite indexes, audit "
                         "every staged line (audit: only the audit). plan [LINK]: what waits for each link, the room "
                         "its pages have left, the chain lines it contests (--write: chain-inbox/PLAN.md). page [LINK]: each "
                         "link's pages, their room and the lines they hold (page LINK --write: open the link's "
                         "next page, with the first page's tables and no lines, and add it to the first page's "
                         "Pages table)")
    ch.add_argument("--date", help="fold: the date to record in chain-inbox/FOLDED.tsv (default today)")
    ch.add_argument("--write", action="store_true", help="index: write every folder's CHAIN-INDEX.md again; "
                                                         "inbox, plan: write their file; page: open the next page")
    ch.add_argument("--status", help="queue: only this status (ready, needs, staged, nothing)")
    ch.add_argument("--check", action="store_true", help="inbox: check the form of the slice files named (or all)")
    ch.add_argument("--coverage", action="store_true", help="inbox: list the ready sections no staged line cites")
    ch.add_argument("terms", nargs="*", help="line IDs (show, read, trace, uses), link numbers (link, next), a file "
                                             "and section (sources) or words to search for (find, settings, builds)")
    ch.add_argument("--kind", default="", help="find: only these kinds of line, e.g. D or CL (D data, L logic, "
                                               "C conclusion, S setting, B build, O open item)")
    ch.add_argument("--link", type=int, help="find: only this link")
    ch.add_argument("--label", default="", help="find: only data with this label, e.g. F7")
    ch.add_argument("--state", default="", help="find, settings, builds: only lines whose state or status starts "
                                                "with this, e.g. untested, idea, open, holds")
    ch.add_argument("--standing", action="store_true", help="find: leave out replaced and withdrawn lines (they "
                                                            "are listed after the standing lines otherwise)")
    ch.add_argument("--exact", action="store_true", help="find, settings, builds: every word as written, in ID "
                                                         "order (the search until 5 Dec 2026)")
    ch.add_argument("--limit", type=int, default=25, help="find, settings, builds: show at most this many lines "
                                                          "(0: all; default %(default)s)")
    ch.add_argument("--no-inbox", action="store_true", help="find: leave out the lines staged in chain-inbox/")
    ch.add_argument("--k", type=int, default=10, help="recall: count a line as reached in the first K "
                                                      "(default %(default)s)")
    ch.add_argument("--refs", action="store_true", help="verify: also read the build refs on GitHub (git "
                                                        "ls-remote and fetch; needs the network)")
    ch.add_argument("--depth", type=int, default=0, help="trace: stop after this many levels (default: to the data)")
    ch.add_argument("--assumed", action="store_true", help="trace: list only the data under the line that was "
                                                           "neither measured on this phone nor read in source code")
    ch.add_argument("--direct", action="store_true", help="uses: only the lines that name it themselves")
    ch.add_argument("--needs", default="", help="open: only items whose Needs holds this word, e.g. owner, adb, "
                                                "cool, game")
    ch.add_argument("--impact", action="store_true", help="open: the items that could move the most standing lines "
                                                          "first")
    ch.add_argument("--lines", type=int, default=80, help="read: show at most this many lines of each section "
                                                          "(0: all; default %(default)s)")
    ch.add_argument("--full", action="store_true", help="do not shorten the text of a line")
    ch.add_argument("--width", type=int, default=170, help="shorten a line's text to this many characters "
                                                           "(default %(default)s)")
    ch.add_argument("--dir", help="read another chain folder (default: the repository's chain/)")
    ch.add_argument("--json", action="store_true", help="find, settings, builds, recall, verify: print the result as "
                                                        "JSON")
    ch.set_defaults(func=cmd_chain)

    mp = sub.add_parser("maps", help="memory maps: how close a Banana Native log came to the limit, or read the "
                                     "phone's limit (research/memory-maps)")
    mp.add_argument("action", choices=["log", "limit"])
    mp.add_argument("paths", nargs="*", help="log: Banana Native log files (the game's Share log)")
    mp.add_argument("--limit", type=int, help="log: count against this limit instead of the one the log states or "
                                              f"{maps.FOLD7_LIMIT} (for example the number f7 maps limit measured)")
    mp.add_argument("--probe", help="limit: the f7-maplimit file to push to the phone and run "
                                    "(kit/tools/maplimit/README.md); once pushed it stays there for later runs")
    mp.add_argument("--json", action="store_true", help="print the result as JSON")
    mp.set_defaults(func=cmd_maps)

    wd = sub.add_parser("winediag", help="Wine in GameNative: collect, read or watch the F7 Wine build's events "
                                         "and the logs around them")
    wd.add_argument("action", choices=["collect", "analyze", "watch"])
    wd.add_argument("paths", nargs="*", help="analyze: files, folders or zip files (a collect folder, Rockstar's "
                                             "launcher.log or service_log.txt, wine_debug.log, a logcat)")
    wd.add_argument("--out", help="collect: the folder to write (default ./wine-diag-<time>); analyze: also write "
                                  "the report to this file")
    wd.add_argument("--zip", action="store_true", help="collect: also zip the folder")
    wd.add_argument("--remote-dir", action="append", help="collect: another folder on the phone to take text files "
                                                          "from (repeatable)")
    wd.add_argument("--save", help="watch: also append what is shown to this file")
    wd.add_argument("--from-start", action="store_true", help="watch: begin with what logcat already holds")
    wd.add_argument("--json", action="store_true", help="analyze: print findings and events as JSON")
    wd.set_defaults(func=cmd_winediag)

    bu = sub.add_parser("bundle", help="zip session logs (redacted) to share for troubleshooting")
    bu.add_argument("sessions", nargs="*", help="session ids or folders (default: the last one)")
    bu.add_argument("--last", type=int, default=1)
    bu.add_argument("--out")
    bu.add_argument("--no-redact", action="store_true")
    bu.set_defaults(func=cmd_bundle)
    return p


def main(argv: Optional[List[str]] = None) -> int:
    for stream in (sys.stdout, sys.stderr):  # never crash on a character the console cannot show
        try:
            stream.reconfigure(errors="replace")
        except (AttributeError, ValueError):
            pass
    parser = build_parser()
    args = parser.parse_args(argv)
    if not args.cmd:
        parser.print_help()
        return EXIT_USAGE
    if args.cmd == "nfl" and args.action in ("check",) and not args.image:
        parser.error("nfl check needs --image")
    if args.cmd == "ladder" and args.action == "simulate" and not args.run_dir:
        parser.error("ladder simulate needs a run folder")
    if args.cmd == "library" and args.action in ("show", "set", "remove") and not args.game:
        parser.error(f"library {args.action} needs a game id")
    s = log.Session(args.cmd, argv if argv is not None else sys.argv[1:], root=args.log_dir, verbose=args.verbose,
                    quiet=args.quiet, enabled=not args.no_log and args.cmd not in ("logs", "chain"))
    try:
        rc = args.func(args)
        s.close("ok" if rc == EXIT_OK else f"exit-{rc}", rc)
        return rc
    except BrokenPipeError:
        # Output piped into a command that stopped reading (for example 'head'): not an error.
        try:
            devnull = os.open(os.devnull, os.O_WRONLY)
            os.dup2(devnull, sys.stdout.fileno())
        except OSError:
            pass
        s.record("stdout.closed")
        s.close("ok", EXIT_OK)
        return EXIT_OK
    except KeyboardInterrupt:
        s.warn("interrupted")
        s.close("interrupted", EXIT_INTERRUPTED)
        return EXIT_INTERRUPTED
    except AdbError as e:
        s.exception(e, "adb")
        s.error(f"phone/adb problem: {e}")
        s.close("adb-error", EXIT_DEVICE)
        return EXIT_DEVICE
    except (ManifestError, FileNotFoundError, importer.ImportError_) as e:
        s.exception(e, "input")
        s.error(str(e))
        s.close("invalid-input", EXIT_USAGE)
        return EXIT_USAGE
    except Exception as e:  # noqa: BLE001 - last resort: keep the traceback and say where it is
        path = s.exception(e, "unexpected")
        s.error(f"unexpected error: {e!r}. Traceback: {path}. Share the logs with: f7 bundle --last 1")
        s.close("crashed", EXIT_ERROR)
        return EXIT_ERROR
