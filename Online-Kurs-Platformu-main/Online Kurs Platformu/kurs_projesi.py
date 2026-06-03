import tkinter as tk
from tkinter import messagebox, ttk, simpledialog
from typing import Any, Callable, Optional
from database import Database


# --- Modern tema paleti ---
BG          = "#f1f5f9"
SURFACE     = "#ffffff"
SURFACE_2   = "#f8fafc"
SIDEBAR     = "#0f172a"
PRIMARY     = "#6366f1"
PRIMARY_H   = "#4f46e5"
SUCCESS     = "#10b981"
SUCCESS_H   = "#059669"
DANGER      = "#ef4444"
DANGER_H    = "#dc2626"
WARNING     = "#f59e0b"
WARNING_H   = "#d97706"
ACCENT      = "#a78bfa"
ACCENT_H    = "#8b5cf6"
MUTED       = "#64748b"
TEXT        = "#0f172a"
BORDER      = "#e2e8f0"
DISABLED_BG = "#e2e8f0"

FONT        = "Segoe UI"
F_HEAD      = (FONT, 16, "bold")
F_SUB       = (FONT, 12, "bold")
F_BODY      = (FONT, 10)
F_BODY_B    = (FONT, 10, "bold")
F_SMALL     = (FONT, 9, "bold")
F_LABEL     = (FONT, 8, "bold")


class Ogrenci:
    def __init__(
        self,
        ad: str,
        email: str,
        yas: int,
        tel: str,
        anne_tel: str,
        baba_tel: str,
        aldigi_kurslar: list[str],
        sifre: str = "1234",
        frozen: bool = False,
    ) -> None:
        self.ad = ad
        self.email = email
        self.yas = yas
        self.tel = tel
        self.anne_tel = anne_tel
        self.baba_tel = baba_tel
        self.aldigi_kurslar = aldigi_kurslar
        self.sifre = sifre
        self.frozen = frozen


class Kurs:
    def __init__(
        self,
        ad: str,
        egitmen: str,
        puan: str,
        gun: str,
        saat: str,
        aciklama: str = "",
    ) -> None:
        self.ad = ad
        self.egitmen = egitmen
        self.puan = puan
        self.gun = gun
        self.saat = saat
        self.aciklama = aciklama


class Hoca:
    def __init__(self, ad: str, maas: int) -> None:
        self.ad = ad
        self.maas = maas


def make_button(
    parent: tk.Misc,
    text: str,
    bg: str,
    hover: str,
    fg: str = "white",
    font: tuple[str, int, str] | tuple[str, int] = F_BODY_B,
    command: str | Callable[[], Any] = "",
    **kw: Any,
) -> tk.Button:
    """Düz, modern görünümlü buton + hover efekti."""
    btn = tk.Button(
        parent, text=text, bg=bg, fg=fg, font=font, command=command,
        relief="flat", bd=0, activebackground=hover, activeforeground=fg,
        cursor="hand2", padx=14, pady=7, **kw,
    )

    def on_enter(_e: "tk.Event[tk.Misc]") -> None:
        if str(btn["state"]) != "disabled":
            btn.configure(bg=hover)

    def on_leave(_e: "tk.Event[tk.Misc]") -> None:
        if str(btn["state"]) != "disabled":
            btn.configure(bg=bg)

    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    return btn


def make_entry(parent: tk.Misc, show: Optional[str] = None) -> tk.Entry:
    return tk.Entry(
        parent, font=F_BODY, show=show or "", relief="flat", bg=SURFACE_2,
        bd=0, highlightbackground=BORDER, highlightcolor=PRIMARY, highlightthickness=1,
        fg=TEXT, insertbackground=PRIMARY,
    )


class KursSistemi:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Akademi Yönetim & İletişim Portalı")
        self.root.geometry("1100x740")
        self.root.minsize(820, 560)
        self.root.configure(bg=BG)

        self.db = Database()
        self.aktif_kullanici: str = ""
        self.ogrenciler: list[Ogrenci] = []
        self.ogrenci_isimleri: list[str] = []
        self.kurslar: list[Kurs] = []
        self.sikayetler: list[dict[str, Any]] = []
        self.hocalar: list[Hoca] = []
        self.ogrenci: Optional[Ogrenci] = None

        self.cards: list[tk.Frame] = []
        self.scrollable_frame: Optional[tk.Frame] = None
        self.columns: int = 3

        self.refresh_data()
        self.giris_ekrani()

    # ---------------- Veri ----------------
    def refresh_data(self) -> None:
        self.sikayetler = self.db.get_sikayetler()
        self.ogrenciler = [Ogrenci(**o) for o in self.db.get_ogrenciler()]
        self.ogrenci_isimleri = [o.ad for o in self.ogrenciler if not o.frozen]
        self.kurslar = [Kurs(**k) for k in self.db.get_kurslar()]
        self.hocalar = [Hoca(**h) for h in self.db.get_hocalar()]
        if self.aktif_kullanici:
            self.ogrenci = next(
                (o for o in self.ogrenciler if o.ad == self.aktif_kullanici and not o.frozen),
                None,
            )
        else:
            self.ogrenci = None

    def _clear(self) -> None:
        # Önceki panele bağlı global event'leri temizle
        try:
            self.root.unbind_all("<MouseWheel>")
        except tk.TclError:
            pass
        try:
            self.root.unbind("<Configure>")
        except tk.TclError:
            pass
        self.scrollable_frame = None
        self.cards = []
        for w in self.root.winfo_children():
            w.destroy()

    # ---------------- Giriş ekranı ----------------
    def giris_ekrani(self) -> None:
        self._clear()
        self.root.geometry("460x620")
        self.root.resizable(False, False)
        self.root.configure(bg=BG)

        outer = tk.Frame(self.root, bg=BG)
        outer.pack(expand=True, fill="both")

        card = tk.Frame(outer, bg=SURFACE, highlightbackground=BORDER, highlightthickness=1)
        card.place(relx=0.5, rely=0.5, anchor="center", width=380, height=500)

        tk.Label(card, text="🚀", bg=SURFACE, font=(FONT, 36)).pack(pady=(28, 0))
        tk.Label(card, text="AKADEMİ", bg=SURFACE, fg=TEXT, font=(FONT, 18, "bold")).pack()
        tk.Label(card, text="Giriş yaparak devam edin", bg=SURFACE, fg=MUTED, font=F_BODY).pack(pady=(2, 22))

        form = tk.Frame(card, bg=SURFACE)
        form.pack(padx=32, fill="x")

        tk.Label(form, text="KULLANICI ADI", bg=SURFACE, fg=MUTED, font=F_LABEL).pack(anchor="w")
        self.e_user = make_entry(form)
        self.e_user.pack(pady=(4, 14), fill="x", ipady=8)

        tk.Label(form, text="ŞİFRE", bg=SURFACE, fg=MUTED, font=F_LABEL).pack(anchor="w")
        self.e_pass = make_entry(form, show="•")
        self.e_pass.pack(pady=(4, 18), fill="x", ipady=8)
        self.e_pass.bind("<Return>", lambda _e: self.kontrol())
        self.e_user.bind("<Return>", lambda _e: self.e_pass.focus_set())

        make_button(card, "GİRİŞ YAP", PRIMARY, PRIMARY_H, command=self.kontrol).pack(
            padx=32, pady=(2, 8), fill="x", ipady=2
        )

        link = tk.Label(card, text="Şifremi unuttum", bg=SURFACE, fg=PRIMARY, font=F_SMALL, cursor="hand2")
        link.pack(pady=(4, 16))
        link.bind("<Button-1>", lambda _e: self.sifre_unuttum_penceresi())
        link.bind("<Enter>", lambda _e: link.configure(fg=PRIMARY_H))
        link.bind("<Leave>", lambda _e: link.configure(fg=PRIMARY))

        self.e_user.focus_set()

    def kontrol(self) -> None:
        u, p = self.e_user.get().strip(), self.e_pass.get()

        if u.lower() == "admin" and p == "1234":
            self.aktif_kullanici = ""
            self.refresh_data()
            self.admin_paneli()
            return

        # Tüm öğrencilerden case-insensitive eşleşme (donmuş olanlar zaten validate'de elenir)
        matched = next(
            (o.ad for o in self.ogrenciler if o.ad.lower() == u.lower()),
            None,
        )
        if matched and self.db.validate_student_password(matched, p):
            self.aktif_kullanici = matched
            self.refresh_data()
            self.ogrenci_paneli()
        else:
            messagebox.showerror("Hata", "Kullanıcı adı veya şifre hatalı.")

    def sifre_unuttum_penceresi(self) -> None:
        win = tk.Toplevel(self.root)
        win.title("Şifremi Unuttum")
        win.geometry("420x440")
        win.configure(bg=BG)
        win.resizable(False, False)
        win.transient(self.root)

        tk.Label(win, text="🔐  Şifre Sıfırla", bg=BG, fg=TEXT, font=F_HEAD).pack(pady=(20, 4))
        tk.Label(win, text="Bilgilerinizi doğrulayın", bg=BG, fg=MUTED, font=F_BODY).pack(pady=(0, 14))

        form = tk.Frame(win, bg=BG)
        form.pack(padx=30, fill="x")

        def add_row(label: str, show: Optional[str] = None) -> tk.Entry:
            tk.Label(form, text=label, bg=BG, fg=MUTED, font=F_LABEL).pack(anchor="w", pady=(8, 2))
            e = make_entry(form, show=show)
            e.pack(fill="x", ipady=7)
            return e

        self.e_forgot_user = add_row("KULLANICI ADI")
        self.e_forgot_email = add_row("E-POSTA")
        self.e_forgot_pass1 = add_row("YENİ ŞİFRE", show="•")
        self.e_forgot_pass2 = add_row("YENİ ŞİFRE (TEKRAR)", show="•")

        make_button(
            win, "ŞİFREYİ YENİLE", SUCCESS, SUCCESS_H,
            command=lambda: self.sifre_sifirla(win),
        ).pack(padx=30, pady=20, fill="x", ipady=2)

    def sifre_sifirla(self, pencere: tk.Toplevel) -> None:
        ad = self.e_forgot_user.get().strip()
        email = self.e_forgot_email.get().strip()
        s1 = self.e_forgot_pass1.get()
        s2 = self.e_forgot_pass2.get()

        if not ad or not email or not s1 or not s2:
            messagebox.showwarning("Uyarı", "Tüm alanları doldurun.")
            return
        if s1 != s2:
            messagebox.showwarning("Uyarı", "Şifreler eşleşmiyor.")
            return

        # Hesap donmuş mu? (db reset_password donmuş hesapta False döner)
        for o in self.db.get_ogrenciler():
            if o["ad"].lower() == ad.lower() and o["email"].lower() == email.lower():
                if o.get("frozen", False):
                    messagebox.showerror(
                        "Hesap Donduruldu",
                        "Hesabınız yönetici tarafından donduruldu. Lütfen yönetici ile iletişime geçin.",
                    )
                    return
                break

        if self.db.reset_password(ad, email, s1):
            messagebox.showinfo("Başarılı", "Şifre güncellendi.")
            pencere.destroy()
        else:
            messagebox.showerror("Hata", "Kullanıcı adı veya e-posta bulunamadı.")

    # ---------------- Öğrenci paneli ----------------
    def ogrenci_paneli(self) -> None:
        self._clear()
        self.root.geometry("1100x740")
        self.root.resizable(True, True)
        self.root.configure(bg=BG)

        # Header
        header = tk.Frame(self.root, bg=SIDEBAR, height=72)
        header.pack(fill="x")
        header.pack_propagate(False)

        left_h = tk.Frame(header, bg=SIDEBAR)
        left_h.pack(side="left", padx=24)
        tk.Label(left_h, text="🎓  Akademi", bg=SIDEBAR, fg="white", font=(FONT, 16, "bold")).pack(side="left", pady=20)
        tk.Label(left_h, text=f"  •  Hoş geldin, {self.aktif_kullanici}",
                 bg=SIDEBAR, fg="#cbd5e1", font=F_BODY).pack(side="left", pady=22)

        right_h = tk.Frame(header, bg=SIDEBAR)
        right_h.pack(side="right", padx=16)
        make_button(right_h, "⚠  Şikayet / Öneri", WARNING, WARNING_H,
                    command=self.sikayet_et_penceresi).pack(side="left", padx=6, pady=18)
        make_button(right_h, "Çıkış", DANGER, DANGER_H,
                    command=self.cikis_yap).pack(side="left", padx=6, pady=18)

        # Body
        body = tk.Frame(self.root, bg=BG)
        body.pack(fill="both", expand=True, padx=24, pady=18)

        # Aldığın dersler
        my = tk.Frame(body, bg=SURFACE, highlightbackground=BORDER, highlightthickness=1)
        my.pack(fill="x", pady=(0, 16))

        tk.Label(my, text="📚  Aldığın Dersler", bg=SURFACE, fg=TEXT, font=F_SUB).pack(
            anchor="w", padx=18, pady=(14, 6)
        )

        if self.ogrenci and self.ogrenci.aldigi_kurslar:
            for kurs_adi in self.ogrenci.aldigi_kurslar:
                row = tk.Frame(my, bg=SURFACE)
                row.pack(fill="x", padx=18, pady=4)
                tk.Label(row, text="●", bg=SURFACE, fg=PRIMARY, font=F_BODY_B).pack(side="left", padx=(0, 8))
                tk.Label(row, text=kurs_adi, bg=SURFACE, fg=TEXT, font=F_BODY).pack(side="left")
                make_button(row, "Bırak", DANGER, DANGER_H, font=F_SMALL,
                            command=lambda x=kurs_adi: self.birak_kurs(x)).pack(side="right")
            tk.Frame(my, bg=SURFACE, height=10).pack()
        else:
            tk.Label(my, text="Henüz kurs seçmediniz.", bg=SURFACE, fg=MUTED, font=F_BODY).pack(
                anchor="w", padx=18, pady=(0, 16)
            )

        tk.Label(body, text="🔎  Tüm Kurslar", bg=BG, fg=TEXT, font=F_SUB).pack(
            anchor="w", pady=(4, 8)
        )

        # Scroll alanı
        canvas_wrap = tk.Frame(body, bg=BG)
        canvas_wrap.pack(fill="both", expand=True)

        canvas = tk.Canvas(canvas_wrap, bg=BG, highlightthickness=0)
        scrollbar = ttk.Scrollbar(canvas_wrap, orient="vertical", command=canvas.yview)
        self.scrollable_frame = tk.Frame(canvas, bg=BG)

        self.scrollable_frame.bind(
            "<Configure>",
            lambda _e: canvas.configure(scrollregion=canvas.bbox("all")),
        )

        win_id = canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(win_id, width=e.width))

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Mouse wheel (güvenli)
        def _on_mw(event: "tk.Event[tk.Misc]") -> None:
            try:
                canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
            except tk.TclError:
                pass

        self.root.bind_all("<MouseWheel>", _on_mw)

        # Kart üretimi
        self.cards = [self._build_kurs_card(self.scrollable_frame, k) for k in self.kurslar]

        # İlk kolon hesabı
        w = self.root.winfo_width() or 1100
        self.columns = 3 if w > 1200 else (2 if w > 820 else 1)
        self.update_grid()
        self.root.bind("<Configure>", self.on_resize)

    def _build_kurs_card(self, parent: tk.Misc, k: Kurs) -> tk.Frame:
        card = tk.Frame(
            parent, bg=SURFACE, highlightbackground=BORDER, highlightthickness=1,
            padx=16, pady=14, width=320, height=240,
        )
        card.pack_propagate(False)

        top = tk.Frame(card, bg=SURFACE)
        top.pack(fill="x")
        tk.Label(top, text=k.ad, font=(FONT, 12, "bold"), bg=SURFACE, fg=TEXT,
                 anchor="w", wraplength=210, justify="left").pack(side="left")
        tk.Label(top, text=k.puan, bg=SURFACE, fg=WARNING, font=F_BODY_B).pack(side="right")

        tk.Label(card, text=f"👤  {k.egitmen}", bg=SURFACE, fg=MUTED, font=F_BODY).pack(
            anchor="w", pady=(6, 2)
        )
        tk.Label(card, text=f"🗓  {k.gun} · {k.saat}", bg=SURFACE, fg=MUTED, font=F_BODY).pack(
            anchor="w", pady=2
        )
        tk.Label(card, text=k.aciklama, bg=SURFACE, fg=TEXT, font=F_BODY,
                 wraplength=280, justify="left").pack(anchor="w", pady=(8, 0))

        tk.Frame(card, bg=SURFACE).pack(fill="both", expand=True)

        registered = bool(self.ogrenci and k.ad in self.ogrenci.aldigi_kurslar)
        if registered:
            btn: tk.Button = tk.Button(
                card, text="✓  KAYITLI", bg=DISABLED_BG, fg=MUTED, font=F_BODY_B,
                relief="flat", bd=0, state="disabled", disabledforeground=MUTED,
                padx=14, pady=7,
            )
        else:
            btn = make_button(card, "KAYIT OL", PRIMARY, PRIMARY_H,
                              command=lambda x=k.ad: self.kayit_ol(x))
        btn.pack(fill="x")

        # Hover — kartın kendisi için ince bir vurgu
        def on_enter(_e: "tk.Event[tk.Misc]") -> None:
            card.configure(highlightbackground=PRIMARY)

        def on_leave(_e: "tk.Event[tk.Misc]") -> None:
            card.configure(highlightbackground=BORDER)

        card.bind("<Enter>", on_enter)
        card.bind("<Leave>", on_leave)

        return card

    def update_grid(self) -> None:
        if not self.scrollable_frame:
            return
        for i, card in enumerate(self.cards):
            r = i // self.columns
            c = i % self.columns
            card.grid(row=r, column=c, padx=10, pady=10, sticky="nsew")

        rows = (len(self.cards) + self.columns - 1) // self.columns
        for r in range(rows):
            self.scrollable_frame.rowconfigure(r, weight=1)
        # Aktif kolonlara weight ver, geri kalanı sıfırla
        for c in range(4):
            self.scrollable_frame.columnconfigure(c, weight=1 if c < self.columns else 0)

    def on_resize(self, event: "tk.Event[tk.Misc]") -> None:
        if event.widget != self.root:
            return
        w = event.width
        new_cols = 3 if w > 1200 else (2 if w > 820 else 1)
        if new_cols != self.columns:
            self.columns = new_cols
            self.update_grid()

    # ---------------- Şikayet ----------------
    def sikayet_et_penceresi(self) -> None:
        win = tk.Toplevel(self.root)
        win.title("Şikayet / Öneri Gönder")
        win.geometry("480x440")
        win.configure(bg=BG)
        win.resizable(False, False)
        win.transient(self.root)

        tk.Label(win, text="💬  Şikayet / Öneri", bg=BG, fg=TEXT, font=F_HEAD).pack(pady=(20, 4))
        tk.Label(win, text="Yazdıklarınız anonim olarak iletilir.",
                 bg=BG, fg=MUTED, font=F_BODY).pack(pady=(0, 12))

        # Önce butonu altta sabitle ki text alanı onu ezmesin
        make_button(win, "GÖNDER", SUCCESS, SUCCESS_H,
                    command=lambda: self.sikayet_gonder(win)).pack(
            side="bottom", padx=24, pady=16, fill="x", ipady=2
        )

        wrap = tk.Frame(win, bg=SURFACE, highlightbackground=BORDER, highlightthickness=1)
        wrap.pack(padx=24, pady=(0, 4), fill="both", expand=True)

        self.txt_sikayet = tk.Text(
            wrap, font=F_BODY, bg=SURFACE, fg=TEXT, relief="flat", bd=0,
            wrap="word", padx=12, pady=10, insertbackground=PRIMARY,
        )
        self.txt_sikayet.pack(fill="both", expand=True)

    def sikayet_gonder(self, win: tk.Toplevel) -> None:
        icerik = self.txt_sikayet.get("1.0", "end").strip()
        if not icerik:
            messagebox.showwarning("Uyarı", "Lütfen şikayet veya öneri yazın.")
            return
        self.db.add_sikayet(self.aktif_kullanici, icerik)
        self.refresh_data()
        win.destroy()
        messagebox.showinfo("Teşekkürler", "İletiniz alındı, en kısa sürede incelenecek.")

    def birak_kurs(self, kurs_adi: str) -> None:
        if self.db.remove_course(self.aktif_kullanici, kurs_adi):
            self.refresh_data()
            self.ogrenci_paneli()
            messagebox.showinfo("Başarılı", f"{kurs_adi} dersi kaldırıldı.")
        else:
            messagebox.showwarning("Hata", "Ders bırakılırken bir sorun oluştu.")

    def kayit_ol(self, kurs_adi: str) -> None:
        if self.db.register_course(self.aktif_kullanici, kurs_adi):
            self.refresh_data()
            self.ogrenci_paneli()
            messagebox.showinfo("Kayıt", f"{kurs_adi} kursuna kayıt oldunuz.")
        else:
            messagebox.showwarning("Uyarı", "Bu kursa zaten kayıtlısınız.")

    # ---------------- Admin paneli ----------------
    def admin_paneli(self) -> None:
        self._clear()
        self.root.geometry("1200x800")
        self.root.resizable(True, True)
        self.root.configure(bg=BG)

        # Header
        header = tk.Frame(self.root, bg=SIDEBAR, height=72)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(header, text="👔  Yönetici Paneli", bg=SIDEBAR, fg="white",
                 font=(FONT, 16, "bold")).pack(side="left", padx=24, pady=20)
        make_button(header, "Çıkış", DANGER, DANGER_H,
                    command=self.cikis_yap).pack(side="right", padx=20, pady=18)

        body = tk.Frame(self.root, bg=BG)
        body.pack(fill="both", expand=True, padx=24, pady=18)

        # İstatistik kartları
        stats = tk.Frame(body, bg=BG)
        stats.pack(fill="x", pady=(0, 16))

        total = self.db.get_total_students()
        popular = self.db.get_most_popular_course()
        frozen = sum(1 for o in self.ogrenciler if o.frozen)

        self._stat_card(stats, "Aktif Öğrenci", str(total), PRIMARY).pack(
            side="left", padx=(0, 12), fill="both", expand=True
        )
        self._stat_card(stats, "Donmuş Hesap", str(frozen), WARNING).pack(
            side="left", padx=12, fill="both", expand=True
        )
        self._stat_card(stats, "En Popüler Kurs", popular, SUCCESS).pack(
            side="left", padx=(12, 0), fill="both", expand=True
        )

        # Aksiyonlar
        actions = tk.Frame(body, bg=BG)
        actions.pack(fill="x", pady=(0, 14))
        make_button(actions, "📬  Şikayetleri Görüntüle", ACCENT, ACCENT_H,
                    command=self.admin_sikayetleri_listele).pack(side="left", padx=(0, 8))
        make_button(actions, "💰  Hoca Maaş Güncelle", WARNING, WARNING_H,
                    command=self.admin_hoca_maas_guncelle).pack(side="left", padx=8)

        # Alt: 2 kolonlu (sol: öğrenciler, sağ: kurs kayıtları)
        bottom = tk.Frame(body, bg=BG)
        bottom.pack(fill="both", expand=True)

        self._build_admin_students(bottom)
        self._build_admin_kurs_kayit(bottom)

    def _make_scrollable(self, parent: tk.Misc) -> tk.Frame:
        """Bir parent içine scrollable canvas + iç frame kurar; mouse wheel sadece hover'da bağlanır."""
        list_wrap = tk.Frame(parent, bg=SURFACE)
        list_wrap.pack(fill="both", expand=True, padx=10, pady=(0, 12))

        canvas = tk.Canvas(list_wrap, bg=SURFACE, highlightthickness=0)
        sb = ttk.Scrollbar(list_wrap, orient="vertical", command=canvas.yview)
        inner = tk.Frame(canvas, bg=SURFACE)
        inner.bind("<Configure>", lambda _e: canvas.configure(scrollregion=canvas.bbox("all")))
        win_id = canvas.create_window((0, 0), window=inner, anchor="nw")
        canvas.configure(yscrollcommand=sb.set)
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(win_id, width=e.width))
        canvas.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")

        def _on_mw(event: "tk.Event[tk.Misc]") -> None:
            try:
                canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
            except tk.TclError:
                pass

        def _enter(_e: "tk.Event[tk.Misc]") -> None:
            canvas.bind_all("<MouseWheel>", _on_mw)

        def _leave(_e: "tk.Event[tk.Misc]") -> None:
            canvas.unbind_all("<MouseWheel>")

        canvas.bind("<Enter>", _enter)
        canvas.bind("<Leave>", _leave)
        return inner

    def _build_admin_students(self, parent: tk.Misc) -> None:
        sec = tk.Frame(parent, bg=SURFACE, highlightbackground=BORDER, highlightthickness=1)
        sec.pack(side="left", fill="both", expand=True, padx=(0, 8))

        head = tk.Frame(sec, bg=SURFACE)
        head.pack(fill="x", padx=18, pady=(14, 8))
        tk.Label(head, text="👥  Kayıtlı Öğrenciler", bg=SURFACE, fg=TEXT, font=F_SUB).pack(side="left")
        tk.Label(head, text=f"  ({len(self.ogrenciler)})", bg=SURFACE, fg=MUTED, font=F_BODY).pack(side="left")

        inner = self._make_scrollable(sec)
        for o in self.ogrenciler:
            self._build_ogrenci_row(inner, o)

    def _build_admin_kurs_kayit(self, parent: tk.Misc) -> None:
        sec = tk.Frame(parent, bg=SURFACE, highlightbackground=BORDER, highlightthickness=1)
        sec.pack(side="right", fill="both", expand=True, padx=(8, 0))

        enrollments = self._course_enrollments()
        kayitli_kurs = [(name, st) for name, st in enrollments.items() if st]
        kayitli_kurs.sort(key=lambda x: (-len(x[1]), x[0]))

        head = tk.Frame(sec, bg=SURFACE)
        head.pack(fill="x", padx=18, pady=(14, 8))
        tk.Label(head, text="📖  Kurs Kayıtları", bg=SURFACE, fg=TEXT, font=F_SUB).pack(side="left")
        tk.Label(head, text=f"  ({len(kayitli_kurs)} aktif)",
                 bg=SURFACE, fg=MUTED, font=F_BODY).pack(side="left")

        inner = self._make_scrollable(sec)

        if not kayitli_kurs:
            tk.Label(inner, text="Henüz kayıtlı kurs yok.",
                     bg=SURFACE, fg=MUTED, font=F_BODY).pack(anchor="w", padx=14, pady=20)
            return

        for course_name, students in kayitli_kurs:
            self._build_kurs_kayit_row(inner, course_name, students)

    def _build_kurs_kayit_row(self, parent: tk.Misc, course_name: str, students: list[str]) -> None:
        row = tk.Frame(parent, bg=SURFACE)
        row.pack(fill="x", padx=8, pady=4)

        card = tk.Frame(row, bg=SURFACE_2, highlightbackground=BORDER, highlightthickness=1)
        card.pack(fill="x")

        head = tk.Frame(card, bg=SURFACE_2)
        head.pack(fill="x", padx=12, pady=(8, 4))
        tk.Label(head, text=f"📘  {course_name}", bg=SURFACE_2, fg=TEXT,
                 font=F_BODY_B, anchor="w", wraplength=320, justify="left").pack(side="left")
        tk.Label(head, text=f"{len(students)} öğrenci", bg="#dbeafe", fg="#1e40af",
                 font=(FONT, 8, "bold"), padx=10, pady=2).pack(side="right")

        for s in students:
            tk.Label(card, text=f"      ●  {s}", bg=SURFACE_2, fg=MUTED,
                     font=F_BODY).pack(anchor="w", padx=14, pady=(0, 1))
        tk.Frame(card, bg=SURFACE_2, height=8).pack()

    def _course_enrollments(self) -> dict[str, list[str]]:
        """Her kurs için kayıtlı öğrencilerin listesini döndürür (kurslar listesinde olmasa bile dahil eder)."""
        enrollments: dict[str, list[str]] = {k.ad: [] for k in self.kurslar}
        for o in self.ogrenciler:
            for course_name in o.aldigi_kurslar:
                enrollments.setdefault(course_name, []).append(o.ad)
        return enrollments

    def _build_ogrenci_row(self, parent: tk.Misc, o: Ogrenci) -> None:
        row = tk.Frame(parent, bg=SURFACE)
        row.pack(fill="x", padx=8, pady=3)

        inner = tk.Frame(row, bg=SURFACE_2, highlightbackground=BORDER, highlightthickness=1)
        inner.pack(fill="x", ipady=4)

        left = tk.Frame(inner, bg=SURFACE_2)
        left.pack(side="left", fill="x", expand=True, padx=12, pady=8)

        tk.Label(left, text=f"👤  {o.ad}", bg=SURFACE_2, fg=TEXT, font=F_BODY_B).pack(side="left")

        pill_bg = "#fee2e2" if o.frozen else "#dcfce7"
        pill_fg = "#b91c1c" if o.frozen else "#15803d"
        pill_tx = "DONDURULDU" if o.frozen else "AKTİF"
        tk.Label(left, text=pill_tx, bg=pill_bg, fg=pill_fg, font=(FONT, 8, "bold"),
                 padx=10, pady=2).pack(side="left", padx=10)

        right = tk.Frame(inner, bg=SURFACE_2)
        right.pack(side="right", padx=10, pady=6)

        make_button(right, "Detay", PRIMARY, PRIMARY_H, font=F_SMALL,
                    command=lambda x=o.ad: self.ogrenci_detay_goster(x)).pack(side="left", padx=3)
        if o.frozen:
            make_button(right, "Aç", SUCCESS, SUCCESS_H, font=F_SMALL,
                        command=lambda x=o.ad: self.ac_ogrenci(x)).pack(side="left", padx=3)
        else:
            make_button(right, "Dondur", WARNING, WARNING_H, font=F_SMALL,
                        command=lambda x=o.ad: self.dondur_ogrenci(x)).pack(side="left", padx=3)
        make_button(right, "Sil", DANGER, DANGER_H, font=F_SMALL,
                    command=lambda x=o.ad: self.sil_ogrenci(x)).pack(side="left", padx=3)

    def _stat_card(self, parent: tk.Misc, title: str, value: str, accent: str) -> tk.Frame:
        f = tk.Frame(parent, bg=SURFACE, highlightbackground=BORDER, highlightthickness=1,
                     padx=18, pady=14)
        tk.Label(f, text=title.upper(), bg=SURFACE, fg=MUTED, font=F_LABEL).pack(anchor="w")
        tk.Label(f, text=value, bg=SURFACE, fg=accent, font=(FONT, 22, "bold")).pack(
            anchor="w", pady=(4, 0)
        )
        return f

    def dondur_ogrenci(self, isim: str) -> None:
        if self.db.freeze_student(isim):
            self.refresh_data()
            self.admin_paneli()
            messagebox.showinfo("Başarılı", f"{isim} donduruldu.")
        else:
            messagebox.showerror("Hata", "Öğrenci bulunamadı.")

    def ac_ogrenci(self, isim: str) -> None:
        if self.db.unfreeze_student(isim):
            self.refresh_data()
            self.admin_paneli()
            messagebox.showinfo("Başarılı", f"{isim} aktif edildi.")
        else:
            messagebox.showerror("Hata", "Öğrenci bulunamadı.")

    def sil_ogrenci(self, isim: str) -> None:
        if messagebox.askyesno("Onay", f"{isim} silinsin mi?"):
            if self.db.delete_student(isim):
                self.refresh_data()
                self.admin_paneli()
                messagebox.showinfo("Başarılı", f"{isim} silindi.")
            else:
                messagebox.showerror("Hata", "Öğrenci bulunamadı.")

    def admin_hoca_maas_guncelle(self) -> None:
        top = tk.Toplevel(self.root)
        top.title("Hoca Maaşları")
        top.geometry("520x460")
        top.configure(bg=BG)
        top.resizable(False, False)
        top.transient(self.root)

        tk.Label(top, text="💰  Hoca Maaşları", bg=BG, fg=TEXT, font=F_HEAD).pack(pady=(18, 12))

        panel = tk.Frame(top, bg=SURFACE, highlightbackground=BORDER, highlightthickness=1)
        panel.pack(fill="both", expand=True, padx=24, pady=(0, 18))

        for h in self.hocalar:
            row = tk.Frame(panel, bg=SURFACE)
            row.pack(fill="x", padx=16, pady=8)
            tk.Label(row, text=f"👨‍🏫  {h.ad}", bg=SURFACE, fg=TEXT, font=F_BODY_B).pack(side="left")
            tk.Label(row, text=f"{h.maas:,} ₺".replace(",", "."), bg=SURFACE, fg=MUTED,
                     font=F_BODY).pack(side="left", padx=12)
            make_button(row, "Güncelle", PRIMARY, PRIMARY_H, font=F_SMALL,
                        command=lambda x=h.ad, t=top: self.guncelle_maas(t, x)).pack(side="right")

    def guncelle_maas(self, top: tk.Toplevel, hoca: str) -> None:
        yeni = simpledialog.askinteger("Maaş Güncelle", f"{hoca} için yeni maaş (₺):", parent=top)
        if yeni is not None and yeni > 0:
            if self.db.update_teacher_salary(hoca, yeni):
                self.refresh_data()
                top.destroy()
                self.admin_hoca_maas_guncelle()
                messagebox.showinfo("Başarılı", f"{hoca} maaşı güncellendi.")
            else:
                messagebox.showerror("Hata", "Hoca bulunamadı.")

    def admin_sikayetleri_listele(self) -> None:
        if not self.sikayetler:
            messagebox.showinfo("Şikayetler", "Henüz şikayet yok.")
            return
        top = tk.Toplevel(self.root)
        top.title("Şikayetler")
        top.geometry("640x540")
        top.configure(bg=BG)
        top.resizable(True, True)
        top.transient(self.root)

        tk.Label(top, text="📬  Gelen Mesajlar", bg=BG, fg=TEXT, font=F_HEAD).pack(pady=(18, 12))

        wrap = tk.Frame(top, bg=SURFACE, highlightbackground=BORDER, highlightthickness=1)
        wrap.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        txt = tk.Text(wrap, wrap="word", font=F_BODY, bg=SURFACE, fg=TEXT,
                      relief="flat", bd=0, padx=14, pady=12)
        txt.pack(expand=True, fill="both")
        for s in self.sikayetler:
            txt.insert("end", f"{s['tarih']}  •  {s['ogrenci']}\n", "head")
            txt.insert("end", f"{s['metin']}\n\n")
        txt.tag_configure("head", font=(FONT, 10, "bold"), foreground=PRIMARY)
        txt.configure(state="disabled")

    def ogrenci_detay_goster(self, isim: str) -> None:
        ogr = next((o for o in self.ogrenciler if o.ad == isim), None)
        if not ogr:
            return

        win = tk.Toplevel(self.root)
        win.title(f"Öğrenci Detay — {ogr.ad}")
        win.geometry("500x680")
        win.configure(bg=BG)
        win.resizable(False, False)
        win.transient(self.root)
        win.grab_set()

        # --- Header (avatar + isim + durum) ---
        header = tk.Frame(win, bg=SIDEBAR, height=150)
        header.pack(fill="x")
        header.pack_propagate(False)

        avatar_color = MUTED if ogr.frozen else PRIMARY
        initial = ogr.ad[0].upper() if ogr.ad else "?"

        avatar = tk.Canvas(header, width=78, height=78, bg=SIDEBAR, highlightthickness=0)
        avatar.place(x=26, y=36)
        avatar.create_oval(0, 0, 78, 78, fill=avatar_color, outline="")
        avatar.create_text(39, 39, text=initial, fill="white", font=(FONT, 28, "bold"))

        info = tk.Frame(header, bg=SIDEBAR)
        info.place(x=120, y=42)
        tk.Label(info, text=ogr.ad, bg=SIDEBAR, fg="white",
                 font=(FONT, 18, "bold")).pack(anchor="w")
        tk.Label(info, text=ogr.email, bg=SIDEBAR, fg="#94a3b8",
                 font=F_BODY).pack(anchor="w", pady=(2, 0))

        pill_bg = "#fee2e2" if ogr.frozen else "#dcfce7"
        pill_fg = "#b91c1c" if ogr.frozen else "#15803d"
        pill_tx = "DONDURULDU" if ogr.frozen else "AKTİF"
        tk.Label(info, text=pill_tx, bg=pill_bg, fg=pill_fg,
                 font=(FONT, 8, "bold"), padx=10, pady=2).pack(anchor="w", pady=(8, 0))

        # Önce Kapat butonu altta sabitlensin
        make_button(win, "Kapat", PRIMARY, PRIMARY_H,
                    command=win.destroy).pack(side="bottom", padx=20, pady=(0, 18), fill="x", ipady=2)

        # --- Body ---
        body = tk.Frame(win, bg=BG)
        body.pack(fill="both", expand=True, padx=20, pady=(16, 8))

        self._detail_section(body, "👤  Kişisel Bilgiler", [
            ("Yaş", str(ogr.yas)),
            ("Telefon", ogr.tel),
        ])

        self._detail_section(body, "📞  Aile İletişimi", [
            ("Anne Tel", ogr.anne_tel),
            ("Baba Tel", ogr.baba_tel),
        ])

        # Kurslar — özel layout
        kurs_card = tk.Frame(body, bg=SURFACE, highlightbackground=BORDER, highlightthickness=1)
        kurs_card.pack(fill="both", expand=True, pady=(0, 12))

        khead = tk.Frame(kurs_card, bg=SURFACE)
        khead.pack(fill="x", padx=14, pady=(12, 6))
        tk.Label(khead, text="📚  Aldığı Kurslar", bg=SURFACE, fg=TEXT,
                 font=F_BODY_B).pack(side="left")
        tk.Label(khead, text=f"{len(ogr.aldigi_kurslar)} kurs",
                 bg="#dbeafe", fg="#1e40af", font=(FONT, 8, "bold"),
                 padx=10, pady=2).pack(side="right")

        if ogr.aldigi_kurslar:
            for k in ogr.aldigi_kurslar:
                row = tk.Frame(kurs_card, bg=SURFACE)
                row.pack(fill="x", padx=14, pady=2)
                tk.Label(row, text="●", bg=SURFACE, fg=PRIMARY,
                         font=F_BODY_B).pack(side="left", padx=(2, 8))
                tk.Label(row, text=k, bg=SURFACE, fg=TEXT, font=F_BODY).pack(side="left")
            tk.Frame(kurs_card, bg=SURFACE, height=10).pack()
        else:
            tk.Label(kurs_card, text="Henüz kayıtlı kurs yok.",
                     bg=SURFACE, fg=MUTED, font=F_BODY).pack(anchor="w", padx=14, pady=(0, 14))

    def _detail_section(self, parent: tk.Misc, title: str, rows: list[tuple[str, str]]) -> None:
        card = tk.Frame(parent, bg=SURFACE, highlightbackground=BORDER, highlightthickness=1)
        card.pack(fill="x", pady=(0, 10))

        tk.Label(card, text=title, bg=SURFACE, fg=TEXT, font=F_BODY_B).pack(
            anchor="w", padx=14, pady=(12, 8)
        )

        for label, value in rows:
            r = tk.Frame(card, bg=SURFACE)
            r.pack(fill="x", padx=14, pady=2)
            tk.Label(r, text=label.upper(), bg=SURFACE, fg=MUTED, font=F_LABEL,
                     width=12, anchor="w").pack(side="left")
            tk.Label(r, text=value, bg=SURFACE, fg=TEXT, font=F_BODY).pack(side="left")

        tk.Frame(card, bg=SURFACE, height=10).pack()

    def cikis_yap(self) -> None:
        self.aktif_kullanici = ""
        self.refresh_data()
        self.giris_ekrani()


if __name__ == "__main__":
    root = tk.Tk()
    KursSistemi(root)
    root.mainloop()
