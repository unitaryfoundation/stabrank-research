"""Post-extraction patches to the verbatim parts (run by assemble.sh)."""
p='10_structure.tex'; s=open(p).read()
anchor="A full-space decomposition is a stabilizer decomposition.\n\\end{proof}"
assert anchor in s
s=s.replace(anchor, anchor+r"""

\begin{remark}[values of $B(m)$]
Exhaustive computation over the full dictionary of $2^m\cdot2^m\cdot2^{\binom m2}$ quadratic phases gives $B(1),B(2),B(3),B(4)=2,3,4,6$, and tensoring the six-term representation of $e(P_4)$ gives $B(m)\le6^{m/4}O(1)=2^{0.646m}$, the best full-space upper bound we know (the $2^{0.396m}$ construction of \cite{QPG} uses proper affine supports). Since $\chi(\lvert T\rangle^{\otimes2})=2<3=B(2)$, the inequality $B(m)\ge\chi(\lvert T\rangle^{\otimes m})$ is strict already at $m=2$; lower bounds on $B$ do not transfer to $\chi$, while upper bounds do.
\end{remark}""")
open(p,'w').write(s)
p='20_qup.tex'; s=open(p).read()
anchor="\\begin{conjecture}[quadratic uncertainty principle, QUP$_2$]"
assert anchor in s
s=s.replace(anchor, r"""The closest published result is Ghasemi--Kopparty \cite{GK}: for the sub-dictionary of $\Z_4$-characters $i^{\ell\cdot x}$ they show that $\delta_0$ needs between $(4/3)^n$ and $4^{n/3}$ terms, the upper bound by grouping coordinates in triples. Their lower bound is a support-covering argument specific to characters and does not extend to quadratic phases, where the pairs construction already beats their upper bound.

"""+anchor)
open(p,'w').write(s)
