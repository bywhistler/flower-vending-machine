import tkinter as tk
import subprocess
from ui.relay_test import open_relay_test
from ui.locker_control import open_locker_control
from ui.q3_test import open_q3_test
from hardware.logger import log

def open_service_menu(root):
    log("Servis menüsü açıldı")

    win = tk.Toplevel(root)
    win.attributes("-fullscreen", True)
    win.configure(bg="#222")
    win.grab_set()

    tk.Label(
        win, text="SERVİS MENÜSÜ",
        fg="white", bg="#222",
        font=("Arial", 32, "bold")
    ).pack(pady=30)

    def btn(text, cmd):
        return tk.Button(
            win, text=text, command=cmd,
            font=("Arial", 26),
            width=28, height=2,
            bg="#444", fg="white"
        )

    btn("🔌 Röle Test", lambda: open_relay_test(win)).pack(pady=10)
    btn("🚪 Kapak Aç", lambda: open_locker_control(win)).pack(pady=10)
    btn("💳 Q3 Bağlantı Testi", lambda: open_q3_test(win)).pack(pady=10)
    btn("🔄 Sistemi Yeniden Başlat", reboot_system).pack(pady=20)
    btn("❌ Geri", win.destroy).pack(pady=30)


def reboot_system():
    log("Sistem yeniden başlatılıyor (servis)")
    subprocess.Popen(["sudo", "/sbin/reboot"])
