#!/usr/bin/env python3
"""Serpentine timeline of laser-based weed removal by laser technology (same design as fig_timeline.tex).
Writes fig_laser_timeline.tex in the working directory."""
import pathlib
OUT = pathlib.Path(__file__).resolve().parent
C = {"B":"blue!65!black","N":"red!65!black","BN":"violet!75!black","F":"orange!85!black","T":"green!45!black","C":"brown!75!black","D":"gray!70!black"}
LEG = (("B","Blue diode (405--460 nm)"),("N","NIR diode (808--990 nm)"),("BN","Blue and NIR diode"),("D","Laser pointers"),
       ("F","Fibre ($\\sim$1 $\\mu$m)"),("T","Thulium fibre ($\\sim$2 $\\mu$m)"),("C","CO$_2$ (10.6 $\\mu$m)"))
# year tag, cite keys, author label, first line (source and power), laser class, kind (d = dose-response, s = vision-guided system, f = field machine or evaluation)
ROWS = [
 [("2001","heisel2001cutting","Heisel 2001","CO$_2$, power n.r.","C","d"),("2002","heisel2002laser","Heisel 2002","CO$_2$, 50 W","C","d"),
  ("2006","mathiassen2006effect","Mathiassen 2006","810 nm diode, 90 W","N","d"),("2008","woltjen2008plant","W\\\"oltjen 2008","CO$_2$ and 940 nm diode","C","d"),
  ("2012","marx2012damage","Marx 2012","CO$_2$, 500 W","C","d"),("2017","xiong2017prototype","Xiong 2017","Laser pointers","D","s"),("2020","rakhmatulin2020concept","Rakhmatulin 2020","Blue diode, 0.3--5 W","B","s"),
  ("2021","coleman2021low","Coleman 2021","975 nm diode, 25 W","N","d"),("2022","zhu2022yolox","Zhu 2022","Blue laser, power n.r.","B","s")],
 [("2024","mwitta2024diode","Mwitta 2024","450 nm diode, 5 W","B","s"),("","du2024static","Du 2024","405 nm diode","B","s"),
  ("","qin2024veronica","Qin 2024","Fibre, 100 W","F","s"),("","hu2024novel","Hu 2024b","Blue and NIR, 50--200 W","BN","s"),
  ("","czymmek2024development","Czymmek 2024","Thulium, 50 W","T","s"),("","krupanek2024environmental","Krupanek 2024","Thulium, 500 W","T","f"),
  ("","andreasen2024common,andreasen2024couch,andreasen2024seed","Andreasen 2024","Thulium, 50 W","T","d")],
 [("2025","wang2025intrarow","Wang 2025a","Blue diode, 30 W","B","s"),
  ("","walsh2025diode","Walsh 2025","445 nm diode array, 97 W","B","d"),("","sixwheel","Usama 2025","450 nm diode","B","s"),("","vargas2025dynamic","Vargas F. 2025","Thulium, 50 W","T","s"),
  ("","jin2025weedssort","Jin 2025","CO$_2$, 180 W","C","s"),("","sosnoskie2025laser","Sosnoskie 2025","CO$_2$, 8 $\\times$ 150 W","C","f")],
 [("2026","hu2026multifunctional","Hu 2026","Blue diode, 50 W","B","s"),
  ("","malik2026delta","Malik 2026","Blue diode, 60 W","B","s"),("","zhang2026sweetcorn","Zhang 2026","Blue and NIR, 25--110 W","BN","s"),
  ("","gspyolo","GSP-YOLO 2026","Blue diode, 200 W","B","s"),("","cao2026salvia","Cao 2026","Fibre, 300 W","F","s"),
  ("","wane2026realworld","Wane 2026","Thulium, 50 W","T","s"),("","czymmek2026field","Czymmek 2026","Thulium, 200 W","T","f"),
  ],
]
W, DY = 14.6, 3.25
def mark(col, kind, x, y):
    if kind == "d": return "\\draw[%s,line width=0.7pt,fill=white] (%.2f,%.2f) circle (2pt);"%(col,x,y)
    if kind == "f": return "\\fill[%s] (%.2f,%.2f) rectangle (%.2f,%.2f);"%(col,x-0.075,y-0.075,x+0.075,y+0.075)
    return "\\fill[%s] (%.2f,%.2f) circle (2pt);"%(col,x,y)
T = ["\\begin{tikzpicture}[lab/.style={font=\\tiny,align=center,text width=1.95cm,inner sep=1pt},yr/.style={font=\\scriptsize\\bfseries,fill=yellow!45,draw=black!50,rounded corners=1.5pt,inner sep=2pt}]"]
for r,row in enumerate(ROWS):
    y = -r*DY; ltr = (r%2==0)
    T.append("\\draw[line width=0.8pt] (0,%.2f) -- (%.2f,%.2f);"%(y,W,y))
    if r < len(ROWS)-1:
        x = W if ltr else 0
        T.append("\\draw[line width=0.8pt] (%.2f,%.2f) arc (%d:%d:%.3f);"%(x,y,90,-90 if ltr else 270,DY/2))
    elif ltr:
        T.append("\\draw[line width=0.8pt,-{Stealth[length=2.5mm]}] (%.2f,%.2f) -- (%.2f,%.2f);"%(W-0.1,y,W+0.6,y))
    else:
        T.append("\\draw[line width=0.8pt,-{Stealth[length=2.5mm]}] (%.2f,%.2f) -- (%.2f,%.2f);"%(0.1,y,-0.6,y))
    for fx in (0.25, 0.5, 0.75):
        x0 = fx*W; s = 1 if ltr else -1
        T.append("\\draw[line width=0.6pt,black!55] (%.2f,%.2f) -- (%.2f,%.2f) -- (%.2f,%.2f);"%(x0-s*0.09,y+0.09,x0+s*0.03,y,x0-s*0.09,y-0.09))
    n = len(row)
    for i,(yr,key,name,txt,cl,kind) in enumerate(row):
        f = (i+0.7)/(n+0.4)
        x = f*W if ltr else (1-f)*W
        up = (i%2==0); col = C[cl]
        T.append("\\draw[%s,line width=0.4pt] (%.2f,%.2f) -- (%.2f,%.2f);"%(col,x,y,x,y+(0.38 if up else -0.38)))
        T.append(mark(col,kind,x,y))
        T.append("\\node[lab,text=%s,anchor=%s] at (%.2f,%.2f) {%s\\\\%s~\\cite{%s}};"%(col,"south" if up else "north",x,y+(0.42 if up else -0.42),txt,name,key))
        if yr:
            T.append("\\node[yr,anchor=%s] at (%.2f,%.2f) {%s};"%("north" if up else "south",x,y+(-0.12 if up else 0.12),yr))
ly = -(len(ROWS)-1)*DY-1.55
for j,(cl,txt) in enumerate(LEG):
    x = 0.2+(j%4)*3.75; yy = ly-(j//4)*0.38
    T.append("\\fill[%s] (%.2f,%.2f) circle (2pt); \\node[font=\\tiny,anchor=west] at (%.2f,%.2f) {%s};"%(C[cl],x,yy,x+0.15,yy,txt))
yy = ly-2*0.38
for j,(kind,txt) in enumerate((("d","Dose--response experiment"),("s","Vision-guided system"),("f","Field machine or field evaluation"))):
    x = 0.2+j*3.75
    T.append(mark("black!70",kind,x,yy)+" \\node[font=\\tiny,anchor=west] at (%.2f,%.2f) {%s};"%(x+0.15,yy,txt))
T.append("\\end{tikzpicture}")
(OUT/"fig_laser_timeline.tex").write_text("\n".join(T)+"\n")
