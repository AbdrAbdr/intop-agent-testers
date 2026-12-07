"""Click. Usage: python scripts/desktop/click.py img X Y [double|right]  (X Y read on the last screenshot: converted for you)
       or: python scripts/desktop/click.py X Y [double|right]      (X Y already in click space)"""
import sys, pyautogui
sys.path.insert(0, __import__("os").path.dirname(__file__))
from _coords import parse
pyautogui.PAUSE = 0.2
x, y, rest = parse(sys.argv[1:])
mode = rest[0] if rest else "left"
w, h = pyautogui.size()
if not (0 <= x < w and 0 <= y < h):
    sys.exit(f"outside the screen ({w}x{h})")
pyautogui.moveTo(x, y, duration=0.15)
{"left": pyautogui.click, "double": pyautogui.doubleClick, "right": pyautogui.rightClick}[mode]()
print(f"{mode} click at ({x},{y}): check it on the next screenshot")
