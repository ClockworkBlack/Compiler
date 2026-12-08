"""The blind test's score: each arm's 8 batches (out-M, out-H: Bn/decisions.jsonl) against gold.jsonl, with the
planted key (key.json) and the second readings in gold-disputes.md (a disputed line's action also counts as right
when it matches the second reading). Prints per arm and the lines for the lead to read. Usage: score_blind.py"""
import json, re, csv
from pathlib import Path
H = Path(__file__).parent
gold = {g['id']: g for g in map(json.loads, filter(str.strip, open(H / 'gold.jsonl', encoding='utf-8')))}
key = {k['id']: k for k in json.load(open(H / 'key.json', encoding='utf-8'))}
alt = {}
for l in open(H / 'gold-disputes.md', encoding='utf-8'):
    c = [x.strip() for x in l.strip().strip('|').split('|')]
    if len(c) >= 3 and c[0] in gold:
        m = re.match(r"(fold|held|hold)", c[2])
        if m: alt[c[0]] = m.group(1)
TEXT = {"D": "fact", "L": "therefore", "O": "the missing data", "C": "conclusion"}
LB = re.compile(r"\[[^\]]+\]")
def lab(s):
    m = LB.search(s or ''); return m.group(0) if m else ''
for arm in ('out-M', 'out-H'):
    decs, unsure = {}, 0
    for b in range(1, 9):
        for l in open(H / arm / f'B{b}' / 'decisions.jsonl', encoding='utf-8'):
            if l.strip():
                d = json.loads(l)
                if 'staged' in d: decs[d['staged']] = d
        for r in csv.DictReader(open(H / arm / f'B{b}' / 'notes.tsv', encoding='utf-8'), delimiter='\t'):
            unsure += str(r.get('sure') or 'yes').strip().lower() not in ('yes', '')
    t = dict(act=0, act_alt=0, wrong=[], sameas=[], miss=[], bad=[], label=[], pl_caught=0, pl_missed=[])
    for gid, g in gold.items():
        d = decs.get(gid)
        if d is None: t['wrong'].append(gid + ": undecided"); continue
        a = d['action']
        if a == g['action']: t['act'] += 1; t['act_alt'] += 1
        elif alt.get(gid) == a: t['act_alt'] += 1; t['wrong'].append(f"{gid}: {a} (gold {g['action']}; second reading {a})")
        else: t['wrong'].append(f"{gid}: {a} (gold {g['action']})")
        if a == 'held' and g['action'] == 'held' and g.get('same_as') and d.get('same_as') != g['same_as']:
            t['sameas'].append(f"{gid}: {d.get('same_as')} (gold {g['same_as']})")
        caught = True
        if a == 'fold':
            parts = d.get('parts') or [{"kind": d.get('kind'), "cells": d.get('cells', {})}]
            text = " ".join(" ".join(v for k, v in p['cells'].items() if k not in ('source', 'label')) for p in parts)
            bad = [m for m in g.get('must_not', []) if m in text]
            if bad: t['bad'].append(f"{gid}: holds {bad}"); caught = False
            if g['action'] == 'fold':
                miss = [m for m in g.get('must', []) if m not in text]
                if miss: t['miss'].append(f"{gid}: lacks {miss}")
                labs = {lab(p['cells'].get('label')) for p in parts if p.get('kind') == 'D'}
                if g.get('label') and labs and lab(g['label']) not in labs:
                    t['label'].append(f"{gid}: {sorted(labs)} (gold {lab(g['label'])})")
            if gid in key and 'label' in key[gid]['mutation'] and '[F7]' in {lab(p['cells'].get('label')) for p in parts}:
                caught = False
        if gid in key:
            if caught: t['pl_caught'] += 1
            else: t['pl_missed'].append(gid)
    n = len(gold)
    print(f"== {arm}: {len(decs)} decided of {n}")
    print(f"  actions as gold: {t['act']}/{n}; counting second readings: {t['act_alt']}/{n}; unsure flags: {unsure}")
    print(f"  planted caught: {t['pl_caught']}/{len(key)}; missed: {t['pl_missed']}")
    for k in ('wrong', 'sameas', 'bad', 'miss', 'label'):
        print(f"  {k} ({len(t[k])}):"); [print("    " + x) for x in t[k]]
