#!/bin/zsh
# Assemble main.tex from the new parts and the bodies of route2_proved.tex and qup2.tex.
set -e
cd "$(dirname "$0")"
R2=../route2_proved.tex
QP=../qup2.tex

# route-2 body: from "\section{Setting and notation}" up to the line before "\begin{thebibliography}"
awk '/\\section\{Setting and notation\}/{p=1} /\\begin\{thebibliography\}/{p=0} p' "$R2" \
 | sed -e 's/\\section{Setting and notation}/\\section{Setting and notation}\\label{sec:setting}/' \
       -e 's/\\section{Calculus of \$\\abs{x}\/8\$ on affine subspaces}/&\\label{sec:calculus}/' \
       -e 's/\\section{Subspaces on which the cubic degenerates}/&\\label{sec:degenerate}/' \
       -e 's/\\section{Analytic rank versus the rank of the diagonal form}/&\\label{sec:AR}/' \
       -e 's/\\section{Consequences for decompositions}/&\\label{sec:consequences}/' \
       -e 's/\\section{Two coset families with pairing intersection do not exist}/&\\label{sec:t2}/' \
 > 10_all.tex
awk '/\\section\{Two coset families/{p=1} p==0' 10_all.tex > 10_structure.tex
awk '/\\section\{Two coset families/{p=1} p' 10_all.tex | sed -e 's/\\section{Two coset families with pairing intersection do not exist}\\label{sec:t2}/\\appendix\n\\section{Linearly dependent triples, and two coset families with pairing intersection}\\label{app:t2}/' > 45_appendix_t2.tex
rm 10_all.tex
python3 patch_parts.py
sed -i '' 's/\[an independent, weaker proof\]/[the linear form via partition rank]/' 10_structure.tex

# qup2 body: from "\section{Setting}" up to the line before "\begin{thebibliography}"; rename clashing labels
awk '/\\section\{Setting\}/{p=1} /\\begin\{thebibliography\}/{p=0} p' "$QP" \
 | sed -e 's/\\section{Setting}/\\part{A quadratic uncertainty principle}\n\\section{Quadratic phases and their relations}\\label{sec:qupsetting}/' \
       -e 's/{lem:gauss}/{lem:gaussq}/g' \
       -e 's/{thm:main}/{thm:qup}/g' \
       -e 's/\\section{The test problem and the exponent gap}/&\\label{sec:fs}/' \
 > 20_qup.tex

cat 00_preamble_intro.tex 10_structure.tex 20_qup.tex 25_delta.tex 30_barriers.tex 40_open.tex 45_appendix_t2.tex 50_bib.tex > main.tex
echo "assembled main.tex: $(wc -l < main.tex) lines"
