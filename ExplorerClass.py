import globals as g

class Explorer:
    SPRITES = {
        "idle": {
            (0,0): "o", 
            (1,-1): "/", 
            (1,0): "8", 
            (1,1): "\\", 
            (2,-1): "/", 
            (2,1): "\\"
        },
        "attack": {
            (0,0): "o", 
            (0, 1): "/",
            (0, 2): "/",
            (1, 0): "8",
            (2, -1): "/",
            (2, 0): " ",
            (2, 1): ">"
        }
    }
    AIM_ANGLES = [i * 5 for i in range(2, 18)]
    def __init__(self, x, y):
        self.px = x
        self.py = y
        self.state = "idle"
        self.aim_level = 1
        self.angle = self.AIM_ANGLES[self.aim_level]
        self.power = 5     # Default power
        self.min_power = 2
        self.max_power = 10
    def move(self, dx, dy):
        max_y = g.rows - 3
        max_x = g.cols - 1
        self.px = max(0, min(max_x, self.px + dx))
        self.py = max(0, min(max_y, self.py + dy))
    def aim(self):
        self.state = "attack"
        self.angle = self.AIM_ANGLES[self.aim_level]
    def idle(self):
        self.state = "idle"
    def adjust_power(self, adder):
        self.power = min(max(self.min_power, self.power + adder), self.max_power)
    def get_power(self):
        return self.power
    def draw(self, buffer):
        if self.state == "attack":
            # Power percentage display above angle
            percent = int((self.power / self.max_power) * 100)
            percent_str = f"{percent:>3}%"
            percentdisp = list(percent_str)
            buffer[self.py - 1][self.px + 2] = percentdisp[0]
            buffer[self.py - 1][self.px + 3] = percentdisp[1]
            buffer[self.py - 1][self.px + 4] = percentdisp[2]
            if len(percent_str) == 4:
                buffer[self.py - 1][self.px + 5] = percentdisp[3]

            angle_display = f"{self.angle}°"
            displist = list(angle_display)
            buffer[self.py][self.px + 3] = displist[0]
            buffer[self.py][self.px + 4] = displist[1]
            buffer[self.py][self.px + 5] = displist[2]

        sprite = self.SPRITES[self.state]
        for (dy, dx), s in sprite.items():
            r, c = self.py + dy, self.px + dx
            if 0 <= r < g.rows and 0 <= c < g.cols:
                buffer[r][c] = s
