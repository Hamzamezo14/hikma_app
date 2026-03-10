from fill import  *
"""
حِكْمَة - Hikma Tasbih App
تطبيق السبحة الإسلامية - Python/Tkinter
مُحوَّل من React/JSX
"""

import tkinter as tk
from tkinter import ttk
import math

# ─────────────────────────────────────────────
# قائمة الأذكار
# ─────────────────────────────────────────────
DHIKR_LIST = [
    {"ar": "سُبْحَانَ اللَّهِ",       "tr": "Subhanallah"},
    {"ar": "الْحَمْدُ لِلَّهِ",       "tr": "Alhamdulillah"},
    {"ar": "اللَّهُ أَكْبَرُ",         "tr": "Allahu Akbar"},
    {"ar": "لَا إِلَهَ إِلَّا اللَّهُ", "tr": "La ilaha illa Allah"},
    {"ar": "أَسْتَغْفِرُ اللَّهَ",    "tr": "Astaghfirullah"},
]

# ─────────────────────────────────────────────
# الألوان
# ─────────────────────────────────────────────
BG_DARK      = "#0f1a14"
BG_MID       = "#1a2d24"
GOLD         = "#c8960c"
GOLD_LIGHT   = "#f0d080"
GOLD_PALE    = "#f5e4a0"
TEAL         = "#5bb8a0"
TEAL_LIGHT   = "#7ecfbb"
RED_DARK     = "#5a1a10"
RED_MID      = "#8a2a18"
LCD_BG       = "#1c2e22"
LCD_GREEN    = "#7dffcc"


def draw_islamic_star(canvas, cx, cy, radius):
    """رسم نجمة إسلامية ثمانية الأطراف على Canvas."""
    angles = [0, 45, 90, 135, 180, 225, 270, 315]

    # بتلات خارجية
    for i, angle in enumerate(angles):
        rad = math.radians(angle)
        tip_r  = radius * 0.82
        base_r = radius * 0.40
        hw     = radius * 0.13

        tip_x = cx + tip_r  * math.sin(rad)
        tip_y = cy - tip_r  * math.cos(rad)

        b1x = cx + base_r * math.sin(rad) + hw * math.cos(rad)
        b1y = cy - base_r * math.cos(rad) + hw * math.sin(rad)
        b2x = cx + base_r * math.sin(rad) - hw * math.cos(rad)
        b2y = cy - base_r * math.cos(rad) - hw * math.sin(rad)

        color = GOLD if i % 2 == 0 else TEAL
        canvas.create_polygon(tip_x, tip_y, b1x, b1y, b2x, b2y,
                               fill=color, outline="")

    # بتلات داخلية
    for i, angle in enumerate(angles):
        rad = math.radians(angle)
        tip_r  = radius * 0.58
        base_r = radius * 0.35
        hw     = radius * 0.10

        tip_x = cx + tip_r  * math.sin(rad)
        tip_y = cy - tip_r  * math.cos(rad)
        b1x = cx + base_r * math.sin(rad) + hw * math.cos(rad)
        b1y = cy - base_r * math.cos(rad) + hw * math.sin(rad)
        b2x = cx + base_r * math.sin(rad) - hw * math.cos(rad)
        b2y = cy - base_r * math.cos(rad) - hw * math.sin(rad)

        color = GOLD_LIGHT if i % 2 == 0 else TEAL_LIGHT
        canvas.create_polygon(tip_x, tip_y, b1x, b1y, b2x, b2y,
                               fill=color, outline="")

    # دائرة وسطى ذهبية
    cr = radius * 0.30
    canvas.create_oval(cx - cr, cy - cr, cx + cr, cy + cr,
                       fill=GOLD, outline=GOLD_LIGHT, width=1)

    # أيقونة كتاب صغيرة في المنتصف
    bw, bh = cr * 0.55, cr * 0.70
    # الجزء الأيسر
    canvas.create_rectangle(cx - bw - 2, cy - bh, cx - 2, cy + bh,
                             fill="white", outline="", stipple="gray75")
    # الجزء الأيمن
    canvas.create_rectangle(cx + 2, cy - bh, cx + bw + 2, cy + bh,
                             fill="white", outline="", stipple="gray75")
    # خط الفاصل
    canvas.create_line(cx, cy - bh, cx, cy + bh, fill=GOLD, width=1)


# ─────────────────────────────────────────────
# التطبيق الرئيسي
# ─────────────────────────────────────────────
class HikmaApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("حِكْمَة  •  Hikma")
        self.root.geometry("430x820")
        self.root.resizable(False, False)
        self.root.configure(bg=BG_DARK)

        # الحالة
        self.count          = 0
        self.selected_dhikr = 0
        self.dot_frame      = 0
        self.splash_active  = True

        self._show_splash()

    # ──────────────────────────────────────────
    # شاشة البداية (Splash)
    # ──────────────────────────────────────────
    def _clear(self):
        for w in self.root.winfo_children():
            w.destroy()

    def _show_splash(self):
        self._clear()

        self.splash_canvas = tk.Canvas(
            self.root, width=430, height=820,
            bg=BG_DARK, highlightthickness=0
        )
        self.splash_canvas.pack(fill="both", expand=True)
        c = self.splash_canvas

        # نمط شبكي في الخلفية
        for x in range(0, 430, 40):
            c.create_line(x, 0, x, 820, fill="#c4a443", width=0.3)
        for y in range(0, 820, 40):
            c.create_line(0, y, 430, y, fill="#c4a443", width=0.3)

        # توهج دائري في المنتصف
        for r in range(180, 0, -15):
            shade = max(15, int(18 * (1 - r / 180)))
            col = f"#{shade:02x}{int(shade*1.5):02x}{shade:02x}"
            c.create_oval(215 - r, 370 - r, 215 + r, 370 + r,
                          outline=col, width=1)

        # الشعار
        draw_islamic_star(c, 215, 300, 90)

        # اسم التطبيق
        c.create_text(215, 415, text="حِكْمَة",
                      font=("Arial", 56, "bold"),
                      fill=GOLD_LIGHT, anchor="center")
        c.create_text(215, 470, text="Hikma",
                      font=("Georgia", 15, "italic"),
                      fill=TEAL, anchor="center")

        # نقاط التحميل
        self.dot_ids = []
        for i in range(3):
            dot = c.create_oval(200 + i * 18 - 5, 515 - 5,
                                200 + i * 18 + 5, 515 + 5,
                                fill=GOLD, outline="")
            self.dot_ids.append(dot)

        self.dot_frame = 0
        self._animate_dots()

        # الانتقال بعد 2.8 ثانية
        self.root.after(2200, self._fade_splash)
        self.root.after(2800, self._show_tasbih)

    def _animate_dots(self):
        if not self.splash_active:
            return
        c = self.splash_canvas
        try:
            for i, dot in enumerate(self.dot_ids):
                phase = (self.dot_frame / 8.0 + i * 0.7) % (2 * math.pi)
                scale = 0.5 + 0.7 * abs(math.sin(phase))
                size  = 5 * scale
                x = 200 + i * 18
                y = 515
                c.coords(dot, x - size, y - size, x + size, y + size)
                alpha = int(40 + 215 * abs(math.sin(phase)))
                col = f"#{alpha:02x}{int(alpha * 0.6):02x}0c"
                c.itemconfig(dot, fill=col)
            self.dot_frame += 1
            self.root.after(50, self._animate_dots)
        except tk.TclError:
            pass

    def _fade_splash(self):
        self.splash_active = False

    # ──────────────────────────────────────────
    # الشاشة الرئيسية (Tasbih)
    # ──────────────────────────────────────────
    def _show_tasbih(self):
        self._clear()

        outer = tk.Frame(self.root, bg=BG_DARK)
        outer.pack(fill="both", expand=True)

        self._build_header(outer)
        self._build_dhikr_selector(outer)
        self._build_count_display(outer)
        self._build_tasbih_button(outer)
        self._build_lcd_panel(outer)

    # --- هيدر ---
    def _build_header(self, parent):
        hdr = tk.Frame(parent, bg=BG_DARK)
        hdr.pack(fill="x", padx=20, pady=(16, 10))

        logo_c = tk.Canvas(hdr, width=40, height=40,
                           bg=BG_DARK, highlightthickness=0)
        logo_c.pack(side="left")
        draw_islamic_star(logo_c, 20, 20, 20)

        tk.Label(hdr, text="حِكْمَة",
                 font=("Arial", 22, "bold"),
                 fg=GOLD, bg=BG_DARK).pack(side="left", padx=10)

        tk.Label(hdr, text="السبحة",
                 font=("Arial", 13),
                 fg=TEAL, bg=BG_DARK).pack(side="right")

        # فاصل ذهبي
        tk.Frame(parent, bg="#c4a443", height=1).pack(fill="x", padx=20)

    # --- منتقي الذكر ---
    def _build_dhikr_selector(self, parent):
        tk.Label(parent, text="اختر الذكر",
                 font=("Arial", 11),
                 fg="#8a9990", bg=BG_DARK).pack(pady=(12, 4))

        style = ttk.Style()
        style.theme_use("default")
        style.configure("Hikma.TCombobox",
                         fieldbackground=BG_MID,
                         background=BG_MID,
                         foreground=GOLD_LIGHT,
                         selectbackground="#2a3d34",
                         selectforeground=GOLD_LIGHT,
                         arrowcolor=GOLD,
                         relief="flat",
                         padding=(10, 10))
        style.map("Hikma.TCombobox",
                  fieldbackground=[("readonly", BG_MID)],
                  foreground=[("readonly", GOLD_LIGHT)])

        self.dhikr_var = tk.StringVar(value=DHIKR_LIST[0]["ar"])
        options = [d["ar"] for d in DHIKR_LIST]

        cb = ttk.Combobox(parent,
                          textvariable=self.dhikr_var,
                          values=options,
                          state="readonly",
                          font=("Arial", 16, "bold"),
                          style="Hikma.TCombobox",
                          justify="center")
        cb.pack(padx=20, fill="x", ipady=6)
        cb.bind("<<ComboboxSelected>>", self._on_dhikr_change)

        self.tr_label = tk.Label(parent,
                                  text=DHIKR_LIST[0]["tr"],
                                  font=("Georgia", 13, "italic"),
                                  fg=TEAL, bg=BG_DARK)
        self.tr_label.pack(pady=(4, 0))

    # --- عرض العدد الكبير ---
    def _build_count_display(self, parent):
        self.count_label = tk.Label(parent, text="0",
                                     font=("Georgia", 82, "bold"),
                                     fg=GOLD, bg=BG_DARK)
        self.count_label.pack(pady=(2, 0))

    # --- زر التسبيح الدائري ---
    def _build_tasbih_button(self, parent):
        area = tk.Frame(parent, bg=BG_DARK)
        area.pack(expand=True, fill="both")

        self.btn_canvas = tk.Canvas(area, width=240, height=240,
                                     bg=BG_DARK, highlightthickness=0)
        self.btn_canvas.pack(anchor="center", pady=(6, 0))

        self._draw_tasbih_button(pressed=False)
        self.btn_canvas.bind("<ButtonPress-1>",   self._on_btn_press)
        self.btn_canvas.bind("<ButtonRelease-1>", self._on_btn_release)

        # تأثيرات الموجة (ripple) عبر قائمة
        self._ripples = []

        tk.Label(area, text="اضغط للتسبيح",
                 font=("Arial", 13),
                 fg="#5a7870", bg=BG_DARK).pack(pady=(6, 4))

    def _draw_tasbih_button(self, pressed=False):
        c  = self.btn_canvas
        cx, cy, r = 120, 120, 95
        c.delete("all")

        # حلقات التوهج الخارجي
        for i in range(6, 0, -1):
            opacity_tag = "gray12" if i > 3 else "gray25"
            c.create_oval(cx - r - i * 6, cy - r - i * 6,
                          cx + r + i * 6, cy + r + i * 6,
                          outline=TEAL, width=1, dash=(3, 6))

        # ظل (إذا لم يُضغط)
        if not pressed:
            c.create_oval(cx - r + 8, cy - r + 8,
                          cx + r + 8, cy + r + 8,
                          fill="#070e09", outline="")

        # الجسم الرئيسي للزر
        fill = "#b8b0cc" if pressed else "#e8e4f4"
        c.create_oval(cx - r, cy - r, cx + r, cy + r,
                      fill=fill, outline="#c8c4dc", width=2)

        # ملمس الرخام (خطوط متقاطعة)
        for j in range(-5, 10):
            off = j * 20
            c.create_line(cx - r, cy + off,
                          cx + r, cy + off - 40,
                          fill="#ccc8e0", width=1, dash=(4, 8))

        # بريق الضوء العلوي
        c.create_oval(cx - r + 24, cy - r + 18,
                      cx - r + 68, cy - r + 48,
                      fill="white", outline="", stipple="gray50")

        # حلقة معدنية داخلية
        c.create_oval(cx - r + 18, cy - r + 18,
                      cx + r - 18, cy + r - 18,
                      fill="", outline="#d0d0e8", width=2)

        # موجات الضغط (ripple)
        for rdata in self._ripples:
            scale = rdata["scale"]
            alpha = rdata["alpha"]
            rr = int(r * scale)
            if alpha > 10:
                c.create_oval(cx - rr, cy - rr, cx + rr, cy + rr,
                              outline=GOLD, width=2, dash=(2, 4))

    def _on_btn_press(self, _event=None):
        self._draw_tasbih_button(pressed=True)
        self._handle_press()

    def _on_btn_release(self, _event=None):
        self.root.after(120, lambda: self._draw_tasbih_button(pressed=False))

    def _start_ripple(self):
        rdata = {"scale": 0.5, "alpha": 200}
        self._ripples.append(rdata)
        self._animate_ripple(rdata)

    def _animate_ripple(self, rdata):
        if rdata["scale"] < 2.6:
            rdata["scale"] += 0.12
            rdata["alpha"] -= 28
            self._draw_tasbih_button(pressed=False)
            self.root.after(30, lambda: self._animate_ripple(rdata))
        else:
            if rdata in self._ripples:
                self._ripples.remove(rdata)
            self._draw_tasbih_button(pressed=False)

    # --- لوحة LCD السفلية ---
    def _build_lcd_panel(self, parent):
        panel = tk.Frame(parent, bg="#181e1a",
                         highlightbackground="#333", highlightthickness=1)
        panel.pack(fill="x", padx=20, pady=(0, 20))

        # شاشة LCD
        lcd = tk.Frame(panel, bg=LCD_BG, pady=10, padx=14)
        lcd.pack(fill="x", padx=14, pady=(14, 10))

        tk.Label(lcd, text="العدد",
                 font=("Arial", 12), fg=TEAL, bg=LCD_BG).pack(side="left")

        self.lcd_label = tk.Label(lcd, text="0000",
                                   font=("Courier", 24, "bold"),
                                   fg=LCD_GREEN, bg=LCD_BG)
        self.lcd_label.pack(side="left", expand=True)

        tk.Label(lcd, text="تسبيحة",
                 font=("Arial", 12), fg=TEAL, bg=LCD_BG).pack(side="right")

        # أزرار عدّ / إعادة
        btns = tk.Frame(panel, bg="#181e1a")
        btns.pack(fill="x", padx=14, pady=(0, 14))

        count_btn = tk.Button(
            btns, text="عدّ",
            font=("Arial", 15, "bold"),
            fg=TEAL, bg="#1a4030",
            activeforeground=TEAL, activebackground="#2a6048",
            relief="flat", bd=0, cursor="hand2",
            command=self._handle_press
        )
        count_btn.pack(side="left", expand=True, fill="x",
                       padx=(0, 6), ipady=10)
        count_btn.bind("<Enter>", lambda e: count_btn.config(bg="#2a6048"))
        count_btn.bind("<Leave>", lambda e: count_btn.config(bg="#1a4030"))

        reset_btn = tk.Button(
            btns, text="↺  إعادة",
            font=("Arial", 15, "bold"),
            fg="#ff9070", bg=RED_DARK,
            activeforeground="#ff9070", activebackground=RED_MID,
            relief="flat", bd=0, cursor="hand2",
            command=self._handle_reset
        )
        reset_btn.pack(side="right", expand=True, fill="x",
                       padx=(6, 0), ipady=10)
        reset_btn.bind("<Enter>", lambda e: reset_btn.config(bg=RED_MID))
        reset_btn.bind("<Leave>", lambda e: reset_btn.config(bg=RED_DARK))

    # ──────────────────────────────────────────
    # منطق التطبيق
    # ──────────────────────────────────────────
    def _handle_press(self):
        self.count += 1
        self._update_display()
        self._start_ripple()

    def _handle_reset(self):
        self.count = 0
        self._ripples.clear()
        self._update_display()
        self._draw_tasbih_button(pressed=False)

    def _on_dhikr_change(self, _event=None):
        names = [d["ar"] for d in DHIKR_LIST]
        self.selected_dhikr = names.index(self.dhikr_var.get())
        self.count = 0
        self.tr_label.config(text=DHIKR_LIST[self.selected_dhikr]["tr"])
        self._update_display()

    def _update_display(self):
        self.count_label.config(text=str(self.count))
        self.lcd_label.config(text=str(self.count).zfill(4))


# ─────────────────────────────────────────────
# نقطة الدخول
# ─────────────────────────────────────────────
if __name__ == "__main__":
    root = tk.Tk()
    app  = HikmaApp(root)
    root.mainloop()
