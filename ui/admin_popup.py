import tkinter as tk
from tkinter import simpledialog
from config import ADMIN_PASSWORD
from ui.admin_state import can_access, record_fail, reset_fail
from hardware.price_store import save_prices
from hardware.logger import log

def open_admin_popup(root, prices, refresh_ui):
    if not can_access():
        return

    pw = simpledialog.askstring("Admin", "Şifre:", show="*")
    if pw != ADMIN_PASSWORD:
        record_fail()
        return

    reset_fail()
    win = tk.Toplevel(root)
    win.geometry("400x600")
    win.grab_set()

    entries = {}
    for i in range(1, 10):
        tk.Label(win, text=f"Çiçek {i}").pack()
        e = tk.Entry(win)
        e.insert(0, prices[i])
        e.pack()
        entries[i] = e

    def save():
        for i, e in entries.items():
            prices[i] = int(e.get())
        save_prices(prices)
        refresh_ui()
        log("Admin fiyatları güncelledi")
        win.destroy()

    tk.Button(win, text="Kaydet", command=save).pack(pady=20)
