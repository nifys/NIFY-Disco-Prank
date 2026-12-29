import tkinter as tk
from pathlib import Path
import time
import pygame

BASE = Path(__file__).resolve().parent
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
        root.config(cursor="none")  # Hides the pointer only inside this window.
        root.bind("<Escape>", lambda _event: self.close())
        root.bind("<Alt-F4>", lambda _event: self.close())
        root.protocol("WM_DELETE_WINDOW", self.close)

        self.photo = tk.PhotoImage(file=str(IMAGE))
        screen_w = root.winfo_screenwidth()
        screen_h = root.winfo_screenheight()

        # Resize by integer subsampling so the image fits the display.
        factor = max(1, (self.photo.width() + screen_w - 1) // screen_w,
                     (self.photo.height() + screen_h - 1) // screen_h)
        shown = self.photo.subsample(factor, factor)

        self.image_label = tk.Label(root, image=shown, bg="black", borderwidth=0)
        self.image_label.image = shown
        self.image_label.place(relx=0.5, rely=0.5, anchor="center")

        self.hint = tk.Label(
            root, text="Нажмите Esc или Alt+F4 для выхода",
            bg="black", fg="white", font=("Arial", 11)
        )
        self.hint.place(relx=0.5, rely=0.98, anchor="s")

        pygame.mixer.init()
        pygame.mixer.music.load(str(SOUND))
        pygame.mixer.music.play(loops=-1)
        root.after(100, self.check_audio_timer)

    def check_audio_timer(self):
        if time.monotonic() - self.started >= PLAY_SECONDS:
            pygame.mixer.music.stop()
        else:
            self.root.after(100, self.check_audio_timer)

    def close(self):
        try:
            pygame.mixer.music.stop()
            pygame.mixer.quit()
        finally:
            self.root.destroy()

if __name__ == "__main__":
    app = tk.Tk()
    PrankScreen(app)
    app.mainloop()
