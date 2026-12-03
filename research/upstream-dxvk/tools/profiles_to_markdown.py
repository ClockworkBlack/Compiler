#!/usr/bin/env python3
"""Render data/app-profiles.tsv as the Markdown list 14a-app-profile-list.md.

Usage: python3 -I profiles_to_markdown.py ../data/app-profiles.tsv ../14a-app-profile-list.md <dxvk-commit>
"""
import csv
import sys

src, dst, commit = sys.argv[1], sys.argv[2], sys.argv[3]
rows = list(csv.DictReader(open(src, encoding='utf-8'), delimiter='\t'))

order = ['D3D12 GAMES (vkd3d-proton with dxvk dxgi)', 'D3D11 GAMES', 'D3D9 GAMES', 'D3D8 GAMES', '']
titles = {
    'D3D12 GAMES (vkd3d-proton with dxvk dxgi)': 'D3D12 games (vkd3d-proton on DXVK\'s DXGI)',
    'D3D11 GAMES': 'D3D11 (and D3D10) games',
    'D3D9 GAMES': 'D3D9 games',
    'D3D8 GAMES': 'D3D8 games',
    '': 'Steam Deck only (`SteamDeck=1`)',
}


def esc(s):
    return s.replace('|', '\\|').replace('`', "'")


out = []
out.append('# DXVK 14a: every built-in app profile\n')
out.append(f'> Generated from `src/util/config/config.cpp` at DXVK `{commit}` by '
           '[tools/parse_app_profiles.py](tools/parse_app_profiles.py) and '
           '[tools/profiles_to_markdown.py](tools/profiles_to_markdown.py). '
           f'{len(rows)} profiles. The "Game" column is the name part of the source comment '
           '(or the executable pattern when there is no comment); the reasons are in the source. '
           'Patterns are POSIX extended regular expressions matched case-insensitively against the full '
           'executable path. See [chapter 14](14-app-profiles.md) for what the options mean. **[doc]**\n')
for sec in order:
    sec_rows = [r for r in rows if r['section'] == sec]
    if not sec_rows:
        continue
    out.append(f'\n## {titles[sec]} ({len(sec_rows)})\n')
    out.append('| # | Game | Executable pattern | Options |')
    out.append('|---|---|---|---|')
    for i, r in enumerate(sec_rows, 1):
        opts = '<br>'.join(f'`{esc(o)}`' for o in r['options'].split('; ') if o)
        out.append(f"| {i} | {esc(r['game'])} | `{esc(r['regex'])}` | {opts} |")
open(dst, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(f'wrote {dst}: {len(rows)} rows')
