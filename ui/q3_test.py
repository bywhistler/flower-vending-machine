import tkinter as tk
from hardware.payment import q3_status
from hardware.logger import log

def open_q3_test(parent):
    win = tk.Toplevel(parent)
    win.attributes("-fullscreen", True)
    win.configure(bg="#003")

    tk.Label(
        win,
        text="Q3 BAĞLANTI TESTİ",
        fg="white", bg="#003",
        font=("Arial", 28, "bold")
    ).pack(pady=40)

    lbl = tk.Label(
        win,
        text="Test ediliyor...",
        fg="yellow",
        bg="#003",
        font=("Arial", 22)
    )
    lbl.pack(pady=20)

    def run_test():
        ok = q3_status()
        if ok:
            lbl.config(text="Q3 BAĞLI ✅", fg="lightgreen")
            log("Q3 bağlantı OK")
        else:
            lbl.config(text="Q3 BAĞLI DEĞİL ❌", fg="red")
            log("Q3 bağlantı HATA")

    win.after(500, run_test)

    tk.Button(
        win, text="Geri",
        font=("Arial", 22),
        command=win.destroy
    ).pack(pady=40)
