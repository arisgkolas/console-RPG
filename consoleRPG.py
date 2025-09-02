import msvcrt
import time
import os
import ctypes
#------------------
import ExplorerClass
import SpearClass
import globals as g
import BasketClass


os.system("echo \033[?25l")  # Hide cursor

# Windows API ctypes libr -> windows dll libr -> keystate func ------ basically gat pressed state
GetAsyncKeyState = ctypes.windll.user32.GetAsyncKeyState
VK_A = 0x41 
VK_SPACE = 0x20

print("\n"*g.rows)
explorer = ExplorerClass.Explorer(g.x, g.y)
spear = SpearClass.Spear(g.x, g.y)
basket = BasketClass.Basket(g.x, g.y)

while True:
    if GetAsyncKeyState(VK_A) & 0x8000:
        explorer.aim() # 0x8000 high bit
    else:
        explorer.idle()

    if msvcrt.kbhit():
        k = msvcrt.getch()
        if k == b'\xe0': 
            a = msvcrt.getch()
            if explorer.state != "attack":
                if a == b'K': explorer.move(-1,0)
                elif a == b'M': explorer.move(1,0)
                elif a == b'P': explorer.move(0,1)
                elif a == b'H': explorer.move(0,-1)
            else:
                if a == b'H': explorer.aim_level = min(len(explorer.AIM_ANGLES) - 1, explorer.aim_level + 1)
                elif a == b'P': explorer.aim_level = max(0, explorer.aim_level - 1)
                elif a == b'K': explorer.adjust_power(-2/10)
                elif a == b'M': explorer.adjust_power(2/10)
                explorer.aim()
        elif k == b' ':  
            if not spear.active:
                spear.sx, spear.sy = explorer.px, explorer.py
                spear.launch(power=explorer.get_power(), angle=explorer.angle)
            explorer.idle()
        elif k == b'\x1b':  
            break

    spear.update()
    g.render([explorer, spear, basket])
    time.sleep(0.05)
