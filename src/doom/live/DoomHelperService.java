package doom.live;

import android.accessibilityservice.AccessibilityService;
import android.accessibilityservice.GestureDescription;
import android.app.UiModeManager;
import android.content.Intent;
import android.content.res.Configuration;
import android.graphics.Path;
import android.graphics.Rect;
import android.os.Handler;
import android.os.Looper;
import android.provider.Settings;
import android.util.DisplayMetrics;
import android.util.Log;
import android.view.accessibility.AccessibilityEvent;
import android.view.accessibility.AccessibilityNodeInfo;
import android.widget.Toast;

import java.util.ArrayList;
import java.util.LinkedList;
import java.util.List;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.TimeUnit;

/**
 * Setup helper. It acts ONLY while a setup run started from the Doomsday Theme screen is in progress.
 * It taps through Settings / Wallpaper & style for the user. It has no network access.
 */
public class DoomHelperService extends AccessibilityService {
    static final String TAG = "DoomHelper";
    static volatile DoomHelperService inst;
    static volatile boolean running;
    static volatile String status = "";
    final Handler main = new Handler(Looper.getMainLooper());

    @Override protected void onServiceConnected() { inst = this; }
    @Override public boolean onUnbind(Intent i) { inst = null; return super.onUnbind(i); }
    @Override public void onAccessibilityEvent(AccessibilityEvent e) { }
    @Override public void onInterrupt() { }

    // ------------------------------------------------------------------ entry
    void run(final String task) {
        if (running) return;
        running = true;
        new Thread(new Runnable() {
            public void run() {
                try {
                    if (task.contains("wall")) wallpaper();
                    if (task.contains("dark")) darkTheme();
                    if (task.contains("icons")) icons();
                    if (task.contains("layout")) DoomLayoutBuilder.build(DoomHelperService.this);
                    say("Setup finished");
                } catch (Throwable t) {
                    Log.e(TAG, "setup failed", t);
                    say("Stopped: " + t);
                } finally {
                    running = false;
                    performGlobalAction(GLOBAL_ACTION_HOME);
                }
            }
        }, "doom-helper").start();
    }

    // ------------------------------------------------------------------ steps
    boolean isNight() {
        UiModeManager u = (UiModeManager) getSystemService(UI_MODE_SERVICE);
        boolean cfg = (getResources().getConfiguration().uiMode & Configuration.UI_MODE_NIGHT_MASK) == Configuration.UI_MODE_NIGHT_YES;
        return cfg || u.getNightMode() == UiModeManager.MODE_NIGHT_YES;
    }

    void darkTheme() {
        if (isNight()) { say("Dark theme is already on"); return; }
        say("Turning on dark theme");
        launch(new Intent(Settings.ACTION_DISPLAY_SETTINGS));
        for (int s = 0; s < 6 && find("Dark theme") == null; s++) { swipe(0.8f, 0.35f); sleep(700); }
        AccessibilityNodeInfo sw = null, row = null;
        for (AccessibilityNodeInfo n : nodes()) {
            if (!same(n.getText(), new String[]{"Dark theme"}) && !same(n.getContentDescription(), new String[]{"Dark theme"})) continue;
            if (n.isCheckable() || String.valueOf(n.getClassName()).contains("Switch")) sw = n;
            else if (row == null) row = n;
        }
        if (sw == null && row == null) { say("Could not find the Dark theme setting"); back(2); return; }
        AccessibilityNodeInfo t = sw != null ? sw : row;
        Rect r = new Rect(); t.getBoundsInScreen(r);
        if (sw != null && sw.isClickable()) sw.performAction(AccessibilityNodeInfo.ACTION_CLICK); else tap(r.centerX(), r.centerY());
        sleep(1800);
        if (!isNight()) {
            // the row opened a details page: flip its switch
            AccessibilityNodeInfo sw2 = null;
            for (AccessibilityNodeInfo n : nodes()) if (n.isCheckable()) { sw2 = n; break; }
            if (sw2 != null) clickNode(sw2);
            else waitClick(3, "Turn on now", "Use Dark theme");
            sleep(1800);
        }
        say(isNight() ? "Dark theme is on" : "Dark theme could not be turned on");
        back(3);
    }

    void wallpaper() {
        say("Applying the live wallpaper");
        Intent i = new Intent(android.app.WallpaperManager.ACTION_CHANGE_LIVE_WALLPAPER);
        i.putExtra(android.app.WallpaperManager.EXTRA_LIVE_WALLPAPER_COMPONENT,
            new android.content.ComponentName(this, DoomWallpaperService.class));
        launch(i);
        if (waitClick(12, "Set wallpaper", "Set as wallpaper", "Apply")) {
            sleep(1500);
            waitClick(6, "Home screen and lock screen", "Home and lock screen", "Both", "Home screen & lock screen");
            sleep(2500);
        } else say("Could not find the Set wallpaper button");
    }

    void icons() {
        say("Switching to green Minimal icons");
        Intent i = new Intent(Intent.ACTION_SET_WALLPAPER).setPackage("com.google.android.apps.wallpaper");
        launch(i);
        if (!waitFor(10, "Home screen wallpaper preview")) { say("Wallpaper & style did not open"); logScreen(); return; }
        AccessibilityNodeInfo t0 = find("Home screen wallpaper preview");
        if (t0 != null) { Rect r0 = new Rect(); t0.getBoundsInScreen(r0); tap(Math.min(r0.centerX(), dm().widthPixels - 60), r0.centerY()); }
        sleep(2500);
        waitFor(6, "Icons");
        for (int s = 0; s < 4 && find("Icons") == null; s++) { swipe(0.8f, 0.35f); sleep(800); }
        AccessibilityNodeInfo row = find("Icons");
        if (row == null) { say("Could not find the Icons setting"); logScreen(); back(2); return; }
        clickNode(row);
        if (!waitClick(8, "Minimal")) { say("Minimal icon style not found"); back(2); return; }
        sleep(900);
        waitClick(5, "Apply");
        sleep(2500);
        back(3);
    }

    // ------------------------------------------------------------------ toolkit
    void say(final String s) {
        status = s; Log.i(TAG, s);
        main.post(new Runnable() { public void run() { Toast.makeText(DoomHelperService.this, s, Toast.LENGTH_SHORT).show(); } });
    }

    void logScreen() {
        AccessibilityNodeInfo r = getRootInActiveWindow();
        Log.i(TAG, "root=" + (r == null ? "null" : r.getPackageName()));
        for (AccessibilityNodeInfo n : nodes())
            if (n.getText() != null || n.getContentDescription() != null)
                Log.i(TAG, "  [" + n.getText() + "] [" + n.getContentDescription() + "] " + n.getClassName());
    }

    void sleep(long ms) { try { Thread.sleep(ms); } catch (InterruptedException ignored) { } }

    void launch(Intent i) {
        i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_CLEAR_TASK);
        try { startActivity(i); } catch (Exception e) { Log.e(TAG, "launch failed", e); }
        sleep(1800);
    }

    void back(int n) { for (int k = 0; k < n; k++) { performGlobalAction(GLOBAL_ACTION_BACK); sleep(600); } }

    AccessibilityNodeInfo root() {
        for (int k = 0; k < 8; k++) {
            AccessibilityNodeInfo r = getRootInActiveWindow();
            if (r != null) return r;
            sleep(250);
        }
        return null;
    }

    static boolean same(CharSequence c, String[] labels) {
        if (c == null) return false;
        String s = c.toString().trim();
        for (String l : labels) if (s.equalsIgnoreCase(l)) return true;
        return false;
    }

    List<AccessibilityNodeInfo> nodes() {
        List<AccessibilityNodeInfo> out = new ArrayList<AccessibilityNodeInfo>();
        AccessibilityNodeInfo r = root();
        if (r == null) return out;
        LinkedList<AccessibilityNodeInfo> q = new LinkedList<AccessibilityNodeInfo>();
        q.add(r);
        while (!q.isEmpty()) {
            AccessibilityNodeInfo n = q.removeFirst();
            out.add(n);
            for (int k = 0; k < n.getChildCount(); k++) {
                AccessibilityNodeInfo c = n.getChild(k);
                if (c != null) q.add(c);
            }
        }
        return out;
    }

    AccessibilityNodeInfo find(String... labels) {
        for (AccessibilityNodeInfo n : nodes())
            if (same(n.getText(), labels) || same(n.getContentDescription(), labels)) return n;
        return null;
    }

    AccessibilityNodeInfo waitFind(int secs, String... labels) {
        long end = System.currentTimeMillis() + secs * 1000L;
        while (System.currentTimeMillis() < end) {
            AccessibilityNodeInfo n = find(labels);
            if (n != null) return n;
            sleep(600);
        }
        return null;
    }

    boolean waitFor(int secs, String... labels) { return waitFind(secs, labels) != null; }

    boolean waitClick(int secs, String... labels) {
        AccessibilityNodeInfo n = waitFind(secs, labels);
        return n != null && clickNode(n);
    }

    boolean clickNode(AccessibilityNodeInfo n) {
        AccessibilityNodeInfo c = n;
        while (c != null) {
            if (c.isClickable() && c.isEnabled() && c.performAction(AccessibilityNodeInfo.ACTION_CLICK)) return true;
            c = c.getParent();
        }
        Rect r = new Rect(); n.getBoundsInScreen(r);
        return tap(r.centerX(), r.centerY());
    }

    DisplayMetrics dm() { return getResources().getDisplayMetrics(); }

    // ------------------------------------------------------------------ gestures
    boolean dispatch(GestureDescription g) {
        final CountDownLatch done = new CountDownLatch(1);
        final boolean[] ok = {false};
        boolean sent = dispatchGesture(g, new GestureResultCallback() {
            @Override public void onCompleted(GestureDescription d) { ok[0] = true; done.countDown(); }
            @Override public void onCancelled(GestureDescription d) { done.countDown(); }
        }, main);
        if (!sent) return false;
        try { done.await(15, TimeUnit.SECONDS); } catch (InterruptedException ignored) { }
        return ok[0];
    }

    boolean tap(float x, float y) {
        Path p = new Path(); p.moveTo(x, y);
        return dispatch(new GestureDescription.Builder().addStroke(new GestureDescription.StrokeDescription(p, 0, 60)).build());
    }

    boolean swipe(float fromFrac, float toFrac) {
        DisplayMetrics m = dm();
        Path p = new Path(); p.moveTo(m.widthPixels / 2f, m.heightPixels * fromFrac); p.lineTo(m.widthPixels / 2f, m.heightPixels * toFrac);
        return dispatch(new GestureDescription.Builder().addStroke(new GestureDescription.StrokeDescription(p, 0, 350)).build());
    }

    /** A finger that can press, hold, and glide: used to drag an icon. */
    class Finger {
        GestureDescription.StrokeDescription cur;
        float x, y;
        boolean down(float px, float py, long holdMs) {
            x = px; y = py;
            Path p = new Path(); p.moveTo(px, py);
            cur = new GestureDescription.StrokeDescription(p, 0, holdMs, true);
            return dispatch(new GestureDescription.Builder().addStroke(cur).build());
        }
        boolean move(float px, float py, long ms, boolean more) {
            Path p = new Path(); p.moveTo(x, y); p.lineTo(px, py);
            cur = cur.continueStroke(p, 0, ms, more);
            x = px; y = py;
            return dispatch(new GestureDescription.Builder().addStroke(cur).build());
        }
        boolean hold(long ms, boolean more) { return move(x, y, ms, more); }
        boolean up() { return hold(60, false); }
    }
}
