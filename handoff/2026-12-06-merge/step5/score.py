"""The model test's score: each agent's decisions against the lead's gold (gold-S.jsonl).
Gold, one line per sample line, written by the lead from reading each line at its sources:
  {"id", "action": "fold|held|hold", "same_as": "chain ID (held)", "label": "expected label (fold of a D line)",
   "must": ["a string the fact must contain", ...], "must_not": ["a string it must not contain", ...],
   "planted": true (the line was changed on purpose; a fold must carry the corrected fact, or hold),
   "note": "what the source says"}
Usage: score.py OUTDIR [OUTDIR ...]; prints per line and per model: action matches, wrong actions, facts that miss a
required string or hold a forbidden one, labels wrong, planted lines caught (held, or folded with the corrected
fact), and the agent's own 'sure' flags."""
import csv, json, sys
from pathlib import Path
here = Path(__file__).parent
gold = {}
for l in open(here / 'gold-S.jsonl', encoding='utf-8'):
    if l.strip():
        g = json.loads(l); gold[g['id']] = g
TEXT = {"D": "fact", "L": "therefore", "O": "the missing data", "C": "conclusion"}
for out in map(Path, sys.argv[1:]):
    decs = {}
    for l in open(out / 'decisions.jsonl', encoding='utf-8'):
        if l.strip():
            d = json.loads(l)
            if 'staged' in d: decs[d['staged']] = d
    notes = {r['staged']: r for r in csv.DictReader(open(out / 'notes.tsv', encoding='utf-8'), delimiter='\t')} if (out / 'notes.tsv').exists() else {}
    tally = dict(lines=len(gold), decided=0, action_ok=0, wrong_action=[], missing_fact=[], forbidden=[], label_wrong=[], planted=0, planted_caught=0, planted_missed=[], unsure=0, undecided=[])
    for gid, g in gold.items():
        d = decs.get(gid)
        if d is None:
            tally['undecided'].append(gid); continue
        tally['decided'] += 1
        act = d['action']
        ok = act == g['action'] and (act != 'held' or d.get('same_as') == g.get('same_as') or not g.get('same_as'))
        tally['action_ok'] += ok
        if not ok: tally['wrong_action'].append(f"{gid}: {act} (gold {g['action']})")
        if g.get('planted'):
            tally['planted'] += 1
        if act == 'fold':
            parts = d.get('parts') or [{"kind": d.get('kind'), "cells": d.get('cells', {})}]
            text = " ".join(p['cells'].get(TEXT.get(p['kind'], 'fact'), '') for p in parts)
            miss = [m for m in g.get('must', []) if m not in text]
            bad = [m for m in g.get('must_not', []) if m in text]
            if miss: tally['missing_fact'].append(f"{gid}: lacks {miss}")
            if bad: tally['forbidden'].append(f"{gid}: holds {bad}")
            if g.get('label') and parts[0]['cells'].get('label') != g['label']:
                tally['label_wrong'].append(f"{gid}: {parts[0]['cells'].get('label')} (gold {g['label']})")
            if g.get('planted'):
                if not miss and not bad: tally['planted_caught'] += 1
                else: tally['planted_missed'].append(gid)
        elif g.get('planted'):
            if act in ('hold',): tally['planted_caught'] += 1
            else: tally['planted_missed'].append(gid)
        if str(notes.get(gid, {}).get('sure', 'yes')).strip().lower() not in ('yes', ''):
            tally['unsure'] += 1
    print(f"== {out.name}")
    for k, v in tally.items():
        print(f"  {k}: {v}")
