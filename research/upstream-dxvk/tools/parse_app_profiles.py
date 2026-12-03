#!/usr/bin/env python3
"""Parse DXVK's built-in app profile table (src/util/config/config.cpp).

Usage: python3 -I parse_app_profiles.py <dxvk>/src/util/config/config.cpp <out.tsv>

Writes one row per profile: list, section, line, game, regex, options.
'game' is only the name part of the comment above the entry (no reasons).
"""
import re
import sys

src_path, out_path = sys.argv[1], sys.argv[2]
lines = open(src_path, encoding="utf-8").read().split("\n")

list_re = re.compile(r'const static ProfileList (g_\w+)')
section_re = re.compile(r'^\s*/\*\s*(D3D\w+ GAMES[^*]*?)\s*\*/\s*$')
entry_re = re.compile(r'^\s*\{\s*R"\((.*)\)",\s*\{\{')
opt_re = re.compile(r'\{\s*"([\w.]+)"\s*,\s*"([^"]*)"\s*\}')
comment_start = re.compile(r'^\s*/\*(.*)$')

rows = []
cur_list = None
section = ""
comment_lines = []
in_comment = False
cur = None

def clean_name(text):
    text = re.sub(r'\s+', ' ', text).strip()
    # Name part only: cut at the first separator that starts a reason
    for sep in [' - ', ': ', ' -- ', '. ', ' – ', ', ']:
        i = text.find(sep)
        if 0 < i:
            text = text[:i]
    text = re.split(r' (breaks|needs|requires|crashes|fails|has|uses|is|does|will|won\'t|can|expects|relies)\b', text)[0]
    text = text.strip(' .:-*')
    if '?' in text or len(text) > 48:
        return ''
    return text

def regex_name(rx):
    name = rx.split('\\\\')[-1]
    name = re.sub(r'\\.exe\$?$|\$$', '', name)
    name = name.replace('\\', '')
    return name + ' (from exe name)'


for idx, line in enumerate(lines, 1):
    m = list_re.search(line)
    if m:
        cur_list = m.group(1)
        section = ""
        continue
    if cur_list is None:
        continue
    m = section_re.match(line)
    if m:
        section = re.sub(r'\s+', ' ', m.group(1)).strip()
        comment_lines = []
        continue
    if in_comment:
        part = line.strip().rstrip('/').rstrip('*').strip()
        part = part.lstrip('*').strip()
        if part:
            comment_lines.append(part)
        if '*/' in line:
            in_comment = False
        continue
    m = comment_start.match(line)
    if m and not line.strip().startswith('/****'):
        body = m.group(1)
        closed = '*/' in body
        body = body.replace('*/', '').strip().rstrip('*').strip()
        comment_lines = [body] if body else []
        in_comment = not closed
        continue
    m = entry_re.match(line)
    if m:
        cur = {
            'list': cur_list, 'section': section, 'line': idx,
            'game': (clean_name(comment_lines[0]) if comment_lines else '') or regex_name(m.group(1)),
            'regex': m.group(1), 'options': []
        }
        comment_lines = []
        continue
    if cur is not None:
        for k, v in opt_re.findall(line):
            cur['options'].append(f'{k}={v}')
        if re.match(r'^\s*\}\}\s*\},?\s*$', line):
            rows.append(cur)
            cur = None

with open(out_path, 'w', encoding='utf-8') as f:
    f.write('list\tsection\tline\tgame\tregex\toptions\n')
    for r in rows:
        f.write('\t'.join([r['list'], r['section'], str(r['line']), r['game'],
                           r['regex'], '; '.join(r['options'])]) + '\n')

print(len(rows), 'profiles')
from collections import Counter
print(Counter((r['list'], r['section']) for r in rows))
opt_count = Counter(o.split('=')[0] for r in rows for o in r['options'])
print(opt_count.most_common())
