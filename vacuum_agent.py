import random

class Environment:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.grid = [[1 for _ in range(cols)] for _ in range(rows)]  # 1 = dirty

    def clean_tile(self, x, y):
        self.grid[x][y] = 0  # 0 = clean

    def is_dirty(self, x, y):
        return self.grid[x][y] == 1


class VacuumAgent:
    def __init__(self, environment):
        self.env = environment
        self.x = 0
        self.y = 0

    def move(self):
        direction = random.choice(["up", "down", "left", "right"])

        if direction == "up" and self.x > 0:
            self.x -= 1
        elif direction == "down" and self.x < self.env.rows - 1:
            self.x += 1
        elif direction == "left" and self.y > 0:
            self.y -= 1
        elif direction == "right" and self.y < self.env.cols - 1:
            self.y += 1

    def act(self):
        if self.env.is_dirty(self.x, self.y):
            self.env.clean_tile(self.x, self.y)
        else:
            self.move()
