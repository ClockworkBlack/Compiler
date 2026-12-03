#!/usr/bin/env python3
"""Regenerate the data/*.tsv tables of research/upstream-dxvk from a DXVK checkout.

Usage:
  python3 -I extract_dxvk_data.py /path/to/dxvk /path/to/research/upstream-dxvk/data

Needs: a full (non-shallow) clone of https://github.com/doitsujin/dxvk with tags.
Uses only the Python standard library and the git command line.
It reads files and git metadata; it never builds or runs DXVK code.
"""
import collections
import os
import re
import subprocess
import sys

if len(sys.argv) != 3:
    sys.exit(__doc__)

DXVK = os.path.abspath(sys.argv[1])
OUT = os.path.abspath(sys.argv[2])
os.makedirs(OUT, exist_ok=True)


def git(*args):
    return subprocess.run(['git', '-C', DXVK, *args], check=True,
                          capture_output=True, text=True).stdout


def read(rel):
    with open(os.path.join(DXVK, rel), encoding='utf-8', errors='replace') as f:
        return f.read()


def write_tsv(name, header, rows):
    path = os.path.join(OUT, name)
    with open(path, 'w', encoding='utf-8') as f:
        f.write('\t'.join(header) + '\n')
        for r in rows:
            f.write('\t'.join(str(c).replace('\t', ' ') for c in r) + '\n')
    print(f'{name}: {len(rows)} rows')


head = git('rev-parse', '--short=8', 'HEAD').strip()
describe = git('describe', '--tags', 'HEAD').strip()
print(f'DXVK checkout at {head} ({describe})')

# ---------------------------------------------------------------- options
src_files = git('ls-files', 'src').split()
opt_re = re.compile(r'getOption\s*<\s*([A-Za-z0-9_:]+)\s*>\s*\(\s*"([A-Za-z0-9_]+\.[A-Za-z0-9_]+)"\s*')


def call_args_rest(text, pos):
    """Return the remaining argument text of a call whose '(' was already
    consumed, up to the matching ')'. Handles nested parentheses and strings."""
    depth, i, in_str = 1, pos, False
    while i < len(text) and depth:
        c = text[i]
        if in_str:
            if c == '\\':
                i += 1
            elif c == '"':
                in_str = False
        elif c == '"':
            in_str = True
        elif c == '(':
            depth += 1
        elif c == ')':
            depth -= 1
        i += 1
    return text[pos:i - 1]


options = collections.OrderedDict()
for rel in src_files:
    if not rel.endswith('.cpp'):
        continue
    text = read(rel)
    for m in opt_re.finditer(text):
        line = text.count('\n', 0, m.start()) + 1
        typ, name = m.group(1), m.group(2)
        rest = call_args_rest(text, m.end()).strip()
        default = re.sub(r'\s+', ' ', rest.lstrip(',').strip())
        options.setdefault(name, []).append((typ, default, f'{rel}:{line}'))

conf = read('dxvk.conf')
conf_defaults = {}
for line in conf.split('\n'):
    m = re.match(r'^#\s*([a-z0-9]+\.[A-Za-z0-9_]+)\s*=\s*(.*?)\s*$', line)
    if m:
        conf_defaults[m.group(1)] = m.group(2)

rows = []
for name in sorted(set(options) | set(conf_defaults)):
    uses = options.get(name, [])
    typ = uses[0][0] if uses else ''
    default = uses[0][1] if uses else ''
    where = ' '.join(u[2] for u in uses)
    rows.append([name, name.split('.')[0], typ, default,
                 'yes' if name in conf_defaults else 'no',
                 conf_defaults.get(name, ''), where])
write_tsv('config-options.tsv',
          ['option', 'section', 'type', 'code_default', 'in_dxvk_conf',
           'dxvk_conf_shows', 'read_at'], rows)

# ---------------------------------------------------------------- env vars
env_re = re.compile(r'getEnvVar\("([A-Za-z0-9_]+)"\)')
envs = collections.defaultdict(list)
for rel in src_files:
    if not (rel.endswith('.cpp') or rel.endswith('.h')):
        continue
    text = read(rel)
    for m in env_re.finditer(text):
        line = text.count('\n', 0, m.start()) + 1
        envs[m.group(1)].append(f'{rel}:{line}')
write_tsv('env-vars.tsv', ['variable', 'read_at'],
          [[k, ' '.join(v)] for k, v in sorted(envs.items())])

# ---------------------------------------------------------------- Vulkan features
devinfo = read('src/dxvk/dxvk_device_info.cpp')
feat_rows = []
for m in re.finditer(r'ENABLE_(FEATURE|EXT_FEATURE|EXT)\(\s*([A-Za-z0-9_.]+)\s*,\s*([A-Za-z0-9_]+)\s*(?:,\s*(true|false)\s*)?\)', devinfo):
    kind, a, b, req = m.groups()
    if kind == 'EXT':
        name, required = a, b
    else:
        name, required = f'{a}.{b}', req
    if required not in ('true', 'false'):
        continue
    group = name.split('.')[0]
    feat_rows.append([name, group, 'required' if required == 'true' else 'optional'])
write_tsv('vulkan-features.tsv', ['feature_or_extension', 'group', 'status'], feat_rows)

# ---------------------------------------------------------------- source tree
tree_rows = []
for rel in git('ls-files').split('\n'):
    if not rel or rel.startswith(('include/vulkan', 'include/spirv', 'include/native/directx', 'subprojects/')):
        continue
    path = os.path.join(DXVK, rel)
    if not os.path.isfile(path):
        continue
    with open(path, 'rb') as f:
        n = f.read().count(b'\n')
    tree_rows.append([rel, n])
write_tsv('source-tree.tsv', ['path', 'lines'], tree_rows)

# ---------------------------------------------------------------- releases
tags = git('for-each-ref', '--sort=creatordate',
           '--format=%(refname:short)\t%(creatordate:short)', 'refs/tags').strip().split('\n')
rel_rows = []
prev = None
for t in tags:
    tag, date = t.split('\t')
    count = git('rev-list', '--count', f'{prev}..{tag}').strip() if prev else git('rev-list', '--count', tag).strip()
    rel_rows.append([tag, date, count])
    prev = tag
write_tsv('releases.tsv', ['tag', 'tag_date', 'commits_since_previous_tag'], rel_rows)

# ---------------------------------------------------------------- activity
years = collections.Counter(git('log', '--format=%ad', '--date=format:%Y').split())
write_tsv('commits-per-year.tsv', ['year', 'commits'], sorted(years.items()))

authors = []
for line in git('shortlog', '-sn', '--no-merges', 'HEAD').strip().split('\n')[:30]:
    n, name = line.strip().split('\t', 1)
    authors.append([name, n])
write_tsv('top-authors.tsv', ['author', 'commits_no_merges'], authors)

tags_count = collections.Counter()
for s in git('log', '--format=%s').split('\n'):
    m = re.match(r'^\[([a-z0-9_]+)\]', s)
    if m:
        tags_count[m.group(1)] += 1
write_tsv('commit-subject-tags.tsv', ['subject_tag', 'commits'], tags_count.most_common())
