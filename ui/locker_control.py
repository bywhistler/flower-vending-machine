import tkinter as tk
from hardware.relay import open_locker
from hardware.logger import log

def open_locker_control(parent):
    win = tk.Toplevel(parent)
    win.attributes("-fullscreen", True)
    win.configure(bg="#111")

    tk.Label(win, text="KAPAK AÇ", fg="white", bg="#111",
             font=("Arial", 28, "bold")).pack(pady=20)

    frame = tk.Frame(win, bg="#111")
    frame.pack()

    for i in range(1, 10):
        tk.Button(
            frame,
            text=f"Bölme {i}",
            font=("Arial", 22),
            width=12,
            height=2,
            bg="#2b7",
            command=lambda i=i: (
                log(f"Bölme {i} manuel açıldı"),
                open_locker(i)
            )
        ).grid(row=(i-1)//3, column=(i-1)%3, padx=15, pady=15)

    tk.Button(
        win, text="Geri",
        font=("Arial", 22),
        bg="gray",
        command=win.destroy
    ).pack(pady=30)
