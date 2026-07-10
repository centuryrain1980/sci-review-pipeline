# -*- coding: utf-8 -*-
import argparse,os,sys
import matplotlib
matplotlib.use(chr(65)+chr(103)+chr(103))
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch,FancyArrowPatch
from docx import Document
from docx.shared import Inches,Pt
D=chr(34)
OFF=chr(111)+chr(102)+chr(102)
CENTER=chr(99)+chr(101)+chr(110)+chr(116)+chr(101)+chr(114)
BOX_STYLE=chr(114)+chr(111)+chr(117)+chr(110)+chr(100)+chr(44)+chr(112)+chr(97)+chr(100)+chr(61)+chr(48)+chr(46)+chr(48)+chr(50)+chr(44)+chr(114)+chr(111)+chr(117)+chr(110)+chr(100)+chr(105)+chr(110)+chr(103)+chr(95)+chr(115)+chr(105)+chr(122)+chr(101)+chr(61)+chr(48)+chr(46)+chr(49)+chr(53)
FILL_MAIN=chr(35)+chr(69)+chr(48)+chr(70)+chr(50)+chr(70)+chr(69)
EDGE_MAIN=chr(35)+chr(48)+chr(51)+chr(54)+chr(57)+chr(65)+chr(49)
FILL_SIDE=chr(35)+chr(70)+chr(49)+chr(70)+chr(53)+chr(70)+chr(57)
EDGE_SIDE=chr(35)+chr(54)+chr(52)+chr(55)+chr(52)+chr(56)+chr(66)
FILL_FINAL=chr(35)+chr(68)+chr(67)+chr(70)+chr(67)+chr(69)+chr(55)
EDGE_FINAL=chr(35)+chr(49)+chr(53)+chr(56)+chr(48)+chr(51)+chr(68)
ARROW_COLOR=chr(35)+chr(51)+chr(51)+chr(52)+chr(49)+chr(53)+chr(53)
ARROW_STYLE=chr(45)+chr(62)
DASH=chr(45)+chr(45)
LIGHT_LIST=chr(76)+chr(105)+chr(103)+chr(104)+chr(116)+chr(32)+chr(76)+chr(105)+chr(115)+chr(116)
NL=chr(10)
K_ID=chr(105)+chr(100)+chr(101)+chr(110)+chr(116)+chr(105)+chr(102)+chr(105)+chr(99)+chr(97)+chr(116)+chr(105)+chr(111)+chr(110)
K_SCR=chr(115)+chr(99)+chr(114)+chr(101)+chr(101)+chr(110)+chr(105)+chr(110)+chr(103)
K_ELI=chr(101)+chr(108)+chr(105)+chr(103)+chr(105)+chr(98)+chr(105)+chr(108)+chr(105)+chr(116)+chr(121)
K_INC=chr(105)+chr(110)+chr(99)+chr(108)+chr(117)+chr(100)+chr(101)+chr(100)
K_EXS=chr(101)+chr(120)+chr(99)+chr(108)+chr(117)+chr(100)+chr(101)+chr(100)+chr(95)+chr(115)+chr(99)+chr(114)+chr(101)+chr(101)+chr(110)+chr(105)+chr(110)+chr(103)
K_EXE=chr(101)+chr(120)+chr(99)+chr(108)+chr(117)+chr(100)+chr(101)+chr(100)+chr(95)+chr(101)+chr(108)+chr(105)+chr(103)+chr(105)+chr(98)+chr(105)+chr(108)+chr(105)+chr(116)+chr(121)
def draw_prisma_png(counts,out_png):
    fig,ax=plt.subplots(figsize=(8.5,11))
    ax.set_xlim(0,10);ax.set_ylim(0,13);ax.axis(OFF)
    def box(x,y,w,h,t,fill=FILL_MAIN,edge=EDGE_MAIN):
        b=FancyBboxPatch((x,y),w,h,boxstyle=BOX_STYLE,linewidth=1.2,facecolor=fill,edgecolor=edge)
        ax.add_patch(b)
        ax.text(x+w/2,y+h/2,t,ha=CENTER,va=CENTER,fontsize=10,wrap=True)
    def side(x,y,w,h,t):
        b=FancyBboxPatch((x,y),w,h,boxstyle=BOX_STYLE,linewidth=1.0,facecolor=FILL_SIDE,edgecolor=EDGE_SIDE,linestyle=DASH)
        ax.add_patch(b)
        ax.text(x+w/2,y+h/2,t,ha=CENTER,va=CENTER,fontsize=8,wrap=True)
    def arrow(x1,y1,x2,y2):
        a=FancyArrowPatch((x1,y1),(x2,y2),arrowstyle=ARROW_STYLE,mutation_scale=15,linewidth=1.0,color=ARROW_COLOR)
        ax.add_patch(a)
    T1=NL+NL+chr(73)+chr(100)+chr(101)+chr(110)+chr(116)+chr(105)+chr(102)+chr(105)+chr(99)+chr(97)+chr(116)+chr(105)+chr(111)+chr(110)+chr(32)+chr(111)+chr(102)+chr(32)+chr(115)+chr(116)+chr(117)+chr(100)+chr(105)+chr(101)+chr(115)+chr(10)+chr(10)+chr(82)+chr(101)+chr(99)+chr(111)+chr(114)+chr(100)+chr(115)+chr(32)+chr(105)+chr(100)+chr(101)+chr(110)+chr(116)+chr(105)+chr(102)+chr(105)+chr(101)+chr(100)+chr(32)+chr(40)+chr(110)+chr(61)+chr(123)+chr(48)+chr(125)+chr(41)+chr(10)+chr(82)+chr(101)+chr(112)+chr(111)+chr(114)+chr(116)+chr(101)+chr(100)+chr(32)+chr(102)+chr(114)+chr(111)+chr(109)+chr(32)+chr(100)+chr(97)+chr(116)+chr(97)+chr(98)+chr(97)+chr(115)+chr(101)+chr(115)+chr(32)+chr(97)+chr(110)+chr(100)+chr(32)+chr(114)+chr(101)+chr(103)+chr(105)+chr(115)+chr(116)+chr(101)+chr(114)+chr(115)
    T1=T1.format(counts[K_ID])
    box(2.5,11.3,5,1.2,T1)
    arrow(5,11.3,5,10.3)
    T2=NL+NL+chr(83)+chr(99)+chr(114)+chr(101)+chr(101)+chr(110)+chr(105)+chr(110)+chr(103)+chr(10)+chr(10)+chr(82)+chr(101)+chr(99)+chr(111)+chr(114)+chr(100)+chr(115)+chr(32)+chr(115)+chr(99)+chr(114)+chr(101)+chr(101)+chr(110)+chr(101)+chr(100)+chr(32)+chr(40)+chr(110)+chr(61)+chr(123)+chr(48)+chr(125)+chr(41)
    T2=T2.format(counts[K_SCR])
    box(2.5,9.5,5,0.8,T2)
    T2S=NL+NL+chr(82)+chr(101)+chr(99)+chr(111)+chr(114)+chr(100)+chr(115)+chr(32)+chr(101)+chr(120)+chr(99)+chr(108)+chr(117)+chr(100)+chr(101)+chr(100)+chr(32)+chr(40)+chr(110)+chr(61)+chr(123)+chr(48)+chr(125)+chr(41)
    T2S=T2S.format(counts[K_EXS])
    side(7.7,9.5,2.0,0.8,T2S)
    arrow(7.5,9.9,7.7,9.9)
    arrow(5,9.5,5,8.5)
    T3=NL+NL+chr(69)+chr(108)+chr(105)+chr(103)+chr(105)+chr(98)+chr(105)+chr(108)+chr(105)+chr(116)+chr(121)+chr(10)+chr(10)+chr(82)+chr(101)+chr(112)+chr(111)+chr(114)+chr(116)+chr(115)+chr(32)+chr(115)+chr(111)+chr(117)+chr(103)+chr(104)+chr(116)+chr(32)+chr(102)+chr(111)+chr(114)+chr(32)+chr(114)+chr(101)+chr(116)+chr(114)+chr(105)+chr(101)+chr(118)+chr(97)+chr(108)+chr(32)+chr(40)+chr(110)+chr(61)+chr(123)+chr(48)+chr(125)+chr(41)
    T3=T3.format(counts[K_ELI])
    box(2.5,7.7,5,0.8,T3)
    T3S=NL+NL+chr(82)+chr(101)+chr(112)+chr(111)+chr(114)+chr(116)+chr(115)+chr(32)+chr(110)+chr(111)+chr(116)+chr(32)+chr(114)+chr(101)+chr(116)+chr(114)+chr(105)+chr(101)+chr(118)+chr(101)+chr(100)+chr(32)+chr(40)+chr(110)+chr(61)+chr(48)+chr(41)
    side(7.7,7.7,2.0,0.8,T3S)
    arrow(7.5,8.1,7.7,8.1)
    arrow(5,7.7,5,6.7)
    T4=NL+NL+chr(73)+chr(110)+chr(99)+chr(108)+chr(117)+chr(100)+chr(101)+chr(100)+chr(10)+chr(10)+chr(83)+chr(116)+chr(117)+chr(100)+chr(105)+chr(101)+chr(115)+chr(32)+chr(105)+chr(110)+chr(99)+chr(108)+chr(117)+chr(100)+chr(101)+chr(100)+chr(32)+chr(105)+chr(110)+chr(32)+chr(114)+chr(101)+chr(118)+chr(105)+chr(101)+chr(119)+chr(32)+chr(40)+chr(110)+chr(61)+chr(123)+chr(48)+chr(125)+chr(41)
    T4=T4.format(counts[K_INC])
    box(2.5,5.9,5,0.8,T4,fill=FILL_FINAL,edge=EDGE_FINAL)
    T4S=NL+NL+chr(82)+chr(101)+chr(112)+chr(111)+chr(114)+chr(116)+chr(115)+chr(32)+chr(101)+chr(120)+chr(99)+chr(108)+chr(117)+chr(100)+chr(101)+chr(100)+chr(32)+chr(119)+chr(105)+chr(116)+chr(104)+chr(32)+chr(114)+chr(101)+chr(97)+chr(115)+chr(111)+chr(110)+chr(115)+chr(32)+chr(40)+chr(110)+chr(61)+chr(123)+chr(48)+chr(125)+chr(41)
    T4S=T4S.format(counts[K_EXE])
    side(7.7,5.9,2.0,0.8,T4S)
    arrow(7.5,6.3,7.7,6.3)
    TITLE=NL+chr(80)+chr(82)+chr(73)+chr(83)+chr(77)+chr(65)+chr(32)+chr(50)+chr(48)+chr(50)+chr(48)+chr(32)+chr(70)+chr(108)+chr(111)+chr(119)+chr(32)+chr(68)+chr(105)+chr(97)+chr(103)+chr(114)+chr(97)+chr(109)
    ax.set_title(TITLE,fontsize=14,fontweight=chr(98)+chr(111)+chr(108)+chr(100),pad=20)
    plt.tight_layout()
    plt.savefig(out_png,dpi=300,bbox_inches=chr(116)+chr(105)+chr(103)+chr(104)+chr(116))
    plt.close(fig)
def write_prisma_docx(counts,out_docx,png_path=None):
    doc=Document()
    HEAD=NL+chr(80)+chr(82)+chr(73)+chr(83)+chr(77)+chr(65)+chr(32)+chr(50)+chr(48)+chr(50)+chr(48)+chr(32)+chr(70)+chr(108)+chr(111)+chr(119)+chr(32)+chr(68)+chr(105)+chr(97)+chr(103)+chr(114)+chr(97)+chr(109)
    H2_1=chr(67)+chr(111)+chr(117)+chr(110)+chr(116)+chr(115)+chr(32)+chr(98)+chr(121)+chr(32)+chr(83)+chr(116)+chr(97)+chr(103)+chr(101)
    H2_2=chr(69)+chr(120)+chr(99)+chr(108)+chr(117)+chr(100)+chr(101)+chr(100)
    H1_S=chr(83)+chr(116)+chr(97)+chr(103)+chr(101)
    H1_N=chr(82)+chr(101)+chr(99)+chr(111)+chr(114)+chr(100)+chr(115)+chr(32)+chr(40)+chr(110)+chr(41)
    L1=chr(73)+chr(100)+chr(101)+chr(110)+chr(116)+chr(105)+chr(102)+chr(105)+chr(99)+chr(97)+chr(116)+chr(105)+chr(111)+chr(110)+chr(32)+chr(111)+chr(102)+chr(32)+chr(115)+chr(116)+chr(117)+chr(100)+chr(105)+chr(101)+chr(115)
    L2=chr(82)+chr(101)+chr(99)+chr(111)+chr(114)+chr(100)+chr(115)+chr(32)+chr(115)+chr(99)+chr(114)+chr(101)+chr(101)+chr(110)+chr(101)+chr(100)
    L3=chr(82)+chr(101)+chr(112)+chr(111)+chr(114)+chr(116)+chr(115)+chr(32)+chr(115)+chr(111)+chr(117)+chr(103)+chr(104)+chr(116)+chr(32)+chr(102)+chr(111)+chr(114)+chr(32)+chr(114)+chr(101)+chr(116)+chr(114)+chr(105)+chr(101)+chr(118)+chr(97)+chr(108)
    L4=chr(83)+chr(116)+chr(117)+chr(100)+chr(105)+chr(101)+chr(115)+chr(32)+chr(105)+chr(110)+chr(99)+chr(108)+chr(117)+chr(100)+chr(101)+chr(100)+chr(32)+chr(105)+chr(110)+chr(32)+chr(114)+chr(101)+chr(118)+chr(105)+chr(101)+chr(119)
    E1=chr(82)+chr(101)+chr(99)+chr(111)+chr(114)+chr(100)+chr(115)+chr(32)+chr(101)+chr(120)+chr(99)+chr(108)+chr(117)+chr(100)+chr(101)+chr(100)+chr(32)+chr(97)+chr(102)+chr(116)+chr(101)+chr(114)+chr(32)+chr(115)+chr(99)+chr(114)+chr(101)+chr(101)+chr(110)+chr(105)+chr(110)+chr(103)+chr(58)+chr(32)
    E2=chr(82)+chr(101)+chr(112)+chr(111)+chr(114)+chr(116)+chr(115)+chr(32)+chr(101)+chr(120)+chr(99)+chr(108)+chr(117)+chr(100)+chr(101)+chr(100)+chr(32)+chr(97)+chr(102)+chr(116)+chr(101)+chr(114)+chr(32)+chr(101)+chr(108)+chr(105)+chr(103)+chr(105)+chr(98)+chr(105)+chr(108)+chr(105)+chr(116)+chr(121)+chr(58)+chr(32)
    doc.add_heading(HEAD,level=1)
    if png_path and os.path.exists(png_path):
        doc.add_picture(png_path,width=Inches(6.0))
    doc.add_paragraph()
    doc.add_heading(H2_1,level=2)
    table=doc.add_table(rows=5,cols=2)
    table.style=LIGHT_LIST
    table.cell(0,0).text=H1_S
    table.cell(0,1).text=H1_N
    rows=[(L1,counts[K_ID]),(L2,counts[K_SCR]),(L3,counts[K_ELI]),(L4,counts[K_INC])]
    for i,(k,v) in enumerate(rows,1):
        table.cell(i,0).text=k
        table.cell(i,1).text=str(v)
    doc.add_paragraph()
    doc.add_heading(H2_2,level=2)
    p=doc.add_paragraph()
    p.add_run(E1).bold=True
    p.add_run(str(counts[K_EXS]))
    p=doc.add_paragraph()
    p.add_run(E2).bold=True
    p.add_run(str(counts[K_EXE]))
    doc.save(out_docx)
def main():
    parser=argparse.ArgumentParser(description=NL+chr(80)+chr(82)+chr(73)+chr(83)+chr(77)+chr(65)+chr(32)+chr(50)+chr(48)+chr(50)+chr(48)+chr(32)+chr(102)+chr(108)+chr(111)+chr(119)+chr(32)+chr(100)+chr(105)+chr(97)+chr(103)+chr(114)+chr(97)+chr(109))
    parser.add_argument(chr(45)+chr(45)+chr(105)+chr(100)+chr(101)+chr(110)+chr(116)+chr(105)+chr(102)+chr(105)+chr(99)+chr(97)+chr(116)+chr(105)+chr(111)+chr(110),type=int,required=True)
    parser.add_argument(chr(45)+chr(45)+chr(115)+chr(99)+chr(114)+chr(101)+chr(101)+chr(110)+chr(105)+chr(110)+chr(103),type=int,required=True)
    parser.add_argument(chr(45)+chr(45)+chr(101)+chr(108)+chr(105)+chr(103)+chr(105)+chr(98)+chr(105)+chr(108)+chr(105)+chr(116)+chr(121),type=int,required=True)
    parser.add_argument(chr(45)+chr(45)+chr(105)+chr(110)+chr(99)+chr(108)+chr(117)+chr(100)+chr(101)+chr(100),type=int,required=True)
    parser.add_argument(chr(45)+chr(45)+chr(101)+chr(120)+chr(99)+chr(108)+chr(117)+chr(100)+chr(101)+chr(100)+chr(45)+chr(115)+chr(99)+chr(114)+chr(101)+chr(101)+chr(110)+chr(105)+chr(110)+chr(103),type=int,default=0)
    parser.add_argument(chr(45)+chr(45)+chr(101)+chr(120)+chr(99)+chr(108)+chr(117)+chr(100)+chr(101)+chr(100)+chr(45)+chr(101)+chr(108)+chr(105)+chr(103)+chr(105)+chr(98)+chr(105)+chr(108)+chr(105)+chr(116)+chr(121),type=int,default=0)
    parser.add_argument(chr(45)+chr(45)+chr(111)+chr(117)+chr(116)+chr(45)+chr(112)+chr(114)+chr(101)+chr(102)+chr(105)+chr(120),default=chr(112)+chr(114)+chr(105)+chr(115)+chr(109)+chr(97)+D)
    parser.add_argument(chr(45)+chr(45)+chr(111)+chr(117)+chr(116)+chr(45)+chr(100)+chr(105)+chr(114),default=chr(46)+D)
    args=parser.parse_args()
    counts={K_ID:args.identification,K_SCR:args.screening,K_ELI:args.eligibility,K_INC:args.included,K_EXS:args.excluded_screening,K_EXE:args.excluded_eligibility}
    out_png=os.path.join(args.out_dir,args.out_prefix+chr(46)+chr(112)+chr(110)+chr(103))
    out_docx=os.path.join(args.out_dir,args.out_prefix+chr(46)+chr(100)+chr(111)+chr(99)+chr(120))
    draw_prisma_png(counts,out_png)
    write_prisma_docx(counts,out_docx,png_path=out_png)
    print(chr(87)+chr(114)+chr(111)+chr(116)+chr(101)+chr(58)+chr(32),out_png,out_docx)


if __name__=="__main__":
    main()
