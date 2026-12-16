import json,subprocess,os,re
from concurrent.futures import ThreadPoolExecutor
D='/home/claude/tree/cards'
cards=json.load(open(D+'/cards.json'))
def ocr(c):
    f=f"{D}/c{c['id']:03d}.png"
    # text region: skip photo (top ~ 44% of card width*? ) -> photo height approx 0.95*width
    from PIL import Image
    im=Image.open(f); w,h=im.size
    import numpy as np
    p=np.asarray(Image.open(f"{D}/p{c['id']:03d}.jpg").convert('RGB')).astype(int)
    r,g,b=p[:,:,0],p[:,:,1],p[:,:,2]
    fillc=((abs(r-146)<35)&(abs(g-221)<35)&(abs(b-249)<30))|((abs(r-240)<30)&(abs(g-134)<40)&(abs(b-206)<40))|((r>225)&(abs(g-152)<30)&(abs(b-104)<30))
    fr=fillc.mean(1); n=len(fr); top=0
    for i in range(0,n):
        if fr[i]>0.6 and fr[i+1:i+4].min()>0.5 if i+4<n else False:
            top=i; break
    top=max(0,top*2-6-4)
    if top>h-30: top=0
    im.crop((0,top,w,h)).save(f"/tmp/t{c['id']}.png")
    t=subprocess.run(['tesseract',f"/tmp/t{c['id']}.png",'-','-l','rus','--psm','6'],capture_output=True,text=True).stdout
    return c['id'],t
with ThreadPoolExecutor(4) as ex:
    res=dict(ex.map(ocr,cards))
for c in cards: c['ocr']=res[c['id']]
json.dump(cards,open('/home/claude/tree/cards_ocr.json','w'),ensure_ascii=False,indent=0)
print(len(cards))
