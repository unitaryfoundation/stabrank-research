# Round 16: new ideas for the exponent, pure mathematics only (2026-09-19)

**Rule of this round (from the user): no computation.** No Python, no C++, no scripts, no numerical tools of any kind. Hand calculation, proofs, structural arguments and small explicit identities checked by hand only. You may *read* anything in the repo. Write only your own report file.

**Goal.** Beat the exponent of Qassim–Pashayan–Gosset (QPG, arXiv:2106.07740): $\chi(\ket T^{\otimes n})=O(2^{\alpha n})$ with $\alpha=\log_2 3/4\approx0.3963$, coming from $\chi(\mathrm{cat}_6)=3$ and gluing. Any construction with a strictly smaller exponent is a breakthrough. A *proof that a natural class of constructions cannot beat* $0.3963$ is the second-best outcome. Notation: $\ket T=\ket0+\omega\ket1$, $\omega=e^{i\pi/4}$, $T^{\otimes n}\propto\sum_x\omega^{\lvert x\rvert}\ket x$, $\mathrm{cat}_m\propto\sum_{\lvert x\rvert\text{ even}}\omega^{\lvert x\rvert}\ket x=\sum_{\lvert x\rvert\ \mathrm{even}}i^{\lvert x\rvert/2}\ket x$.

## What is known (exact unless marked)

- $\chi(T^{\otimes n})=2,2,3,4,6,6$ for $n=1..6$ (note $\chi(\ket T)=2$); $6\le\chi(T^{\otimes7})\le9$; $\chi(T^{\otimes8})\le12$, $\chi(T^{\otimes9})\le18$, $\chi(T^{\otimes10})\le18$.
- $\chi(\mathrm{cat}_m)=2,2,3,3,6,6$ for $m=3..8$; $\chi(\mathrm{cat}_9)\le\chi(\mathrm{cat}_{10})\le9$. Explicitly $\mathrm{cat}_6=\tfrac{-1+i}2E_6+\tfrac{-1-i}2K_6+2(\ket{0^6}-i\ket{1^6})$ with $E_6=\sum_{\lvert x\rvert\ \mathrm{even}}\ket x$, $K_6=\sum_{\lvert x\rvert\ \mathrm{even}}(-1)^{\lvert x\rvert/2}\ket x$ (check normalisations yourself).
- **Gluing.** $\langle\mathrm{cat}_2\rvert$ contraction of one qubit of $\mathrm{cat}_a$ with one of $\mathrm{cat}_b$ gives $\mathrm{cat}_{a+b-2}$; $\chi(T^{\otimes m})\le2\chi(\mathrm{cat}_m)$. Rate of a node: $\log_2\chi(\mathrm{cat}_m)/(m-2)$.
- **Code states (QPG Thm 4).** For a code $L\subseteq\mathbb F_2^m$, $\dim L=k<m/2$: $\ket{\hat L}\propto\sum_{x\in L^\perp}\omega^{\lvert x\rvert}\ket x$ gives $\alpha\le\log_2\chi(\hat L)/(m-2k)$. $k=1$ is cat. Equivalent "gadget" view: $\sum_{x\in C}\omega^{\lvert x\rvert}\ket x$ for $C=L^\perp$ with generator matrix rows $r_1..r_m\in\mathbb F_2^{m-k}$ is Clifford-equivalent to the $(m-k)$-qubit phase-polynomial state $\sum_y\prod_{i\le m}\omega^{(r_i\cdot y\bmod2)}\ket y$ ($m$ phase gadgets on $m-k$ variables). $\mathrm{cat}_6$ = $T^{\otimes5}$ plus one gadget on the full parity, and its rank is $3$, half of $\chi(T^{\otimes5})=6$.
- **Uniform lifts / Pauli pairs** (repo `writeup/tclass/note.tex`, Sec. 6). Stabilizer-preserving one-qubit maps are exactly $E\ket0=a$, $E\ket1=\mu Pa$ ($a$ stabilizer, $P$ Pauli, $\mu^4=1$). If $T^{\otimes(b+1)}=\sum_{i\le r}c_i(a_i+\omega\mu_iP_ia_i)$ then $\chi(T^{\otimes(n+b)})\le r\chi(T^{\otimes n})$, rate $\log_2r/b$. $\nu(\psi)$ = least number of "units" (stabilizer rays or pairs $t+\bar\omega\lambda Pt$). QPG = $(r,b)=(3,4)$. **Closed:** $\nu(T^{\otimes4})=3$, $\nu(T^{\otimes6})\ge5$, $\nu(T^{\otimes7})=6$ (exact, computer). Two-bra fold ($w=2$): $\nu_2(T^{\otimes m})=\nu(T^{\otimes(m-1)})$ for $m\le6$, $\nu_2(T^{\otimes7})\le3$ false.
- $k=2$ code states at $m=10$: all excluded ($\chi\ge6$), incl. $\chi((3,3,1))=6$; products $\mathrm{cat}_6\otimes\mathrm{cat}_4$, $\mathrm{cat}_5\otimes\mathrm{cat}_5$ not found at rank 5 (search only).
- **Mod-4 wall** (round 15, `attacks/round15-symmetric/README.md`). $S_m$-invariant stabilizer states: exactly 18 rays for $m\ge3$ (all-weight $i^{cw}(-1)^{d\binom w2}$; even/odd-weight with $(\pm1)^{\lfloor w/2\rfloor}$; GHZ-type $\{0,m\}$; $\ket{0^m}$, $\ket{1^m}$); they see only $w\bmod4$ on the interior plus the endpoints, span dim $\min(m+1,6)$. $T^{\otimes m}$ in their span iff $m\le5$, $\mathrm{cat}_m$ iff $m\le6$. $\omega^{w}=\omega^{w_0}i^{w_1}(-1)^{w_2}$ with $w_j$ binary digits of $w=\lvert x\rvert$; $w_2=e_4(x)\bmod2$ is quartic. Young subgroups: termwise $\prod S_{a_j}$-invariant decompositions need all $a_j\le5$; in $S_5\times S_5$, $\chi(\mathrm{cat}_{10})=9$ exactly (QPG optimal there); in $S_5\times S_4$, $\chi(\mathrm{cat}_9)\ge8$.
- Lower-bound tools (projection–separation lemma, fibre lemma: in a Pauli-$Q$ picture every stabilizer state is $t\otimes\ket\beta$, $t\otimes\ket{\bar\beta}$ or $t\otimes\ket\beta+\lambda Pt\otimes\ket{\bar\beta}$) are in the note.

## Targets that would beat $0.3963$ (any single one suffices)

| object | needs | known | would give |
|---|---|---|---|
| $\chi(T^{\otimes8})$ | $\le8$ | $\le12$ | $0.375$ |
| $\chi(T^{\otimes9})$ | $\le11$ | $\le18$ | $0.384$ |
| $\chi(T^{\otimes10})$ | $\le15$ | $\le18$ | $0.391$ |
| $\chi(T^{\otimes12})$ | $\le26$ | $\le36$ | |
| $\chi(\mathrm{cat}_9)$ | $\le6$ | $\le9$ | $0.369$ |
| $\chi(\mathrm{cat}_{10})$ | $\le8$ | $\le9$ | $0.375$ |
| $\chi(\mathrm{cat}_{14})$ | $\le26$ | $\le27$ | |
| $\nu(T^{\otimes8})$, $\nu(T^{\otimes9})$ | $\le6$, $\le8$ | $\le9$, $\le12$ | $0.369$, $0.375$ |
| code state, $\dim L=k$ | $\chi(\hat L)<3^{(m-2k)/4}$ | | |
| any recursion $\chi(n+b)\le r\,\chi(n)$ | $\log_2r/b<0.3963$ | | |

Also any *new mechanism* (a family closed under some composition with a rate formula) whose rate can be evaluated by hand counts, even if its first instance does not beat QPG, as long as you can say what instance would.

## How to work and report

1. Your report is `attacks/round16-ideas/NN-slug.md` (your number and slug are in your prompt). **Create it immediately** with a title and your plan, then **append a dated progress entry after every significant step** (idea, computation by hand, dead end, lemma). The session may die at any time; whatever is not in the file is lost.
2. Math in LaTeX: inline `$...$`, display `$$...$$` on their own lines; no Unicode math symbols; in tables use `\lvert`, not bare `|`. The folder is an Obsidian vault.
3. Label every claim **Proved** (full argument written), **Sketch**, **Heuristic** or **Conjecture**. A claimed decomposition must come with an explicit hand verification (amplitude-by-amplitude on weight classes / orbits, or a structural proof). Be adversarial with yourself: most "breakthroughs" in earlier rounds were errors (normalisations, forgotten phases, $\omega$ vs $i$, a support that is not affine, a phase that is not quadratic).
4. Stabilizer state test by hand: support is an affine subspace $A$ and amplitude on $A$ is (up to a global scalar) $i^{\ell(x)}(-1)^{q(x)}$ with $\ell$ linear (over $\mathbb Z_4$ via 0/1 lifts, i.e. $i^{\sum c_jx_j}$) and $q$ quadratic over $\mathbb F_2$, in affine coordinates of $A$.
5. Do not re-derive known results at length; cite the repo. Do not propose further computer searches as your main output (you may list at the end which small computation would settle a question).
6. End with a section **Verdict**: the best concrete outcome, its status label, and your confidence (0-100%) that it is correct and that it beats (or bounds) the exponent. Your final message to the coordinator: at most 250 words, same content.
