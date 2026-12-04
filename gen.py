#!/usr/bin/env python3
"""Signal edition: Friday 4 December 2026 world news, one 1024x1024 image."""
import math, textwrap
from PIL import Image, ImageDraw, ImageFont
W=H=1024
BG=(8,13,34); PANEL=(18,26,58); PANEL2=(23,33,72); INK=(242,245,255); MUT=(178,190,224)
CY=(45,212,238); AM=(251,191,36); CO=(251,113,133); LI=(163,230,53); VI=(167,139,250); TE=(45,212,191)
ACC=[CO,AM,CY,TE,CO,VI,LI,AM,AM,CY,VI,TE,CO]
F="/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FB="/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FM="/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
def f(p,s): return ImageFont.truetype(p,s)
img=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(img,"RGBA")
# signal field: diagonal scan lines + broadcast arcs top-right (macro geometry)
for i in range(-8,30): d.line([(i*64,1024),(i*64+420,0)],fill=(45,212,238,14),width=10)
for r in (52,92,132,172,212):
    d.arc([1024-r-18,-r+58,1024+r-18,r+58],start=95,end=205,fill=(45,212,238,120),width=7)
d.ellipse([982,42,1010,70],fill=CO)
# left signal rail with ticks
d.rectangle([0,0,16,1024],fill=CY)
for y in range(30,1024,46): d.rectangle([0,y,30,y+7],fill=(8,13,34))
def wrap(t,font,width):
    words=t.split(); lines=[]; cur=""
    for w in words:
        s=(cur+" "+w).strip()
        if d.textlength(s,font=font)<=width: cur=s
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
def text(x,y,t,font,fill=INK,lh=None,width=None,maxlines=9):
    lines=wrap(t,font,width) if width else [t]
    for ln in lines[:maxlines]:
        d.text((x,y),ln,font=font,fill=fill); y+=lh or (font.size+3)
    return y
# masthead
d.text((38,16),"SIGNAL",font=f(FB,64),fill=INK)
d.text((292,30),"FRIDAY 4 DECEMBER 2026",font=f(FB,31),fill=CY)
d.text((294,70),"41 STORIES  ·  13 LEAD CARDS  ·  ALSO 14-41  ·  DATE CHECK",font=f(FM,15),fill=AM)
d.text((40,88),"THE WORLD, RECEIVED LOUD AND CLEAR",font=f(FM,14),fill=MUT)
d.rounded_rectangle([812,78,1004,108],8,fill=CO)
d.text((830,84),"● LIVE WIRE · FRI",font=f(FB,16),fill=(20,8,16))
LEAD=[
("INDONESIA · PAPUA","62 dead in Papua, 2 in Kendari","Police said Friday: 64 dead in unrest mainly 1-2 Dec; 69 injured, 11,111 displaced. Wamena alone: 39 dead.","Reuters · AP — OFFICIAL"),
("RUSSIA · NUCLEAR SITE","5 staff killed at Sarov centre","Thursday-night blast disclosed Friday. Gunpowder self-detonated at a conventional site; radiation normal, no public threat.","Reuters · AP — OFFICIAL"),
("UKRAINE · WAR","Ukraine hits explosives plant","Sverdlov plant in Dzerzhinsk struck overnight into Friday; Arsenal No.53 also targeted. Governor: 2 industrial sites damaged.","Reuters · UA General Staff — REPORTED"),
("GAZA · AID","Camps called 'disaster zones'","Winter Emergency Committee Friday urged relocation to higher ground. The 22,500 flooded/damaged tents figure was Thursday's.","Anadolu · ANTARA — REPORTED"),
("IRAN · HORMUZ","IRGC: 3 tankers hit mines","Claim Friday: tankers burned overnight, 2 north of Khasab, 1 near Musandam. Unverified; no names or casualties given.","AP · Arab News — CLAIM"),
("RUSSIA · UK / FRANCE","Transcript row escalates","UK envoy Nigel Casey in Moscow Friday called the Burnham-Macron transcript fake; France summoned a Russian official in Paris.","Reuters · AP — CONFIRMED"),
("UNITED STATES · JOBS","Payrolls fall 6,000 in November","Released Friday vs +90,000 expected. Jobless rate 4.1% to 4.0% as workforce shrank; October revised to +144,000.","Reuters · BLS — OFFICIAL"),
("INDIA · RATES","RBI hikes repo rate to 6.00%","Up 50bp from 5.50% Friday, MPC vote 5-1. October inflation 6.09%, above the 6% cap; stance: calibrated tightening.","RBI · Reuters — OFFICIAL"),
("MARKETS · CRYPTO","Bitcoin tests $50,000","About $51,100 in a Friday snapshot, lowest since Aug 2024. US spot Bitcoin ETFs lost $715.6m on Thursday.","CoinDesk · Reuters — TODAY"),
("TECH · OPENAI","OpenAI revenue about $50bn a year","WSJ Friday: year to November, flat about 2 months, nearly 20% below Q4 internal target. Nvidia fell about 4% early.","WSJ · Investopedia — REPORTED"),
("SOUTH KOREA · COURTS","Yoon sentence cut 30 to 23 years","Seoul appeals court Friday in the North Korea drone case. Kim Yong-hyun also 23 years; Yeo In-hyung 10 years.","Reuters · Yonhap — CONFIRMED"),
("NORTH KOREA · SUBMARINE","Nuclear sub exterior near done","South Korean military intel Friday: first boat, 8,700 tonnes, final construction stage. Reactor and launch timing unclear.","Reuters · Yonhap — REPORTED"),
("SAUDI ARABIA · HOUTHI","Missile toward Riyadh intercepted","Saudi air defence Friday, second straight night. Debris that hurt four people was Thursday's incident, not Friday's.","Al Jazeera · SPA — REPORTED"),
]
def scene(x,y,w,h,i,acc):
    d.rounded_rectangle([x,y,x+w,y+h],7,fill=(10,18,44))
    cx,cy=x+w//2,y+h//2
    if i%4==0:
        for r in (12,24,36): d.arc([cx-r,cy-r,cx+r,cy+r],200,340,fill=acc,width=4)
        d.ellipse([cx-5,cy-5,cx+5,cy+5],fill=acc)
    elif i%4==1:
        for k in range(5): d.rectangle([cx-42+k*18,cy+16-k*8,cx-30+k*18,cy+18],fill=acc)
    elif i%4==2:
        d.polygon([(cx-46,cy+16),(cx-12,cy-20),(cx+16,cy+2),(cx+46,cy-16),(cx+46,cy+16)],fill=acc)
        d.ellipse([cx+24,cy-24,cx+40,cy-8],fill=AM)
    else:
        d.ellipse([cx-34,cy-20,cx+34,cy+20],outline=acc,width=4)
        d.line([cx-34,cy,cx+34,cy],fill=acc,width=3); d.line([cx,cy-20,cx,cy+20],fill=acc,width=3)
def card(x,y,w,h,i,hero=False):
    tag,head,deck,src=LEAD[i]; acc=ACC[i]
    d.rounded_rectangle([x,y,x+w,y+h],10,fill=PANEL if i%2==0 else PANEL2,outline=acc,width=2)
    d.rectangle([x,y,x+8,y+h],fill=acc)
    if hero: scene(x+14,y+8,w-28,52,i,acc); ty=y+66
    else: ty=y+9
    d.text((x+14,ty),f"{i+1:02d}  {tag}",font=f(FM,12 if hero else 11),fill=acc)
    yy=text(x+14,ty+(19 if hero else 17),head,f(FB,20 if hero else 16),INK,23 if hero else 19,w-26,2)
    yy=text(x+14,yy+2,deck,f(F,13 if hero else 12),MUT,17 if hero else 15,w-26,4 if hero else 5)
    d.text((x+14,y+h-17),src,font=f(FB,9),fill=CY)
# hero row: cards 1-3
for i in range(3): card(34+i*330,118,318,176,i,True)
# cards 4-13: two rows of five
for j in range(10):
    card(34+(j%5)*198,302+(j//5)*168,186,158,3+j)
# pinned map band (signal sweep across the middle)
my=636
d.rounded_rectangle([34,my,990,my+64],10,fill=(7,32,48),outline=TE,width=2)
d.text((46,my+5),"WORLD MAP · PINS 1-13",font=f(FM,12),fill=TE)
for gx in range(60,990,36):
    for gy in range(my+24,my+62,12): d.ellipse([gx,gy,gx+3,gy+3],fill=(45,212,191,70))
land=[[(90,668),(210,656),(300,664),(270,690),(150,694),(95,686)],[(315,672),(390,664),(430,682),(380,696),(330,690)],[(470,660),(590,652),(660,664),(620,690),(500,692),(465,678)],[(665,658),(820,652),(905,668),(860,692),(700,692)],[(880,684),(955,680),(970,694),(900,698)]]
for poly in land: d.polygon(poly,fill=(24,96,104))
pins=[(930,686),(618,662),(562,666),(580,678),(632,682),(540,660),(205,668),(705,680),(330,688),(130,672),(845,666),(862,660),(600,688)]
for i,(px,py) in enumerate(pins):
    d.ellipse([px-11,py-11,px+11,py+11],fill=ACC[i],outline=BG,width=2)
    t=str(i+1); d.text((px-d.textlength(t,font=f(FB,11))/2,py-7),t,font=f(FB,11),fill=(8,13,34))
ALSO=[
"OECD lifts world growth to 3.2% in 2026 — OECD·Reuters","EU duties: China tyres 23.89-24.01%, thermal paper 28.8-70.5% — Reuters·MLex",
"Mercosur leaders meet in Montevideo amid Milei-Lula tension — Reuters·CNA","Abby Choi ex-husband + 2 ex-in-laws jailed for life, Hong Kong — AP·BBC",
"Ethiopia amended constitution effective 8 Dec, proclaimed Fri — Abay/Fana·EBC","Paris: about 40 states target Russia 'shadow fleet' — Reuters·Le Monde",
"Estonia: would close Baltic to Russia if it attacks EU/NATO — RND·DW","Kyiv mourning Fri; sometimes 700MW of 1,600MW needed — Reuters·SRN",
"Bodies of 4 Syrian officers reach Damascus; died Thu in Saudi — SANA·MEE","Trump: Putin not expected at Florida G20, 14-15 Dec — AP·NY Post",
"Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs + $2.25m — Reuters·AP","Japan weighs ¥70tn/$439bn 5-yr defence budget vs ¥43tn plan — Reuters",
"France to back EU Tesla assisted-driving authorisation — Reuters","Six EU public banks plan at least €500m defence infra funds — Reuters·Euronext",
"Tesla sends assisted-driving upgrade to some China models — Reuters","Kioxia files for US listing; buyback up to 25%, ¥2.2tn — Reuters·Morningstar",
"AirAsia carbon surcharge RM2-RM15 international from 15 Jan — Reuters·AFP","Sensex +429.57 (+0.52%) to 83,796.94; Nifty 25,698.90 — BusinessLine",
"STOXX 600 -0.25% to 654.91 at 08:00 GMT Fri open — Reuters","Brent about $93, gold about $3,735/oz, Fri snapshot — Moneycontrol",
"Verstappen fastest Abu Dhabi FP1, 1:26.381; Leclerc +0.254 — BBC·F1i","Real Madrid extend captain Valverde to 30 Jun 2031 — Real Madrid·Reuters",
"Andhra chase 204/5, beat Punjab 203/8, first SMAT final — IANS","KL Rahul replaces Iyer as India ODI vice-captain v Sri Lanka — Reuters",
"Amarinder Singh quits BJP, returns to Congress after 5 yrs — BusinessLine","Esther Wanja Muthoni back in Kenya with her baby Fri — People Daily",
"M5.3 quake 12:47 UTC, 113km NW of Lata, Solomon Islands — USGS","Baroda 167/3 beat Vidarbha 162 by 7 wkts; final v Andhra Sun — Hollywoodbets",
]
ay=708
d.rounded_rectangle([34,ay,990,ay+202],10,fill=(13,20,48),outline=CY,width=2)
d.text((46,ay+7),"ALSO ON FRIDAY 14-41",font=f(FM,14),fill=AM)
for j,s in enumerate(ALSO):
    col=j//14; row=j%14; x=46+col*478; y=ay+30+row*12
    d.text((x,y),f"{14+j}",font=f(FB,10),fill=CY)
    t=s
    while d.textlength(t,font=f(F,11))>438 and len(t)>10: t=t[:-2]
    d.text((x+28,y),t,font=f(F,11),fill=INK)
# DATE CHECK: two explicit lines, Thursday items excluded
dy=918
d.rounded_rectangle([34,dy,990,dy+58],10,fill=(62,18,32),outline=CO,width=2)
d.text((46,dy+6),"DATE CHECK — NOT FRIDAY NEWS, DELIBERATELY EXCLUDED:",font=f(FB,13),fill=CO)
d.text((46,dy+25),"Thu 3 Dec: Gonzalez returns to Venezuela · Carney: Canada misses 2030 emissions · Kyiv mall strike, 4 dead · Nepal 3,915 missing declared dead",font=f(F,11),fill=INK)
d.text((46,dy+41),"Thu 3 Dec: WMO El Nino warning · Kim Jong Un leaves China · 1-tanker Hormuz claim · Houthi debris hurts 4 · UBS billionaires · Europa Clipper flyby",font=f(F,11),fill=INK)
d.text((38,984),"Every story above happened or was first reported Fri 4 Dec 2026; earlier events carry their real date. Sources on each card.",font=f(F,11),fill=MUT)
d.text((38,1001),"SIGNAL EDITION · 41 stories · Reuters AP BLS RBI CoinDesk WSJ Yonhap USGS + more",font=f(FM,11),fill=CY)
img.save("entry.png",optimize=True)
print("entry.png",img.size)
