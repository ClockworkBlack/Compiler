#!/bin/bash
# Read-only adb reads for FRO6 and FRO8 (staged in chain-inbox/2026-12-05-fold7-reads; EO6 and EO8 until 6 Dec),
# O45.4 and O22.4 (chain links 45 and 22), and the battery current's unit and sign (FPS 07, gap 5).
# Run from the Compiler folder on the Chromebook, with wireless debugging connected and Ocarina running.
# Each read goes to research/12-fold7-heat-fix/logs/<date-time>-<name>.txt as the command wrote it.
set -u
D=research/12-fold7-heat-fix/logs
S=$(date -u +%Y-%m-%d-%H%M)
K=/sys/class/kgsl/kgsl-3d0
mkdir -p "$D"

kgsl() {
  adb shell "cat /proc/uptime; for f in clock_mhz max_clock_mhz gpu_busy_percentage temp thermal_pwrlevel max_pwrlevel throttling thermal_time gpu_clock_stats; do echo \"\$f: \$(cat $K/\$f 2>&1)\"; done"
}

{ echo "@@0s"; kgsl; sleep 60; echo "@@60s"; kgsl; } > "$D/$S-kgsl-60s.txt" 2>&1

adb shell "for f in gpuclk max_gpuclk; do echo \"\$f: \$(cat $K/\$f 2>&1)\"; done" > "$D/$S-gpuclk.txt" 2>&1

adb shell cmd gpu vkjson 2>&1 | python3 -c '
import json, sys
raw = sys.stdin.read()
try:
    j = json.loads(raw)
except ValueError:
    print(raw[:400]); sys.exit()
keep = {"apiVersion", "driverVersion", "deviceName", "deviceType", "vendorID", "deviceID",
        "driverID", "driverName", "driverInfo", "conformanceVersion"}
def walk(o, path):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in keep and not isinstance(v, (dict, list)):
                print(f"{path}/{k}: {v}")
            elif k in keep:
                print(f"{path}/{k}: {json.dumps(v)}")
            else:
                walk(v, f"{path}/{k}")
    elif isinstance(o, list) and o and isinstance(o[0], (dict, list)):
        for i, v in enumerate(o):
            walk(v, f"{path}[{i}]")
walk(j, "")
' > "$D/$S-vkjson-versions.txt" 2>&1

{ echo "persist: $(adb shell getprop persist.sys.fflag.override.settings_enable_monitor_phantom_procs)";
  echo "global: $(adb shell settings get global settings_enable_monitor_phantom_procs)";
  echo "max_phantom_processes: $(adb shell device_config get activity_manager max_phantom_processes)"; } > "$D/$S-phantom.txt" 2>&1

adb shell "for f in current_now voltage_now status; do echo \"\$f: \$(cat /sys/class/power_supply/battery/\$f 2>&1)\"; done; dumpsys battery | grep -E 'powered|status|level|current|voltage'" > "$D/$S-power-units.txt" 2>&1

ls -1 "$D"/"$S"-*
