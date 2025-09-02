import globals as g

class Basket:
    SPRITES = {
        "NonScore": {
            (-3, 30): "_",
            (-3, 31): "_",
            (-3, 32): "_",
            (-3, 33): "_",
            (-3, 34): "_",
            (-3, 35): "|",
            (-2, 30): "\\",
            (-2, 31): "%",
            (-2, 32): "%",
            (-2, 33): "/",
            (-2, 34): " ",
            (-2, 35): "|",
            (-2, 36): "~",
            (-2, 37): "~",
            (-2, 38): "\\",
            (-1, 38): "|",
            (0, 38): "|",
            (1, 38): "|",
            (2, 38): "|",
            (3, 36): "~",
            (3, 37): "~",
            (3, 38): "~",
            (3, 39): "~",
            (3, 40): "~",
        }
    }
    def __init__(self, x, y):
        self.bx = x
        self.by = y
        self.state = "NonScore"        
    def draw(self, buffer):
        sprite = self.SPRITES[self.state]
        for (dy, dx), s in sprite.items():
            r, c = self.by + dy, self.bx + dx
            if 0 <= r < g.rows and 0 <= c < g.cols:
                buffer[r][c] = s