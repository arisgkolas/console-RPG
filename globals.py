rows, cols = 40, 100
x, y = 10, 25

def clear_screen():
    print("\033[H", end="")
def render(entities):
    buf = [["." for _ in range(cols)] for _ in range(rows)]
    for e in entities: e.draw(buf)
    clear_screen()
    for r in buf: print("".join(r))
