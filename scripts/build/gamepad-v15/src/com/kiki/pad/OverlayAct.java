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
        // Appear only after the dev logo (video: logo ~13s, title ~18s)
        getWindow().getDecorView().postDelayed(new Runnable() {
            public void run() { buildOverlay(); }
        }, 15000);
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
        v.setAlpha(0.80f);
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
                    view.setAlpha(0.80f);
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
        View decor = getWindow().getDecorView();
        int W = decor.getWidth(), H = decor.getHeight();
        if (W == 0 || H == 0) { decor.post(new Runnable(){public void run(){buildOverlay();}}); return; }
        float d = getResources().getDisplayMetrics().density;
        int m = (int)(12 * d);
        final FrameLayout root = new FrameLayout(this);
        decor.post(new Runnable(){public void run(){}});
        ((android.view.ViewGroup) decor).addView(root,
            new FrameLayout.LayoutParams(-1, -1));

        int dpad = (int)(H * 0.36f);
        int btn = (int)(H * 0.18f);
        int lbw = (int)(H * 0.188f), lbh = (int)(H * 0.12f);
        int inset = Math.max(24, (int)(H * 0.03f)); // safe inset, nothing flush/cropped
        int dpadX = inset, dpadY = H - inset - dpad;
        // LB / RB at Pocket Mirror height: center y = 0.30H + lbh/2
        int bumperY = (int)(H * 0.30f);
        button(root, "lb_button.png", KeyEvent.KEYCODE_ESCAPE, inset, bumperY, lbw, lbh);
        button(root, "rb_button.png", KeyEvent.KEYCODE_ENTER, W - inset - lbw, bumperY, lbw, lbh);
        // D-pad with direction detection + pressed sprites
        dpadView = new ImageView(this);
        dpadView.setImageBitmap(bmp("dpad.png"));
        dpadView.setScaleType(ImageView.ScaleType.FIT_CENTER);
        dpadView.setAlpha(0.80f);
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
                    view.setAlpha(0.80f);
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
        int cy = H - inset - off - btn / 2; // A bottom edge = H-inset
        button(root, "y_button.png", KeyEvent.KEYCODE_C, cx - btn/2, cy - off - btn/2, btn, btn);
        button(root, "x_button.png", KeyEvent.KEYCODE_SHIFT_LEFT, cx - off - btn/2, cy - btn/2, btn, btn);
        button(root, "b_button.png", KeyEvent.KEYCODE_X, cx + off - btn/2, cy - btn/2, btn, btn);
        button(root, "a_button.png", KeyEvent.KEYCODE_Z, cx - btn/2, cy + off - btn/2, btn, btn);
        // show/hide eye bottom-right corner, Pocket Mirror size/opacity
        int eye = (int)(H * 0.06f);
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
