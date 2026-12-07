"""Scroll the mouse wheel. Usage: python scripts/desktop/scroll.py [img] X Y down|up [clicks]  (img = X Y read on the last screenshot)"""
import sys, pyautogui
sys.path.insert(0, __import__("os").path.dirname(__file__))
from _coords import parse
x, y, rest = parse(sys.argv[1:])
d = rest[0]; n = int(rest[1]) if len(rest) > 1 else 5
pyautogui.moveTo(x, y); pyautogui.scroll(-n if d == "down" else n)
print(f"scrolled {d} {n}")
