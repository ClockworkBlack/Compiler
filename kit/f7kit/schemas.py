"""The judge's files against their JSON Schemas (kit/judge/schemas/).

    python3 kit/judge/run.py validate      # every file below, against its schema; exit 1 on any problem

The checker here covers the part of JSON Schema (draft 2020-12) the schemas use: type, enum, const, required,
properties, additionalProperties, items, minItems, minLength, pattern, minimum, maximum, oneOf. It needs no
package, so the workflow and the tests run it anywhere; where the `jsonschema` package is installed the tests also
check that it agrees.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Dict, List

SCHEMAS = "kit/judge/schemas"

# file (or glob) -> schema; .jsonl files are checked line by line
FILES = {
    "kit/judge/golden/golden.json": "golden.schema.json",
    "kit/judge/golden/stager.json": "stager-golden.schema.json",
    "kit/judge/config.json": "config.schema.json",
    "chain-inbox/judge/latest.json": "latest.schema.json",
    "chain-inbox/judge/runs.json": "runs.schema.json",
    "chain-inbox/judge/stager.json": "stager-state.schema.json",
    "chain-inbox/judge/decisions.jsonl": "decision.schema.json",
    "chain-inbox/judge/calls.jsonl": "call.schema.json",
    "chain-inbox/judge/errors.jsonl": "error.schema.json",
    "chain-inbox/judge/lines/index.json": "lines-index.schema.json",
    "chain-inbox/judge/lines/[!i]*.json": "lines.schema.json",
    "chain-inbox/judge/log/status.json": "status.schema.json",
    "chain-inbox/judge/log/alerts.jsonl": "alert.schema.json",
    "chain-inbox/judge/log/left-out/left-out.jsonl": "left-out.schema.json",
    "chain-inbox/rejected-data/lines.json": "rejected.schema.json",
}

_TYPES = {"object": dict, "array": list, "string": str, "boolean": bool, "null": type(None)}


def _is(value: Any, t: str) -> bool:
    if t == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if t == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    return isinstance(value, _TYPES[t])


def check(value: Any, schema: Dict, path: str = "$") -> List[str]:
    """Problems of `value` against `schema`, each with its JSON path; empty when it conforms."""
    out: List[str] = []
    if "oneOf" in schema:
        ok = [s for s in schema["oneOf"] if not check(value, s, path)]
        if len(ok) != 1:
            out.append(f"{path}: matches {len(ok)} of oneOf's {len(schema['oneOf'])} shapes, not one")
        return out
    t = schema.get("type")
    if t is not None:
        types = t if isinstance(t, list) else [t]
        if not any(_is(value, x) for x in types):
            return [f"{path}: is {type(value).__name__}, not {'/'.join(types)}"]
    if "const" in schema and value != schema["const"]:
        out.append(f"{path}: is {value!r}, not {schema['const']!r}")
    if "enum" in schema and value not in schema["enum"]:
        out.append(f"{path}: {value!r} is not one of {schema['enum']}")
    if isinstance(value, str):
        if len(value) < schema.get("minLength", 0):
            out.append(f"{path}: shorter than {schema['minLength']}")
        if "maxLength" in schema and len(value) > schema["maxLength"]:
            out.append(f"{path}: longer than {schema['maxLength']}")
        if "pattern" in schema and not re.search(schema["pattern"], value):
            out.append(f"{path}: {value[:60]!r} does not match {schema['pattern']}")
    if _is(value, "number"):
        if "minimum" in schema and value < schema["minimum"]:
            out.append(f"{path}: under {schema['minimum']}")
        if "maximum" in schema and value > schema["maximum"]:
            out.append(f"{path}: over {schema['maximum']}")
    if isinstance(value, dict):
        for k in schema.get("required", []):
            if k not in value:
                out.append(f"{path}: no {k!r}")
        props = schema.get("properties", {})
        extra = schema.get("additionalProperties", True)
        for k, v in value.items():
            if k in props:
                out += check(v, props[k], f"{path}.{k}")
            elif extra is False:
                out.append(f"{path}: unexpected {k!r}")
            elif isinstance(extra, dict):
                out += check(v, extra, f"{path}.{k}")
    if isinstance(value, list):
        if len(value) < schema.get("minItems", 0):
            out.append(f"{path}: fewer than {schema['minItems']} items")
        if "items" in schema:
            for i, v in enumerate(value):
                out += check(v, schema["items"], f"{path}[{i}]")
    return out


def load(root: Path, name: str) -> Dict:
    return json.loads((root / SCHEMAS / name).read_text(encoding="utf-8"))


def validate_file(root: Path, rel: str, schema_name: str) -> List[str]:
    schema = load(root, schema_name)
    path = root / rel
    if rel.endswith(".jsonl"):
        out = []
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if line.strip():
                try:
                    out += [f"{rel}:{n}: {p}" for p in check(json.loads(line), schema)]
                except ValueError as e:
                    out.append(f"{rel}:{n}: not JSON ({e})")
        return out
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as e:
        return [f"{rel}: not JSON ({e})"]
    return [f"{rel}: {p}" for p in check(data, schema)]


def golden_rules(root: Path) -> List[str]:
    """Rules of the golden set a schema cannot state: at least CANNOT_TELL_FLOOR of its items, overall and in each
    split, are items whose right answer is "cannot tell", each expecting it on the question it tests."""
    from .judge import CANNOT_TELL_FLOOR, GOLDEN, UNSURE
    path = root / GOLDEN
    if not path.is_file():
        return []
    items = json.loads(path.read_text(encoding="utf-8")).get("items", [])
    out = []
    for split in ("train", "test", None):
        some = [i for i in items if split is None or i.get("split") == split]
        if some:
            share = sum(1 for i in some if i.get("kind") == "cannot_tell") / len(some)
            if share < CANNOT_TELL_FLOOR:
                out.append(f"{GOLDEN}: {round(100 * share)} % of the {split or 'whole'} set's items teach 'cannot "
                           f"tell', under the floor of {round(100 * CANNOT_TELL_FLOOR)} %")
    for i in items:
        if i.get("kind") == "cannot_tell" and i.get("expected", {}).get(i.get("fault"), {}).get("verdict") != UNSURE:
            out.append(f"{GOLDEN}: {i.get('id')} teaches 'cannot tell' but does not expect it on {i.get('fault')!r}")
    return out


def validate_all(root: Path) -> Dict[str, List[str]]:
    """{file: problems} for every file of FILES that exists (an absent log is not a problem), and the golden set's
    rules (golden_rules)."""
    out: Dict[str, List[str]] = {}
    for pattern, schema in FILES.items():
        for path in sorted(root.glob(pattern)) if any(c in pattern for c in "*[") else [root / pattern]:
            if path.is_file():
                rel = path.relative_to(root).as_posix()
                out[rel] = validate_file(root, rel, schema)
    from .judge import GOLDEN
    if GOLDEN in out:
        out[GOLDEN] += golden_rules(root)
    return out
