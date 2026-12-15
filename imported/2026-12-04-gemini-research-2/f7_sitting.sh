#!/usr/bin/env bash
# f7_sitting.sh: one read-only adb sitting on the Galaxy Z Fold 7 (SM-F966U1,
# Android 16, One UI 8, no root), run from a Linux host (e.g. a Chromebook).
#
# UNTESTED ON THE PHONE. Written 4 Dec 2026 from AOSP android16-release source,
# Samsung's SM8750 kernel source and our own Fold 7 dumps. Expect some steps to
# be refused; each refusal is recorded, nothing stops the script.
# Steps that may be denied: cpufreq time_in_state, cpufreq_limit, kgsl gpubusy,
# gpu_clock_stats, max_clock_mhz, gpu_busy_percentage, /sys/kernel/gpu,
# sec thermistors, thermal_zone temps, zram0 (SELinux: denied in AOSP),
# floating_feature.xml, dumpsys of the IPowerStats HAL and vendor.perfservice,
# the SELinux policy pull, and Samsung's SIOP/SDHMS/SGM log lines (may be silent).
#
# What it writes on the phone: only the Perfetto trace in
# /data/misc/perfetto-traces/, pulled to the host and then deleted.
# Everything else is a read (dumpsys, cmd ... read-only subcommands, cat, getprop,
# pm path, logcat). Nothing is cleared, set or reset.
#
# Privacy: times in the output are seconds from the start, not clock times.
# Some files list other apps (dumpsys power, meminfo, batterystats --usage) and
# the logcat filter keeps only thermal and game-manager lines. Review the folder
# before you commit any of it. Rename the folder if you want.
#
# Usage:  ADDR=<ip:port> ./f7_sitting.sh        (ADDR as shown by `adb devices`)
# Optional: PKG=<runner package>  POLL_EVERY_S=2  PLAY_MAX_S=1500  COOL_MAX_S=300
#           TRACE_S=20  GET_POLICY=1 (pull the SELinux policy, read-only)

set -u

ADDR="${ADDR:-${1:-}}"
PKG="${PKG:-dev.nxnative.android.f7}"
POLL_EVERY_S="${POLL_EVERY_S:-2}"
PLAY_MAX_S="${PLAY_MAX_S:-1500}"
COOL_MAX_S="${COOL_MAX_S:-300}"
TRACE_S="${TRACE_S:-20}"
GET_POLICY="${GET_POLICY:-1}"

if [[ -z "$ADDR" ]]; then
  echo "Set ADDR to the phone's adb address, e.g. ADDR=<ip:port> $0" >&2
  exit 1
fi
command -v adb >/dev/null 2>&1 || { echo "adb not found on this host" >&2; exit 1; }
if ! adb -s "$ADDR" get-state </dev/null >/dev/null 2>&1; then
  echo "Cannot reach $ADDR over adb (adb connect first)." >&2
  exit 1
fi

# Output folder: date only plus a run number, no clock time.
DAY="$(date +%Y%m%d)"
N=1
while [[ -e "./f7_sitting_${DAY}_${N}" ]]; do N=$((N + 1)); done
OUTDIR="./f7_sitting_${DAY}_${N}"
mkdir -p "$OUTDIR" || exit 1
MANIFEST="$OUTDIR/00_manifest.tsv"
printf 'file\texpect\tbytes\tresult\n' > "$MANIFEST"
T0="$(date +%s)"
TMPD="$(mktemp -d)"
TRACE_REMOTE="/data/misc/perfetto-traces/f7_sitting.pftrace"
LOGPID=""

el() { echo $(( $(date +%s) - T0 )); }   # seconds since start

# All adb shell calls read stdin from /dev/null, so they cannot eat the
# operator's key presses.
adb_sh() { adb -s "$ADDR" shell "$@" </dev/null; }

cleanup() {
  [[ -n "$LOGPID" ]] && kill "$LOGPID" 2>/dev/null
  adb_sh "rm -f $TRACE_REMOTE" >/dev/null 2>&1
  rm -rf "$TMPD"
}
trap cleanup EXIT
trap 'exit 130' INT TERM

ask() {   # operator prompt; Enter continues
  local _r
  read -r -p ">>> $1 Press Enter when done. " _r
}

# capture <file> <expect> <remote command>
capture() {
  local f="$1" expect="$2" cmd="$3" out="$OUTDIR/$1" rc bytes result="OK"
  adb_sh "$cmd" > "$out" 2>&1
  rc=$?
  bytes=$(wc -c < "$out" | tr -d ' ')
  if grep -qiE 'permission denial|permission denied|securityexception|not allowed' "$out"; then
    result="DENIED"
  elif grep -qiE 'no such file|can.t find service|unknown option|unknown command|not found' "$out"; then
    result="MISSING_OR_UNKNOWN"
  elif [[ "$bytes" -eq 0 ]]; then
    result="EMPTY_rc$rc"
  elif [[ "$rc" -ne 0 ]]; then
    result="PARTIAL_rc$rc"
  fi
  printf '%s\t%s\t%s\t%s\n' "$f" "$expect" "$bytes" "$result" >> "$MANIFEST"
  printf '[+%4ss] %-40s %s\n' "$(el)" "$f" "$result"
}

note() { printf '%s\t%s\t%s\t%s\n' "$1" "$2" "$3" "$4" >> "$MANIFEST"; }

# --- Background logcat, from now on, filtered on the host -------------------
# -T 1: start at the newest line, so the phone's older log is not copied.
LOGRAW="$TMPD/logcat.raw"
adb -s "$ADDR" logcat -v epoch -T 1 </dev/null > "$LOGRAW" 2>&1 &
LOGPID=$!
LOGPAT='SIOP::|SDHMS|thermal_core|samsung\.hardware\.thermal|SemGameManager|SGM:|ATC'

# --- One poll: one adb call, parsed on the host ------------------------------
POLL_TSV="$OUTDIR/30_poll.tsv"
printf 't_s\tphase\tpoll_ms\thr0\thr10\tstatus\tskin_c\tskin_st\tap_c\tbat_c\tsubbat_c\tcur_ua\tvolt_mv\tbatt_dC\tbatt_w\tpol0_khz\tpol6_khz\tkgsl_tpl\tkgsl_max_mhz\tgpu_busy_pct\n' > "$POLL_TSV"

POLL_SCRIPT='echo @@HR0; cmd thermalservice headroom 0 2>&1
echo @@HR10; cmd thermalservice headroom 10 2>&1
echo @@TH; dumpsys thermalservice 2>&1
echo @@BT; dumpsys battery 2>&1
echo @@P0; cat /sys/devices/system/cpu/cpufreq/policy0/scaling_max_freq 2>&1
echo @@P6; cat /sys/devices/system/cpu/cpufreq/policy6/scaling_max_freq 2>&1
echo @@TPL; cat /sys/class/kgsl/kgsl-3d0/thermal_pwrlevel 2>&1
echo @@GMAX; cat /sys/class/kgsl/kgsl-3d0/max_clock_mhz 2>&1
echo @@GBUSY; cat /sys/class/kgsl/kgsl-3d0/gpu_busy_percentage 2>&1
echo @@END'

parse_poll() {   # stdin: POLL_SCRIPT output; args: t_s phase poll_ms
  awk -v t="$1" -v ph="$2" -v ms="$3" '
    function num(s) { return (s ~ /^-?[0-9]+(\.[0-9]+)?([eE][-+]?[0-9]+)?$/ || s == "NaN") ? s : "NA" }
    /^@@/ { sec = substr($0, 3); inhal = 0; next }
    { sub(/\r$/, "") }
    sec == "HR0"  && /Headroom in [0-9]+ seconds:/ { hr0 = num($NF) }
    sec == "HR10" && /Headroom in [0-9]+ seconds:/ { hr10 = num($NF) }
    sec == "TH" && /^Thermal Status:/ { st = num($3) }
    # Only the "Current temperatures from HAL" block: the cached block can be stale.
    sec == "TH" && /^Current temperatures from HAL:/ { inhal = 1; next }
    sec == "TH" && inhal && /^[^ \t]/ { inhal = 0 }
    sec == "TH" && inhal && /Temperature[{]/ {
      v = $0; sub(/.*mValue=/, "", v); sub(/,.*/, "", v)
      n = $0; sub(/.*mName=/, "", n); sub(/,.*/, "", n)
      s = $0; sub(/.*mStatus=/, "", s); sub(/[^0-9-].*/, "", s)
      val[n] = num(v); sts[n] = s
    }
    sec == "BT" && /current now:/ && cur == "" { c = $0; sub(/.*current now:[ \t]*/, "", c); sub(/[^-0-9].*/, "", c); cur = c }
    sec == "BT" && /^[ \t]*voltage:/ && volt == "" { volt = $2 }
    sec == "BT" && /^[ \t]*temperature:/ && btemp == "" { btemp = $2 }
    sec == "P0" && NF == 1 { p0 = num($1) }
    sec == "P6" && NF == 1 { p6 = num($1) }
    sec == "TPL" && NF == 1 { tpl = num($1) }
    sec == "GMAX" && NF == 1 { gmax = num($1) }
    sec == "GBUSY" && NF == 1 { gb = num($1) }
    END {
      # current now is in microamps on this phone, voltage in millivolts.
      w = "NA"
      if (cur ~ /^-?[0-9]+$/ && volt ~ /^[0-9]+$/) { a = cur < 0 ? -cur : cur; w = sprintf("%.3f", a * volt / 1e9) }
      printf "%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n", t, ph, ms,
        (hr0 == "" ? "NA" : hr0), (hr10 == "" ? "NA" : hr10), (st == "" ? "NA" : st),
        ("SKIN" in val ? val["SKIN"] : "NA"), ("SKIN" in sts ? sts["SKIN"] : "NA"),
        ("AP" in val ? val["AP"] : "NA"), ("BAT" in val ? val["BAT"] : "NA"), ("SUBBAT" in val ? val["SUBBAT"] : "NA"),
        (cur == "" ? "NA" : cur), (volt == "" ? "NA" : volt), (btemp == "" ? "NA" : btemp), w,
        (p0 == "" ? "NA" : p0), (p6 == "" ? "NA" : p6), (tpl == "" ? "NA" : tpl),
        (gmax == "" ? "NA" : gmax), (gb == "" ? "NA" : gb)
    }'
}

poll_once() {
  local a b raw
  a=$(date +%s%N); raw="$(adb_sh "$POLL_SCRIPT" 2>&1)"; b=$(date +%s%N)
  printf '%s\n' "$raw" | parse_poll "$(el)" "$1" "$(( (b - a) / 1000000 ))" >> "$POLL_TSV"
}

# poll_until <phase> <max_s>: polls every POLL_EVERY_S until Enter or max_s.
poll_until() {
  local end=$(( $(date +%s) + $2 )) _r
  echo ">>> Polling ($1). Press Enter to end this phase (max $2 s)."
  while (( $(date +%s) < end )); do
    poll_once "$1"
    if read -r -t "$POLL_EVERY_S" _r; then break; fi
  done
}

echo "Output folder: $OUTDIR"

# --- Phase 1: rested phone ----------------------------------------------------
ask "Phone rested (screen off, unplugged, game closed) for 15 min or more?"
poll_once REST
capture 01_rest_thermalservice.txt read "dumpsys thermalservice"
capture 02_rest_headroom.txt read "cmd thermalservice headroom 0; cmd thermalservice headroom 10"
capture 03_rest_battery.txt read "dumpsys battery"
capture 04_cpufreq_policies.txt read \
  'for p in /sys/devices/system/cpu/cpufreq/policy*; do echo "== $p"; cat $p/related_cpus $p/cpuinfo_max_freq $p/scaling_max_freq 2>&1; done'
capture 05_rest_time_in_state.txt may-deny \
  'for p in /sys/devices/system/cpu/cpufreq/policy*; do echo "== $p"; cat $p/stats/time_in_state 2>&1; done'
capture 06_cpufreq_limit.txt may-deny \
  'ls -lZ /sys/devices/system/cpu/cpufreq_limit/ 2>&1; for f in /sys/devices/system/cpu/cpufreq_limit/*; do echo "== $f"; cat $f 2>&1; done'
capture 07_kgsl.txt may-deny \
  'for f in thermal_pwrlevel max_pwrlevel max_clock_mhz min_clock_mhz freq_table_mhz gpu_busy_percentage gpubusy max_gpuclk gpu_clock_stats; do echo "== $f"; cat /sys/class/kgsl/kgsl-3d0/$f 2>&1; done'
capture 08_sys_kernel_gpu.txt may-deny \
  'ls -lZ /sys/kernel/gpu/ 2>&1; for f in gpu_max_clock gpu_min_clock gpu_clock gpu_busy gpu_freq_table gpu_model; do echo "== $f"; cat /sys/kernel/gpu/$f 2>&1; done'
capture 09_thermistors_zones.txt may-deny \
  'for f in /sys/class/sec/sec-*-thermistor/temperature; do echo "== $f"; cat $f 2>&1; done; for z in /sys/class/thermal/thermal_zone*; do echo "$z $(cat $z/type 2>&1) $(cat $z/temp 2>&1)"; done'
capture 10_rest_vmstat_swap.txt read "grep -E '^(pswpin|pswpout|pgmajfault) ' /proc/vmstat; grep -E 'Swap|MemAvailable' /proc/meminfo"

# --- Phase 2: static inventory (phone still idle) -------------------------------
capture 11_props.txt read \
  "getprop graphics.gpu.profiler.support; getprop persist.traced.enable; getprop | grep -iE 'ro\.gfx\.driver|graphics\.gpu|siop|sdhms|ssrm'"
capture 12_floating_feature_siop.txt may-deny \
  "for f in /system/etc/floating_feature.xml /vendor/etc/floating_feature.xml; do [ -e \$f ] && grep -iE 'SIOP|SSRM' \$f; done"
capture 13_pm_paths.txt read \
  "for p in com.sec.android.sdhms com.samsung.android.game.gos com.qualcomm.qti.gpudrivers.sun.api35 $PKG; do echo \"== \$p\"; pm path \$p 2>&1; done"
capture 14_gpu_vkjson.json read "cmd gpu vkjson"
capture 15_dev_ntsync.txt read "ls -lZ /dev/ntsync"
capture 16_dumpsys_power.txt read "dumpsys power"
capture 17_dumpsys_powerstats.txt read "dumpsys powerstats"
capture 18_batterystats_power_profile.txt read "dumpsys batterystats --power-profile"
capture 19_batterystats_measured_energy.txt read "dumpsys batterystats --measured-energy"
capture 20_batterystats_usage.txt read "dumpsys batterystats --usage"
capture 21_ipowerstats_hal.txt may-deny-no-AOSP-rule "dumpsys android.hardware.power.stats.IPowerStats/default"
capture 22_vendor_perfservice.txt may-deny "dumpsys vendor.perfservice"
capture 23_rest_meminfo.txt read "dumpsys meminfo"
capture 24_zram0.txt may-deny "cat /sys/block/zram0/mm_stat /sys/block/zram0/io_stat"
capture 25_activity_cao.txt read "dumpsys activity cao"
capture 26_game_list_modes.txt read "cmd game list-modes $PKG"

# SIOP policy: pull Samsung's SDHMS APK to the host (a read on the phone).
APK="$(adb_sh "pm path com.sec.android.sdhms" 2>/dev/null | tr -d '\r' | sed -n 's/^package://p' | head -n1)"
if [[ -n "$APK" ]]; then
  if adb -s "$ADDR" pull "$APK" "$OUTDIR/27_sdhms.apk" </dev/null >/dev/null 2>&1; then
    note 27_sdhms.apk read "$(wc -c < "$OUTDIR/27_sdhms.apk" | tr -d ' ')" OK
    if command -v unzip >/dev/null 2>&1; then
      unzip -l "$OUTDIR/27_sdhms.apk" > "$OUTDIR/27_sdhms_files.txt" 2>&1
      grep -iE 'siop|\.xml$|assets/' "$OUTDIR/27_sdhms_files.txt" > "$OUTDIR/27_sdhms_siop_entries.txt"
    fi
  else
    note 27_sdhms.apk read 0 PULL_FAILED
  fi
else
  note 27_sdhms.apk read 0 NO_PACKAGE
fi

# SELinux policy as loaded: AOSP lets shell read it (for CTS). Search it on the
# host with setools' sesearch, e.g. sesearch -A -s shell -t sysfs_zram policy.bin
if [[ "$GET_POLICY" == "1" ]]; then
  adb -s "$ADDR" exec-out cat /sys/fs/selinux/policy </dev/null > "$OUTDIR/28_selinux_policy.bin" 2>/dev/null
  note 28_selinux_policy.bin may-deny "$(wc -c < "$OUTDIR/28_selinux_policy.bin" | tr -d ' ')" \
    "$( [[ -s "$OUTDIR/28_selinux_policy.bin" ]] && echo OK || echo EMPTY)"
fi

# --- Phase 3: game running --------------------------------------------------------
ask "Start the game ($PKG), load the heavy outdoor scene and play normally."
capture 31_play_game_dumpsys.txt read "dumpsys game"
capture 32_play_performance_hint.txt read "dumpsys performance_hint"   # target durations only
capture 32b_play_gpuwork.txt untested-on-F7 "dumpsys gpu --gpuwork"   # per-app GPU active time (CDD 6.1)

echo ">>> Perfetto: ${TRACE_S} s trace (GPU and CPU-limit events, power rails). Keep playing."
CFG="$TMPD/perfetto.cfg"
cat > "$CFG" <<EOF
buffers: { size_kb: 32768 fill_policy: RING_BUFFER }
duration_ms: $(( TRACE_S * 1000 ))
data_sources: { config { name: "linux.ftrace" ftrace_config {
  ftrace_events: "power/gpu_frequency"
  ftrace_events: "power/gpu_work_period"
  ftrace_events: "power/cpu_frequency"
  ftrace_events: "power/cpu_frequency_limits"
  ftrace_events: "thermal/thermal_temperature"
  ftrace_events: "gpu_mem/gpu_mem_total"
} } }
data_sources: { config { name: "android.power" android_power_config {
  battery_poll_ms: 500
  battery_counters: BATTERY_COUNTER_CURRENT
  battery_counters: BATTERY_COUNTER_VOLTAGE
  collect_power_rails: true
  collect_energy_estimation_breakdown: true
} } }
EOF
# Config goes in on stdin (perfetto -c -), as Perfetto's docs show for adb.
adb -s "$ADDR" shell perfetto -c - --txt -o "$TRACE_REMOTE" < "$CFG" > "$OUTDIR/33_perfetto_cli.txt" 2>&1
if adb -s "$ADDR" pull "$TRACE_REMOTE" "$OUTDIR/33_play.pftrace" </dev/null >/dev/null 2>&1; then
  note 33_play.pftrace read "$(wc -c < "$OUTDIR/33_play.pftrace" | tr -d ' ')" OK_PULLED
else
  note 33_play.pftrace read 0 PULL_FAILED
fi
adb_sh "rm -f $TRACE_REMOTE" >/dev/null 2>&1

poll_until PLAY "$PLAY_MAX_S"
capture 34_hot_meminfo_pkg.txt read "dumpsys meminfo $PKG"
capture 35_hot_vmstat_swap.txt read "grep -E '^(pswpin|pswpout|pgmajfault) ' /proc/vmstat; grep -E 'Swap|MemAvailable' /proc/meminfo"
capture 36_hot_time_in_state.txt may-deny \
  'for p in /sys/devices/system/cpu/cpufreq/policy*; do echo "== $p"; cat $p/stats/time_in_state 2>&1; done'
capture 37_hot_thermalservice.txt read "dumpsys thermalservice"

# --- Phase 4: cool-down -------------------------------------------------------------
ask "Close the game (home screen), screen off, phone open and unplugged."
poll_until COOL "$COOL_MAX_S"
capture 38_cool_thermalservice.txt read "dumpsys thermalservice"

# --- Logcat: stop, keep only matching lines, times as seconds from start ---------
kill "$LOGPID" 2>/dev/null; wait "$LOGPID" 2>/dev/null; LOGPID=""
grep -E "$LOGPAT" "$LOGRAW" | awk -v t0="$T0" '$1 ~ /^[0-9]+\.[0-9]+$/ { $1 = sprintf("%.3f", $1 - t0) } { print }' \
  > "$OUTDIR/39_logcat_thermal_game.txt"
note 39_logcat_thermal_game.txt may-be-silent "$(wc -l < "$OUTDIR/39_logcat_thermal_game.txt" | tr -d ' ')_lines" OK
note 30_poll.tsv read "$(( $(wc -l < "$POLL_TSV") - 1 ))_rows" OK

# --- Summary ---------------------------------------------------------------------------
echo
echo "== Summary ($OUTDIR)"
if command -v column >/dev/null 2>&1; then column -t -s $'\t' "$MANIFEST"; else cat "$MANIFEST"; fi
awk -F'\t' 'NR > 1 {
    n[$2]++
    if ($7 != "NA") { if (!($2 in sx) || $7 > sx[$2]) sx[$2] = $7; if (!($2 in sn) || $7 < sn[$2]) sn[$2] = $7 }
    if ($4 != "NA" && (!($2 in hx) || $4 > hx[$2])) hx[$2] = $4
    if ($3 != "NA") { ms[$2] += $3 }
    if ($16 != "NA" && (!($2 in c0) || $16 < c0[$2])) c0[$2] = $16
    if ($17 != "NA" && (!($2 in c6) || $17 < c6[$2])) c6[$2] = $17
  }
  END { for (p in n) printf "%-5s polls %4d  skin %s-%s C  max headroom(0) %s  lowest CPU caps %s / %s kHz  mean poll %d ms\n",
          p, n[p], (p in sn ? sn[p] : "NA"), (p in sx ? sx[p] : "NA"), (p in hx ? hx[p] : "NA"),
          (p in c0 ? c0[p] : "NA"), (p in c6 ? c6[p] : "NA"), ms[p] / n[p] }' "$POLL_TSV"
echo "Headroom unreadable if hr0 is NA in every row: see 02_rest_headroom.txt."
echo "Review the files for anything personal before committing them."
