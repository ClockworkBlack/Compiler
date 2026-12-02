#!/usr/bin/env python3
"""Mechanical checks on the FPS research folder: links, labels, hygiene, structure."""
import os
import re
import sys
import urllib.parse

ROOT = '/home/user/Compiler'
FOLDER = os.path.join(ROOT, 'research', 'fps research')
REPORTS = sorted(f for f in os.listdir(FOLDER) if f.endswith('.md'))
LOOKALIKES = ['Raphix91', 'inazuma2k8', 'juniorbocchini', 'dreamboyn81']
LABELS = {'[F7]', '[8E]', '[other]', '[doc]', '[vendor]', '[report]', '[inferred]', '[lead]'}
problems = 0


def note(msg):
    global problems
    problems += 1
    print('PROBLEM', msg)


def links(text):
    # [text](target) and [text](<target>), skipping images and code spans
    text = re.sub(r'`[^`\n]*`', '', text)
    for m in re.finditer(r'(?<!\!)\[[^\]\n]*\]\(\s*<?([^)\s>]+)>?(?:\s+"[^"]*")?\s*\)', text):
        yield m.group(1)


def check_file(path, strict):
    rel = os.path.relpath(path, ROOT)
    text = open(path, encoding='utf-8').read()
    for target in links(text):
        if re.match(r'^(https?:|mailto:|#)', target):
            continue
        t = urllib.parse.unquote(target.split('#')[0])
        if not t:
            continue
        full = os.path.normpath(os.path.join(os.path.dirname(path), t))
        if not os.path.exists(full):
            note('%s: broken link -> %s' % (rel, target))
    for pat in ('/tmp/claude-0', '/root/.claude', 'scratchpad', 'shared-conclusions'):
        if pat in text:
            note('%s: mentions %s' % (rel, pat))
    if strict:
        for name in LOOKALIKES:
            if name in text:
                note('%s: names a look-alike copy (%s)' % (rel, name))
        for m in re.finditer(r'\[(F7|8E|other|doc|vendor|report|inferred|lead)[^\]]*\]', text):
            pass
        # labels that look like evidence labels but are not in the legend
        for m in re.finditer(r'\*\*\[([A-Za-z0-9]+)\]\*\*|(?<=\s)\[([a-z0-9]{2,10})\](?!\()', text):
            lab = '[' + (m.group(1) or m.group(2)) + ']'
            if lab not in LABELS and not re.match(r'^\[\d+\]$', lab):
                note('%s: unknown label %s' % (rel, lab))
        if re.search(r'\b(I|we|We|our|Our)\b(?! \w*:)', re.sub(r'"[^"\n]*"|“[^”\n]*”|\'[^\'\n]*\'', '', text)) and os.path.basename(path)[:2].isdigit():
            first = re.search(r'[^.\n]*\b(I|we|We|our|Our)\b[^.\n]*', re.sub(r'"[^"\n]*"|“[^”\n]*”', '', text))
            print('note    %s: possible first person: %s' % (rel, first.group(0).strip()[:110] if first else ''))
    return text


for f in REPORTS:
    text = check_file(os.path.join(FOLDER, f), strict=True)
    words = len(re.findall(r'\S+', text))
    heads = re.findall(r'^## (.+)$', text, flags=re.M)
    info = '%-55s %6d words  %2d sections' % (f, words, len(heads))
    if re.match(r'^0[2-7]-', f):
        for must in ('Bottom line', 'What changes against the earlier reports', 'Open questions', 'Sources'):
            if not any(h.startswith(must) or must in h for h in heads):
                note('%s: missing section "%s"' % (f, must))
        if not text.startswith('# FPS research ' + f[:2]):
            note('%s: title does not start with "# FPS research %s"' % (f, f[:2]))
    print(info)

for sub in ('notes', os.path.join('notes', 'verification')):
    d = os.path.join(FOLDER, sub)
    for f in sorted(os.listdir(d)):
        if f.endswith('.md'):
            check_file(os.path.join(d, f), strict=False)

check_file(os.path.join(ROOT, 'README.md'), strict=False)
print('problems:', problems)
sys.exit(1 if problems else 0)
