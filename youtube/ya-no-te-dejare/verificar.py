import sys, glob
from PIL import Image
bad = []
for f in sorted(glob.glob(sys.argv[1] + "/[0-9][0-9]_*.png")):
    try:
        im = Image.open(f); im.load()
        assert im.size == (1920, 1080), im.size
    except Exception as e:
        bad.append((f, str(e)[:60]))
print("corruptas:", bad if bad else "ninguna")
