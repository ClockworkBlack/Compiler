#!/usr/bin/env bash
# Installs the official GameNative APK and then the F7 APK on the Android device that adb sees
# (the workflow's emulator), and reports what Android did with each.
#
#   install-check.sh <folder with official APKs> <folder with the F7 APK> <report folder>
#
# Passes when both packages are installed afterwards. Starting the F7 app is reported, not
# judged: the emulator translates ARM code, which is not how the phone runs it.

set -u

OFFICIAL_DIR="${1:?folder with the official APK}"
F7_DIR="${2:?folder with the F7 APK}"
OUT="${3:?report folder}"
mkdir -p "$OUT"
REPORT="$OUT/report.txt"
: > "$REPORT"

say() { echo "$*" | tee -a "$REPORT"; }

BT="$(ls -d "${ANDROID_HOME:?ANDROID_HOME is not set}"/build-tools/* | sort -V | tail -1)"
package_of() { "$BT/aapt2" dump badging "$1" 2>/dev/null | sed -n "s/^package: name='\([^']*\)'.*/\1/p"; }
label_of() { "$BT/aapt2" dump badging "$1" 2>/dev/null | sed -n "s/^application-label:'\(.*\)'$/\1/p"; }
prop() { adb shell getprop "$1" | tr -d '\r'; }
installed() { adb shell pm list packages 2>/dev/null | tr -d '\r' | grep -x "package:$1" > /dev/null; }

say "Device: Android $(prop ro.build.version.release) (API $(prop ro.build.version.sdk)), $(prop ro.product.model), ABIs $(prop ro.product.cpu.abilist)"

official=""
for f in "$OFFICIAL_DIR"/*.apk; do
  [ -f "$f" ] || continue
  say "Official release file: $(basename "$f") -> package $(package_of "$f")"
  if [ -z "$official" ] && [ "$(package_of "$f")" = "app.gamenative" ]; then official="$f"; fi
done
f7="$(ls "$F7_DIR"/*.apk 2>/dev/null | head -1)"
if [ -z "$official" ] || [ -z "$f7" ]; then
  say "RESULT: could not run. Official APK: '${official:-none}', F7 APK: '${f7:-none}'"
  exit 2
fi
say "F7 file: $(basename "$f7") -> package $(package_of "$f7"), shown as '$(label_of "$f7")'"

install() {
  local what="$1" file="$2" log="$OUT/install-$1.txt"
  say ""
  say "adb install ($what): $(basename "$file")"
  adb install "$file" > "$log" 2>&1
  local code=$?
  tail -3 "$log" | tee -a "$REPORT"
  return $code
}

install official "$official"; official_code=$?
install f7 "$f7"; f7_code=$?

say ""
say "Packages after both installs:"
adb shell pm list packages 2>/dev/null | tr -d '\r' | grep gamenative | tee -a "$REPORT"

if grep -q NO_MATCHING_ABIS "$OUT"/install-*.txt; then
  say "RESULT: inconclusive. This emulator image cannot install ARM-only apps."
  exit 3
fi
if ! installed app.gamenative || ! installed app.gamenative.f7; then
  say "RESULT: FAILED. Android did not keep both apps (official exit $official_code, F7 exit $f7_code)."
  exit 1
fi
say "RESULT: both installed. The F7 build installs next to the official app without replacing it."

# Informational from here on.
say ""
say "Starting the F7 app once (reported, not judged):"
adb logcat -c 2>/dev/null
adb shell monkey -p app.gamenative.f7 -c android.intent.category.LAUNCHER 1 > "$OUT/start.txt" 2>&1
sleep 45
adb exec-out screencap -p > "$OUT/f7-first-screen.png" 2>/dev/null
pid="$(adb shell pidof app.gamenative.f7 | tr -d '\r')"
adb logcat -d -b crash > "$OUT/crash-buffer.txt" 2>/dev/null
adb logcat -d > "$OUT/logcat.txt" 2>/dev/null
if [ -n "$pid" ]; then
  say "After 45 s the F7 app is running (pid $pid). Screenshot: f7-first-screen.png"
else
  say "After 45 s the F7 app is not running. See crash-buffer.txt (on this emulator that can be the ARM translation)."
  grep -m 12 -E "FATAL EXCEPTION|Process: app.gamenative.f7|Caused by|UnsatisfiedLinkError|signal [0-9]+" "$OUT/crash-buffer.txt" | cut -c1-240 | tee -a "$REPORT"
fi
say "The official app is still installed: $(installed app.gamenative && echo yes || echo NO)"
exit 0
