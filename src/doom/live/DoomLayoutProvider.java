package doom.live;

import android.content.ContentProvider;
import android.content.Context;
import android.content.ContentValues;
import android.content.Intent;
import android.content.pm.ApplicationInfo;
import android.content.pm.PackageManager;
import android.content.pm.ResolveInfo;
import android.database.Cursor;
import android.net.Uri;
import android.os.ParcelFileDescriptor;
import android.provider.MediaStore;
import android.provider.Settings;
import android.util.Log;

import java.io.File;
import java.io.FileOutputStream;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.HashSet;
import java.util.List;
import java.util.Set;

/**
 * Feeds the Pixel Launcher a default home-screen layout (Launcher3 "launcher3.layout.provider").
 * Four pages whose icons spell D, O, O, M. Used when the launcher database is (re)created.
 * Grid size comes from Settings.Global "doom_grid" ("COLSxROWS", default 4x5), written by the setup script.
 */
public class DoomLayoutProvider extends ContentProvider {
    static final String TAG = "DoomLayout";

    static final String[][] BIG = {
        {"XXXX.", "X...X", "X...X", "X...X", "X...X", "XXXX."},
        {".XXX.", "X...X", "X...X", "X...X", "X...X", ".XXX."},
        {".XXX.", "X...X", "X...X", "X...X", "X...X", ".XXX."},
        {"X...X", "XX.XX", "X.X.X", "X...X", "X...X", "X...X"}};
    static final String[][] MED = {
        {"XXX..", "X..X.", "X..X.", "X..X.", "XXX.."},
        {".XX..", "X..X.", "X..X.", "X..X.", ".XX.."},
        {".XX..", "X..X.", "X..X.", "X..X.", ".XX.."},
        {"X...X", "XX.XX", "X.X.X", "X...X", "X...X"}};
    static final String[][] NARROW = {
        {"XXX.", "X..X", "X..X", "X..X", "XXX."},
        {".XX.", "X..X", "X..X", "X..X", ".XX."},
        {".XX.", "X..X", "X..X", "X..X", ".XX."},
        {"X..X", "XXXX", "X..X", "X..X", "X..X"}};

    static class App { String pkg, cls, label; boolean system; }
    static class Cell { int page, x, y; App app; }
    static class Plan { List<Cell> cells = new ArrayList<Cell>(); List<App> dock = new ArrayList<App>(); int cols, rows; }

    @Override public boolean onCreate() { return true; }

    @Override
    public ParcelFileDescriptor openFile(Uri uri, String mode) throws java.io.FileNotFoundException {
        try {
            int cols = 4, rows = 6;
            String g = Settings.Global.getString(getContext().getContentResolver(), "doom_grid");
            if (g != null && g.contains("x")) { cols = Integer.parseInt(g.split("x")[0]); rows = Integer.parseInt(g.split("x")[1]); }
            String xml = toXml(plan(getContext(), cols, rows));
            File f = new File(getContext().getCacheDir(), "layout.xml");
            FileOutputStream o = new FileOutputStream(f);
            o.write(xml.getBytes("UTF-8")); o.close();
            return ParcelFileDescriptor.open(f, ParcelFileDescriptor.MODE_READ_ONLY);
        } catch (Exception e) {
            Log.e(TAG, "layout failed", e);
            throw new java.io.FileNotFoundException(e.toString());
        }
    }

    static List<App> launchables(Context ctx) {
        PackageManager pm = ctx.getPackageManager();
        Intent main = new Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_LAUNCHER);
        List<App> out = new ArrayList<App>(); Set<String> seen = new HashSet<String>();
        for (ResolveInfo r : pm.queryIntentActivities(main, 0)) {
            String p = r.activityInfo.packageName;
            if (p.equals(ctx.getPackageName()) || !seen.add(p)) continue;
            App a = new App(); a.pkg = p; a.cls = r.activityInfo.name; a.label = String.valueOf(r.loadLabel(pm));
            a.system = (r.activityInfo.applicationInfo.flags & ApplicationInfo.FLAG_SYSTEM) != 0
                && (r.activityInfo.applicationInfo.flags & ApplicationInfo.FLAG_UPDATED_SYSTEM_APP) == 0;
            out.add(a);
        }
        Collections.sort(out, new Comparator<App>() {
            public int compare(App x, App y) {
                if (x.system != y.system) return x.system ? 1 : -1;   // your own apps first
                return x.label.compareToIgnoreCase(y.label);
            }
        });
        return out;
    }

    static App resolve(Context ctx, Intent i, List<App> all) {
        ResolveInfo r = ctx.getPackageManager().resolveActivity(i, PackageManager.MATCH_DEFAULT_ONLY);
        if (r == null || r.activityInfo == null) return null;
        for (App a : all) if (a.pkg.equals(r.activityInfo.packageName)) return a;
        return null;
    }

    /** Four pages, letters D, O, O, M. Row 0 stays free: the date/weather widget lives there. */
    static Plan plan(Context ctx, int cols, int rows) {
        Plan pl = new Plan(); pl.cols = cols; pl.rows = rows;
        List<App> all = launchables(ctx);
        Intent[] di = {
            new Intent(Intent.ACTION_DIAL),
            Intent.makeMainSelectorActivity(Intent.ACTION_MAIN, Intent.CATEGORY_APP_MESSAGING),
            new Intent(Intent.ACTION_VIEW, Uri.parse("https://example.com")),
            new Intent(MediaStore.ACTION_IMAGE_CAPTURE)};
        for (Intent i : di) {
            App a = resolve(ctx, i, all);
            if (a != null && !pl.dock.contains(a)) pl.dock.add(a);
        }
        all.removeAll(pl.dock);

        String[][] font = NARROW; int[] dim = {4, 5};
        String[][][] fonts = {BIG, MED, NARROW};
        for (String[][] f : fonts) {
            int w = f[0][0].length(), h = f[0].length, cnt = 0;
            for (String[] letter : f) for (String row : letter) for (char c : row.toCharArray()) if (c == 'X') cnt++;
            if (w <= cols && h <= rows - 1 && cnt <= all.size()) { font = f; dim = new int[]{w, h}; break; }
        }
        int ox = (cols - dim[0]) / 2, oy = 1 + (rows - 1 - dim[1]) / 2;
        int k = 0;
        for (int page = 0; page < 4; page++) {
            String[] letter = font[page];
            for (int y = 0; y < letter.length; y++)
                for (int x = 0; x < letter[y].length(); x++) {
                    if (letter[y].charAt(x) != 'X' || k >= all.size()) continue;
                    Cell c = new Cell(); c.page = page; c.x = x + ox; c.y = y + oy; c.app = all.get(k++);
                    pl.cells.add(c);
                }
        }
        return pl;
    }

    static String toXml(Plan pl) {
        StringBuilder sb = new StringBuilder("<?xml version=\"1.0\" encoding=\"utf-8\"?>\n<workspace>\n");
        for (Cell c : pl.cells)
            sb.append("<autoinstall container=\"desktop\" screen=\"").append(c.page)
              .append("\" x=\"").append(c.x).append("\" y=\"").append(c.y)
              .append("\" packageName=\"").append(c.app.pkg).append("\" className=\"").append(c.app.cls).append("\" />\n");
        for (int i = 0; i < pl.dock.size(); i++) {
            App a = pl.dock.get(i);
            sb.append("<autoinstall container=\"hotseat\" rank=\"").append(i)
              .append("\" packageName=\"").append(a.pkg).append("\" className=\"").append(a.cls).append("\" />\n");
        }
        sb.append("</workspace>\n");
        Log.i(TAG, "grid " + pl.cols + "x" + pl.rows + ", placed " + pl.cells.size() + " apps");
        return sb.toString();
    }

    @Override public Cursor query(Uri u, String[] p, String s, String[] a, String o) { return null; }
    @Override public String getType(Uri u) { return null; }
    @Override public Uri insert(Uri u, ContentValues v) { return null; }
    @Override public int delete(Uri u, String s, String[] a) { return 0; }
    @Override public int update(Uri u, ContentValues v, String s, String[] a) { return 0; }
}
