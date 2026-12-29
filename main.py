import tkinter as tk
from tkinter import messagebox
from pathlib import Path
import sys
import time
import pygame
from PIL import Image, ImageTk

BASE = Path(getattr(sys, "_MEIPASS", Path(__file__).parent))
IMAGE = BASE / "prank.png"
SOUND = BASE / "sound.mp3"
PLAY_SECONDS = 60


class PrankScreen:
    def __init__(self, root):
        self.root = root
        self.started = time.monotonic()

        root.title("NIFY Prank Screen")
        root.configure(bg="black")
        root.attributes("-fullscreen", True)
        root.attributes("-topmost", True)
        root.config(cursor="none")
        root.bind("<Escape>", lambda e: self.close())
        root.bind("<Alt-F4>", lambda e: self.close())
        root.protocol("WM_DELETE_WINDOW", self.close)

        # Load PNG/JPEG/WebP using Pillow
        image = Image.open(IMAGE).convert("RGB")
        image.thumbnail(
            (root.winfo_screenwidth(), root.winfo_screenheight()),
            Image.Resampling.LANCZOS
        )

        self.photo = ImageTk.PhotoImage(image)

        self.label = tk.Label(
            root, image=self.photo,
            bg="black", borderwidth=0
        )
        self.label.place(relx=0.5, rely=0.5, anchor="center")

        self.hint = tk.Label(
            root,
            text="Нажмите ESC или ALT+F4 для выхода",
            bg="black", fg="white",
            font=("Arial", 11)
        )
        self.hint.place(relx=0.5, rely=0.98, anchor="s")

        pygame.mixer.init()
        pygame.mixer.music.load(str(SOUND))
        pygame.mixer.music.play(loops=-1)

        root.after(100, self.check_timer)

    def check_timer(self):
        if time.monotonic() - self.started >= PLAY_SECONDS:
            pygame.mixer.music.stop()
        else:
            self.root.after(100, self.check_timer)

    def close(self):
        try:
            pygame.mixer.music.stop()
            pygame.mixer.quit()
        except pygame.error:
            pass
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    try:
        app = PrankScreen(root)
        root.mainloop()
    except Exception as error:
        messagebox.showerror("NIFY Error", str(error))
        root.destroy()
