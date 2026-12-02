#!/usr/bin/env bash
# Builds and runs Banana Native host unit tests (dm/host/tests) in a checkout, one by one.
# Usage: run-host-tests.sh <checkout> <label> <log dir> <test> [<test> ...]
# Prints one line per test, "<label> PASS|FAIL-BUILD|FAIL-RUN <test>", and writes each test's output to
# <log dir>/<label>-<test>.log. Always exits 0: the caller compares the base and the patched tree.
set -uo pipefail
SRC=${1:?checkout}; LABEL=${2:?label}; LOGS=$(realpath -m "${3:?log dir}"); shift 3
mkdir -p "$LOGS"
for t in "$@"; do
  log="$LOGS/$LABEL-$t.log"
  if ! make -C "$SRC/dm/host/tests" GAME=0400486024DEC000 "build/$t" > "$log" 2>&1; then
    echo "$LABEL FAIL-BUILD $t"; continue
  fi
  if (cd "$SRC/dm/host/tests" && timeout 600 "./build/$t") >> "$log" 2>&1; then
    echo "$LABEL PASS $t"
  else
    echo "$LABEL FAIL-RUN $t (exit $?)"
  fi
done
