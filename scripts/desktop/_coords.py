"""Shared by click.py and scroll.py: `img X Y` = a position read on the last screenshot, converted with the factor screen.py saved."""
import sys, tempfile
from pathlib import Path

def parse(argv):
    """argv without the script name -> (x, y, rest) in click space."""
    if argv and argv[0] == "img":
        f = Path(tempfile.gettempdir()) / "intop-desktop-click-factor"
        if not f.exists():
            sys.exit("take a screenshot with screen.py first: it saves the factor img positions need")
        k = float(f.read_text())
        x, y = round(float(argv[1]) * k), round(float(argv[2]) * k)
        print(f"image ({argv[1]},{argv[2]}) x {k:.3f} -> click space ({x},{y})")
        return x, y, argv[3:]
    return int(argv[0]), int(argv[1]), argv[2:]
