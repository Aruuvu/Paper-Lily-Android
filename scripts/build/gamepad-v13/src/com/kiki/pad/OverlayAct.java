package com.kiki.pad;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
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
        super.onCreate(b);
        getWindow().getDecorView().post(new Runnable() {
            public void run() { buildOverlay(); }
        });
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
        v.setAlpha(0.85f);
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
                    view.setAlpha(0.85f);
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

        int dpad = (int)(H * 0.44f);
        int btn = (int)(H * 0.21f);
        int lbw = (int)(H * 0.24f), lbh = (int)(H * 0.15f);
        int dpadX = m, dpadY = H - dpad - m;
        // LB / RB above dpad / buttons (Pocket Mirror sides)
        button(root, "lb_button.png", KeyEvent.KEYCODE_ESCAPE, m, dpadY - lbh - m/2, lbw, lbh);
        button(root, "rb_button.png", KeyEvent.KEYCODE_ENTER, W - m - lbw, dpadY - lbh - m/2, lbw, lbh);
        // D-pad with direction detection + pressed sprites
        dpadView = new ImageView(this);
        dpadView.setImageBitmap(bmp("dpad.png"));
        dpadView.setScaleType(ImageView.ScaleType.FIT_CENTER);
        dpadView.setAlpha(0.85f);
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
                    view.setAlpha(0.85f);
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
        int cx = W - m - (int)(btn * 1.55f);
        int cy = H - m - (int)(btn * 1.55f);
        int off = (int)(btn * 0.62f);
        button(root, "y_button.png", KeyEvent.KEYCODE_C, cx, cy - off, btn, btn);          // special
        button(root, "x_button.png", KeyEvent.KEYCODE_SHIFT_LEFT, cx - off, cy, btn, btn); // run
        button(root, "b_button.png", KeyEvent.KEYCODE_X, cx + off, cy, btn, btn);          // cancel/menu
        button(root, "a_button.png", KeyEvent.KEYCODE_Z, cx, cy + off, btn, btn);          // action/confirm
        // show/hide eye top-right (always visible)
        int eye = (int)(40 * d);
        ImageView eyeV = new ImageView(this);
        eyeV.setImageBitmap(bmp("show_button.png"));
        eyeV.setScaleType(ImageView.ScaleType.FIT_CENTER);
        eyeV.setAlpha(0.85f);
        FrameLayout.LayoutParams elp = new FrameLayout.LayoutParams(eye, eye);
        elp.gravity = Gravity.LEFT | Gravity.TOP;
        elp.leftMargin = W - m - eye; elp.topMargin = m;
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
