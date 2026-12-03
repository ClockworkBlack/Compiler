#!/usr/bin/env python3
"""Independent re-derivation of Turnip's GMEM tiling on the Adreno 830.

Written from Mesa main as read on 3 Dec 2026 (chaotic-cx/mesa-mirror):
- fd6_gmem_cache.h: fd6_calc_gmem_cache_offsets / __calc_gmem_cache_offsets (chip 8)
- freedreno_devices.py: A830 entry (gmem 12 MiB, 6 CCU, tile_align 96x32,
  tile_max 16416x16384), a8xx_gen1 and a8xx_vpc_cache_lg gmem carve-outs
- tu_pass.cc: tu_render_pass_gmem_config (block_align_shift, nblocks, pixels)
- tu_util.cc: tu_tiling_config_update_tile_layout, tu_tiling_config_update_binning
Single subpass, one layer, no FDM, no TU_DEBUG flags.
"""

KIB = 1024
GMEM = 12 * 1024 * KIB
NUM_CCU = 6
# chip 8 gmem-mode carve-outs, per CCU (a8xx_vpc_cache_lg + a8xx_gen1)
VPC_BV_POS, VPC_ATTR, VPC_POS = 32 * KIB, 48 * KIB, 24 * KIB
COLOR_CCU, DEPTH_CCU = 16 * KIB, 256 * KIB
TILE_ALIGN_W, TILE_ALIGN_H = 96, 32
TILE_MAX_W, TILE_MAX_H = 16416, 16384


def usable_gmem():
    off = GMEM
    for size in (VPC_BV_POS, VPC_ATTR, VPC_POS, COLOR_CCU, DEPTH_CCU):
        off -= NUM_CCU * size
    return off


def gmem_pixels(atts):
    """atts: list of (cpp, samples, is_d32s8) in attachment order."""
    block_align_shift = 3
    tile_align_w = TILE_ALIGN_W
    gmem_align = (1 << block_align_shift) * tile_align_w * TILE_ALIGN_H
    allocs = []
    for cpp, samples, d32s8 in atts:
        cpp1 = (cpp == 1)
        allocs.append(cpp)
        if d32s8:
            cpp1 = (samples == 1)
            allocs.append(samples)          # separate stencil, cpp = samples
        if cpp1 and tile_align_w % 64 != 0:
            tile_align_w *= 2
            block_align_shift -= 1
    cpp_total = sum(allocs)
    blocks = usable_gmem() // gmem_align
    pixels = None
    for cpp in allocs:
        align = max(1, cpp >> block_align_shift)
        nblocks = max(((blocks * cpp) // cpp_total) & ~(align - 1), align)
        if nblocks > blocks:
            return 0, tile_align_w
        blocks -= nblocks
        cpp_total -= cpp
        p = nblocks * gmem_align // cpp
        pixels = p if pixels is None else min(pixels, p)
    return pixels, tile_align_w


def ceil_div(a, b):
    return -(-a // b)


def align_up(v, a):
    return ceil_div(v, a) * a


def tile_layout(width, height, pixels, tile_align_w):
    max_w = min(TILE_MAX_W, align_up(width, tile_align_w))
    max_h = min(TILE_MAX_H, align_up(height, TILE_ALIGN_H))
    best = None  # (count, w, h, cw, ch)
    w = tile_align_w
    while w <= max_w:
        h = pixels // w
        h = min(h, max_h)
        h = (h // TILE_ALIGN_H) * TILE_ALIGN_H
        if h:
            cw = ceil_div(width, w)
            ch = ceil_div(height, h)
            h = align_up(ceil_div(height, ch), TILE_ALIGN_H)
            total = cw * ch
            if best is None or total < best[0] or (
                    total == best[0] and abs(w - h) < abs(best[1] - best[2])):
                best = (total, w, h, cw, ch)
        w += tile_align_w
    return best


FORMATS = {
    "RGBA8+D24S8 (8 B/px)": [(4, 1, False), (4, 1, False)],
    "RGBA16F+D32 (12 B/px)": [(8, 1, False), (4, 1, False)],
    "4xRGBA8+D24S8 (20 B/px)": [(4, 1, False)] * 4 + [(4, 1, False)],
    "MSAA4x RGBA8+D24S8 (32 B/px)": [(16, 4, False), (16, 4, False)],
    "MSAA4x RGBA16F+D32 (48 B/px)": [(32, 4, False), (16, 4, False)],
    "RGBA8+D32S8 (4+4+1 B/px)": [(4, 1, False), (4, 1, True)],
}

SIZES = [
    ("Inner screen 2184x1968", 2184, 1968),
    ("Cover screen 2520x1080", 2520, 1080),
    ("1920x1080", 1920, 1080),
    ("1600x900", 1600, 900),
    ("1280x720", 1280, 720),
    ("Dolphin 2x 1280x1056", 1280, 1056),
    ("Dolphin 3x 1920x1584", 1920, 1584),
]

if __name__ == "__main__":
    u = usable_gmem()
    print(f"usable GMEM for tiles: {u} B = {u // KIB} KiB; blocks of 24576 B: {u / 24576}")
    for name, atts in FORMATS.items():
        px, taw = gmem_pixels(atts)
        print(f"\n{name}: {px} px per tile (tile_align_w {taw})")
        for sname, w, h in SIZES:
            t = tile_layout(w, h, px, taw)
            star = "*" if t[0] <= 2 else ""
            print(f"  {sname:26s} {t[0]:3d}{star:1s} tiles  tile {t[1]}x{t[2]}  grid {t[3]}x{t[4]}")
