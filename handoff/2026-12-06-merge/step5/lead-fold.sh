#!/bin/bash
# The lead's per-batch fold. Usage:
#   fold.sh dry B [deferred files...]   merge5 + chain fold (dry run)
#   fold.sh write B                      chain fold --write, regenerate, checks, tests
set -e
MODE=$1; B=$2; shift 2
cd /home/user/Compiler
export TZ=UTC
S=handoff/2026-12-06-merge/step5
if [ "$MODE" = dry ]; then
  python3 $S/merge5.py "$B" "$@"
  python3 kit/f7.py chain fold $S/final-$B.jsonl 2>&1 | grep -v "^held back" | tail -15
  exit 0
fi
if [ "$MODE" = write ]; then
  python3 kit/f7.py chain fold $S/final-$B.jsonl --write 2>&1 | grep -v "^held back" | grep -E "^(problem|written|Now)" | cut -c1-400
  python3 kit/f7.py chain index --write >/dev/null
  python3 kit/f7.py chain inbox --write >/dev/null
  python3 kit/f7.py chain prep >/dev/null
  python3 kit/f7.py chain plan --write >/dev/null
  echo "== check"; python3 kit/f7.py chain check 2>&1 | tail -3
  echo "== verify"; python3 kit/f7.py chain verify 2>&1 | tail -3
  echo "== tests"; (cd kit/tests && F7_LOG_DIR=/tmp/f7-logs python3 -m unittest 2>&1 | tail -3)
  exit 0
fi
echo "mode?"; exit 2
