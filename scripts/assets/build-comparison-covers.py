#!/usr/bin/env python3
"""Build comparison covers from the owner's template and verified original icons.

Run: python3 scripts/assets/build-comparison-covers.py
Icons and their source URLs are recorded in images/blog/compares/icon-sources.json.
No image generation or logo reconstruction is involved.
"""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / 'images/blog/compares'
TEMPLATE = ASSETS / 'comparison-cover-template.jpg'
FONT = '/System/Library/Fonts/HelveticaNeue.ttc'
# The left icon and LaunchMe's existing right icon share a 256px square.
ICON_BOX = (110, 119, 366, 375)
LABEL_CENTER = (238, 412)

def clean_template():
    im = Image.open(TEMPLATE).convert('RGB')
    # Remove only the thin white placement guide, using the local median texture.
    band = Image.new('L', im.size)
    draw = ImageDraw.Draw(band)
    draw.rounded_rectangle((107, 116, 368, 378), radius=66, fill=255)
    draw.rounded_rectangle((114, 123, 361, 371), radius=59, fill=0)
    im = Image.composite(im.filter(ImageFilter.MedianFilter(9)), im, band)
    return im

def make_cover(base, entry):
    im = base.copy().convert('RGBA')
    icon = Image.open(ROOT / entry['file']).convert('RGBA')
    # Some source icons include faint shadows reaching the image edges.
    # Optional bounds fit the visible app tile rather than its shadow.
    bounds = entry.get('cropBounds') or icon.getchannel('A').getbbox()
    if bounds:
        icon = icon.crop(bounds)
    ratio = min(256 / icon.width, 256 / icon.height)
    icon = icon.resize((round(icon.width * ratio), round(icon.height * ratio)), Image.Resampling.LANCZOS)
    # Round square opaque backgrounds as in the supplied macOS app-icon example.
    if icon.width == icon.height and icon.getchannel('A').getextrema() == (255, 255):
        mask = Image.new('L', icon.size)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, icon.width-1, icon.height-1), radius=icon.width*0.22, fill=255)
        icon.putalpha(mask)
    x = ICON_BOX[0] + (256 - icon.width)//2
    y = ICON_BOX[1] + (256 - icon.height)//2
    im.alpha_composite(icon, (x, y))
    # Match the existing LaunchMe label; fit long product names to the left half.
    size = 38
    name = entry['label']
    while size > 22:
        font = ImageFont.truetype(FONT, size, index=1)
        if font.getlength(name) <= 350:
            break
        size -= 1
    draw = ImageDraw.Draw(im)
    box = draw.textbbox((0, 0), name, font=font)
    x = round(LABEL_CENTER[0] - (box[2]-box[0])/2 - box[0])
    y = 399 - box[1]
    draw.text((x, y), name, font=font, fill='white')
    output = ASSETS / f'{entry["slug"]}-vs-launchme-cover.jpg'
    im.convert('RGB').save(output, quality=95, subsampling=0, optimize=True)
    return output

def main():
    data = json.loads((ASSETS / 'icon-sources.json').read_text())
    base = clean_template()
    for entry in data['icons']:
        make_cover(base, entry)
    print(f'Built {len(data["icons"])} covers at 856 × 494.')

if __name__ == '__main__':
    main()
