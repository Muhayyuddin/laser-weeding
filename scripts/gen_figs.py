import math, sys, pathlib
OUT = pathlib.Path(sys.argv[1])
N = {  # key -> short author label
"zhu2022yolox":"Zhu 2022","mwitta2024diode":"Mwitta 2024","wane2026realworld":"Wane 2026","sixwheel":"Usama 2025",
"zhao2025dinlw":"Zhao P. 2025","xiong2017prototype":"Xiong 2017","qin2024veronica":"Qin 2024","liu2025stem":"Liu 2025",
"bajraktari2025bytetrack":"Bajraktari 2025","fatima2023lightweight":"Fatima 2023","xu2025lily":"Xu 2025",
"hu2026multifunctional":"Hu 2026","du2024static":"Du 2024","jin2025weedssort":"Jin 2025","cao2026salvia":"Cao 2026",
"moeinnia2026liteweed":"Moeinnia 2026","wang2025intrarow":"Wang 2025a","vargas2025dynamic":"Vargas Fern\\'andez 2025",
"czymmek2026field":"Czymmek 2026","rakhmatulin2020concept":"Rakhmatulin 2020","malik2026delta":"Malik 2026",
"gspyolo":"GSP-YOLO 2026","zhu2024improvedyolox":"Zhu 2024","hu2024realtime":"Hu 2024a","gao2026intelligent":"Gao 2026",
"hu2024novel":"Hu 2024b","marx2012damage":"Marx 2012","wang2022gimbal":"Wang 2022","zhang2026sweetcorn":"Zhang 2026",
"lijun2025maize":"Zhao L. 2025","xu2024dictamnus":"Xu 2024","wang2025targeting":"Wang 2025b",
"czymmek2024development":"Czymmek 2024","krupanek2024environmental":"Krupanek 2024","sosnoskie2025laser":"Sosnoskie 2025",
"bian2026cotton":"Bian 2026","arsa2023eco":"Arsa 2023","heisel2001cutting":"Heisel 2001","woltjen2008plant":"W\\\"oltjen 2008",
"coleman2021low":"Coleman 2021","andreasen2024common":"Andreasen 2024a","andreasen2024couch":"Andreasen 2024b",
"andreasen2024seed":"Andreasen 2024c","walsh2025diode":"Walsh 2025",
"andreasen2024common,andreasen2024couch,andreasen2024seed":"Andreasen 2024a--c"}
TREE = [
 ("Detection module","orange!85!black",[
   ("YOLOv4 / v5",["mwitta2024diode","fatima2023lightweight","lijun2025maize"]),
   ("YOLOX",["zhu2022yolox","zhu2024improvedyolox","moeinnia2026liteweed"]),
   ("YOLOv7",["qin2024veronica","liu2025stem","vargas2025dynamic","hu2024realtime","hu2026multifunctional","gao2026intelligent"]),
   ("YOLOv8",["bajraktari2025bytetrack","du2024static","wang2025intrarow","zhao2025dinlw","bian2026cotton"]),
   ("YOLO11",["jin2025weedssort"]),
   ("Custom YOLO",["xu2025lily","cao2026salvia","gspyolo","zhang2026sweetcorn","xu2024dictamnus"]),
   ("Classical CV",["wane2026realworld","sixwheel","xiong2017prototype","rakhmatulin2020concept"]),
   ("Other CNN",["arsa2023eco","czymmek2026field","czymmek2024development","sosnoskie2025laser"])]),
 ("Laser source","violet!80!black",[
   ("Blue diode",["mwitta2024diode","zhu2022yolox","hu2026multifunctional","du2024static","wang2025intrarow","rakhmatulin2020concept","malik2026delta","gspyolo","hu2024novel","zhang2026sweetcorn","walsh2025diode","sixwheel"]),
   ("Laser pointers",["xiong2017prototype"]),
   ("Thulium fibre",["wane2026realworld","vargas2025dynamic","czymmek2026field","czymmek2024development","krupanek2024environmental","andreasen2024common","andreasen2024couch","andreasen2024seed"]),
   ("CO$_2$",["jin2025weedssort","marx2012damage","sosnoskie2025laser","heisel2001cutting","woltjen2008plant"]),
   ("NIR diode",["woltjen2008plant","hu2024novel","zhang2026sweetcorn","coleman2021low"]),
   ("Fibre (1 $\\mu$m)",["qin2024veronica","cao2026salvia"])]),
 ("Beam steering","teal!80!black",[
   ("Galvanometer",["rakhmatulin2020concept","du2024static","cao2026salvia","bian2026cotton"]),
   ("Pan--tilt",["xiong2017prototype","wane2026realworld","vargas2025dynamic","wang2022gimbal"]),
   ("Cartesian",["sixwheel"]),("Delta robot",["malik2026delta"]),("Robotic arm",["zhu2022yolox"])]),
]
# ---------------- radial tree ----------------
# concentric layout: centre -> ring of the three design dimensions -> categories -> studies
RC, RA0, RA1, R2, R3 = 1.00, 1.12, 1.66, 4.14, 5.58
GAP2, GAP1 = 0.9, 2.4      # extra slots between categories / between the three sectors
WT = {"Beam steering": 2.1}   # wider leaf spacing for the smallest sector, so that its name fits on the arc
slots = sum(len(l)*WT.get(n,1.0)+GAP2 for n,_,g in TREE for _,l in g) + GAP1*len(TREE)
step = 360.0/slots
P = lambda r,a: "(%.3f,%.3f)"%(r*math.cos(math.radians(a)), r*math.sin(math.radians(a)))
L = ["\\begin{tikzpicture}[every node/.style={inner sep=1pt}]"]
ang = 90.0
for name,col,groups in TREE:
    ang -= GAP1*step/2; a_start = ang; body=[]
    for gname,leaves in groups:
        ang -= GAP2*step/2; la=[]
        for k in leaves:
            w = WT.get(name,1.0)
            ang -= w*step/2; la.append(ang); ang -= w*step/2
        ang -= GAP2*step/2
        gc = sum(la)/len(la)
        # straight radial spoke from the sector to the category node, then curved links to the studies
        body.append("\\draw[%s,line width=0.6pt] %s -- %s;"%(col,P(RA1,gc),P(R2,gc)))
        for a,k in zip(la,leaves):
            body.append("\\draw[%s,line width=0.35pt] %s .. controls %s and %s .. %s;"%(col,P(R2,gc),P(R2+0.75,gc),P(R3-0.85,a),P(R3,a)))
            flip = 90 < (a%360) < 270
            body.append("\\fill[%s] %s circle (1pt);"%(col,P(R3,a)))
            body.append("\\node[font=\\tiny,rotate=%.2f,anchor=%s] at %s {%s~\\cite{%s}};"%(a+180 if flip else a,"east" if flip else "west",P(R3+0.08,a),N[k],k))
        flip = 90 < (gc%360) < 270
        body.append("\\fill[%s] %s circle (1.5pt);"%(col,P(R2,gc)))
        body.append("\\node[font=\\tiny\\bfseries,text=%s,fill=white,inner sep=1.2pt,rotate=%.2f,anchor=%s] at %s {%s (%d)};"%(col,(gc+180 if flip else gc),"east" if flip else "west",P(RA1+0.12,gc),gname,len(leaves)))
    a_end = ang; ang -= GAP1*step/2
    m = 0.25*step
    s0, s1 = a_start-m, a_end+m
    # annular sector of the design dimension, with its name set along the arc
    L.append("\\fill[%s!18] %s arc (%.2f:%.2f:%.2f) -- %s arc (%.2f:%.2f:%.2f) -- cycle;"%(col,P(RA0,s0),s0,s1,RA0,P(RA1,s1),s1,s0,RA1))
    L.append("\\draw[%s,line width=0.6pt] %s arc (%.2f:%.2f:%.2f) -- %s arc (%.2f:%.2f:%.2f) -- cycle;"%(col,P(RA0,s0),s0,s1,RA0,P(RA1,s1),s1,s0,RA1))
    mid = (s0+s1)/2
    upper = math.sin(math.radians(mid)) >= 0
    rt = RA0+0.18 if upper else RA1-0.18
    t0, t1 = (s0, s1) if upper else (s1, s0)
    L.append("\\path[postaction={decorate,decoration={text along path,text align=center,text color=%s,text={|\\tiny\\bfseries|%s}}}] %s arc (%.2f:%.2f:%.2f);"%(col,name,P(rt,t0),t0,t1,rt))
    L += body
L.append("\\draw[black!70,line width=0.6pt,fill=black!5] (0,0) circle (%.2f);"%RC)
L.append("\\node[font=\\tiny\\bfseries,align=center] at (0,0) {Laser\\\\weeding};")
L.append("\\end{tikzpicture}")
(OUT/"fig_radial.tex").write_text("\n".join(L)+"\n")
# ---------------- serpentine timeline ----------------
C = {"Y":"blue!65!black","C":"orange!85!black","O":"green!45!black","N":"gray!70!black"}
ROWS = [
 [("2001","heisel2001cutting","CO$_2$ weed cutting","N"),("2002","heisel2002laser","CO$_2$ stem cutting","N"),("2006","mathiassen2006effect","Dose--response study","N"),
  ("2008","woltjen2008plant","Meristem irradiation","N"),("2012","marx2012damage","Weed damage model","N"),("2017","xiong2017prototype","Static prototype","C"),
  ("2020","rakhmatulin2020concept","Viola--Jones + SqueezeNet","C"),("2021","coleman2021low","Diode dose--response","N"),("2022","zhu2022yolox","YOLOX corn robot","Y"),
  ("","wang2022gimbal","2-DOF gimbal","N"),("2023","fatima2023lightweight","Lightweight YOLOv5","Y"),("","arsa2023eco","Growing-point CNN","O")],
 [("2024","mwitta2024diode","YOLOv4-tiny, cotton","Y"),("","qin2024veronica","YOLOv7, rapeseed","Y"),("","du2024static","YOLOv8 + image fusion","Y"),
  ("","zhu2024improvedyolox","Improved YOLOX","Y"),("","hu2024realtime","Multi-module YOLOv7","Y"),("","hu2024novel","Mechanical--laser tool","N"),
  ("","xu2024dictamnus","YOLO + ByteTrack","Y"),("","czymmek2024development","Thulium laser system","O"),("","krupanek2024environmental","WeLASER life-cycle study","N"),
  ("","andreasen2024common,andreasen2024couch,andreasen2024seed","Thulium dose--response","N")],
 [("2025","zhao2025dinlw","DIN-LW-YOLO","Y"),("","liu2025stem","Weed stem detection","Y"),("","bajraktari2025bytetrack","YOLOv8 + ByteTrack","Y"),
  ("","xu2025lily","YOLO-MORSE","Y"),("","jin2025weedssort","WeedsSORT","Y"),("","wang2025intrarow","YOLOv8s-CBAM","Y"),
  ("","vargas2025dynamic","Tracking + scheduling","Y"),("","lijun2025maize","YOLOv5 + DeepSORT","Y"),
  ("","wang2025targeting","Targeting-error analysis","N"),("","sosnoskie2025laser","Field trial vs.\\ herbicide","O"),
  ("","walsh2025diode","Blue diode-array dosing","N"),("","sixwheel","Six-wheel robot, OpenCV","C")],
 [("2026","wane2026realworld","Multispectral dynamic system","C"),("","hu2026multifunctional","Mechanical--laser system","Y"),("","cao2026salvia","WEED-YOLO","Y"),
  ("","moeinnia2026liteweed","LiteWeed","Y"),("","czymmek2026field","Organic field validation","O"),("","malik2026delta","Delta-robot dosing","N"),
  ("","gao2026intelligent","YOLOv7 + DeepLabv3+","Y"),("","zhang2026sweetcorn","YOLO-GFD","Y"),("","gspyolo","GSP-YOLO","Y"),
  ("","bian2026cotton","YOLOv8n-pose + seg","Y")],
]
# re-chunk the chronological list into rows of similar length
_flat = [e for row in ROWS for e in row]
ROWS, _i = [], 0
for _n in (8, 9, 9, 9, len(_flat)):
    if _i < len(_flat):
        ROWS.append(_flat[_i:_i+_n]); _i += _n
W, DY = 14.6, 3.1
T = ["\\begin{tikzpicture}[lab/.style={font=\\tiny,align=center,text width=1.95cm,inner sep=1pt},yr/.style={font=\\scriptsize\\bfseries,fill=yellow!45,draw=black!50,rounded corners=1.5pt,inner sep=2pt}]"]
for r,row in enumerate(ROWS):
    y = -r*DY; ltr = (r%2==0)
    T.append("\\draw[line width=0.8pt] (0,%.2f) -- (%.2f,%.2f);"%(y,W,y))
    if r < len(ROWS)-1:
        x = W if ltr else 0
        T.append("\\draw[line width=0.8pt] (%.2f,%.2f) arc (%d:%d:%.3f);"%(x,y,90,-90 if ltr else 270,DY/2))
    else:
        if ltr:
            T.append("\\draw[line width=0.8pt,-{Stealth[length=2.5mm]}] (%.2f,%.2f) -- (%.2f,%.2f);"%(W-0.1,y,W+0.6,y))
        else:
            T.append("\\draw[line width=0.8pt,-{Stealth[length=2.5mm]}] (%.2f,%.2f) -- (%.2f,%.2f);"%(0.1,y,-0.6,y))
    # small chevrons along the row show the reading direction
    for fx in (0.25, 0.5, 0.75):
        x0 = fx*W
        if ltr:
            T.append("\\draw[line width=0.6pt,black!55] (%.2f,%.2f) -- (%.2f,%.2f) -- (%.2f,%.2f);"%(x0-0.09,y+0.09,x0+0.03,y,x0-0.09,y-0.09))
        else:
            T.append("\\draw[line width=0.6pt,black!55] (%.2f,%.2f) -- (%.2f,%.2f) -- (%.2f,%.2f);"%(x0+0.09,y+0.09,x0-0.03,y,x0+0.09,y-0.09))
    n = len(row)
    for i,(yr,key,txt,fam) in enumerate(row):
        f = (i+0.7)/(n+0.4)
        x = f*W if ltr else (1-f)*W
        up = (i%2==0)
        T.append("\\fill[%s] (%.2f,%.2f) circle (2pt);"%(C[fam],x,y))
        T.append("\\draw[%s,line width=0.4pt] (%.2f,%.2f) -- (%.2f,%.2f);"%(C[fam],x,y,x,y+(0.38 if up else -0.38)))
        T.append("\\node[lab,text=%s,anchor=%s] at (%.2f,%.2f) {%s\\\\%s~\\cite{%s}};"%(C[fam],"south" if up else "north",x,y+(0.42 if up else -0.42),txt,N.get(key,{"heisel2002laser":"Heisel 2002","mathiassen2006effect":"Mathiassen 2006"}.get(key)),key))
        if yr:
            T.append("\\node[yr,anchor=%s] at (%.2f,%.2f) {%s};"%("north" if up else "south",x,y+(-0.12 if up else 0.12),yr))
ly = -(len(ROWS)-1)*DY-1.55
for j,(fam,txt) in enumerate((("Y","YOLO-family detector"),("C","Classical image processing"),("O","Other CNN"),("N","No detector / not reported"))):
    T.append("\\fill[%s] (%.2f,%.2f) circle (2pt); \\node[font=\\tiny,anchor=west] at (%.2f,%.2f) {%s};"%(C[fam],0.3+j*3.7,ly,0.45+j*3.7,ly,txt))
T.append("\\end{tikzpicture}")
(OUT/"fig_timeline.tex").write_text("\n".join(T)+"\n")
