package doom.live;

import android.app.Activity;
import android.app.WallpaperManager;
import android.content.ActivityNotFoundException;
import android.content.ComponentName;
import android.content.Intent;
import android.graphics.Color;
import android.graphics.Typeface;
import android.graphics.drawable.GradientDrawable;
import android.os.Bundle;
import android.provider.Settings;
import android.util.TypedValue;
import android.view.Gravity;
import android.view.View;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;

/** Setup screen: one tap to apply the live wallpaper, plus the steps Android only lets the user do. */
public class DoomSetupActivity extends Activity {
    static final int BG = 0xFF07090A, GREEN = 0xFF8AAB36, DIM = 0xFF9BB07E, CARD = 0xFF0D1209;
    TextView status;

    int dp(float v) { return (int) (v * getResources().getDisplayMetrics().density + 0.5f); }

    TextView text(String s, float sp, int color, boolean bold) {
        TextView t = new TextView(this);
        t.setText(s); t.setTextSize(TypedValue.COMPLEX_UNIT_SP, sp); t.setTextColor(color);
        if (bold) t.setTypeface(Typeface.DEFAULT_BOLD);
        t.setLineSpacing(0, 1.15f);
        return t;
    }

    Button button(String s, boolean primary, View.OnClickListener l) {
        Button b = new Button(this);
        b.setText(s); b.setAllCaps(false); b.setTextSize(TypedValue.COMPLEX_UNIT_SP, 16);
        b.setTextColor(primary ? 0xFF07090A : GREEN);
        GradientDrawable g = new GradientDrawable();
        g.setCornerRadius(dp(14)); g.setColor(primary ? GREEN : 0x00000000); g.setStroke(dp(1.5f), GREEN);
        b.setBackground(g); b.setOnClickListener(l); b.setMinHeight(dp(52));
        return b;
    }

    LinearLayout.LayoutParams lp(int top) {
        LinearLayout.LayoutParams p = new LinearLayout.LayoutParams(-1, -2);
        p.topMargin = dp(top); return p;
    }

    @Override
    protected void onCreate(Bundle b) {
        super.onCreate(b);
        getWindow().setStatusBarColor(BG);
        getWindow().setNavigationBarColor(BG);

        ScrollView sv = new ScrollView(this);
        sv.setBackgroundColor(BG); sv.setFillViewport(true);
        LinearLayout outer = new LinearLayout(this);
        outer.setOrientation(LinearLayout.VERTICAL); outer.setGravity(Gravity.CENTER_HORIZONTAL);
        outer.setPadding(dp(20), dp(28), dp(20), dp(28));

        // content column: full width on phones, capped width on tablets / foldables / landscape
        int sw = getResources().getDisplayMetrics().widthPixels - dp(40);
        LinearLayout col = new LinearLayout(this);
        col.setOrientation(LinearLayout.VERTICAL);
        outer.addView(col, new LinearLayout.LayoutParams(Math.min(sw, dp(520)), -2));

        TextView title = text("DOOMSDAY", 34, GREEN, true);
        title.setLetterSpacing(0.18f);
        col.addView(title, lp(0));
        col.addView(text("Live wallpaper and Doom-green system look", 15, DIM, false), lp(4));

        status = text("", 14, GREEN, true);
        status.setPadding(dp(14), dp(12), dp(14), dp(12));
        GradientDrawable cg = new GradientDrawable();
        cg.setCornerRadius(dp(12)); cg.setColor(CARD); cg.setStroke(dp(1), 0xFF1E2A12);
        status.setBackground(cg);
        col.addView(status, lp(22));

        col.addView(text("Step 1", 13, DIM, true), lp(26));
        col.addView(button("Apply live wallpaper", true, new View.OnClickListener() {
            public void onClick(View v) { applyWallpaper(); }
        }), lp(6));
        col.addView(text("Revolving Avengers ring, drifting fog, wind-blown embers and a flying cloak. "
            + "Choose \"Home and lock screen\" when Android asks.", 13, DIM, false), lp(8));

        col.addView(text("Step 2: dark theme and green icons", 13, DIM, true), lp(26));
        col.addView(button("Set up automatically", false, new View.OnClickListener() {
            public void onClick(View v) { autoSetup(); }
        }), lp(6));
        col.addView(text("Android does not let an app change these directly, so a small setup helper (an accessibility service) "
            + "taps the Settings screens for you: dark theme on, Wallpaper & style > Icons > Minimal. "
            + "It acts only while you run this, never reads or sends your data, and this app has no internet permission. "
            + "First time: tap the button, switch on \"Doomsday setup helper\" in Accessibility, come back and tap again. "
            + "On Android 13+, if the switch is greyed out, open App info > \u22ee > Allow restricted settings first.", 12, DIM, false), lp(8));

        col.addView(text("Manual alternative", 13, DIM, true), lp(26));
        col.addView(text("• Settings > Display > Dark theme.\n"
            + "• Long-press the home screen > Wallpaper & style > Icons > Minimal.\n"
            + "• Wallpaper & style > Colors > Wallpaper colors > pick the green swatch.", 14, 0xFFCFE3B0, false), lp(6));

        col.addView(text("The DOOM letter layout of the home screen needs a computer: see the README (doomsday_setup script).", 12, DIM, false), lp(26));

        sv.addView(outer, new ScrollView.LayoutParams(-1, -2));
        setContentView(sv);

        String task = getIntent().getStringExtra("run");
        if (task != null && DoomHelperService.inst != null) DoomHelperService.inst.run(task);

        // First launch: go straight to the wallpaper preview so the user only has to tap "Set wallpaper".
        android.content.SharedPreferences sp = getSharedPreferences("doom", MODE_PRIVATE);
        if (!sp.getBoolean("auto", false)) {
            sp.edit().putBoolean("auto", true).apply();
            sv.post(new Runnable() { public void run() { if (!isActive()) applyWallpaper(); } });
        }
    }

    boolean isActive() {
        try {
            android.app.WallpaperInfo i = WallpaperManager.getInstance(this).getWallpaperInfo();
            return i != null && getPackageName().equals(i.getPackageName());
        } catch (Exception e) { return false; }
    }

    @Override protected void onNewIntent(Intent i) {
        super.onNewIntent(i);
        String task = i.getStringExtra("run");
        if (task != null && DoomHelperService.inst != null) DoomHelperService.inst.run(task);
    }

    @Override protected void onResume() { super.onResume(); refresh(); }

    void refresh() {
        boolean on = false;
        try {
            android.app.WallpaperInfo i = WallpaperManager.getInstance(this).getWallpaperInfo();
            on = i != null && getPackageName().equals(i.getPackageName());
        } catch (Exception ignored) { }
        status.setText(on ? "Wallpaper is active" : "Wallpaper is not applied yet");
        status.setTextColor(on ? GREEN : 0xFFE0B040);
    }

    void applyWallpaper() {
        try {
            Intent i = new Intent(WallpaperManager.ACTION_CHANGE_LIVE_WALLPAPER);
            i.putExtra(WallpaperManager.EXTRA_LIVE_WALLPAPER_COMPONENT,
                new ComponentName(this, DoomWallpaperService.class));
            startActivity(i);
        } catch (ActivityNotFoundException e) {
            open(WallpaperManager.ACTION_LIVE_WALLPAPER_CHOOSER);
        }
    }

    void autoSetup() {
        if (DoomHelperService.inst == null) {
            android.widget.Toast.makeText(this, "Switch on \"Doomsday setup helper\", then come back and tap again", android.widget.Toast.LENGTH_LONG).show();
            open(Settings.ACTION_ACCESSIBILITY_SETTINGS);
        } else {
            DoomHelperService.inst.run("dark icons");
        }
    }

    void open(String action) {
        try { startActivity(new Intent(action)); }
        catch (ActivityNotFoundException e) { startActivity(new Intent(Settings.ACTION_SETTINGS)); }
    }
}
