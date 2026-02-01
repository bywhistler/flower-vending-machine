import tkinter as tk
from ui.gif_player import GifPlayer

def show_thank_you_screen(root):
    screen = tk.Toplevel(root)
    screen.attributes("-fullscreen", True)
    screen.configure(bg="white")

    screen.lift()
    screen.focus_force()

    # ---------- METİN ----------
    lbl_thanks = tk.Label(
        screen,
        text="Ödemeniz için teşekkür ederiz 💐",
        font=("Arial", 36, "bold"),
        fg="#006600",
        bg="white"
    )
    lbl_thanks.pack(pady=40)

    lbl_reminder = tk.Label(
        screen,
        text="Çiçeğinizi almayı unutmayın",
        font=("Arial", 28, "bold"),
        fg="#333333",
        bg="white"
    )
    lbl_reminder.pack(pady=20)

    # ---------- ANİMASYON ----------
    try:
        gif = GifPlayer(screen, "assets/animations/take_flower.gif")
        gif.pack(pady=30)
    except Exception as e:
        print("Teşekkür GIF yüklenemedi:", e)

    # ---------- OTOMATİK KAPANMA ----------
    screen.after(5000, screen.destroy)
