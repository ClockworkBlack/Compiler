"""Runs every scene through host_core and prints the quality next to two plain alternatives.

  python3 run_scenes.py /path/to/host_core [out_dir_for_png]
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

import scenes as S


def run(binary, out_dir=None, debug=0, scenes=None):
    rows = []
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        for name, a, b, truth in (scenes or S.scenes)():
            a8, b8, t8 = S.to_rgba(a), S.to_rgba(b), S.to_rgba(truth)
            (tmp / "a.rgba").write_bytes(a8.tobytes())
            (tmp / "b.rgba").write_bytes(b8.tobytes())
            r = subprocess.run([binary, str(S.W), str(S.H), str(tmp / "a.rgba"), str(tmp / "b.rgba"), str(tmp / "o.rgba"), str(debug)],
                               capture_output=True, text=True)
            if r.returncode != 0:
                raise RuntimeError(f"{name}: host_core failed: {r.stderr.strip()}")
            o8 = np.frombuffer((tmp / "o.rgba").read_bytes(), dtype=np.uint8).reshape(S.H, S.W, 4)
            blend = ((a8.astype(np.uint16) + b8.astype(np.uint16) + 1) // 2).astype(np.uint8)
            rows.append((name, S.psnr(o8, t8), S.psnr(blend, t8), S.psnr(b8, t8), S.psnr(o8, b8), r.stdout.strip(), S.worst(o8, t8), S.worst(blend, t8)))
            if out_dir:
                from PIL import Image
                d = Path(out_dir)
                d.mkdir(parents=True, exist_ok=True)
                Image.fromarray(o8[..., :3]).save(d / f"{name}-out.png")
                Image.fromarray(t8[..., :3]).save(d / f"{name}-truth.png")
                diff = np.abs(o8[..., :3].astype(np.int16) - t8[..., :3].astype(np.int16)).astype(np.uint8)
                Image.fromarray(np.clip(diff.astype(np.uint16) * 4, 0, 255).astype(np.uint8)).save(d / f"{name}-diff.png")
    return rows


def probe(binary, scenes):
    """The generator's own check against the truth: for each scene, the true error of the made frame (mean of
    the largest colour difference, 0..1) and what f7fg_core_probe reports with the real middle frame stored."""
    out = {}
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        for name, a, b, truth in scenes:
            a8, b8, t8 = S.to_rgba(a), S.to_rgba(b), S.to_rgba(truth)
            for f, d in (("a", a8), ("b", b8), ("m", t8)):
                (tmp / f).write_bytes(d.tobytes())
            r = subprocess.run([binary, str(S.W), str(S.H), str(tmp / "a"), str(tmp / "b"), str(tmp / "o"), "0", "0.5", str(tmp / "m")],
                               capture_output=True, text=True)
            if r.returncode != 0:
                raise RuntimeError(f"{name}: host_core failed: {r.stderr.strip()}")
            o8 = np.frombuffer((tmp / "o").read_bytes(), dtype=np.uint8).reshape(S.H, S.W, 4)
            true = float(np.abs(o8[..., :3].astype(np.float32) - t8[..., :3].astype(np.float32)).max(axis=2).mean() / 255)
            f = [l for l in r.stdout.splitlines() if l.startswith("probe")][0].split()
            out[name] = dict(true=true, error=float(f[2]), mix=float(f[4]), worst=float(f[6]), wrong=float(f[8]), fast=float(f[10]),
                             why_fast=float(f[12]), why_edge=float(f[13]), why_match=float(f[14]), why_new=float(f[15]))
    return out


if __name__ == "__main__":
    out = sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] != "-" else None
    debug = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    print(f"{'scene':14} {'ours':>7} {'mix':>7} {'repeat':>7} {'worst':>7} {'mix':>7}   (dB against the true middle frame, higher is better; worst = the worst 2 % of 32x32 squares)")
    info = ""
    for group in (S.scenes, S.game_scenes):
        for name, ours, blend, rep, _, info, w_ours, w_mix in run(sys.argv[1], out, debug, group):
            print(f"{name:14} {ours:7.2f} {blend:7.2f} {rep:7.2f} {w_ours:7.2f} {w_mix:7.2f}   {info.split('|')[0].strip()}")
    print(info)
