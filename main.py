import tkinter as tk
import time
from ui.main_screen import create_main_screen
from ui.service_menu import open_service_menu
from hardware.logger import log

# ---------------- CONFIG ----------------
CORNER_SIZE = 120
HOLD_SECONDS = 5
ADMIN_PIN = "1234"

# ---------------- GLOBAL ----------------
corner_press_time = None
root = None
watchdog_enabled = True


# ---------- SOL ÜST KÖŞE ----------
def corner_pressed(event):
    global corner_press_time
    if event.x <= CORNER_SIZE and event.y <= CORNER_SIZE:
        corner_press_time = time.time()
        log("Sol üst köşeye basıldı")


def corner_released(event):
    global corner_press_time
    corner_press_time = None


# ---------- WATCHDOG ----------
def watchdog():
    global corner_press_time
    if watchdog_enabled and corner_press_time:
        if time.time() - corner_press_time >= HOLD_SECONDS:
            corner_press_time = None
            show_admin_pin()
    root.after(100, watchdog)


# ---------- ADMIN PIN ----------
def show_admin_pin():
    global watchdog_enabled
    watchdog_enabled = False   # 🔴 ÇOK ÖNEMLİ

    log("Admin PIN ekranı açılıyor")

    popup = tk.Toplevel(root)
    popup.configure(bg="black")

    # Root boyutunu al → siyah ekran bug’ını çözer
    popup.geometry(
        f"{root.winfo_screenwidth()}x{root.winfo_screenheight()}+0+0"
    )

    popup.transient(root)
    popup.focus_force()

    container = tk.Frame(popup, bg="black")
    container.pack(expand=True)

    tk.Label(
        container,
        text="SERVİS MODU",
        fg="white",
        bg="black",
        font=("Arial", 32, "bold")
    ).pack(pady=30)

    entry = tk.Entry(
        container,
        font=("Arial", 28),
        justify="center",
        show="*"
    )
    entry.pack(pady=20)
    entry.focus_set()

    lbl_status = tk.Label(
        container,
        text="PIN giriniz",
        fg="gray",
        bg="black",
        font=("Arial", 18)
    )
    lbl_status.pack(pady=10)

    def check_pin():
        global watchdog_enabled
        if entry.get() == ADMIN_PIN:
            log("Admin PIN doğru")
            popup.destroy()
            watchdog_enabled = True
            open_service_menu(root)
        else:
            log("Admin PIN hatalı")
            lbl_status.config(text="Hatalı PIN", fg="red")
            popup.after(1200, lambda: (
                popup.destroy(),
                enable_watchdog()
            ))

    tk.Button(
        container,
        text="GİRİŞ",
        font=("Arial", 24),
        bg="green",
        fg="white",
        width=10,
        command=check_pin
    ).pack(pady=30)


def enable_watchdog():
    global watchdog_enabled
    watchdog_enabled = True


# ---------- ANA ----------
def main():
    global root

    log("Flower Vending UI başlatılıyor")

    root = tk.Tk()
    root.title("Flower Vending Machine")

    root.attributes("-fullscreen", True)
    root.configure(bg="white")
    root.focus_force()
    root.config(cursor="none")

    root.bind("<ButtonPress-1>", corner_pressed)
    root.bind("<ButtonRelease-1>", corner_released)

    create_main_screen(root)

    watchdog()
    root.mainloop()


# ---------- ENTRY ----------
if __name__ == "__main__":
    main()
