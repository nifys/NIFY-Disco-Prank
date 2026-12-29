import math
import random
import sys
import tkinter as tk
from pathlib import Path

import pygame

APP_TITLE = "NIFY Disco Prank"
ICON_SET = ["🎉", "🪩", "🎈", "⭐", "💥", "🎵", "🎊", "✨", "🕺", "💃", "🌟", "🎁"]

def resource_path(relative):
    root = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
    return root / relative

class DiscoScreen:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title(APP_TITLE)
        self.root.configure(bg="#090016")
        self.root.attributes("-fullscreen", True)
        self.root.attributes("-topmost", True)
        self.root.protocol("WM_DELETE_WINDOW", self.close)
        self.root.bind("<Escape>", self.close)
        self.root.bind("<Alt-F4>", self.close)
        self.root.bind("<Control-q>", self.close)

        self.width = self.root.winfo_screenwidth()
        self.height = self.root.winfo_screenheight()
        self.canvas = tk.Canvas(
            self.root, width=self.width, height=self.height,
            bg="#090016", highlightthickness=0
        )
        self.canvas.pack(fill="both", expand=True)

        self.items = []
        for _ in range(38):
            x = random.randint(35, self.width - 35)
            y = random.randint(35, self.height - 35)
            icon = random.choice(ICON_SET)
            size = random.randint(22, 54)
            item = self.canvas.create_text(
                x, y, text=icon, font=("Segoe UI Emoji", size, "bold"),
                fill="white"
            )
            self.items.append({
                "id": item,
                "x": float(x), "y": float(y),
                "vx": random.uniform(-5.0, 5.0),
                "vy": random.uniform(-4.5, 4.5),
                "phase": random.random() * math.tau,
                "size": size,
            })

        # Semi-transparent-looking in-app notice, drawn with stipple.
        panel_w, panel_h = 440, 76
        px = (self.width - panel_w) // 2
        py = 24
        self.canvas.create_rectangle(
            px, py, px + panel_w, py + panel_h,
            fill="#20202b", outline="#b9a7ff", width=2, stipple="gray50"
        )
        self.canvas.create_text(
            self.width // 2, py + panel_h // 2,
            text="Для выхода нажмите ESC или Alt+F4",
            fill="white", font=("Segoe UI", 19, "bold")
        )

        self.start_audio()
        self.animate()
        self.root.mainloop()

    def start_audio(self):
        try:
            pygame.mixer.init()
            pygame.mixer.music.load(str(resource_path("assets/disco.mp3")))
            pygame.mixer.music.play(-1)
        except Exception as exc:
            print(f"Audio could not be started: {exc}")

    def animate(self):
        if not self.root.winfo_exists():
            return
        for item in self.items:
            item["phase"] += 0.13
            item["x"] += item["vx"] + math.sin(item["phase"]) * 2.0
            item["y"] += item["vy"] + math.cos(item["phase"] * 1.3) * 2.0
            if item["x"] < 24 or item["x"] > self.width - 24:
                item["vx"] *= -1
            if item["y"] < 105 or item["y"] > self.height - 24:
                item["vy"] *= -1
            self.canvas.coords(item["id"], item["x"], item["y"])
            self.canvas.itemconfigure(
                item["id"],
                font=("Segoe UI Emoji",
                      max(18, int(item["size"] + math.sin(item["phase"] * 2) * 8)),
                      "bold")
            )
        self.root.after(25, self.animate)

    def close(self, event=None):
        try:
            pygame.mixer.music.stop()
            pygame.mixer.quit()
        except Exception:
            pass
        self.root.destroy()

if __name__ == "__main__":
    DiscoScreen()
