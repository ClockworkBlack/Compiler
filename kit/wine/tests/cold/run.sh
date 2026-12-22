#!/bin/bash
# run.sh NAME MB SECONDS MODE COLD_MB|off AGE EVERY_MS: one test of patch 0038, see README.md
# WINE: the wine to run (an x86-64 build); WORK: a directory with coldtest.exe, nouffd, pageout and the prefix pfx
: "${WINE:?}" "${WORK:?}"; name=$1
export WINEPREFIX=$WORK/pfx WINEDEBUG=-all WINE_F7_EVENTLOG=off WINEDLLOVERRIDES="mscoree,mshtml="
export WINE_F7_COLD_AGE=$6 WINE_F7_COLD_MIN_MB=64
[ "$5" != off ] && export WINE_F7_COLD_MB=$5
log=$WORK/$name.log
"$WORK/nouffd" "$WINE" "$WORK/coldtest.exe" "$2" "$3" "$4" > "$log" 2>&1 & w=$!
for i in $(seq 100); do base=$(grep -aoE "^READY [0-9A-Fa-f]+" "$log" | cut -d' ' -f2); [ -n "$base" ] && break; sleep 0.2; done
pid=$(pgrep -f "coldtest.exe $2 $3 $4" | while read -r p; do grep -qi coldtest "/proc/$p/maps" 2>/dev/null && echo "$p"; done | tail -1)
"$WORK/pageout" "$pid" "$base" "$2" "$7" "$3" &
wait $w; code=$?
grep -a "^BAD\|^DONE\|^single\|^same\|moves nothing" "$log" | tail -4
grep -a "F7 cold: [0-9]* res" "$log" | tail -1
exit $code
