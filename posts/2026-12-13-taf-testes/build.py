import sys;sys.path.insert(0,'/home/claude/provax-midia/posts')
from common import *
def s1(d):
    tag(d,'SÉRIE  100 DIAS RUMO AO TAF',90,290)
    d.text((90,420),'OS 5 TESTES',font=fit(d,'OS 5 TESTES',B,900,84),fill=WHITE)
    d.text((90,540),'ELIMINATÓRIOS',font=fit(d,'ELIMINATÓRIOS',BI,900,96),fill=YEL)
    d.text((90,660),'DO TAF DA PRF',font=fit(d,'DO TAF DA PRF',B,900,84),fill=WHITE)
    d.rectangle((90,785,400,795),fill=YEL)
    para(d,'Referência do último edital (2021). Confira o próximo.',90,830,R(36),SOFT,860,48)
    d.rounded_rectangle((90,1040,990,1120),40,fill=CARD,outline=YEL,width=4)
    d.text((330,1062),'DESLIZE PARA VER  >',font=B(36),fill=WHITE)
def s2(d):
    tag(d,'OS 5 TESTES',90,290)
    d.text((90,415),'O que você precisa',font=B(54),fill=WHITE);d.text((90,485),'passar:',font=BI(70),fill=YEL)
    y=590
    for n,t in enumerate(['Barra fixa','Abdominal','Impulsão horizontal','Shuttle run','Corrida de 12 minutos'],1):
        d.ellipse((90,y,160,y+70),fill=YEL);d.text((125-d.textlength(str(n),font=B(40))/2,y+12),str(n),font=B(40),fill=NAVY)
        d.text((190,y+10),t,font=B(44),fill=WHITE);y+=95
    d.text((90,1085),'Todos são eliminatórios.',font=R(30),fill=SOFT)
def s3(d):
    tag(d,'MÍNIMOS DE REFERÊNCIA',90,290,fill=WHITE)
    d.text((90,410),'Último edital (2021)',font=B(54),fill=YEL)
    y=card(d,495,'Barra fixa','3 repetições (masculino)',hf=34,bf=34)
    y=card(d,y+16,'Abdominal','35 repetições (masc.) · 28 (fem.)',hf=34,bf=34)
    y=card(d,y+16,'Corrida de 12 minutos','2.301 m (masc.) · 2.001 m (fem.)',hf=34,bf=34)
    para(d,'Shuttle run e impulsão: confira no edital. Os números podem mudar no próximo.',90,y+22,R(30),SOFT,880,42)
def s4(d):
    tag(d,'COMO TREINAR',90,290)
    d.text((90,400),'3 treinos',font=B(64),fill=WHITE);d.text((440,400),'por semana.',font=BI(64),fill=YEL)
    y=card(d,485,'Treino A','Corrida',hf=32,bf=32)
    y=card(d,y+14,'Treino B','Força: barra, abdominal e impulsão',hf=32,bf=32)
    y=card(d,y+14,'Treino C','Tiros e agilidade (shuttle run)',hf=32,bf=32)
    para(d,'Avalie sua saúde com um médico antes de começar.',90,y+18,R(30),SOFT,880,40)
    cta(d,y+66,'SALVA E MANDA PRA QUEM TREINA PRA PRF')
    print('s4',y)
for i,f in enumerate([s1,s2,s3,s4],1): slide('slide',i,f)
