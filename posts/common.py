from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/truetype/dejavu/'
B=lambda s:ImageFont.truetype(F+'DejaVuSans-Bold.ttf',s)
R=lambda s:ImageFont.truetype(F+'DejaVuSans.ttf',s)
BI=lambda s:ImageFont.truetype(F+'DejaVuSans-BoldOblique.ttf',s)
YEL=(255,196,0);WHITE=(255,255,255);SOFT=(150,170,205);CARD=(18,38,82);NAVY=(10,26,58)
logo0=Image.open('/mnt/user-data/uploads/Prova X - Kit de marca/1-logos/logo-horizontal_para-fundo-escuro.png').convert('RGBA')
def bg(W,H,logoy,lw=300):
    im=Image.new('RGB',(W,H));d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H;d.line([(0,y),(W,y)],fill=(int(10-3*t),int(26-8*t),int(58-15*t)))
    d.line([(W//2,int(H*.78)),(W//2,H)],fill=(40,45,60),width=4)
    lg=logo0.resize((lw,int(logo0.height*lw/logo0.width)));im.paste(lg,(90,logoy),lg);return im
def wrap(d,txt,font,maxw):
    out=[];line=''
    for w in txt.split():
        t=(line+' '+w).strip()
        if d.textlength(t,font=font)<=maxw: line=t
        else: out.append(line);line=w
    out.append(line);return out
def para(d,txt,x,y,font,fill,maxw,lh):
    for l in wrap(d,txt,font,maxw): d.text((x,y),l,font=font,fill=fill);y+=lh
    return y
def fit(d,txt,fn,maxw,start):
    s=start
    while d.textlength(txt,font=fn(s))>maxw: s-=2
    return fn(s)
def tag(d,txt,x,y,fill=YEL,tc=NAVY,size=34):
    f=fit(d,txt,B,900-50,size);w=d.textlength(txt,font=f)+50
    d.rounded_rectangle((x,y,x+w,y+size+36),14,fill=fill);d.text((x+25,y+16),txt,font=f,fill=tc);return y+size+36
def card(d,y,header,body,hf=36,bf=32,lh=44,maxw=800,x=90,w=900):
    lines=wrap(d,body,R(bf),maxw)
    h=34+hf+16+len(lines)*lh+22
    d.rounded_rectangle((x,y,x+w,y+h),26,fill=CARD);d.rectangle((x,y,x+12,y+h),fill=YEL)
    d.text((x+40,y+30),header,font=B(hf),fill=YEL)
    yy=y+30+hf+16
    for l in lines: d.text((x+40,yy),l,font=R(bf),fill=WHITE);yy+=lh
    return y+h
def slide(prefix,n,build,total=4):
    W,H=1080,1350
    im=bg(W,H,170);d=ImageDraw.Draw(im)
    d.text((880,180),f'{n}/{total}',font=B(34),fill=SOFT)
    build(d);d.text((90,1150),'DISCIPLINA HOJE, LIBERDADE SEMPRE',font=B(26),fill=SOFT)
    im.save(f'{prefix}{n}.png')
def cta(d,y,txt):
    d.rounded_rectangle((90,y,990,y+90),45,fill=YEL)
    f=fit(d,txt,B,820,32);w=d.textlength(txt,font=f)
    d.text((540-w/2,y+45-f.size/2-2),txt,font=f,fill=NAVY)
