package doom.live;

import android.content.Intent;
import android.graphics.Rect;
import android.net.Uri;
import android.provider.Settings;
import android.util.Log;
import android.view.accessibility.AccessibilityNodeInfo;

import java.util.ArrayList;
import java.util.List;

/**
 * Rebuilds the Pixel Launcher home screen: resets it, clears the default items, then drags apps
 * out of the app drawer so that four pages spell D, O, O, M. Runs only inside a setup run.
 */
class DoomLayoutBuilder {
    static final String TAG = "DoomLayout";
    static final String LAUNCHER = "com.google.android.apps.nexuslauncher";
    static final float SPRING = 0.752f;          // the launcher shrinks the page by this much while you drag an icon

    static class Geo { Rect outer; int cols, rows; }

    static void build(DoomHelperService s) {
        try { s.getPackageManager().getPackageInfo(LAUNCHER, 0); }
        catch (Exception e) { s.say("Pixel Launcher not found: home layout skipped"); return; }

        s.say("Resetting the home screen");
        if (!resetLauncher(s)) { s.say("Could not reset the home screen"); return; }
        waitHome(s);
        clearDefaults(s);
        Geo g = geometry(s);
        if (g == null) { s.say("Could not read the home grid"); return; }
        DoomLayoutProvider.Plan plan = DoomLayoutProvider.plan(s, g.cols, g.rows);
        Log.i(TAG, "grid " + g.cols + "x" + g.rows + " outer=" + g.outer + " icons=" + plan.cells.size());
        int page = 0, ok = 0;
        for (int i = 0; i < plan.cells.size(); i++) {
            DoomLayoutProvider.Cell c = plan.cells.get(i);
            boolean done = false;
            for (int a = 0; a < 2 && !done; a++) done = place(s, g, c, page);
            if (done) { ok++; page = c.page; }
            s.say("Arranging icons: " + (i + 1) + " of " + plan.cells.size());
        }
        s.say("Home screen ready: " + ok + " icons placed");
    }

    // ------------------------------------------------------------------ reset
    static boolean resetLauncher(DoomHelperService s) {
        s.launch(new Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS, Uri.parse("package:" + LAUNCHER)));
        s.waitFind(8, "Pixel Launcher", "Storage", "Storage & cache");
        s.sleep(1000);
        if (s.find("Clear storage", "Clear data") == null) {
            if (s.find("Space used") == null) s.waitClick(6, "Storage & cache", "Storage and cache");
            s.sleep(1200);
        }
        AccessibilityNodeInfo cs = s.find("Clear storage", "Clear data", "Clear all data");
        if (cs != null) s.clickNode(cs);
        else s.tap(s.dm().widthPixels * 0.28f, s.dm().heightPixels * 0.36f);   // the button is not exposed to accessibility on some builds
        s.sleep(1500);
        AccessibilityNodeInfo ok = s.find("Delete", "OK");
        if (ok != null) s.clickNode(ok);
        else s.tap(s.dm().widthPixels * 0.83f, s.dm().heightPixels * 0.583f);   // the dialog's Delete button
        s.sleep(2500);
        s.performGlobalAction(android.accessibilityservice.AccessibilityService.GLOBAL_ACTION_HOME);
        return true;
    }

    static void waitHome(DoomHelperService s) {
        s.performGlobalAction(android.accessibilityservice.AccessibilityService.GLOBAL_ACTION_HOME);
        for (int k = 0; k < 20; k++) {
            if (s.find("Phone", "Camera") != null) break;
            s.sleep(700);
        }
        s.sleep(2500);
    }

    // ------------------------------------------------------------------ geometry
    static Geo geometry(DoomHelperService s) {
        Geo g = new Geo();
        int W = s.dm().widthPixels, H = s.dm().heightPixels;
        int hotTop = H;
        List<AccessibilityNodeInfo> all = s.nodes();
        for (AccessibilityNodeInfo n : all)
            if (String.valueOf(n.getViewIdResourceName()).endsWith(":id/hotseat")) { Rect r = new Rect(); n.getBoundsInScreen(r); hotTop = r.top; }
        Rect best = null;                                        // the page grid: wide, tall, above the dock, smallest such box
        for (AccessibilityNodeInfo n : all) {
            Rect r = new Rect(); n.getBoundsInScreen(r);
            if (r.width() >= W * 0.85f && r.height() >= H * 0.55f && r.top > H * 0.04f && r.bottom <= hotTop + 2 && r.width() < W) {
                if (best == null || r.width() * r.height() < best.width() * best.height()) best = r;
            }
        }
        if (best == null) return null;
        g.outer = best;
        int cols = 0;
        for (AccessibilityNodeInfo n : all)
            if (String.valueOf(n.getClassName()).endsWith("TextView") && n.getText() != null && n.isLongClickable()) {
                Rect r = new Rect(); n.getBoundsInScreen(r);
                if (r.top >= hotTop) cols++;
            }
        g.cols = cols >= 3 && cols <= 7 ? cols : 4;
        g.rows = Math.max(4, Math.min(9, Math.round(best.height() / (1.086f * best.width() / g.cols))));
        return g;
    }

    /** Where a cell centre sits on screen while the page is shrunk during a drag. */
    static float[] spring(DoomHelperService s, Geo g, int cx, int cy) {
        float W = s.dm().widthPixels, H = s.dm().heightPixels;
        float nx = g.outer.left + (cx + 0.5f) * g.outer.width() / g.cols;
        float ny = g.outer.top + (cy + 0.5f) * g.outer.height() / g.rows;
        float cyN = g.outer.centerY(), cyS = cyN + 0.028f * H;
        return new float[]{W / 2 + (nx - W / 2) * SPRING, cyS + (ny - cyN) * SPRING};
    }

    // ------------------------------------------------------------------ clearing the default page
    static List<AccessibilityNodeInfo> homeItems(DoomHelperService s, Geo g) {
        List<AccessibilityNodeInfo> out = new ArrayList<AccessibilityNodeInfo>();
        for (AccessibilityNodeInfo n : s.nodes()) {
            String cls = String.valueOf(n.getClassName());
            boolean widget = cls.endsWith("AppWidgetHostView");
            boolean icon = cls.endsWith("TextView") && n.getText() != null && n.isLongClickable();
            if (!widget && !icon) continue;
            Rect r = new Rect(); n.getBoundsInScreen(r);
            if (r.top < g.outer.top + 250 || r.bottom > g.outer.bottom) continue;   // smartspace row, dock
            out.add(n);
        }
        return out;
    }

    static void clearDefaults(DoomHelperService s) {
        for (int k = 0; k < 14; k++) {
            Geo g = geometry(s);
            if (g == null) return;
            List<AccessibilityNodeInfo> items = homeItems(s, g);
            if (items.isEmpty()) return;
            AccessibilityNodeInfo it = items.get(0);
            boolean widget = String.valueOf(it.getClassName()).endsWith("AppWidgetHostView");
            Rect r = new Rect(); it.getBoundsInScreen(r);
            DoomHelperService.Finger f = s.new Finger();
            f.down(r.centerX(), r.centerY(), 1000);
            AccessibilityNodeInfo rm = s.find("Remove");
            if (widget) {
                f.up();
                rm = s.waitFind(3, "Remove");
                if (rm != null) s.clickNode(rm); else s.back(1);
            } else {
                if (rm != null) {
                    Rect t = new Rect(); rm.getBoundsInScreen(t);
                    f.move(t.centerX(), t.centerY(), 600, true);
                    f.hold(300, true);
                }
                f.up();
            }
            s.sleep(1200);
        }
    }

    // ------------------------------------------------------------------ one icon
    static boolean place(DoomHelperService s, Geo g, DoomLayoutProvider.Cell c, int curPage) {
        if (!openDrawer(s)) return false;
        Rect r = findInDrawer(s, c.app.label);
        if (r == null) { s.performGlobalAction(android.accessibilityservice.AccessibilityService.GLOBAL_ACTION_HOME); s.sleep(900); return false; }
        float[] t = spring(s, g, c.x, c.y);
        float W = s.dm().widthPixels;
        DoomHelperService.Finger f = s.new Finger();
        f.down(r.centerX(), r.centerY(), 900);
        if (c.page != curPage) {                  // hold at the right edge: the launcher moves to / creates the next page
            f.move(W - 6, t[1], 700, true);
            f.hold(1900, true);
        }
        f.move(t[0], t[1], 700, true);
        f.hold(350, true);
        f.up();
        s.sleep(1100);
        return onHome(s, c.app.label);
    }

    static boolean onHome(DoomHelperService s, String label) {
        for (AccessibilityNodeInfo n : s.nodes()) {
            if (n.getText() != null && n.getText().toString().equalsIgnoreCase(label) && n.isLongClickable()) {
                Rect r = new Rect(); n.getBoundsInScreen(r);
                if (r.top > 400 && r.bottom < s.dm().heightPixels * 0.8) return true;
            }
        }
        return false;
    }

    static boolean openDrawer(DoomHelperService s) {
        for (int k = 0; k < 3; k++) {
            s.swipe(0.93f, 0.3f);
            s.sleep(900);
            if (s.find("Search apps", "Search your phone and more", "Search web and more", "Search") != null) return true;
        }
        return false;
    }

    static Rect findInDrawer(DoomHelperService s, String label) {
        for (int pass = 0; pass < 2; pass++) {
            for (int k = 0; k < 14; k++) {
                for (AccessibilityNodeInfo n : s.nodes()) {
                    CharSequence d = n.getContentDescription();
                    if (d == null || !n.isLongClickable()) continue;
                    String ds = d.toString();
                    if (!ds.equalsIgnoreCase(label) && !ds.toLowerCase().startsWith(label.toLowerCase() + ",")) continue;
                    Rect r = new Rect(); n.getBoundsInScreen(r);
                    if (r.top > s.dm().heightPixels * 0.2f && r.bottom < s.dm().heightPixels - 40) return r;
                }
                if (!scroll(s, true)) break;
            }
            for (int k = 0; k < 14; k++) if (!scroll(s, false)) break;   // back to the top, then try once more
        }
        return null;
    }

    static boolean scroll(DoomHelperService s, boolean forward) {
        for (AccessibilityNodeInfo n : s.nodes()) {
            Rect r = new Rect(); n.getBoundsInScreen(r);
            if (n.isScrollable() && r.height() > 900) {
                boolean ok = n.performAction(forward ? AccessibilityNodeInfo.ACTION_SCROLL_FORWARD : AccessibilityNodeInfo.ACTION_SCROLL_BACKWARD);
                s.sleep(500);
                return ok;
            }
        }
        return false;
    }
}
