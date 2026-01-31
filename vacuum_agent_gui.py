import tkinter as tk
import time
import random
from vacuum_agent import Environment, VacuumAgent
from PIL import Image, ImageTk


class VacuumGUI:
    def __init__(self, root, rows=5, cols=5):
        self.root = root
        self.rows = rows
        self.cols = cols

        self.env = Environment(rows, cols)
        self.agent = VacuumAgent(self.env)

        self.running = False
        self.speed = 500
        self.moves_count = 0
        self.start_time = None

        self.images = {}
        self.load_images()

        self.canvas = tk.Canvas(root, width=cols*80, height=rows*80, bg="white")
        self.canvas.grid(row=0, column=0, rowspan=10)

        self.control_frame = tk.Frame(root)
        self.control_frame.grid(row=0, column=1, sticky="n")

        self.status_label = tk.Label(self.control_frame, text="Status: Idle", font=("Arial", 12))
        self.status_label.pack(pady=5)

        self.moves_label = tk.Label(self.control_frame, text="Moves: 0", font=("Arial", 12))
        self.moves_label.pack(pady=5)

        self.progress_label = tk.Label(self.control_frame, text="Progress: 0%", font=("Arial", 12))
        self.progress_label.pack(pady=5)

        tk.Button(self.control_frame, text="Start", command=self.start).pack(pady=5)
        tk.Button(self.control_frame, text="Pause", command=self.pause).pack(pady=5)
        tk.Button(self.control_frame, text="Reset", command=self.reset).pack(pady=5)

        self.speed_slider = tk.Scale(
            self.control_frame,
            from_=100,
            to=1000,
            orient="horizontal",
            label="Speed (ms)",
            command=self.update_speed
        )
        self.speed_slider.set(self.speed)
        self.speed_slider.pack(pady=5)

        self.place_obstacles()
        self.update_gui()

    def load_images(self):
        self.images["vacuum"] = ImageTk.PhotoImage(Image.open("vacuum image.png").resize((80, 80)))
        self.images["clean"] = ImageTk.PhotoImage(Image.open("Cleaned_tile_image.png").resize((80, 80)))
        self.images["dirty"] = ImageTk.PhotoImage(Image.open("Dirty tile image.png").resize((80, 80)))
        self.images["obstacle"] = ImageTk.PhotoImage(Image.open("Obstacles image.png").resize((80, 80)))

    def place_obstacles(self, count=5):
        self.obstacles = set()
        while len(self.obstacles) < count:
            x = random.randint(0, self.rows - 1)
            y = random.randint(0, self.cols - 1)
            if (x, y) != (self.agent.x, self.agent.y):
                self.obstacles.add((x, y))

    def update_gui(self):
        self.canvas.delete("all")

        for i in range(self.rows):
            for j in range(self.cols):
                x1, y1 = j*80, i*80
                if (i, j) in self.obstacles:
                    self.canvas.create_image(x1, y1, anchor="nw", image=self.images["obstacle"])
                elif self.env.grid[i][j] == 1:
                    self.canvas.create_image(x1, y1, anchor="nw", image=self.images["dirty"])
                else:
                    self.canvas.create_image(x1, y1, anchor="nw", image=self.images["clean"])

        self.canvas.create_image(
            self.agent.y*80,
            self.agent.x*80,
            anchor="nw",
            image=self.images["vacuum"]
        )

        cleaned = sum(row.count(0) for row in self.env.grid)
        total = self.rows * self.cols
        progress = int((cleaned / total) * 100)

        self.progress_label.config(text=f"Progress: {progress}%")
        self.moves_label.config(text=f"Moves: {self.moves_count}")

    def start(self):
        if not self.running:
            self.running = True
            self.status_label.config(text="Status: Running")
            self.run_agent()

    def pause(self):
        self.running = False
        self.status_label.config(text="Status: Paused")

    def reset(self):
        self.running = False
        self.env = Environment(self.rows, self.cols)
        self.agent = VacuumAgent(self.env)
        self.moves_count = 0
        self.place_obstacles()
        self.update_gui()
        self.status_label.config(text="Status: Reset")

    def update_speed(self, value):
        self.speed = int(value)

    def run_agent(self):
        if self.running:
            if (self.agent.x, self.agent.y) in  self.obstacles:
                self.agent.move()
            else:    
                self.agent.act()
                self.moves_count += 1
                self.update_gui()
            self.root.after(self.speed, self.run_agent)


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Smart Vacuum Cleaner AI Agent")
    app = VacuumGUI(root)
    root.mainloop()
