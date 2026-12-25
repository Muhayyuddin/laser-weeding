#!/usr/bin/env python3
"""Generates the taxonomy tree (fig:taxonomy) and writes it into new_sec4.tex."""
import pathlib
W = pathlib.Path(__file__).resolve().parent
B = [
 ("Sensing\\\\modality", "blue!55!black", [
   ("RGB camera", "used in nearly all reviewed systems"),
   ("Stereo and RGB-D camera", "\\cite{mwitta2024diode}"),
   ("Multispectral (RGB + NIR)", "\\cite{wane2026realworld,sa2018weednet}"),
   ("Monocular or ultrasonic ranging", "\\cite{zhu2022yolox,sixwheel}")]),
 ("Classical\\\\methods", "orange!75!black", [
   ("Colour indices and thresholding", "\\cite{woebbecke1995color,xiong2017prototype,coleman2022owl}"),
   ("Morphology, contours, row geometry", "\\cite{xiong2017prototype,sixwheel,wane2026realworld}"),
   ("Hand-crafted features, shallow classifiers", "\\cite{viola2001rapid,rakhmatulin2020concept}")]),
 ("Deep\\\\learning", "green!40!black", [
   ("Image classification", "\\cite{ferreira2017weed,olsen2019deepweeds}"),
   ("Single-stage detectors (YOLO family)", "\\cite{zhu2022yolox,mwitta2024diode,qin2024veronica,zhao2025dinlw,wang2025intrarow,jin2025weedssort,gspyolo}"),
   ("Two-stage and transformer detectors", "\\cite{ren2017faster,zhao2024detrs,li2024performance,allmendinger2025assessing}"),
   ("Semantic and instance segmentation", "\\cite{milioto2018real,champ2020instance,xu2025lily,gao2026intelligent}"),
   ("Foundation and vision--language models", "\\cite{kirillov2023sam,radford2021clip}; \\cref{tab:vlm}")]),
 ("Laser-specific\\\\outputs", "violet!70!black", [
   ("Stem and growing-point keypoints", "\\cite{lottes2018joint,arsa2023eco,zhao2025dinlw,liu2025stem,cao2026salvia,bian2026cotton}"),
   ("Multi-object tracking", "\\cite{xu2024dictamnus,bajraktari2025bytetrack,lijun2025maize,jin2025weedssort}"),
   ("3D localization in the laser frame", "\\cite{zhu2022yolox,mwitta2024diode}"),
   ("Target scheduling", "\\cite{vargas2025dynamic}")]),
]
RH, GAP = 0.60, 0.30            # leaf row pitch and gap between branches (cm)
X1, W1 = 1.25, 2.25             # level-1 boxes: left edge, width
X2, W2 = 4.35, 5.75             # category boxes
X3, W3 = 10.35, 5.6             # representative studies
T = ["\\begin{tikzpicture}[x=1cm,y=1cm,font=\\scriptsize,",
     "  l1/.style={rounded corners=1.5pt,line width=0.5pt,align=center,text width=%.2fcm,inner sep=2.5pt,minimum height=9mm,font=\\scriptsize\\bfseries,anchor=west},"%(W1-0.2),
     "  l2/.style={rounded corners=1.5pt,line width=0.4pt,align=left,text width=%.2fcm,inner xsep=3pt,inner ysep=0pt,minimum height=4.6mm,anchor=west},"%(W2-0.25),
     "  l3/.style={align=left,text width=%.2fcm,inner xsep=3pt,inner ysep=0pt,minimum height=4.6mm,anchor=west,text=black!80},"%(W3-0.2),
     "  hd/.style={font=\\scriptsize\\bfseries,text=black!65,anchor=south west,inner xsep=3pt,inner ysep=2pt}]"]
y = 0.0; mids = []
T.append("\\node[hd] at (%.2f,0.42) {Axis};\\node[hd] at (%.2f,0.42) {Category};\\node[hd] at (%.2f,0.42) {Representative studies};"%(X1,X2,X3))
T.append("\\draw[black!35,line width=0.4pt] (%.2f,0.42) -- (%.2f,0.42);"%(X1,X3+W3))
for bi,(name,col,leaves) in enumerate(B):
    ys = [y - i*RH for i in range(len(leaves))]
    ym = (ys[0]+ys[-1])/2; mids.append((ym,col))
    T.append("\\node[l1,draw=%s,fill=%s!14,text=%s] (b%d) at (%.2f,%.2f) {%s};"%(col,col,col,bi,X1,ym,name))
    xj = X1+W1+0.42
    T.append("\\draw[%s,line width=0.6pt] (b%d.east) -- (%.2f,%.2f);"%(col,bi,xj,ym))
    T.append("\\draw[%s,line width=0.6pt] (%.2f,%.2f) -- (%.2f,%.2f);"%(col,xj,ys[0],xj,ys[-1]))
    for i,((lab,refs),yy) in enumerate(zip(leaves,ys)):
        T.append("\\draw[%s,line width=0.6pt] (%.2f,%.2f) -- (%.2f,%.2f);"%(col,xj,yy,X2,yy))
        T.append("\\node[l2,draw=%s!70,fill=%s!5] at (%.2f,%.2f) {%s};"%(col,col,X2,yy,lab))
        T.append("\\draw[black!30,line width=0.3pt,densely dotted] (%.2f,%.2f) -- (%.2f,%.2f);"%(X2+W2+0.02,yy,X3,yy))
        T.append("\\node[l3] at (%.2f,%.2f) {%s};"%(X3,yy,refs))
    y = ys[-1] - RH - GAP
top, bot = mids[0][0], mids[-1][0]
yc = (0.0 + (y+RH+GAP))/2
T.append("\\node[rounded corners=1.5pt,draw=black!75,fill=black!6,line width=0.6pt,rotate=90,font=\\scriptsize\\bfseries,inner sep=3.5pt,minimum width=%.2fcm,minimum height=6mm] (root) at (0.30,%.2f) {Vision-based weed perception for laser weeding};"%(abs(y+RH+GAP),yc))
T.append("\\draw[black!70,line width=0.6pt] (0.92,%.2f) -- (0.92,%.2f);"%(top,bot))
T.append("\\draw[black!70,line width=0.6pt] (root.south) -- (0.92,%.2f);"%yc)
for bi,(ym,col) in enumerate(mids):
    T.append("\\draw[black!70,line width=0.6pt] (0.92,%.2f) -- (b%d.west);"%(ym,bi))
T.append("\\end{tikzpicture}")
p = W/"new_sec4.tex"; s = p.read_text()
i = s.index("\\begin{figure}[t]\\centering\n\\begin{tikzpicture}"); j = s.index("\\end{figure}", i)+len("\\end{figure}")
cap = ("\\caption{Taxonomy of vision-based weed perception for laser weeding along three axes: the sensing modality, the algorithmic family (classical or deep learning) and the outputs that are specific to a laser actuator. "
       "Representative studies are given for each category; they include reviewed laser-weeding systems, the original method papers and approaches from the wider weed-detection literature.}\\label{fig:taxonomy}")
s = s[:i]+"\\begin{figure}[t]\\centering\n"+"\n".join(T)+"\n"+cap+"\n\\end{figure}"+s[j:]
p.write_text(s)
