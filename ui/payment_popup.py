from ui.thank_you_screen import show_thank_you_screen
import tkinter as tk
from hardware.payment import request_payment
from hardware.relay import open_locker
from ui.gif_player import GifPlayer
from hardware.logger import log
import threading
import time

TIMEOUT_SECONDS = 30


def show_payment_popup(root, box_id, price):
    popup = tk.Toplevel(root)
    popup.title("Ödeme")
    popup.geometry("500x450")
    popup.configure(bg="white")

    popup.transient(root)
    popup.lift()
    popup.focus_force()
    popup.after(100, popup.grab_set)

    state = {
        "active": True,
        "payment_started": False
    }

    # ---------- UI ----------
    tk.Label(
        popup,
        text=f"{price} ₺",
        font=("Arial", 32, "bold"),
        bg="white"
    ).pack(pady=10)

    try:
        gif = GifPlayer(popup, "assets/animations/tap_card.gif")
        gif.pack(pady=10)
    except Exception as e:
        log(f"GIF yüklenemedi: {e}")

    lbl_status = tk.Label(
        popup,
        text="Lütfen kartınızı okutunuz",
        font=("Arial", 18, "bold"),
        fg="#333333",
        bg="white"
    )
    lbl_status.pack(pady=20)

    btn_cancel = tk.Button(
        popup,
        text="İptal",
        font=("Arial", 16),
        bg="#cc0000",
        fg="white",
        width=12,
        command=lambda: cancel("İşlem iptal edildi")
    )
    btn_cancel.pack(pady=10)

    # ---------- UI SAFE ----------
    def ui_update(text, color="#333333"):
        if popup.winfo_exists():
            lbl_status.config(text=text, fg=color)

    # ---------- CANCEL ----------
    def cancel(reason):
        if not state["active"]:
            return
        state["active"] = False
        log(reason)
        root.after(0, lambda: ui_update(reason, "#cc0000"))
        root.after(1500, popup.destroy)

    # ---------- TIMEOUT ----------
    def timeout_checker():
        start = time.time()
        while time.time() - start < TIMEOUT_SECONDS:
            if not state["active"] or state["payment_started"]:
                return
            time.sleep(0.5)

        cancel("Ödeme zaman aşımı")

    # ---------- PAYMENT ----------
    def payment_worker():
        state["payment_started"] = True
        log(f"Ödeme başlatıldı: Bölme {box_id}, {price}₺")

        success = request_payment(price)

        if not state["active"]:
            return

        if success:
            root.after(
                0,
                lambda: ui_update("Ödemeniz için teşekkür ederiz 💐", "#006600")
            )
            log("Ödeme başarılı")

            open_locker(box_id)
            log(f"Bölme {box_id} açıldı")

            time.sleep(2)
            root.after(0, popup.destroy)
            root.after(100, lambda: show_thank_you_screen(root))

        else:
            root.after(
                0,
                lambda: ui_update("Ödeme alınamadı", "#cc0000")
            )
            log("Ödeme başarısız")
            time.sleep(2)
            root.after(0, popup.destroy)

    # ---------- THREADS ----------
    threading.Thread(target=timeout_checker, daemon=True).start()
    threading.Thread(target=payment_worker, daemon=True).start()
