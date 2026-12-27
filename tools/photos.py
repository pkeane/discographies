# Upright copies of photos: OUT/<number>.jpg (2000px) and OUT/r/<number>.jpg (full size).
# usage: photos.py OUT photo.JPG ...      (needs Pillow)
import os, sys
from PIL import Image, ImageOps
out = sys.argv[1]; os.makedirs(out + '/r', exist_ok=True)
for f in sys.argv[2:]:
    n = os.path.splitext(os.path.basename(f))[0].split('_')[-1]
    im = ImageOps.exif_transpose(Image.open(f)).convert('RGB'); im.save(f'{out}/r/{n}.jpg', quality=93)
    im.thumbnail((2000, 2000)); im.save(f'{out}/{n}.jpg'); print(n, im.size)
