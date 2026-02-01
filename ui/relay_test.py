import tkinter as tk
from hardware.relay import open_locker
from hardware.logger import log

def open_relay_test(parent):
    win = tk.Toplevel(parent)
    win.attributes("-fullscreen", True)
    win.configure(bg="black")

    tk.Label(win, text="RÖLE TEST", fg="white", bg="black",
             font=("Arial", 28, "bold")).pack(pady=20)

    frame = tk.Frame(win, bg="black")
    frame.pack()

    for i in range(1, 10):
        tk.Button(
            frame,
            text=f"Röle {i}",
            font=("Arial", 22),
            width=10,
            height=2,
            command=lambda i=i: (
                log(f"Röle {i} test"),
                open_locker(i)
            )
        ).grid(row=(i-1)//3, column=(i-1)%3, padx=20, pady=20)

    tk.Button(
        win, text="Geri",
        font=("Arial", 22),
        command=win.destroy
    ).pack(pady=30)
