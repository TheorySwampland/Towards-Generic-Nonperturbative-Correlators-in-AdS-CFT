"""Regenerate the five-loop figure and the covariance-aware shape comparison.

Run from the repository root. Add --plot with pdflatex (TikZ) and pdftoppm
on PATH to rebuild the PNG. Without it, only the standard library is used.
"""
import csv
from math import sqrt
from pathlib import Path
from statistics import mean
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent / "research/stress-tensor-four-point"


def rows(path):
    with (ROOT / path).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def measure(batch, i, expected, base):
    """Means of equal-weight batches. Propagate the within-batch covariance."""
    n = len(batch)
    a = mean(float(r[f"h{i}"]) for r in batch)
    b = mean(float(r["h0"]) for r in batch)
    var = lambda j, k: sum(float(r[f"cov{j}{k}"]) for r in batch) / n**2
    value, se = 100*(a/expected-1), 100*sqrt(var(i, i))/expected
    ratio = (a/b)/(expected/base)
    if not i:
        return value, se, 0, 0
    relvar = var(i, i)/a**2 + var(0, 0)/b**2 - 2*var(i, 0)/(a*b)
    return value, se, 100*(ratio-1), 100*ratio*sqrt(relvar)


def figure(data):
    tex = [r"""\documentclass[tikz,border=8pt]{standalone}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\definecolor{ink}{HTML}{18354C}
\definecolor{teal}{HTML}{00776C}
\definecolor{clay}{HTML}{AE4925}
\begin{document}
\begin{tikzpicture}[x=1cm,y=1cm,font=\sffamily\small,text=ink]
\fill[white] (-.1,-.7) rectangle (16.6,5.95);
\node[anchor=west,font=\sffamily\bfseries] at (0,5.6) {Five-loop graph integrals versus the Bessel prediction};
\fill[teal] (11.4,5.6) circle (.067);
\node[anchor=west] at (11.55,5.6) {Grouping 0};
\fill[clay] (14.1,5.6) ++(-.06,-.06) rectangle ++(.12,.12);
\node[anchor=west] at (14.24,5.6) {Grouping 4};
\node at (1.1,4.95) {$(U,V)$};
\node at (5.95,4.95) {Deviation in $h_5$ (\%)};
\node at (13.10,4.95) {Deviation in $h_5/h_5(1,1)$ (\%)};
\foreach \n in {0,2,4} {
  \fill[ink!4] (0,4.40-.73*\n-.35) rectangle (16.5,4.40-.73*\n+.35);
}
\foreach \x in {5.95,13.10} {
  \foreach \t in {-0.4,-0.2,0,0.2,0.4} {
    \draw[ink!15] (\x+6.2*\t,.36)--(\x+6.2*\t,4.73);
    \node[font=\sffamily\footnotesize] at (\x+6.2*\t,.13) {$\t$};
  }
  \draw[ink!70] (\x,.36)--(\x,4.73);
  \foreach \t in {-.5,.5} {\draw[ink!42,dashed] (\x+6.2*\t,.36)--(\x+6.2*\t,4.73);}
}
\node[font=\sffamily\footnotesize,text=ink!80] at (13.10,4.4) {Reference point};
\node[anchor=west,font=\sffamily\footnotesize,text=ink!85] at (0,-.40)
{Bars show one sampling standard error. Dashed lines mark the $\pm0.5\%$ scale of the pointwise test.};
"""]
    for i, (uv, results) in enumerate(data):
        y = 4.4-.73*i
        tex.append(rf"\node at (1.1,{y}) {{$({uv})$}};")
        for color, offset, result in zip(("teal","clay"), (.12,-.12), results):
            for j, x in enumerate((5.95,13.10)):
                if j and i == 0:
                    continue
                dx, error = result[2*j:2*j+2]
                center, hw, h = x+6.2*dx,6.2*error,y+offset
                tex.append(rf"\draw[{color},line width=.7pt] ({center-hw},{h})--({center+hw},{h});")
                for edge in (center-hw,center+hw):
                    tex.append(rf"\draw[{color}] ({edge},{h-.047})--({edge},{h+.047});")
                mark = "circle (.067)" if color=="teal" else "++(-.06,-.06) rectangle ++(.12,.12)"
                tex.append(rf"\fill[{color}] ({center},{h}) {mark};")
    tex.extend([r"\end{tikzpicture}",r"\end{document}"])
    with tempfile.TemporaryDirectory() as folder:
        p = Path(folder)
        (p/"figure.tex").write_text("\n".join(tex), encoding="ascii")
        subprocess.run(["pdflatex","-no-shell-escape","-halt-on-error","-interaction=batchmode",
                        "figure.tex"],cwd=p,check=True)
        subprocess.run(["pdftoppm","-png","-r","210","-singlefile","figure.pdf",
                        str(HERE/"five-loop")],cwd=p,check=True)


def main():
    frozen = rows("predictions/2026-12-20-1739-bessel.tsv")
    batches = [rows(f"data/mc5{group}.tsv") for group in (0,4)]
    assert len(frozen)==6 and [len(b) for b in batches]==[16,6]
    data = []
    print("U,V  grouping  pointwise %  SE  normalized %  SE")
    for i,row in enumerate(frozen):
        uv = f"{row['U']},{row['V']}"
        results = []
        for group,batch in zip((0,4),batches):
            result = measure(batch,i,float(row["h5"]),float(frozen[0]["h5"]))
            results.append(result)
            print(uv,group,*(f"{x:.5f}" for x in result))
        data.append((uv,results))
    if "--plot" in sys.argv:
        figure(data)


if __name__ == "__main__":
    main()
