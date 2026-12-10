#!/usr/bin/env python3
"""Create original local category/monogram icons, without third-party logos."""
import hashlib
import json
import sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont

root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
palette=['#136F63','#335C81','#5E4B8B','#A84728','#1F7383','#695A38','#3B6571']
fonts=['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf']
font=next((x for x in fonts if Path(x).exists()),None)
for path in root.glob('kiunit-*/manifest.json'):
    m=json.loads(path.read_text());name=m['name'];slug=m['code']
    text=''.join(c for c in name.split(' ')[0] if c.isalnum())[:2].upper()
    color=palette[int(hashlib.sha256(m.get('category','other').encode()).hexdigest()[:4],16)%len(palette)]
    img=Image.new('RGB',(256,256),'#F3F4EF');d=ImageDraw.Draw(img)
    d.rounded_rectangle((14,14,242,242),radius=38,fill=color)
    big=ImageFont.truetype(font,88) if font else ImageFont.load_default(size=70)
    small=ImageFont.truetype(font,20) if font else ImageFont.load_default(size=20)
    d.text((128,118),text,font=big,fill='white',anchor='mm')
    d.text((128,197),'KI UNIT',font=small,fill='#DDEDE8',anchor='mm')
    img.save(path.with_name('icon.png'),optimize=True)
print('Icons generated:',len(list(root.glob('kiunit-*/icon.png'))))
