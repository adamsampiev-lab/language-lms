import sys,os
from PIL import Image, ImageDraw
d=sys.argv[1]; out=sys.argv[2]
fs=sorted(os.listdir(d)); n=len(fs); cols=8; w,h=280,210
sheet=Image.new('RGB',(cols*w,((n+cols-1)//cols)*(h+18)),'white'); dr=ImageDraw.Draw(sheet)
for i,f in enumerate(fs):
    im=Image.open(os.path.join(d,f)).convert('RGB').resize((w,h)); x,y=(i%cols)*w,(i//cols)*(h+18)
    sheet.paste(im,(x,y)); dr.text((x+4,y+h+3),f[:-4],fill='black')
sheet.save(out,quality=80)
