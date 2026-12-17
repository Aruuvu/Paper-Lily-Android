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
        v.setAlpha(0.65f);
        FrameLayout.LayoutParams lp = new FrameLayout.LayoutParams(w, h);
        lp.gravity = Gravity.LEFT | Gravity.TOP;
        lp.leftMargin = x; lp.topMargin = y;
        v.setOnTouchListener(new View.OnTouchListener() {
            public boolean onTouch(View view, MotionEvent e) {
                int a = e.getAction();
                if (a == MotionEvent.ACTION_DOWN) {
                    view.setAlpha(1.0f);
                    sendKey(KeyEvent.ACTION_DOWN, key);
                } else if (a == MotionEvent.ACTION_UP || a == MotionEvent.ACTION_CANCEL) {
                    view.setAlpha(0.65f);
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
        float d = getResources().getDisplayMetrics().density;
        int m = (int)(12 * d);
        final FrameLayout root = new FrameLayout(this);
        decor.post(new Runnable(){public void run(){}});
        ((android.view.ViewGroup) decor).addView(root,
            new FrameLayout.LayoutParams(-1, -1));

        int dpad = (int)(H * 0.36f);
        int btn = (int)(H * 0.18f);
        int inset = Math.max(12, (int)(H * 0.02f));
        int dpadX = inset, dpadY = H - inset - dpad;
        // D-pad with direction detection + pressed sprites
        dpadView = new ImageView(this);
        dpadView.setImageBitmap(bmp("dpad.png"));
        dpadView.setScaleType(ImageView.ScaleType.FIT_CENTER);
        dpadView.setAlpha(0.65f);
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
                    view.setAlpha(0.65f);
                    return true;
                }
                if (a == MotionEvent.ACTION_DOWN || a == MotionEvent.ACTION_MOVE) {
                    float dx = e.getX() - ds / 2f, dy = e.getY() - ds / 2f;
                    int key; String img;
                    if (Math.abs(dx) > Math.abs(dy)) {
                        if (dx > 0) { key = KeyEvent.KEYCODE_DPAD_RIGHT; img = "dpad_right.png"; }
                        else { key = KeyEvent.KEYCODE_DPAD_LEFT; img = "dpad_left.png"; }
                    } else {
                        if (dy > 0) { key = KeyEvent.KEYCODE_DPAD_DOWN; img = "dpad_down.png"; }
                        else { key = KeyEvent.KEYCODE_DPAD_UP; img = "dpad_up.png"; }
                    }
                    if (key != dpadKey) {
                        if (dpadKey != 0) sendKey(KeyEvent.ACTION_UP, dpadKey);
                        dpadKey = key;
                        sendKey(KeyEvent.ACTION_DOWN, key);
                        dpadView.setImageBitmap(bmp(img));
                    }
                    view.setAlpha(1.0f);
                    return true;
                }
                return true;
            }
        });
        root.addView(dpadView, dlp);
        controls.add(dpadView);
        // A/B/X/Y diamond bottom-right, fully inside screen
        // Pocket Mirror: container center (W-btn, H-btn), offsets 0.75*btn
        int off = (int)(btn * 0.75f);
        int cx = W - inset - off - btn / 2; // B right edge = W-inset
        int cy = dpadY + dpad / 2; // diamond center aligned with dpad center (balanced)
        button(root, "y_button.png", KeyEvent.KEYCODE_C, cx - btn/2, cy - off - btn/2, btn, btn);
        button(root, "x_button.png", KeyEvent.KEYCODE_SHIFT_LEFT, cx - off - btn/2, cy - btn/2, btn, btn);
        button(root, "b_button.png", KeyEvent.KEYCODE_X, cx + off - btn/2, cy - btn/2, btn, btn);
        button(root, "a_button.png", KeyEvent.KEYCODE_Z, cx - btn/2, cy + off - btn/2, btn, btn);
        // show/hide eye bottom-right corner, Pocket Mirror size/opacity
        int eye = (int)(H * 0.055f);
        ImageView eyeV = new ImageView(this);
        eyeV.setImageBitmap(bmp("show_button.png"));
        eyeV.setScaleType(ImageView.ScaleType.FIT_CENTER);
        eyeV.setAlpha(0.40f);
        FrameLayout.LayoutParams elp = new FrameLayout.LayoutParams(eye, eye);
        elp.gravity = Gravity.LEFT | Gravity.TOP;
        elp.leftMargin = W - inset - eye; elp.topMargin = inset;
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
