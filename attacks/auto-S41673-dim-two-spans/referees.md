# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee-s42740-s42742

## Referee report on S42740, S42741, S42742

I am a fresh-context referee; I did not write the proofs under review
(attacks/auto-S41673-dim-two-spans/README.md#02-dim-three, Sections 2 to 4).

### S42740

Statement judged: for $C$ the code of $G_C$ (rank $n-m$), $s\notin C$ a stabilizer state, $2^{D'}$ the dimension of the code of the signed intersection $G_C\cap G(s)$: $\|P_Cs\|^2\in\{0,2^{-(D'-m)}\}$; and with $P_Cs=\mu s'$, every $W\subseteq C+\mathrm{span}(s)$ has $\mathrm{cap}_W\le\mathrm{cap}_C+(|\langle s|\psi\rangle|+\mu|\langle s'|\psi\rangle|)^2/(1-\mu^2)$.

**Projection size (Lemma 1), rechecked.** $\|P_Cs\|^2=\langle s|P_C|s\rangle=2^{-(n-m)}\sum_{g\in G_C}\langle s|g|s\rangle$. For a Hermitian signed Pauli $g$ and a stabilizer state $s$: if $g$ commutes with all of $G(s)$ then, $G(s)$ being maximal abelian and $g$ Hermitian, $g=\epsilon h$ with $h\in G(s)$, $\epsilon=\pm1$, and $\langle s|g|s\rangle=\epsilon$; otherwise $g$ anticommutes with some $h\in G(s)$ and $\langle s|g|s\rangle=\langle s|gh|s\rangle=-\langle s|hg|s\rangle=-\langle s|g|s\rangle=0$. The set $H=\{g\in G_C:\pm g\in G(s)\}$ is a subgroup, and $\epsilon(gh)=\epsilon(g)\epsilon(h)$ because $(\epsilon(g)g)(\epsilon(h)h)\in G(s)$; so $\epsilon$ is a character of $H$ and the sum is $|H|$ or $0$. When $\epsilon$ is trivial, $H=\ker\epsilon=G_C\cap G(s)$ (signed), of order $2^{n-D'}$, giving $2^{(n-D')-(n-m)}=2^{-(D'-m)}$. When $\epsilon$ is nontrivial the value is $0$ (and $D'$ is still well defined, as the code of $\ker\epsilon$). Signs are right in both cases. The exclusion $s\notin C$ is not needed for this part (for $s\in C$ one has $D'=m$ and the formula gives $1$); it is needed for the second part, where it gives $\mu<1$: indeed $\mu=1$ would force $s=P_Cs\in C$. In fact $s\notin C$ gives $D'>m$ (if $D'=m$ then $G_C\subseteq G(s)$ and $s\in C$), so $\mu^2\le\frac12$.

**$P_Cs$ is a multiple of a stabilizer state of $C$.** This is Lemma B of `attacks/auto-S41673-three-dim-spans/01-three-dim.md`, which I rechecked: each factor $\frac{I+g}2$ ($g$ a generator of $G_C$) maps a stabilizer state $t$ to $t$ or $0$ if $\pm g\in G(t)$, and otherwise to $2^{-1/2}t_g$ with $t_g$ the stabilizer state of $\langle g,\{h\in G(t):hg=gh\}\rangle$ (norm: $\frac12(1+\langle t|g|t\rangle)=\frac12$; the vector is fixed by that group, which has rank $n$). The final vector is fixed by every generator, so lies in $C$. Rephasing $s'$ gives $\mu\ge0$; for $\mu=0$ any $s'$ works. Note: the fact is in the Description and proof file of [[S42042]], not in its Statement; the card's `uses: [S42042]` should be read as "proof file of S42042, Lemma B" (the card's Description says so). Not a gap: Lemma B is short and correct, and I reproved it.

**Capture bound (Lemma 2), rechecked.** $(I-P_C)s=s-\mu s'$ has squared norm $1-\|P_Cs\|^2=1-\mu^2>0$. Then $r=(s-\mu s')/\sqrt{1-\mu^2}$ is a unit vector orthogonal to $C$ and $s=\mu s'+\sqrt{1-\mu^2}\,r$ with $s'\in C$, so $C+\mathrm{span}(s)=C\oplus\mathrm{span}(r)$. Capture is monotone under inclusion and additive on orthogonal sums, so for every subspace $W\subseteq C+\mathrm{span}(s)$ (proper or not) $\mathrm{cap}_W\le\mathrm{cap}_C+|\langle r|\psi\rangle|^2$, and $|\langle r|\psi\rangle|=|\langle s|\psi\rangle-\mu\langle s'|\psi\rangle|/\sqrt{1-\mu^2}\le(|\langle s|\psi\rangle|+\mu|\langle s'|\psi\rangle|)/\sqrt{1-\mu^2}$ by the triangle inequality. At $\mu=0$ it reads $\mathrm{cap}_C+f(s)$, which is exact for $W=C\oplus\mathrm{span}(s)$. There is no "$\mu$ close to 1" regime: $\mu^2\le\frac12$ by the remark above, so the denominator is at least $\frac12$.

Minor remarks (no change to the Statement needed): (i) the citation of [[S42042]] is to Lemma B of its proof file, not its Statement; (ii) the hypothesis $s\notin C$ could be noted as implying $D'\ge m+1$, hence $\mu^2\le\frac12$.

Verdict: Correct


### S42741

**Setup.** $\psi=T^{\otimes n}$, $f(s)=|\langle s|\psi\rangle|^2$, $\xi=1/F=4-2\sqrt2$, $\theta=12-8\sqrt2$, $\sqrt\theta=2\sqrt2-2$ (check: $(2\sqrt2-2)^2=12-8\sqrt2$). $\theta F^n=\frac12\xi^2F^n=\frac12F^{n-2}$ since $\xi^2=24-16\sqrt2$.

**$D$ is intrinsic and equals $D'$ of S42740.** For any spanning set $t_1,\dots,t_k$ of $W$, the signed intersection $\bigcap G(t_i)$ is exactly the set of signed Paulis $g$ with $gw=w$ for all $w\in W$ (a signed Pauli lies in $G(t)$ iff it fixes $t$). Since $a,b$ are non-parallel and a third state $s\notin\mathrm{span}(a,b)$, $(a,b,s)$ is a basis of $W$, so $G(a)\cap G(b)\cap G(s)=G(s_1)\cap G(s_2)\cap G(s_3)$ as signed groups, and with $C=C_{ab}$ (code of $G_{ab}=G(a)\cap G(b)$, rank $n-m$, dimension $2^m$) S42740 gives $\|P_Cs\|^2\in\{0,2^{-(D-m)}\}$. Also $m\ge1$ (distinct stabilizer states have distinct groups) and $m\le D$ (the group of $W$ lies in $G_{ab}$).

**Third states outside $C_{ab}$.** If $D>m$, every third state $s$ is outside $C_{ab}$: otherwise $W=\mathrm{span}(a,b,s)\subseteq C_{ab}$, so $G_{ab}$ fixes $W$, so $G_{ab}$ equals the group of $W$ and $D=m$. A third state exists: some $s_i\notin\mathrm{span}(a,b)$. In particular a *non-top* third state, when the hypothesis supplies one, is itself outside $C_{ab}$ and S42740 applies to it. If $D=m$ then $D\le5$ in every case of the Statement that uses the case, and [[S42041]] gives $\le\xi^5F^n<3F^n$.

**$\mu=0$.** Then $s\perp C_{ab}\supseteq\mathrm{span}(a,b)$, $W=\mathrm{span}(a,b)\oplus\mathrm{span}(s)$ orthogonally, and $\mathrm{cap}_W=\mathrm{cap}_{\mathrm{span}(a,b)}+f(s)<2F^n+F^n$ by Theorem 1.2 of the [[S41819]] proof file (`attacks/round66-exponent-push/19-exact-capture-S41812-and-seed-compression-routes.md`, line 114 to 117: strict $<2F^n$; I confirmed the theorem there states strictness) and $f\le F^n$. Correct, strict.

**$\mu>0$.** $\mu=2^{-(D-m)/2}$; S42740 with $\mathrm{cap}_C\le F^{n-m}=\xi^mF^n$ ([[S4550]] with $\ell=n-m$; matches its Statement) and $f(s'),f(s)\le F^n$ gives $\xi^m+\frac{(1+\mu)^2}{1-\mu^2}=\xi^m+\frac{1+\mu}{1-\mu}$; for non-top $s$, $f(s)\le\theta F^n$ gives $\xi^m+\frac{(\sqrt\theta+\mu)^2}{1-\mu^2}$. Both are increasing in $\mu$ on $[0,1)$, and $\mu$ decreases in $D$, so the smallest admissible $D$ is the worst case. Correct.

**Citation of the fidelity bound $f(s)\le\theta F^n$ for non-top $s$.** The [[S41819]] Statement says the largest and second-largest stabilizer fidelities are $F^n$ and $\frac12F^{n-2}$. Read literally (as values), this does not exclude a non-top state of fidelity exactly $F^n$; the needed form "every $s\notin\{|+\rangle,|{+i}\rangle\}^{\otimes n}$ has $f(s)\le\frac12F^{n-2}$" is Theorem 1.1 of the same proof file (line 33 and 56 onward, $n\ge2$; refereed twice with the card). So the citation should be to Theorem 1.1 of the proof file, as is already done for Theorem 1.2. $n=1$ is vacuous (no three independent states in $\mathbb C^2$). Minor fix.

**Exact arithmetic (all recomputed by hand).** $\xi^2=24-16\sqrt2\approx1.372583$, $\xi^3=160-112\sqrt2\approx1.608081$, $\xi^4=1088-768\sqrt2\approx1.883984$, $\xi^5=7424-5248\sqrt2\approx2.207225$, $\xi^6\approx2.585925<3$. The proof file's decimals for $\xi^3,\xi^4,\xi^5$ (1.608060, 1.884035, 2.207273) are off by up to $5\cdot10^{-5}$; this is cosmetic, since every case is either exact or has margin above $0.02$.

Case by case (at the worst admissible $D$):

- **(1) $m=1$.** $C_{ab}$ has dimension 2 and contains $a,b$, so $C_{ab}=\mathrm{span}(a,b)\subseteq W$. It is a one-qubit code and $a$ is a logical stabilizer state of it; the logical state $c$ that is unbiased to $a$ (group $G_{ab}$ plus a logical Pauli anticommuting with $a$'s logical one) is an $n$-qubit stabilizer state in $W$ with $|\langle a|c\rangle|^2=\frac12$. That is exactly hypothesis (a) of [[S42042]], whose Statement gives $<3F^n$. Correct.
- **(1) $m=2$.** $D\le6$: [[S42041]], $\xi^6<3$. $D\ge7$: $\mu=2^{-5/2}=\sqrt2/8$, $\frac{1+\mu}{1-\mu}=\frac{(8+\sqrt2)^2}{62}=\frac{33+8\sqrt2}{31}$; $\xi^2+$ this $=\frac{777-488\sqrt2}{31}$. $<3\iff684<488\sqrt2\iff467856<2\cdot238144=476288$. True ($\approx2.8021$).
- **(2) $m=3$, $D\notin\{7,8\}$.** $3\le D\le6$: [[S42041]]. $D\ge9$: $\mu=\frac18$, $\frac{1+\mu}{1-\mu}=\frac97$; $\xi^3+\frac97<3\iff1120-784\sqrt2+9<21\iff1108<784\sqrt2\iff1227664<2\cdot614656=1229312$. True ($\approx2.8938$).
- **(3) $m=3$, some third state non-top, any $D$.** $D\notin\{7,8\}$ is case (2) (the non-top hypothesis is not needed there), so the Statement, which puts no restriction on $D$ in (3), is fully covered, including $D\le6$ and $D\ge9$. $D=7$: $\mu=\frac14$, $s$ the non-top third state (outside $C_{ab}$ as shown): $\frac{16}{15}(2\sqrt2-\frac74)^2=\frac{16}{15}(\frac{177}{16}-7\sqrt2)=\frac{177-112\sqrt2}{15}$; total $\frac{2577-1792\sqrt2}{15}$; $<3\iff2532<1792\sqrt2\iff6411024<2\cdot3211264=6422528$. True ($\approx2.8486$). $D=8$: $\mu=\sqrt2/8$, $\sqrt\theta+\mu=\frac{17\sqrt2}8-2$, square $\frac{417}{32}-\frac{17\sqrt2}2$, times $\frac{32}{31}$: $\frac{417-272\sqrt2}{31}$; total $\frac{5377-3744\sqrt2}{31}$; $<3\iff5284<3744\sqrt2\iff27920656<2\cdot14017536=28035072$. True ($\approx2.6511$; the proof file gives only decimals here, I supply the exact check).
- **(4) $m=4$, $D\ge13$, any third state.** $\mu=2^{-9/2}=\sqrt2/32$, $\frac{1+\mu}{1-\mu}=\frac{513+32\sqrt2}{511}$; $<3\iff554948<392416\sqrt2\iff1109896<784832\sqrt2$; $1109896^2=1231869130816<1231922536448=2\cdot784832^2$. True ($\approx2.97646$).
- **(4) $m=4$, $D\ge9$, non-top third state.** $\mu=\sqrt2/8$, term $\frac{417-272\sqrt2}{31}$ as above; total $\frac{34145-24080\sqrt2}{31}$; $<3\iff34052<24080\sqrt2\iff1159538704<2\cdot579846400=1159692800$. True ($\approx2.9270$).
- **(5) $m=5$, $D\ge14$, non-top third state.** $\mu=\sqrt2/32$, $\sqrt\theta+\mu=\frac{65\sqrt2}{32}-2$, square $\frac{6273}{512}-\frac{65\sqrt2}8$, times $\frac{512}{511}$: $\frac{6273-4160\sqrt2}{511}$; total $<3\iff3798404<2685888\sqrt2$; $3798404^2=14427872947216<14427988697088=2\cdot2685888^2$. True ($\approx2.97018$; exact check supplied here, the file has decimals only).

All five cases are proved, $\mu=0$ is strict, and every case with $D=m$ or $D\le6$ falls to [[S42041]]. The Statement's case list is a disjunction of hypotheses on the chosen pair $(a,b)$, and each is used with that same pair, so nothing depends on choosing a "closest" pair.

Minor fixes: (i) cite Theorem 1.1 of the [[S41819]] proof file for $f(s)\le\theta F^n$ on non-top $s$ (the card Statement gives only the two top values); (ii) the Statement writes $m=n-\mathrm{rank}(G(a)\cap G(b))$ without the word "signed"; the proof needs the signed intersection (e.g. $a=|0\rangle|u\rangle$, $b=|1\rangle|u\rangle$ have unsigned common rank $n$), so add "(signed intersection)" as for $D$; (iii) correct the decimals of $\xi^3,\xi^4,\xi^5$ in the proof file (1.608081, 1.883984, 2.207225).

Verdict: Correct with minor fixes (i) citation of S41819 Theorem 1.1 for the non-top fidelity bound; (ii) say "signed" in the definition of $m$; (iii) decimals of $\xi^3,\xi^4,\xi^5$ in the proof file.


### S42742

Statement judged: $W=\mathrm{span}(s_1,s_2,s_3)$, $\tau\le2$ of the $s_i$ top, $p=\sum_{i<j}|\langle s_i|s_j\rangle|^2\le\frac{(3-\tau)^2}{12}(1-\theta)^2$ imply $\mathrm{cap}_W\le3F^n$.

**Gram formula.** With $G_{ij}=\langle s_i|s_j\rangle$ positive definite and $u_i=\langle s_i|\psi\rangle$, $P_W\psi=\sum_jc_js_j$ with $Gc=u$, so $\mathrm{cap}_W=u^*G^{-1}u\le\|u\|^2/\lambda_{\min}(G)$. Correct.

**Eigenvalue bound.** $E=G-I$ is Hermitian with zero diagonal, $\mathrm{tr}E=0$ and $\|E\|_F^2=\sum_{i\ne j}|G_{ij}|^2=2p$. Its real eigenvalues $e_1,e_2,e_3$ satisfy $\sum e_i=0$, $\sum e_i^2=2p$. If $|e_1|=L$ is the largest modulus, $e_2^2+e_3^2\ge\frac12(e_2+e_3)^2=\frac12L^2$, so $\frac32L^2\le2p$, $L\le2\sqrt{p/3}$, and $\lambda_{\min}(G)=1+\min e_i\ge1-2\sqrt{p/3}$. Correct; it is sharp for $e=(-L,L/2,L/2)$.

**The regimes $p\ge3/4$ and $\tau=3$.** $\tau=3$ is excluded by the hypothesis $\tau\le2$ (three top states are [[S41670]]'s case, not claimed here). Under the hypothesis, $p\le\frac34(1-\theta)^2<\frac34$ since $0<1-\theta=8\sqrt2-11<1$, so $1-2\sqrt{p/3}>0$: $G$ is positive definite, the $s_i$ are automatically linearly independent, and the division is legitimate. The Statement does not assume independence and does not need to.

**Fidelity sum.** Top states have $f=F^n$; non-top states have $f\le\frac12F^{n-2}=\theta F^n$ ($n\ge2$; $n=1$ is vacuous here since the hypothesis forces independence). As for S42741, this is Theorem 1.1 of the [[S41819]] proof file; the card's Statement only gives the two largest fidelity values, so the citation should name Theorem 1.1. So $\|u\|^2\le(\tau+(3-\tau)\theta)F^n$.

**Final inequality.** $\frac{\tau+(3-\tau)\theta}{1-2\sqrt{p/3}}\le3\iff\tau+(3-\tau)\theta\le3-6\sqrt{p/3}\iff6\sqrt{p/3}\le(3-\tau)(1-\theta)\iff\frac{4p}3\le\frac{(3-\tau)^2(1-\theta)^2}9\iff p\le\frac{(3-\tau)^2}{12}(1-\theta)^2$ (both sides nonnegative, $1-\theta>0$). Matches the Statement exactly, with equality allowed, so $\le3F^n$ (not strict) is the right conclusion.

**Constants and Description examples.** $(1-\theta)^2=(8\sqrt2-11)^2=249-176\sqrt2\approx0.098413$ (the proof file's $0.098409$ is a slip in the fifth decimal). Thresholds: $\tau=0$: $0.073810$; $\tau=1$: $0.032804$; $\tau=2$: $0.008201$. Examples: $3\cdot2^{-6}=0.046875$, $3\cdot2^{-7}=0.023438$, $3\cdot2^{-9}=0.005859$, each below its threshold, using $|\langle s_i|s_j\rangle|^2\in\{0,2^{-m_{ij}}\}$. Correct.

Minor fixes: (i) cite Theorem 1.1 of the S41819 proof file for the non-top fidelity bound; (ii) decimal of $(1-\theta)^2$ in the proof file ($0.098413$).

Verdict: Correct with minor fixes (i) citation of S41819 Theorem 1.1 for $f\le\theta F^n$ on non-top states; (ii) decimal $0.098413$ for $(1-\theta)^2$ in the proof file.
