import tkinter as tk
from PIL import Image, ImageTk
from config import GRID_POSITIONS
from hardware.price_store import load_prices
from ui.payment_popup import show_payment_popup
from ui.admin_popup import open_admin_popup

prices = load_prices()
buttons = {}
images = {}

def load_images():
    for i in range(1, 10):
        img = Image.open(f"assets/flowers/{i}.png").resize((450, 450))
        images[i] = ImageTk.PhotoImage(img)

def create_main_screen(root):
    load_images()
    frame = tk.Frame(root, bg="black")
    frame.pack(expand=True)

    def refresh_ui():
        for i, c in buttons.items():
            c.itemconfig("price", text=f"{prices[i]} ₺")

    secret = tk.Button(root, text="", bg="black",
        command=lambda: open_admin_popup(root, prices, refresh_ui))
    secret.place(x=5, y=5)

    for box_id, (r, c) in GRID_POSITIONS.items():
        canvas = tk.Canvas(frame, width=460, height=520, bg="black", highlightthickness=0)
        canvas.grid(row=r, column=c, padx=40, pady=30)
        canvas.create_image(230, 230, image=images[box_id])
        canvas.create_rectangle(0, 460, 460, 520, fill="black")
        canvas.create_text(230, 490, text=f"{prices[box_id]} ₺",
            fill="white", font=("Arial", 28, "bold"), tags="price")
        canvas.bind("<Button-1>",
            lambda e, i=box_id: show_payment_popup(root, i, prices[i]))
        buttons[box_id] = canvas
