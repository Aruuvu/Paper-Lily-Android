package com.kiki.pad;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.graphics.drawable.ColorDrawable;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.os.SystemClock;
import android.view.Gravity;
import android.view.KeyEvent;
import android.view.MotionEvent;
import android.view.View;
import android.widget.FrameLayout;
import android.widget.ImageView;
import com.godot.game.GodotApp;
import java.io.InputStream;
import java.util.ArrayList;
import java.util.List;

public class OverlayAct extends GodotApp {
    // VND_ONSControls (Pocket Mirror/OMORI) exact layout incl. PIXI container 0.8 scale, red theme.
    // buttonsScale=120, buttonsOpacity=80, safeArea=100, LB/RB hidden (not created).
    private static final float SCALE = 1.2f;    // buttonsScale 120%
    private static final float OPACITY = 0.8f;  // buttonsOpacity 80%
    // vh(p) = screenHeight * p, as in VND canvas.vh()
    private static float vh(int H, float p) { return H * p; }
    // VND toSafeArea(): sx=vh(0.032), sy=vh(0.024), n=safeArea=1.0
    // safeX = 10*sx*|n-1| + sx + elementWidth/2 ; clamp center into screen.
    private static int safeCenterX(int W, int H, float cx, float elemW) {
        float safeX = vh(H, 0.032f) + elemW / 2f;
        return Math.round(Math.max(safeX, Math.min(W - safeX, cx)));
    }
    private static int safeCenterY(int W, int H, float cy, float elemH) {
        float safeY = vh(H, 0.024f) + elemH / 2f;
        return Math.round(Math.max(safeY, Math.min(H - safeY, cy)));
    }
    private final List<View> controls = new ArrayList<View>();
    private boolean shown = true;
    private int dpadKey = 0;
    private ImageView dpadView;
    private Bitmap dpadBase, dpadUp, dpadDown, dpadLeft, dpadRight;
    private boolean padBuilt = false;
    private int skipTaps = 0;
    // v2.5 pad timing: NEVER during dev/GALAT logos. Measured cold
    // boot (Aru video): loading spinner to ~11.5s, then dev logo
    // 4s + GALAT logo 4s (SimpleScreen WaitTime=4), title ~19.5s.
    // Old fixed 19s timer landed INSIDE the GALAT logo. No scene
    // signal reaches Java (GodotHost callbacks fire at engine
    // setup/main-loop start, before pack loading), so: conservative
    // fallback + skip-aware rescheduling that only moves earlier.
    private static final long PAD_FALLBACK_MS = 21000; // 11.5+4+4+1.5 margin
    private static final long SKIP_COUNT_AFTER_MS = 12000; // ignore loading taps
    private static final long AFTER_FIRST_SKIP_MS = 4900; // GALAT 4s + 0.9
    private static final long AFTER_SECOND_SKIP_MS = 900; // title transition
    private long bootStartMs = 0;
    private long padDeadlineMs = 0;
    private final Runnable padRunnable = new Runnable() {
        public void run() { buildOverlay(); }
    };

    // Move the pad earlier only; never push it past the fallback.
    private void schedulePadEarlier(long delayMs) {
        long candidate = SystemClock.uptimeMillis() + delayMs;
        if (padBuilt || candidate >= padDeadlineMs) return;
        padDeadlineMs = candidate;
        View decor = getWindow().getDecorView();
        decor.removeCallbacks(padRunnable);
        decor.postDelayed(padRunnable, delayMs);
    }

    public void onCreate(Bundle b) {
        // Black window/theme background: kill white top bar / startup flash
        try {
            getWindow().setBackgroundDrawable(new ColorDrawable(0xFF000000));
            getWindow().setStatusBarColor(0xFF000000);
            getWindow().setNavigationBarColor(0xFF000000);
            getWindow().addFlags(1024); // FLAG_FULLSCREEN
            getWindow().getDecorView().setBackgroundColor(0xFF000000);
        } catch (Exception e) {}
        super.onCreate(b);
        try {
            getWindow().setBackgroundDrawable(new ColorDrawable(0xFF000000));
            getWindow().setStatusBarColor(0xFF000000);
            getWindow().setNavigationBarColor(0xFF000000);
            getWindow().getDecorView().setBackgroundColor(0xFF000000);
        } catch (Exception e) {}
        // Pad appears after dev + GALAT logos; skip taps bring it
        // in earlier (see dispatchTouchEvent), never during a logo.
        bootStartMs = SystemClock.uptimeMillis();
        padDeadlineMs = bootStartMs + PAD_FALLBACK_MS;
        getWindow().getDecorView().postDelayed(padRunnable, PAD_FALLBACK_MS);
    }

    // Tap-to-skip during boot logos, at Activity level: NO fullscreen
    // overlay view (v1.7 suspect). Each tap sends Z (input_action),
    // which SimpleScreen treats as skip; logos are 4s each.
    // Only taps after the loading window count as logo skips, so
    // tapping the loading spinner cannot pull the pad into a logo:
    // 1 counted tap = dev skipped, GALAT runs its 4s, pad at +4.9s;
    // 2 counted taps = both skipped, pad at +0.9s (title transition).
    // Once the pad exists, touches pass through untouched.
    public boolean dispatchTouchEvent(MotionEvent e) {
        if (!padBuilt && e.getAction() == MotionEvent.ACTION_DOWN) {
            sendKey(KeyEvent.ACTION_DOWN, KeyEvent.KEYCODE_Z);
            sendKey(KeyEvent.ACTION_UP, KeyEvent.KEYCODE_Z);
            long elapsed = SystemClock.uptimeMillis() - bootStartMs;
            if (elapsed >= SKIP_COUNT_AFTER_MS) {
                skipTaps++;
                if (skipTaps == 1) schedulePadEarlier(AFTER_FIRST_SKIP_MS);
                else if (skipTaps >= 2) schedulePadEarlier(AFTER_SECOND_SKIP_MS);
            }
            return true;
        }
        if (!padBuilt) return true; // swallow logo-period touches
        return super.dispatchTouchEvent(e);
    }

    // v2.5: kill Android touch feedback (ripple/pressed state/haptic)
    // so only VND press animation shows, like Pocket Mirror canvas.
    // NOTE: the white dot in screen recordings is Android system
    // "Show taps" (developer option), drawn by the OS above every
    // app -- identical in Pocket Mirror video; no app can remove it.
    private static void noTouchFx(View v) {
        v.setBackground(null);
        v.setClickable(false);
        v.setFocusable(false);
        v.setHapticFeedbackEnabled(false);
        v.setSoundEffectsEnabled(false);
    }

    private Bitmap bmp(String name) {
        try {
            InputStream in = getAssets().open("gamepad_red/" + name);
            Bitmap bm = BitmapFactory.decodeStream(in);
            in.close();
            return bm;
        } catch (Exception e) { return null; }
    }

    private void sendKey(int action, int code) {
        dispatchKeyEvent(new KeyEvent(action, code));
    }

    // Hold-to-repeat (v27 staged): OMORI/RPGM repeats confirm and
    // direction while held (dialogue fast-advance, menu scroll).
    // Our overlay sent one ACTION_DOWN only, so holding A/dpad in
    // Paper Lily did nothing extra. Repeat A + dpad only: B repeat
    // could toggle the menu, X is run (held state), Y is special.
    // Timing mirrors RPGM Input repeat: 400ms delay, 100ms interval.
    private final Handler repeatHandler = new Handler(Looper.getMainLooper());
    private Runnable repeatRunnable = null;
    private int repeatKey = 0;
    private int repeatCount = 0;
    private long repeatDownTime = 0;
    private void startRepeat(final int key) {
        stopRepeat();
        boolean isDpad = key >= KeyEvent.KEYCODE_DPAD_UP
            && key <= KeyEvent.KEYCODE_DPAD_RIGHT;
        if (key != KeyEvent.KEYCODE_Z && !isDpad) return;
        repeatKey = key; repeatCount = 0;
        repeatDownTime = SystemClock.uptimeMillis();
        repeatRunnable = new Runnable() {
            public void run() {
                if (repeatKey != key) return;
                repeatCount++;
                dispatchKeyEvent(new KeyEvent(repeatDownTime,
                    SystemClock.uptimeMillis(), KeyEvent.ACTION_DOWN,
                    key, repeatCount));
                repeatHandler.postDelayed(this, 100);
            }
        };
        repeatHandler.postDelayed(repeatRunnable, 400);
    }
    private void stopRepeat() {
        if (repeatRunnable != null) repeatHandler.removeCallbacks(repeatRunnable);
        repeatRunnable = null; repeatKey = 0; repeatCount = 0;
    }

    private ImageView button(FrameLayout root, String img, final int key,
                             int x, int y, int w, int h) {
        ImageView v = new ImageView(this);
        v.setImageBitmap(bmp(img));
        v.setScaleType(ImageView.ScaleType.FIT_CENTER);
        v.setAlpha(OPACITY);
        noTouchFx(v);
        FrameLayout.LayoutParams lp = new FrameLayout.LayoutParams(w, h);
        lp.gravity = Gravity.LEFT | Gravity.TOP;
        lp.leftMargin = x; lp.topMargin = y;
        v.setOnTouchListener(new View.OnTouchListener() {
            public boolean onTouch(View view, MotionEvent e) {
                int a = e.getAction();
                if (a == MotionEvent.ACTION_DOWN) {
                    view.setAlpha(OPACITY / 1.5f); // VND pressAnimation
                    sendKey(KeyEvent.ACTION_DOWN, key);
                    startRepeat(key);
                } else if (a == MotionEvent.ACTION_UP || a == MotionEvent.ACTION_CANCEL) {
                    stopRepeat();
                    view.setAlpha(OPACITY);
                    sendKey(KeyEvent.ACTION_UP, key);
                }
                return true;
            }
        });
        root.addView(v, lp);
        controls.add(v);
        return v;
    }

    private void buildOverlay() {
        if (padBuilt) return;
        View decor = getWindow().getDecorView();
        int W = decor.getWidth(), H = decor.getHeight();
        if (W == 0 || H == 0) { decor.post(new Runnable(){public void run(){buildOverlay();}}); return; }
        padBuilt = true;
        final FrameLayout root = new FrameLayout(this);
        decor.post(new Runnable(){public void run(){}});
        ((android.view.ViewGroup) decor).addView(root,
            new FrameLayout.LayoutParams(-1, -1));

        // VND sizes: buttonsSize=vh(0.18)*scale, dPadSize=vh(0.36)*scale
        int btn = Math.round(vh(H, 0.18f) * SCALE);
        int dpad = Math.round(vh(H, 0.36f) * SCALE);
        // VND dpad default center (dPadSize/2, H-dPadSize/2), then toSafeArea
        int dpadCx = safeCenterX(W, H, dpad / 2f, dpad);
        int dpadCy = safeCenterY(W, H, H - dpad / 2f, dpad);
        int dpadX = dpadCx - dpad / 2, dpadY = dpadCy - dpad / 2;
        // D-pad with direction detection + pressed sprites
        dpadBase = bmp("dpad.png"); dpadUp = bmp("dpad_up.png");
        dpadDown = bmp("dpad_down.png"); dpadLeft = bmp("dpad_left.png");
        dpadRight = bmp("dpad_right.png");
        dpadView = new ImageView(this);
        dpadView.setImageBitmap(dpadBase);
        dpadView.setScaleType(ImageView.ScaleType.FIT_CENTER);
        dpadView.setAlpha(OPACITY);
        noTouchFx(dpadView);
        FrameLayout.LayoutParams dlp = new FrameLayout.LayoutParams(dpad, dpad);
        dlp.gravity = Gravity.LEFT | Gravity.TOP;
        dlp.leftMargin = dpadX; dlp.topMargin = dpadY;
        final int ds = dpad;
        dpadView.setOnTouchListener(new View.OnTouchListener() {
            public boolean onTouch(View view, MotionEvent e) {
                int a = e.getAction();
                if (a == MotionEvent.ACTION_UP || a == MotionEvent.ACTION_CANCEL) {
                    stopRepeat();
                    if (dpadKey != 0) sendKey(KeyEvent.ACTION_UP, dpadKey);
                    dpadKey = 0;
                    dpadView.setImageBitmap(dpadBase);
                    return true;
                }
                if (a == MotionEvent.ACTION_DOWN || a == MotionEvent.ACTION_MOVE) {
                    float dx = e.getX() - ds / 2f, dy = e.getY() - ds / 2f;
                    // VND container.down(): threshold = width/5, y checked
                    // first, x second so diagonals resolve to horizontal.
                    float threshold = ds / 5f;
                    int key = 0; String img = null;
                    if (dy < -threshold) { key = KeyEvent.KEYCODE_DPAD_UP; img = "dpad_up.png"; }
                    else if (dy > threshold) { key = KeyEvent.KEYCODE_DPAD_DOWN; img = "dpad_down.png"; }
                    if (dx < -threshold) { key = KeyEvent.KEYCODE_DPAD_LEFT; img = "dpad_left.png"; }
                    else if (dx > threshold) { key = KeyEvent.KEYCODE_DPAD_RIGHT; img = "dpad_right.png"; }
                    if (key != 0 && key != dpadKey) {
                        if (dpadKey != 0) sendKey(KeyEvent.ACTION_UP, dpadKey);
                        dpadKey = key;
                        sendKey(KeyEvent.ACTION_DOWN, key);
                        startRepeat(key);
                        dpadView.setImageBitmap(
                            key == KeyEvent.KEYCODE_DPAD_UP ? dpadUp :
                            key == KeyEvent.KEYCODE_DPAD_DOWN ? dpadDown :
                            key == KeyEvent.KEYCODE_DPAD_LEFT ? dpadLeft : dpadRight);
                    }
                    // VND dpad: texture swap only, alpha stays OPACITY
                    return true;
                }
                return true;
            }
        });
        root.addView(dpadView, dlp);
        controls.add(dpadView);
        // VND A/B/X/Y: nominal btn, offsets +/-(btn/2+btn/4)=0.75*btn,
        // then container.width=container.height=2*btn. In PIXI that
        // setter SCALES the whole container: natural extent is
        // 2*(0.75*btn+btn/2)=2.5*btn, so scale=2/2.5=0.8. Effective
        // visual button=0.8*btn, offset=0.6*btn, diamond extent
        // exactly 2*btn = dpad size -- that is why Pocket Mirror is
        // balanced (measured 2048x921 shot: dpad 383px y508-890,
        // diamond 388px y504-891, side insets 37/37px). v2.2 omitted
        // the 0.8 container scale, so its diamond was 1.25x too big
        // and cropped at right/bottom. Clamp still uses container
        // size 2*btn, default center (W-btn, H-btn), as in VND.
        int btnVis = Math.round(btn * 0.8f);
        int off = Math.round(btn * 0.6f);
        int cx = safeCenterX(W, H, W - btn, btn * 2f);
        int cy = safeCenterY(W, H, H - btn, btn * 2f);
        button(root, "y_button.png", KeyEvent.KEYCODE_C, cx - btnVis/2, cy - off - btnVis/2, btnVis, btnVis);
        button(root, "x_button.png", KeyEvent.KEYCODE_SHIFT_LEFT, cx - off - btnVis/2, cy - btnVis/2, btnVis, btnVis);
        button(root, "b_button.png", KeyEvent.KEYCODE_X, cx + off - btnVis/2, cy - btnVis/2, btnVis, btnVis);
        button(root, "a_button.png", KeyEvent.KEYCODE_Z, cx - btnVis/2, cy + off - btnVis/2, btnVis, btnVis);
        // VND show button: additonalSize=vh(0.06)*scale, alpha opacity/2,
        // default center (W-eye/2, H-eye/2) bottom-right, then toSafeArea
        int eye = Math.round(vh(H, 0.06f) * SCALE);
        ImageView eyeV = new ImageView(this);
        eyeV.setImageBitmap(bmp("show_button.png"));
        eyeV.setScaleType(ImageView.ScaleType.FIT_CENTER);
        eyeV.setAlpha(OPACITY / 2f);
        noTouchFx(eyeV);
        FrameLayout.LayoutParams elp = new FrameLayout.LayoutParams(eye, eye);
        elp.gravity = Gravity.LEFT | Gravity.TOP;
        elp.leftMargin = safeCenterX(W, H, W - eye / 2f, eye) - eye / 2;
        elp.topMargin = safeCenterY(W, H, H - eye / 2f, eye) - eye / 2;
        eyeV.setOnTouchListener(new View.OnTouchListener() {
            public boolean onTouch(View view, MotionEvent e) {
                if (e.getAction() == MotionEvent.ACTION_DOWN) {
                    shown = !shown;
                    for (View c : controls) c.setVisibility(shown ? View.VISIBLE : View.GONE);
                }
                return true;
            }
        });
        root.addView(eyeV, elp);
    }
}
