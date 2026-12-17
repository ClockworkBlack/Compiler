package dev.nxnative.android;

import java.util.List;
import java.util.Locale;

/**
 * The heat check before a game starts (Banana Native F7; GameActivity.heatHold), the part that needs no Android classes, so a JVM test can run it: whether the phone
 * is too warm to start a game on, the notice's words and the line for the game's log. On a Galaxy Z Fold 7 (2026-12-01) Ocarina of Time was started three times in
 * one evening with the phone at thermal status 2, then 4: at 4 the system held the GPU at 160-222 MHz of 1,200 and the first 3D scene ran at 3-5 fps, and
 * nothing said so before the start (the overlay's dot turns red only once the game runs). The notice never blocks: Start anyway is always there, the phone's
 * readings are shown (a phone whose thermal service says "severe" while it is cool, docs/reference/packing.md "Prepare stays paused as too hot on a phone that is
 * cool", must not lock its owner out), and DM_START_HOT=0 (Advanced, env.txt or the game's own lines) leaves the notice out. Every start's log gets the readings
 * as one line ({@link #logLine}), notice or not, so a log says what state the phone was started in.
 */
final class HeatStart {
    private HeatStart() {}

    /** PowerManager.THERMAL_STATUS_MODERATE: the notice shows from here (the overlay's red dot, Overlay.level) */
    static final int STATUS_WARM = 2;
    /** getThermalHeadroom(10) from which it shows too (the overlay's yellow, LayerGuard.HEADROOM_WARM; 1.0 is the severe limit) */
    static final float HEADROOM_WARM = 0.85f;
    /** The notice reads the phone again this often, and says the phone has cooled after this many cool readings in a row */
    static final long POLL_MS = 2000;
    static final int COOL_READINGS = 5;

    /** Whether a start stops for the notice. A status below 0 and a NaN headroom are "not known" and never a reason */
    static boolean warm(int status, float headroom) { return status >= STATUS_WARM || headroom >= HEADROOM_WARM; }

    /** Severe or worse, or at the severe limit (PowerManager.THERMAL_STATUS_SEVERE, LayerGuard.HEADROOM_HOT): the system throttles hard from here, and the notice says so */
    static boolean hot(int status, float headroom) { return status >= 3 || headroom >= 1.0f; }

    /** The notice's title */
    static String title(int status, float headroom) {
        return hot(status, headroom) ? Words.s("game_heat_title_hot", "The phone is hot") : Words.s("game_heat_title_warm", "The phone is warm");
    }

    /** Cool readings in a row after this one (run: the count before it) */
    static int coolRun(int run, int status, float headroom) { return warm(status, headroom) ? 0 : run + 1; }

    static boolean cooled(int run) { return run >= COOL_READINGS; }

    /** The check is on unless the last DM_START_HOT line of the run's environment (KEY=VALUE lines, later ones win) says 0 */
    static boolean on(List<String> env) {
        boolean on = true;
        for (String kv : env) if (kv.startsWith("DM_START_HOT=")) on = !kv.substring(13).trim().equals("0");
        return on;
    }

    /** PowerManager's thermal status in a word (0 none ... 6 shutdown) */
    static String statusName(int s) {
        String[] n = {"none", "light", "moderate", "severe", "critical", "emergency", "shutdown"};
        return s >= 0 && s < n.length ? n[s] : "not known";
    }

    /** "thermal status 4 (critical), headroom 1.16, battery 43 C": what the phone says, for the notice and the log (batteryC NaN: left out) */
    static String readings(int status, float headroom, float batteryC) {
        StringBuilder s = new StringBuilder("thermal status ").append(status).append(" (").append(statusName(status)).append(')');
        s.append(", headroom ").append(Float.isNaN(headroom) ? "not known" : String.format(Locale.ROOT, "%.2f", headroom));
        if (!Float.isNaN(batteryC)) s.append(String.format(Locale.ROOT, ", battery %.0f C", batteryC));
        return s.toString();
    }

    /** The notice's text: the readings, then what they mean and what to do; cooled: the phone has read cool COOL_READINGS times in a row since */
    static String message(int status, float headroom, float batteryC, boolean cooled, long waitedS) {
        String r = readings(status, headroom, batteryC);
        if (cooled) return Words.s("game_heat_cooled", "The phone has cooled (%1$s) after %2$d s. Start the game now.", r, waitedS);
        String what = hot(status, headroom)
                ? Words.s("game_heat_hot", "Android slows the processor and the graphics chip hard while it is this hot: the game would run at a fraction of its frame rate and keep the phone hot.")
                : Words.s("game_heat_warm", "Android starts to slow the processor and the graphics chip from here, and a game started on a warm phone gets hot sooner.");
        return Words.s("game_heat_message", "The phone reports %1$s. %2$s Let it cool first: out of its case, off the charger, other apps closed, the screen off. "
                + "This notice follows the readings (%3$d s so far).", r, what, waitedS);
    }

    /** The log's line once the game has started, at every start: the readings at the start's first look, and what happened then (no notice, or how long it was shown and the readings when the player went on) */
    static String logLine(int status, float headroom, float batteryC, String then) {
        return "[nxlaunch] heat at start: " + readings(status, headroom, batteryC) + ": " + then;
    }
}
