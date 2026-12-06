import json
A = {s['id']: s for s in json.load(open('/home/user/Compiler/chain-inbox/audit.json'))['staged']}
D = []
P = "src: Mesa pin d6cc2dc2e495 (expert-src/mesa): "
PD = "src: DXVK pin 736e80be (expert-src/dxvk): "
def SRC(i): return A[i]['source']
def T(i): return A[i]['text']
def fold(sid, link, kind, cells, checked, marks=None):
    if kind == 'D' and 'source' not in cells: cells['source'] = SRC(sid)
    if kind == 'D' and 'label' not in cells: cells['label'] = '[doc]'
    d = {"staged": sid, "action": "fold", "link": link, "kind": kind, "cells": cells, "checked": checked}
    if marks: d["marks"] = marks
    D.append(d)
def asis(sid, link, checked, label='[doc]', marks=None):
    fold(sid, link, 'D', {"fact": T(sid), "label": label}, checked + " Staged text as is.", marks)
def foldp(sid, link, parts, checked, marks=None):
    d = {"staged": sid, "action": "fold", "link": link, "parts": parts, "checked": checked}
    if marks: d["marks"] = marks
    D.append(d)
def dp(sid, fact, label='[doc]'): return {"kind": "D", "cells": {"fact": fact, "label": label, "source": SRC(sid)}}
def held(sid, same, checked): D.append({"staged": sid, "action": "held", "same_as": same, "checked": checked})
def hold(sid, reason): D.append({"staged": sid, "action": "hold", "reason": reason})
