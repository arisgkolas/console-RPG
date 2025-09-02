import math
import globals as g

class Spear:
    def __init__(self, x, y):
        self.sx = x
        self.sy = y
        self.vx = 0  # initial velocity
        self.vy = 0
        self.active = False
    def launch(self, power=2.5, angle=45):
        rad = math.radians(angle)
        self.vx = power * math.cos(rad)
        self.vy = -power * math.sin(rad)
        self.active = True
    def update(self, gravity=0.2, board_height=g.rows):
        if not self.active:
            return
        self.sx += self.vx  # physics / kinematic equasions
        self.sy += self.vy / 1.5
        self.vy += gravity
        if self.sy >= board_height-1 or self.sx >= g.cols-1 or self.sx < 0:  # out of bounds
            self.active = False
    def draw(self, buffer):
        if self.active:
            r, c = int(self.sy), int(self.sx)
            if 0 <= r < g.rows and 0 <= c < g.cols:
                buffer[r][c] = "o"
