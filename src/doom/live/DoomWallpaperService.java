package doom.live;

import android.content.Context;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.opengl.GLES20;
import android.opengl.GLSurfaceView;
import android.opengl.GLUtils;
import android.os.Handler;
import android.os.Looper;
import android.os.SystemClock;
import android.util.Log;
import android.service.wallpaper.WallpaperService;
import android.view.SurfaceHolder;

import java.io.InputStream;
import java.nio.ByteBuffer;
import java.nio.ByteOrder;
import java.nio.FloatBuffer;

import javax.microedition.khronos.egl.EGLConfig;
import javax.microedition.khronos.opengles.GL10;

public class DoomWallpaperService extends WallpaperService {

    @Override
    public Engine onCreateEngine() {
        return new GLEngine();
    }

    static class WGL extends GLSurfaceView {
        static SurfaceHolder pending; // set before construction: GLSurfaceView calls getHolder() inside super()
        WGL(Context c, SurfaceHolder holder) { super(prep(c, holder)); }
        static Context prep(Context c, SurfaceHolder holder) { pending = holder; return c; }
        @Override public SurfaceHolder getHolder() { return pending; }
        void destroy() { super.onDetachedFromWindow(); }
    }

    class GLEngine extends Engine implements Runnable {

        WGL view;
        DoomRenderer renderer;
        final Handler handler = new Handler(Looper.getMainLooper());
        boolean visible;
        int ticks, lastFrames;

        // Tells Android 12+ to build the system (Material You) palette from Doom green, and that dark theme suits it.
        @Override
        public android.app.WallpaperColors onComputeColors() {
            android.graphics.Color p = android.graphics.Color.valueOf(0xFF8AAB36);
            android.graphics.Color s = android.graphics.Color.valueOf(0xFF3F5A14);
            android.graphics.Color t = android.graphics.Color.valueOf(0xFF1A2608);
            if (android.os.Build.VERSION.SDK_INT >= 31)
                return new android.app.WallpaperColors(p, s, t, android.app.WallpaperColors.HINT_SUPPORTS_DARK_THEME);
            return new android.app.WallpaperColors(p, s, t);
        }
        @Override public void run() {
            if (view != null) view.requestRender();
            // Watchdog: if ~2 s of requests produced no frame the GL thread is stuck (seen after rapid visibility flips): restart it.
            if (renderer != null && (++ticks % 48) == 0) {
                if (renderer.frames == lastFrames && visible && view != null) { view.onPause(); view.onResume(); }
                lastFrames = renderer.frames;
            }
            if (visible) handler.postDelayed(this, 42); // ~24 fps: slow effect, light on GPU and battery
        }

        @Override
        public void onCreate(SurfaceHolder holder) {
            super.onCreate(holder);
            view = new WGL(DoomWallpaperService.this, getSurfaceHolder());
            view.setEGLContextClientVersion(2);
            view.setPreserveEGLContextOnPause(true);
            renderer = new DoomRenderer(DoomWallpaperService.this);
            view.setRenderer(renderer);
            view.setRenderMode(GLSurfaceView.RENDERMODE_WHEN_DIRTY);
            notifyColorsChanged();
        }

        @Override
        public void onVisibilityChanged(boolean v) {
            super.onVisibilityChanged(v);
            visible = v;
            if (view == null) return;
            handler.removeCallbacks(this);
            if (v) handler.post(this);   // the GL view is never paused: pause/resume races could leave it frozen
        }

        @Override
        public void onDestroy() {
            super.onDestroy();
            visible = false;
            handler.removeCallbacks(this);
            if (view != null) { view.destroy(); view = null; }
        }
    }

    static class DoomRenderer implements GLSurfaceView.Renderer {
        volatile int frames;
        static final String VS =
            "attribute vec2 aPos;\n" +
            "uniform vec2 uScale;\nuniform vec2 uOff;\n" +
            "varying vec2 vUv;\n" +
            "void main(){\n" +
            "  vec2 uv = vec2(aPos.x*0.5+0.5, 1.0-(aPos.y*0.5+0.5));\n" +
            "  vUv = (uv-0.5)*uScale+0.5+uOff;\n" +
            "  gl_Position = vec4(aPos,0.0,1.0);\n" +
            "}\n";

        static final String FS =
            "#ifdef GL_FRAGMENT_PRECISION_HIGH\nprecision highp float;\n#else\nprecision mediump float;\n#endif\n" +
            "uniform sampler2D uTex;\n" +
            "uniform sampler2D uPlate;\n" +
            "uniform sampler2D uMask;\n" +
            "uniform float uTime;\n" +
            "varying vec2 vUv;\n" +
            "const vec2 C0 = vec2(0.56519, 0.44455);\n" +   // center of the A ring (texture uv)
            "const vec2 PX = vec2(1080.0, 2424.0);\n" +
            "const float RIN = 369.6;\n" +
            "const float ROUT = 453.6;\n" +
            "float hsh(float n){ return fract(sin(n*127.1)*43758.5453); }\n" +
            "float vis(float a){\n" +
            "  float l = a - 150.0; float r = mod(a - 305.0 + 360.0, 360.0);\n" +
            "  float vl = smoothstep(0.0,14.0,l) * (1.0 - smoothstep(86.0,100.0,l));\n" +
            "  float vr = smoothstep(0.0,14.0,r) * (1.0 - smoothstep(109.0,123.0,r));\n" +
            "  return max(vl, vr);\n" +
            "}\n" +
            "float track(float rr, float ang, float seed, float cnt){\n" +
            "  float sg = ang / 6.2831853 * cnt; float k = floor(sg); float fr = fract(sg);\n" +
            "  float len = 0.28 + 0.55*hsh(k*1.7+seed);\n" +
            "  float on = smoothstep(0.0,0.05,fr) * (1.0 - smoothstep(len-0.05,len,fr));\n" +
            "  return on * (0.45 + 0.55*hsh(k*3.1+seed+5.0));\n" +
            "}\n" +
            "void main(){\n" +
            "  vec3 col;\n" +
            "  vec2 pq = vUv * PX;\n" +
            "  if (pq.x < 720.0 && pq.y > 1000.0 && pq.y < 1900.0) {\n" +
            "    vec2 an = vec2(690.0, 1120.0); vec2 vv = pq - an; float ln = length(vv);\n" +
            "    float fw = smoothstep(40.0, 650.0, 700.0 - pq.x);\n" +
            "    float gu = 0.5 + 0.5 * sin(uTime * 0.8 - 0.4); gu = gu * gu * (3.0 - 2.0 * gu);\n" +
            "    float th = fw * (0.10 + 0.55 * gu + 0.06 * sin(uTime * 1.7 + ln * 0.012)) + fw * fw * 0.05 * sin(ln * 0.02 - uTime * 3.0);\n" +
            "    float cs = cos(-th); float sn = sin(-th);\n" +
            "    vec2 qq = an + vec2(cs * vv.x - sn * vv.y, sn * vv.x + cs * vv.y);\n" +
            "    qq.y += fw * 8.0 * sin(ln * 0.02 - uTime * 3.0);\n" +
            "    float mq = texture2D(uMask, qq / PX).r;\n" +
            "    vec3 cq = texture2D(uTex, qq / PX).rgb;\n" +
            "    vec3 bgp = texture2D(uPlate, vUv).rgb;\n" +
            "    col = mix(bgp, cq, mq);\n" +
            "  } else {\n" +
            "    col = texture2D(uTex, vUv).rgb;\n" +
            "  }\n" +
            "  float lum = dot(col, vec3(0.299,0.587,0.114));\n" +
            "  vec2 p = (vUv - C0) * PX;\n" +
            "  float r = length(p);\n" +
            "  if (r < ROUT + 16.0) {\n" +
            "    // slow breathing of the green glass inside the ring\n" +
            "    float breathe = 0.5 + 0.5*sin(uTime*0.7) ;\n" +
            "    float inner = 1.0 - smoothstep(RIN-6.0, RIN+10.0, r);\n" +
            "    col += col * inner * smoothstep(0.25,0.7,lum) * breathe * 0.12;\n" +
            "    // engraved ring segments that revolve, passing behind the A and the cape\n" +
            "    float deg = mod(degrees(atan(p.y, p.x)) + 360.0, 360.0);\n" +
            "    float v = vis(deg);\n" +
            "    if (v > 0.0) {\n" +
            "      float aR = radians(deg) - uTime*0.16;\n" +
            "      aR = aR - 6.2831853*floor(aR/6.2831853);\n" +
            "      float t1 = (1.0 - smoothstep(1.2,3.2,abs(r-396.0))) * track(r, aR, 0.0, 30.0);\n" +
            "      float aR2 = radians(deg) + uTime*0.10;\n" +
            "      aR2 = aR2 - 6.2831853*floor(aR2/6.2831853);\n" +
            "      float t2 = (1.0 - smoothstep(1.2,3.2,abs(r-432.0))) * track(r, aR2, 7.0, 24.0);\n" +
            "      col += vec3(0.55,0.85,0.18) * (t1 + 0.8*t2) * v * 0.55;\n" +
            "    }\n" +
            "    // rotating glint that sweeps around the ring\n" +
            "    float m = smoothstep(RIN-14.0, RIN+6.0, r) * (1.0 - smoothstep(ROUT-6.0, ROUT+14.0, r));\n" +
            "    if (m > 0.0) {\n" +
            "      float ang = atan(p.y, p.x) - uTime*0.60;\n" +
            "      float g = pow(max(cos(ang),0.0), 22.0) + 0.45*pow(max(cos(ang+3.14159),0.0), 22.0);\n" +
            "      col += vec3(0.50,0.78,0.16) * g * m * smoothstep(0.035,0.085,lum) * (0.12 + lum*2.4);\n" +
            "    }\n" +
            "  }\n" +
            "  gl_FragColor = vec4(col, 1.0);\n" +
            "}\n";

        final Context ctx;
        int prog, tex, texPlate, texMask;
        int uTime, uScale, uOff;
        FloatBuffer quad;
        long start = SystemClock.uptimeMillis();
        float sx = 1f, sy = 1f, ox = 0f, oy = 0f;
        static final float IMG_ASPECT = 1080f / 2424f;

        DoomRenderer(Context c) {
            ctx = c;
            float[] v = {-1,-1, 1,-1, -1,1, 1,1};
            quad = ByteBuffer.allocateDirect(v.length*4).order(ByteOrder.nativeOrder()).asFloatBuffer();
            quad.put(v).position(0);
        }

        int compile(int type, String src) {
            int s = GLES20.glCreateShader(type);
            GLES20.glShaderSource(s, src);
            GLES20.glCompileShader(s);
            int[] st = new int[1];
            GLES20.glGetShaderiv(s, GLES20.GL_COMPILE_STATUS, st, 0);
            if (st[0] == 0) Log.e("DoomLive", "shader compile failed: " + GLES20.glGetShaderInfoLog(s));
            return s;
        }

        @Override
        public void onSurfaceCreated(GL10 gl, EGLConfig config) {
            int vs = compile(GLES20.GL_VERTEX_SHADER, VS);
            int fs = compile(GLES20.GL_FRAGMENT_SHADER, FS);
            prog = GLES20.glCreateProgram();
            GLES20.glAttachShader(prog, vs);
            GLES20.glAttachShader(prog, fs);
            GLES20.glBindAttribLocation(prog, 0, "aPos");
            GLES20.glLinkProgram(prog);
            uTime = GLES20.glGetUniformLocation(prog, "uTime");
            uScale = GLES20.glGetUniformLocation(prog, "uScale");
            uOff = GLES20.glGetUniformLocation(prog, "uOff");

            tex = load("doom.jpg");
            texPlate = load("plate.jpg");
            texMask = load("cmask.jpg");
            GLES20.glUseProgram(prog);
            GLES20.glUniform1i(GLES20.glGetUniformLocation(prog, "uTex"), 0);
            GLES20.glUniform1i(GLES20.glGetUniformLocation(prog, "uPlate"), 1);
            GLES20.glUniform1i(GLES20.glGetUniformLocation(prog, "uMask"), 2);
        }

        int load(String name) {
            int[] t = new int[1];
            GLES20.glGenTextures(1, t, 0);
            try {
                InputStream is = ctx.getAssets().open(name);
                BitmapFactory.Options o = new BitmapFactory.Options();
                o.inScaled = false;
                Bitmap b = BitmapFactory.decodeStream(is, null, o);
                is.close();
                GLES20.glBindTexture(GLES20.GL_TEXTURE_2D, t[0]);
                GLES20.glTexParameteri(GLES20.GL_TEXTURE_2D, GLES20.GL_TEXTURE_MIN_FILTER, GLES20.GL_LINEAR);
                GLES20.glTexParameteri(GLES20.GL_TEXTURE_2D, GLES20.GL_TEXTURE_MAG_FILTER, GLES20.GL_LINEAR);
                GLES20.glTexParameteri(GLES20.GL_TEXTURE_2D, GLES20.GL_TEXTURE_WRAP_S, GLES20.GL_CLAMP_TO_EDGE);
                GLES20.glTexParameteri(GLES20.GL_TEXTURE_2D, GLES20.GL_TEXTURE_WRAP_T, GLES20.GL_CLAMP_TO_EDGE);
                GLUtils.texImage2D(GLES20.GL_TEXTURE_2D, 0, b, 0);
                b.recycle();
            } catch (Exception e) {
                throw new RuntimeException(e);
            }
            return t[0];
        }

        @Override
        public void onSurfaceChanged(GL10 gl, int w, int h) {
            GLES20.glViewport(0, 0, w, h);
            float aS = (float) w / h;
            if (aS < IMG_ASPECT) { sx = aS / IMG_ASPECT; sy = 1f; }
            else { sx = 1f; sy = IMG_ASPECT / aS; }
            // wide screens (landscape / tablets / foldables): keep the ring and Doom's face in view
            ox = 0f; oy = 0f;
            if (sy < 1f) oy = Math.max(sy / 2f, Math.min(1f - sy / 2f, 0.46f)) - 0.5f;
        }

        @Override
        public void onDrawFrame(GL10 gl) {
            frames++;
            GLES20.glClearColor(0, 0, 0, 1);
            GLES20.glClear(GLES20.GL_COLOR_BUFFER_BIT);
            GLES20.glUseProgram(prog);
            GLES20.glActiveTexture(GLES20.GL_TEXTURE0);
            GLES20.glBindTexture(GLES20.GL_TEXTURE_2D, tex);
            GLES20.glActiveTexture(GLES20.GL_TEXTURE1);
            GLES20.glBindTexture(GLES20.GL_TEXTURE_2D, texPlate);
            GLES20.glActiveTexture(GLES20.GL_TEXTURE2);
            GLES20.glBindTexture(GLES20.GL_TEXTURE_2D, texMask);
            GLES20.glActiveTexture(GLES20.GL_TEXTURE0);
            GLES20.glUniform1f(uTime, (SystemClock.uptimeMillis() - start) / 1000f);
            GLES20.glUniform2f(uScale, sx, sy);
            GLES20.glUniform2f(uOff, ox, oy);
            GLES20.glEnableVertexAttribArray(0);
            GLES20.glVertexAttribPointer(0, 2, GLES20.GL_FLOAT, false, 0, quad);
            GLES20.glDrawArrays(GLES20.GL_TRIANGLE_STRIP, 0, 4);
        }
    }
}
