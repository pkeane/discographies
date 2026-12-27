# Close-ups from the full-size copies made by photos.py. Coordinates are percentages of the upright photo.
# usage: crop.py OUT 3968:x0,y0,x1,y1 ...   -> OUT/3968_x0_y0.png      (needs Pillow)
import sys
from PIL import Image
out = sys.argv[1]
for a in sys.argv[2:]:
    n, b = a.split(':'); x0, y0, x1, y1 = [int(v) for v in b.split(',')]
    im = Image.open(f'{out}/r/{n}.jpg'); w, h = im.size
    q = im.crop((w*x0//100, h*y0//100, w*x1//100, h*y1//100)); q.thumbnail((1800, 1800))
    p = f'{out}/{n}_{x0}_{y0}.png'; q.save(p); print(p, q.size)
