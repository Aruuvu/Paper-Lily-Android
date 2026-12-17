package com.kiki.pad;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.graphics.drawable.ColorDrawable;
import android.os.Bundle;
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
    private boolean padBuilt = false;
    private int skipTaps = 0;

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
        // Pad appears after dev + GALAT logos (loading + 4s + 4s);
        // two skip taps bring it in early (see dispatchTouchEvent).
        getWindow().getDecorView().postDelayed(new Runnable() {
            public void run() { buildOverlay(); }
        }, 19000);
    }

    // Tap-to-skip during boot logos, at Activity level: NO fullscreen
    // overlay view (v1.7 suspect). Each tap sends Z (input_action),
    // which SimpleScreen treats as skip; logos are 4s each.
    // After two taps both logos are skipped, so build the pad soon.
    // Once the pad exists, touches pass through untouched.
    public boolean dispatchTouchEvent(MotionEvent e) {
        if (!padBuilt && e.getAction() == MotionEvent.ACTION_DOWN) {
            sendKey(KeyEvent.ACTION_DOWN, KeyEvent.KEYCODE_Z);
            sendKey(KeyEvent.ACTION_UP, KeyEvent.KEYCODE_Z);
            skipTaps++;
            if (skipTaps >= 2) {
                getWindow().getDecorView().postDelayed(new Runnable() {
                    public void run() { buildOverlay(); }
                }, 900);
            }
            return true;
        }
        if (!padBuilt) return true; // swallow logo-period touches
        return super.dispatchTouchEvent(e);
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

    private ImageView button(FrameLayout root, String img, final int key,
                             int x, int y, int w, int h) {
        ImageView v = new ImageView(this);
        v.setImageBitmap(bmp(img));
        v.setScaleType(ImageView.ScaleType.FIT_CENTER);
        v.setAlpha(OPACITY);
        FrameLayout.LayoutParams lp = new FrameLayout.LayoutParams(w, h);
        lp.gravity = Gravity.LEFT | Gravity.TOP;
        lp.leftMargin = x; lp.topMargin = y;
        v.setOnTouchListener(new View.OnTouchListener() {
            public boolean onTouch(View view, MotionEvent e) {
                int a = e.getAction();
                if (a == MotionEvent.ACTION_DOWN) {
                    view.setAlpha(OPACITY / 1.5f); // VND pressAnimation
                    sendKey(KeyEvent.ACTION_DOWN, key);
                } else if (a == MotionEvent.ACTION_UP || a == MotionEvent.ACTION_CANCEL) {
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
        dpadView = new ImageView(this);
        dpadView.setImageBitmap(bmp("dpad.png"));
        dpadView.setScaleType(ImageView.ScaleType.FIT_CENTER);
        dpadView.setAlpha(OPACITY);
        FrameLayout.LayoutParams dlp = new FrameLayout.LayoutParams(dpad, dpad);
        dlp.gravity = Gravity.LEFT | Gravity.TOP;
        dlp.leftMargin = dpadX; dlp.topMargin = dpadY;
        final int ds = dpad;
        dpadView.setOnTouchListener(new View.OnTouchListener() {
            public boolean onTouch(View view, MotionEvent e) {
                int a = e.getAction();
                if (a == MotionEvent.ACTION_UP || a == MotionEvent.ACTION_CANCEL) {
                    if (dpadKey != 0) sendKey(KeyEvent.ACTION_UP, dpadKey);
                    dpadKey = 0;
                    dpadView.setImageBitmap(bmp("dpad.png"));
                    view.setAlpha(OPACITY);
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
                        dpadView.setImageBitmap(bmp(img));
                    }
                    view.setAlpha(OPACITY / 1.5f);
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
