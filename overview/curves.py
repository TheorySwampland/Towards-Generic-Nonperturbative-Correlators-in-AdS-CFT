"""Rebuild the coupling plots. Python 3.10+, the root requirements,
pdflatex (TikZ) and pdftoppm. See curves.md for input versions and limits.
"""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from math import log10
os.environ['OPENBLAS_NUM_THREADS'] = '1'
import mpmath as mp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'research/stress-tensor-four-point/scripts'))
import evaluate as four

mp.mp.dps = 55
z3, z5, z7 = [mp.zeta(i) for i in (3, 5, 7)]
pi = mp.pi
c4 = (-1920-56*pi**2-104*pi**4/15-5942*pi**6/945
      +(1104+32*pi**2)*z3-288*z3**2-4104*z5)
weak1 = [0, 1, -2*pi**2-6, 72+120*z3+56*pi**4/15, c4]
weak0 = [0, 2, -4*pi**2-mp.mpf(122)/9,
         112*pi**4/15+736*z3/3+188*pi**2/27+mp.mpf(1460)/9]
strong1 = {0:mp.mpf(1)/35, 3:-216*z3/1001, 5:-270*z5/221,
           6:414720*z3**2/46189, 7:-74657295*z7/739024,
           8:55987200*z3*z5/62491}
strong0 = {0:mp.mpf(1)/21, 3:-600*z3/1001, 5:-463950*z5/46189,
           6:2073600*z3**2/46189, 7:-14033694825*z7/16997552,
           8:8466508800*z3*z5/1062347}


def weak(lam, coeff):
    return mp.polyval(coeff[::-1], lam/(16*pi**2))


def strong(lam, coeff):
    return mp.fsum(t * mp.power(lam, -mp.mpf(k)/2) for k,t in coeff.items())


def historical1(lam):
    # December 9 screened Pade form, powers in ascending order. The archived
    # decimals suffice for the drawing. This model used the older strong input.
    u = 1/mp.sqrt(1+lam/pi**2)
    p = [-.008365561232997032, -.1237872690903938, .1423378342757753,
         -.2536760977354374, -.01520961970316293, -.1046734594140253]
    q = [1,16.79724619098221,11.58490193812473,-20.80325529570911,42.29349137263593]
    return mp.mpf(1)/35 + u**3*(1+u)**2*mp.polyval(p[::-1],u)/mp.polyval(q[::-1],u)


def historical0(lam):
    # December archive, plot_janus.py, old_rational. This decimal fit does
    # not supply a four-loop measurement for the non-supersymmetric wall.
    u = 1/mp.sqrt(1+lam/pi**2)
    w = 1-u
    p = [1,-8.591220992,26.68153603,-36.28472509,24.24289143,-7.018904612,.2840686423]
    q = [1,-6.341220992,12.63701635,-6.653067613]
    return (1-u**3*mp.polyval(p[::-1],w)/mp.polyval(q[::-1],w))/21 + .09732341647*w**4*u**9


def curves():
    for x,y in [(1,.00543031309),(10,.02222369060),(100,.02830684354)]:
        assert abs(historical1(x)-y)<1.e-10
    assert abs(mp.taylor(historical0,0,4)[4]*(16*pi**2)**4+27025.63478924)<1.e-5
    z=four.geometry('0.1','0.9')
    sg,contacts=four.contacts.contact(z)
    weak4=[0]+four.weak.evaluate(z)[1:]
    strong4={0:sg, **contacts}
    fit=four.fit_at('0.1','0.9')

    def bessel(lam):
        g=mp.sqrt(lam)/(4*pi)
        h=four.value(fit,g,104)
        if g>=mp.mpf('.04'):
            assert abs(h-four.value(fit,g,140))<mp.mpf('1e-7')
        return h

    for g,expected in [('0.1','-0.8247253879424'),('0.5','-3.195455024826')]:
        assert abs(bessel((4*pi*mp.mpf(g))**2)-mp.mpf(expected))<mp.mpf('1e-8')
    return [(r'$\mathcal N=1$ Janus',r"$f_3$ \enspace / \enspace Pad\'e model",weak1,strong1,historical1,0,.034,.01,6,18),
            (r'$\mathcal N=0$ Janus',r'$f_3$ \enspace / \enspace Rational fit',weak0,strong0,historical0,0,.055,.01,5.2,27),
            (r'$\mathcal N=4$ four-point',r'$\mathcal H$ \enspace / \enspace Bessel model',weak4,strong4,bessel,-3.7,0,1,6,20)]


def plot():
    tex = [r"""\documentclass[tikz,border=2pt]{standalone}
\usepackage[T1]{fontenc}
\usepackage{lmodern,amsmath}
\definecolor{ink}{HTML}{153550}
\definecolor{mid}{HTML}{4C6578}
\definecolor{weak}{HTML}{2455CA}
\definecolor{strong}{HTML}{C04B0B}
\definecolor{model}{HTML}{008575}
\begin{document}
\begin{tikzpicture}[font=\sffamily,text=ink]
\fill[white] (0,0) rectangle (24.6,8.35);
\tikzset{W/.style={draw=weak,line width=2.3pt,dash pattern=on 5pt off 2.4pt},
S/.style={draw=strong,line width=2.3pt,dash pattern=on 1.8pt off 2pt},
M/.style={draw=model,line width=1.5pt}}
\foreach \x/\t/\style in {2.2/Weak coupling/W,9.6/Strong coupling/S,17.25/Candidate/M}{
\draw[\style] (\x,7.87)--++(1.12,0);
\node[anchor=west,font=\sffamily\large] at (\x+1.24,7.87) {\t};}
\draw[ink!20] (.25,7.40)--(24.35,7.40);
"""]
    for k,(title,sub,w,s,model,lo,hi,step,left,right) in enumerate(curves()):
        start=8.2*k
        x0=start+1.32
        def x(l):
            return x0+6.45*log10(float(l)/.25)/log10(1600)
        def y(v):
            return 1.2+4.58*(float(v)-lo)/(hi-lo)
        tex.append(rf"\node[font=\sffamily\bfseries\Large] at ({start+4.3},6.93) {{{title}}};")
        tex.append(rf"\node[text=mid,font=\sffamily] at ({start+4.3},6.32) {{{sub}}};")
        for i in range(-3 if k==2 else 0,1 if k==2 else 4 if k==0 else 6):
            val=i*step
            tex.append(rf"\draw[ink!13] ({x0},{y(val)})--++(6.45,0);")
            tex.append(rf"\node[left,text=mid] at ({x0},{y(val)}) {{$ {val:g}$}};")
        for l in (.3,1,3,10,30,100,300):
            tex.append(rf"\draw[ink!10] ({x(l)},1.2)--++(0,4.58);")
            tex.append(rf"\node[below,text=mid] at ({x(l)},1.16) {{$ {l:g}$}};")
        tex.append(rf"\draw[ink!55] ({x0},5.78)--({x0},1.2)--++(6.45,0);")
        tex.append(rf"\node at ({x0+3.225},.30) {{Coupling $\lambda$}};")
        for style,fn,a,b in [('M',model,.25,400),('W',lambda l:weak(l,w),.25,left),
                             ('S',lambda l:strong(l,s),right,400)]:
            coords=[]
            for l in mp.linspace(mp.log(a),mp.log(b),111):
                lam=mp.exp(l)
                v=fn(lam)
                assert lo <= v <= hi, (title, style, lam, v)
                coords.append(f"({x(lam):.5f},{y(v):.5f})")
            tex.append(rf"\draw[{style}] "+"--".join(coords)+";")
        print(title, 'candidate at lambda = 1, 10, 100:', *(mp.nstr(model(l),10) for l in (1,10,100)))
    tex.extend([r"\end{tikzpicture}",r"\end{document}"])
    with tempfile.TemporaryDirectory() as folder:
        tmp=Path(folder)
        (tmp/'curves.tex').write_text('\n'.join(tex),encoding='ascii')
        subprocess.run(['pdflatex','-no-shell-escape','-halt-on-error','-interaction=batchmode',
                        'curves.tex'],cwd=tmp,check=True)
        subprocess.run(['pdftoppm','-singlefile','-png','-r','200','curves.pdf',
                        str(HERE/'coupling')],cwd=tmp,check=True)


if __name__=='__main__':
    plot()
