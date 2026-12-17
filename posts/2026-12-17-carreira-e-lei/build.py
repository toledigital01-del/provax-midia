from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/truetype/dejavu/'
B=lambda s:ImageFont.truetype(F+'DejaVuSans-Bold.ttf',s)
R=lambda s:ImageFont.truetype(F+'DejaVuSans.ttf',s)
BI=lambda s:ImageFont.truetype(F+'DejaVuSans-BoldOblique.ttf',s)
YEL=(255,196,0);WHITE=(255,255,255);SOFT=(150,170,205);CARD=(18,38,82)
logo0=Image.open('/mnt/user-data/uploads/Prova X - Kit de marca/1-logos/logo-horizontal_para-fundo-escuro.png').convert('RGBA')
def bg(W,H,logoy,lw=300,road=True):
    im=Image.new('RGB',(W,H));d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H;d.line([(0,y),(W,y)],fill=(int(10-3*t),int(26-8*t),int(58-15*t)))
    if road:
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
def tag(d,txt,x,y,fill=YEL,tc=(10,26,58),size=34):
    f=B(size);w=d.textlength(txt,font=f)+50
    d.rounded_rectangle((x,y,x+w,y+size+36),14,fill=fill);d.text((x+25,y+16),txt,font=f,fill=tc);return y+size+36
def slide(n,build):
    W,H=1080,1350
    im=bg(W,H,170);d=ImageDraw.Draw(im)
    d.text((880,180),f'{n}/4',font=B(34),fill=SOFT)
    build(d);d.text((90,1150),'DISCIPLINA HOJE, LIBERDADE SEMPRE',font=B(26),fill=SOFT)
    im.save(f'slide{n}.png')
def s1(d):
    tag(d,'SÉRIE  CARREIRA E LEI',90,290)
    y=para(d,'PEC PROMULGADA:',90,410,B(76),WHITE,900,96)
    d.text((90,y),'E O CONCURSO',font=BI(80),fill=YEL);d.text((90,y+90),'PRF?',font=BI(110),fill=YEL)
    d.rectangle((90,y+225,400,y+235),fill=YEL)
    para(d,'O que já é oficial e o que ainda é só pedido ou previsão.',90,y+265,R(36),SOFT,860,48)
    d.rounded_rectangle((90,1040,990,1120),40,fill=CARD,outline=YEL,width=4)
    d.text((330,1062),'DESLIZE PARA VER  >',font=B(36),fill=WHITE)
def s2(d):
    tag(d,'JÁ CONFIRMADO',90,290,fill=YEL)
    d.text((90,410),'Emenda Constitucional',font=B(70),fill=WHITE)
    d.text((90,495),'142/2026',font=BI(110),fill=YEL)
    d.text((90,630),'Promulgada em 3 de dezembro de 2026.',font=B(38),fill=WHITE)
    d.rounded_rectangle((90,720,990,1050),26,fill=CARD);d.rectangle((90,720,102,1050),fill=YEL)
    d.text((130,745),'Art. 144, § 2º da Constituição',font=B(36),fill=YEL)
    para(d,'A PRF exerce o policiamento ostensivo das rodovias, ferrovias e hidrovias federais.',130,810,R(42),WHITE,820,60)
    d.text((90,1085),'Fonte: planalto.gov.br (EC 142/2026)',font=R(28),fill=SOFT)
def s3(d):
    tag(d,'AINDA NÃO CONFIRMADO',90,290,fill=WHITE)
    d.text((90,410),'Sobre o concurso PRF,',font=B(54),fill=WHITE)
    d.text((90,480),'sem confirmação oficial:',font=B(54),fill=YEL)
    items=['Autorização do concurso','Número de vagas','Verba da banca','Dobrar o efetivo até 2030 (só imprensa)','Edital, banca e data de prova']
    y=600
    for it in items:
        d.ellipse((96,y+14,118,y+36),fill=YEL);y=para(d,it,140,y,B(40),WHITE,850,52)+18
    d.text((90,1085),'Pedido ou previsão não é edital.',font=B(32),fill=SOFT)
def s4(d):
    tag(d,'SEM EDITAL, COMECE PELO CTB',90,290)
    d.text((90,415),'Trânsito',font=B(96),fill=WHITE);d.text((90,520),'não espera.',font=BI(100),fill=YEL)
    para(d,'Edital e banca ainda não estão definidos. Dá para começar pelo CTB agora. O último edital é de 2021: confira o próximo.',90,670,R(40),WHITE,860,56)
    d.rounded_rectangle((90,925,990,1030),50,fill=YEL)
    d.text((170,953),'TESTE A AULA 1 GRÁTIS · LINK NA BIO',font=B(32),fill=(10,26,58))
    d.text((90,1065),'Projeto independente, sem ligação com a PRF.',font=R(28),fill=SOFT)
for i,f in enumerate([s1,s2,s3,s4],1): slide(i,f)
