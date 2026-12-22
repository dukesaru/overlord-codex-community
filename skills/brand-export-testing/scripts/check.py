import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'universal-quality-control/scripts'))
from support import *
def test(c,d):
    from PIL import Image,ImageColor
    path=file(c['image'])
    d['sha256']=digest(path)
    with Image.open(path) as im:
        im.load()
        d.update(format=im.format,size=im.size,mode=im.mode)
        require(im.format==c['format'] and list(im.size)==c['size'],'export format or size mismatch')
        if 'mode' in c:require(im.mode==c['mode'],'color mode mismatch')
        for x,y,color,tolerance in c.get('swatches',[]):
            require(0<=x<im.width and 0<=y<im.height and 0<=tolerance<255,'invalid swatch')
            rgba=im.convert('RGBA').getpixel((x,y))
            require(max(abs(a-b) for a,b in zip(rgba,ImageColor.getcolor(color,'RGBA')))<=tolerance,'brand swatch mismatch')
        if 'baseline' in c:compare(im,c,d)
run(test)
