#!/usr/bin/env python3
"""Crop the baked-in white bands out of product photographs, on ingest.

Run this on every image that comes in, before the file is committed:

    python3 docs/notes/crop-photos.py photos/p17/*.jpg
    python3 docs/notes/crop-photos.py --check photos/p17/*.jpg   # report, change nothing

The rule, and why it exists. 279 of the first 325 assets on the shelf carried their
own white margins - a stroller in the middle third of a 1200x1500 canvas, pans on a
white field with a third of the frame empty above and below. Styling around that
produced a framed thumbnail at desktop and only worked at phone width by luck of the
aspect ratio. So the crop happens to the asset, once, before it goes near a card.

The method, so it is reproducible rather than remembered:

  1. the background colour is the median of the four corner pixels;
  2. a pixel is content when any channel is more than 10 levels off that colour;
  3. the crop is the bounding box of the content plus a 2% margin of the content
     size, clamped to the image, so the product keeps a little air and never looks
     sheared;
  4. a file that would lose less than 2% on every side is left alone.

Files are written back in place. Palette images are converted to RGB first: a palette
PNG saved with a .jpg name cannot be written back as JPEG and is exactly the file that
stalls a batch, so it is handled rather than skipped.
"""
import sys
from PIL import Image, ImageChops

PAD = 0.02
MIN_GAIN = 0.02
THRESHOLD = 10


def crop(path, dry=False):
    im = Image.open(path)
    rgb = im.convert('RGB')
    w, h = rgb.size
    corners = [rgb.getpixel((2, 2)), rgb.getpixel((w - 3, 2)), rgb.getpixel((2, h - 3)), rgb.getpixel((w - 3, h - 3))]
    corners.sort(key=sum)
    bg = corners[len(corners) // 2]
    mask = ImageChops.difference(rgb, Image.new('RGB', rgb.size, bg)).convert('L').point(lambda v: 255 if v > THRESHOLD else 0)
    box = mask.getbbox()
    if not box:
        return None, 'no content found'
    x0, y0, x1, y1 = box
    px, py = max(4, int((x1 - x0) * PAD)), max(4, int((y1 - y0) * PAD))
    box = (max(0, x0 - px), max(0, y0 - py), min(w, x1 + px), min(h, y1 + py))
    gain = max(box[1] / h, (h - box[3]) / h, box[0] / w, (w - box[2]) / w)
    if gain < MIN_GAIN:
        return None, 'under 2%'
    if not dry:
        out = rgb.crop(box)
        out.save(path, quality=92) if path.lower().endswith(('.jpg', '.jpeg')) else out.save(path)
    return (round(gain * 100, 1), rgb.crop(box).size), None


def main():
    dry = '--check' in sys.argv
    paths = [a for a in sys.argv[1:] if not a.startswith('--')]
    if not paths:
        print(__doc__)
        return 1
    done = skipped = 0
    for p in paths:
        try:
            got, why = crop(p, dry)
        except Exception as e:
            print('FAIL %-60s %s' % (p, e))
            continue
        if got:
            done += 1
            print('%s %-60s lost %s%% of the frame, now %s' % ('would crop' if dry else 'cropped', p, got[0], got[1]))
        else:
            skipped += 1
    print('\n%d %s, %d left alone' % (done, 'to crop' if dry else 'cropped', skipped))
    return 0


if __name__ == '__main__':
    sys.exit(main())
