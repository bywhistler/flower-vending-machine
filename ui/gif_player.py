import tkinter as tk
from PIL import Image, ImageTk, ImageSequence

class GifPlayer(tk.Label):
    def __init__(self, parent, path, delay=80):
        self.frames = []
        img = Image.open(path)
        for f in ImageSequence.Iterator(img):
            self.frames.append(ImageTk.PhotoImage(f))
        self.index = 0
        self.delay = delay
        super().__init__(parent, image=self.frames[0])
        self.after(self.delay, self.play)

    def play(self):
        self.index = (self.index + 1) % len(self.frames)
        self.config(image=self.frames[self.index])
        self.after(self.delay, self.play)
