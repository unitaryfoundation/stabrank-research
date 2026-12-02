# Claim: SA_T (S41673) for every two-dimensional stabilizer span

Agent D, 2026-12-02 (run 9). Card ids reserved: S42740 to S42779.

## Card and link to the goals

S41673 (question SA_T, priority normal, live): is $\mathrm{cap}_W(T^{\otimes n})\le F^n\dim W$
for every stabilizer span $W$? It has two refereed one-hop chains: S41671 to S41800 and S41812
to S41810.

## Why this card, and what is new

The earlier attempts proved SA_T for product spans with restricted letter sets (S42043) and
for block-product spans over certified letters (S42045), and found that four top letters plus
one more two-qubit letter cannot be certified locally (S42046). Their adversary searches over
entangled spans found no violation. No attempt treats arbitrary *entangled* spans of small
dimension. The plan is to settle dimension 2 completely, for every $n$ and every pair of
stabilizer states, and then see whether the method reaches dimension 3.

## Method

1. For $W=\mathrm{span}(a,b)$ with $g=\langle a|b\rangle$, $\alpha=\langle a|T^{\otimes n}\rangle$,
   $\beta=\langle b|T^{\otimes n}\rangle$: $\mathrm{cap}_W\le2F^n$ is the $2\times2$ condition
   $2F^nG-uu^*\succeq0$, i.e. $(2F^n-|\alpha|^2)(2F^n-|\beta|^2)\ge|2F^ng-\alpha\bar\beta|^2$.
2. If $|g|^2=1/2$, then $W$ is a stabilizer code space with an orthonormal stabilizer basis and
   the bound is immediate. In general, use a Clifford normal form for pairs of stabilizer
   states and the Pauli expansion of $(|T\rangle\langle T|)^{\otimes n}$ to control
   $\alpha\bar\beta$ against $g$.
3. Exact computer check at small $n$, over all pairs of states with large fidelity, as a
   control and as a fallback computation card.

## Log

- 2026-12-02: claim opened (PR 77).
- 2026-12-02: the dimension-2 case is already S41819 (refereed twice, round 66 line 19), which
  also settles every span at $n\le6$; I missed it when choosing (I searched the attempts on
  S41673, not the cards that cite it). The notes `README.md#01-dim-two` re-derive S41819 and add
  nothing new. Pivot within this claim to dimension 3, the first open case ($n\ge7$).
- 2026-12-02: `README.md#02-dim-three` proves dimension 3 for a delimited family and states the
  remainder. Carded as S42740 (code plus one stabilizer state), S42741 (spans with a pair at
  distance $m\le2$, and delimited cases at $m=3,4,5$) and S42742 (nearly orthogonal triples,
  Gram bound). `pairs_check.py` (never run, duplicates S41819's certificates) removed. Fresh
  referee report: `referees.md#03-referee-s42740-s42742`.

# 01-dim-two

## S41673, the case $\dim W=2$

Status: **already proved and double-refereed in the ledger** as [[S41819]] (round 66, `attacks/round66-exponent-push/19-exact-capture-S41812-and-seed-compression-routes.md`, Theorems 1.1 and 1.2). This note re-checks that proof line by line (it holds), relates it to the phase-alignment route of the brief (not needed), and specifies an independent exact check `pairs_check.py` for $n=2,\dots,5$. No new card is proposed; the History line of [[S41673]] already records the settlement.

### Setup

$\omega=e^{i\pi/4}$, $|T\rangle=(|0\rangle+\omega|1\rangle)/\sqrt2$, $\psi=|T\rangle^{\otimes n}$, $\rho=2^{-1/2}$, $F=\cos^2(\pi/8)=(1+\rho)/2$, $\theta=1/(2F^2)=12-8\sqrt2\approx0.6863$. "Top" states: the $2^n$ products $\{|+\rangle,|{+i}\rangle\}^{\otimes n}$, of fidelity $F^n$. For stabilizer states $a\ne b$ write $g=\langle a|b\rangle$, $\alpha=\langle a|\psi\rangle$, $\beta=\langle b|\psi\rangle$; if $g\ne0$ then $|g|=2^{-d/2}$ with $d=n-\mathrm{rank}(G(a)\cap G(b))\ge1$.

For $W=\mathrm{span}(a,b)$, with Gram matrix $G=\begin{pmatrix}1&g\\ \bar g&1\end{pmatrix}$ and $u=(\alpha,\beta)^T$,
$$\mathrm{cap}_W(\psi)=u^*G^{-1}u=\frac{|\alpha|^2+|\beta|^2-2\,\mathrm{Re}(\bar\alpha g\beta)}{1-|g|^2}.$$

### Reduction (steps 1 and 2 of the brief, checked)

Step 1. Since $G\succ0$, $u^*G^{-1}u\le c$ iff $cG-uu^*\succeq0$ (Schur complement). For $c=2F^n$ the diagonal entries $2F^n-|\alpha|^2$, $2F^n-|\beta|^2$ are positive (Bravyi et al.: $|\alpha|^2\le F^n$), so the condition is the determinant one: $(2F^n-|\alpha|^2)(2F^n-|\beta|^2)\ge|2F^ng-\alpha\bar\beta|^2$. Correct.

- $g=0$: $\mathrm{cap}=|\alpha|^2+|\beta|^2\le2F^n$.
- $d=1$: $G(a)\cap G(b)$ has rank $n-1$, its code space $\mathcal C_0$ has dimension 2 and contains $a,b$, so $W=\mathcal C_0$; adding $\pm P$ for any $P\in G(a)\setminus G_0$ gives an orthonormal stabilizer basis, and the capture is a sum of two fidelities, $\le2F^n$. Correct.

Step 2 (normal form). Choose generators of $G(a)$ extending generators of $G_0=G(a)\cap G(b)$; a Clifford $C$ maps them to $Z_{j+1},\dots,Z_n$ (for $G_0$) and $Z_1,\dots,Z_j$, signs fixed by Paulis. Then $C^\dagger a=|0^n\rangle$ and $C^\dagger b=|\tilde b\rangle|0^{n-j}\rangle$ with $|\langle0^j|\tilde b\rangle|=2^{-j/2}$, so $\tilde b$ has full support with phases $i^{l(x)}(-1)^{q(x)}$; the diagonal Cliffords $S,Z,CZ$ realise every such phase and fix $|0^j\rangle$, so $b\propto C|{+}^j0^{n-j}\rangle$. (CNOTs are not needed.) With $p,s$ as in the brief the condition reads $(2-|p|^2)(2-|s|^2)\ge|2^{1-j/2}-p\bar s|^2$. Correct.

Threshold used by the script. Violation needs, with ratios $P=|\alpha|^2/F^n\ge Q=|\beta|^2/F^n$ and $t=|g|\le1/2$ ($d\ge2$),
$$P+Q+2t\sqrt{PQ}>2-2t^2 .$$
If $P\le1/2$ the left side is at most $1+t\le2-2t^2$ (as $(2t-1)(t+1)\le0$), so $P>1/2$. With $P\le1$: $(\sqrt Q+t)^2>1-t^2$, i.e. $\sqrt Q>\sqrt{1-t^2}-t\ge(\sqrt3-1)/2$, so $Q>1-\sqrt3/2\approx0.13397$. Hence only pairs with one ratio $>1/2$ and the other $>1-\sqrt3/2$ need to be examined.

### Main lemma and proof

The brief's crux (a phase-alignment lemma for two high-fidelity states) is not needed. The proof of [[S41819]] replaces it by a fidelity gap plus averaging over code states. I re-derived every step; summary with the checks I did.

**Lemma A (Theorem 1.1 of file 19, the gap).** For $n\ge2$ every non-top stabilizer state has $|\langle s|\psi\rangle|^2\le\theta F^n=\tfrac12F^{n-2}$, with equality exactly on $n(n-1)2^{n-2}$ states ($\frac{|00\rangle+i|11\rangle}{\sqrt2}$ or $\frac{|01\rangle+|10\rangle}{\sqrt2}$ on two qubits, top letters elsewhere).

Checks. (i) $f(s)=2^{-n}\sum_{\epsilon P\in G(s),\,P\in\{I,X,Y\}^n}\epsilon\rho^{|P|}$ from $|T\rangle\langle T|=\frac12(I+\rho X+\rho Y)$. (ii) No mixed qubit: the $Z$-free part is a subgroup $\bar S$ of $A=\langle P_1,\dots,P_n\rangle\cong\mathbb F_2^n$ of codimension $c$; Poisson summation gives $f\le2^{-c}F^n\sum_{y\in\bar S^\perp}\kappa^{|y|}\le(2F)^{-c}F^n$ with $\kappa=(1-\rho)/(1+\rho)$, and $1/(2F)\approx0.586<\theta$; $c=0$ gives products of $\{|\pm\rangle,|\pm i\rangle\}$. (iii) Qubit 1 mixed: the cosets $G_I,G_X,G_Y,G_Z$ (size $2^{n-2}$ each) give four $(n-1)$-qubit states with $f(s_X)=a+b$, $f(s_X')=a-b$, $f(s_Y)=a+c$, $f(s_Y')=a-c$ and $f(s)=\frac12(a+\rho b+\rho c)=\frac{1+2\rho}8(f_X+f_Y)-\frac{2\rho-1}8(f_X'+f_Y')$ (I re-expanded $a=\frac14\sum$, $b,c$ as half differences). If $s_X$ or $s_Y$ is non-top, induction gives $f\le\frac{1+\theta}{2\sqrt2}F^n<\theta F^n$ ($2025<2048$). If both are top, $|H_X\cap H_Y|=2^{n-2}$ forces exactly one differing letter $j_0$, $f_X'=f_Y'=(1-F)F^{n-2}$, and $f(s)=\big[\frac{4+3\sqrt2}{16}-\frac{3\sqrt2-4}{16}\big]F^{n-2}=\frac12F^{n-2}$ (recomputed). Base $n=1$: non-top fidelities $\frac12,1-F$ are $<\theta F$. Correct.

**Theorem B (Theorem 1.2 of file 19).** For every $n\ge1$ and every pair of distinct stabilizer states, $\mathrm{cap}_{\mathrm{span}(a,b)}(\psi)\le\max\big(\frac2{1+2^{-n/2}},\frac{121}4-20\sqrt2\big)F^n<2F^n$.

Cases, each checked.

- $g=0$ or $d=1$: sum of two orthogonal fidelities, not both top (two top states are never orthogonal), so $\le(1+\theta)F^n$.
- $d\ge2$, $a$ top, WLOG $a=|+\rangle^{\otimes n}$ (the symmetry $C=(X+Y)/\sqrt2$ per qubit fixes $|T\rangle$ and swaps $|+\rangle,|{+i}\rangle$ up to phase). After $H^{\otimes n}$: $a\mapsto|0^n\rangle$, $\psi\mapsto e^{in\pi/8}F^{n/2}\sum_x(-ir)^{|x|}|x\rangle$ with $r=\tan(\pi/8)$, $1+r=\sqrt2$, and $Hb$ is uniform on a $d$-dimensional *linear* space $V$. Pivot coordinates give $\sum_{x\in V\setminus0}r^{|x|}\le(1+r)^d-1=2^{d/2}-1$, so $\mathrm{cap}\le F^n\big(1+\frac{(2^{d/2}-1)^2}{2^d-1}\big)=\frac{2F^n}{1+2^{-d/2}}$. Sharp: $\{|+\rangle^{\otimes n},|{+i}\rangle^{\otimes d}|+\rangle^{\otimes n-d}\}$.
- $d\ge4$, neither top: $\mathrm{cap}\le\frac{2\theta(1+2^{-d/2})}{1-2^{-d}}F^n=\frac{2\theta}{1-2^{-d/2}}F^n\le\frac{8\theta}3F^n\approx1.830F^n$.
- $d=2$, $a$ non-top: normal form $a=|00\rangle$, $b=|{+}{+}\rangle$ (times $|0^{n-2}\rangle$ after a Clifford). The unit vector $e\perp a$ in $W$ is $\frac1{\sqrt3}(|01\rangle+|10\rangle+|11\rangle)$, and with $a_1,a_2,a_3$ the three two-term states on $\{01,10,11\}$: $\sum_j|a_j\rangle\langle a_j|=\frac12(I+J)=\frac12(I-|e\rangle\langle e|)+2|e\rangle\langle e|$, so $P_W\preceq|a\rangle\langle a|+\frac12\sum_j|a_j\rangle\langle a_j|$. At most one $a_j$ top: $\mathrm{cap}\le(\frac12+2\theta)F^n\approx1.873F^n$. Two $a_j$ top: they differ in two letters, so $\mathcal C_0=\mathbb C^4\otimes|u\rangle$ with $u$ top, and $\mathrm{cap}\le F^{n-2}=2\theta F^n$.
- $d=3$, $a$ non-top: same with $a=|000\rangle$, $b=|{+}{+}{+}\rangle$ and the seven affine-plane states $h_a=\frac12\sum_{a\cdot x=1}|x\rangle$: $\sum_a|h_a\rangle\langle h_a|=\frac12(I_7+J_7)\succeq4|e\rangle\langle e|$. At most one top: $\le(\frac14+\frac52\theta)F^n=(\frac{121}4-20\sqrt2)F^n\approx1.9657F^n$ ($12769<12800$). Two top (pairwise overlap $\frac12$): $\mathcal C_0=\mathbb C^4\otimes\mathcal C_0'$ with $\mathcal C_0'=\mathrm{span}(|+\rangle^{\otimes n-2},Z^v|+\rangle^{\otimes n-2})$, capture $\le F^{n-2}+(1-F)F^{n-3}=F^{n-3}<2F^n$ ($F^3>\frac12$).

The case list is exhaustive ($g=0$; $d=1$; $d\ge2$ with a top state; $d\ge4$; $d=2$; $d=3$), and only one non-top member is used in the $d=2,3$ cases. Verdict: the proof is correct; the 2-dimensional case of [[S41673]] holds for all $n$, strictly.

What replaces the alignment lemma: for $d\ge4$ the gap $\theta<3/4$ beats the worst phase; for $d\le3$ the orthogonal complement of $a$ in $W$ is dominated by an average of stabilizer projectors inside the code $\mathcal C_0$, and at most one of these can be top unless $\mathcal C_0$ is itself a product code around top letters. The anti-aligned worst case of the brief therefore never needs to be controlled directly.

### Small cases by hand

- $n\le4$: $2F^4=\frac{(2+\sqrt2)^4}{128}=\frac{68+48\sqrt2}{128}\approx1.061>1$, trivial. First nontrivial $n$ is $5$ ($2F^5\approx0.906$).
- Top pair at distance $d$: $g=\langle+|{+i}\rangle^d$, $|g|=2^{-d/2}$; the second case of Theorem B is an equality, $\mathrm{cap}/(2F^n)=1/(1+2^{-d/2})$, maximal at $d=n$: $n=5$ gives $1/(1+2^{-5/2})=8/(8+\sqrt2)\approx0.84978$, the value found by the round-66 exhaustive sweep (file 19, after Corollary 1.3).
- $n=2$, $a=\frac{|00\rangle+i|11\rangle}{\sqrt2}$ (ratio $\theta$) with $b=|{+}{+}\rangle$: $|g|=\frac12$, $\alpha=\frac1{\sqrt2}$ up to phase; here $b$ is top, so case 2 applies: ratio $\le\frac1{1+1/2}=\frac23$.
- The anti-aligned pair $\{|-\rangle,|{-i}\rangle\}$ on one qubit spans everything; tensoring with top letters gives $W=\mathbb C^2\otimes|u\rangle$, capture $F^{n-1}$, ratio $\frac1{2F}\approx0.586$: anti-alignment does occur but only on low-fidelity states.

### Script

`pairs_check.py` (numpy only, plus `fractions`/`decimal` for the exact recheck; not run by me). For $n=2,\dots,5$:

1. Enumerates every stabilizer state once: affine subspace $c+\mathrm{rowspace}(R)$ with $R$ in reduced row echelon form and $c$ zero on the pivot columns, amplitudes $2^{-k/2}i^{E(u)}$ with $E(u)=l\cdot u+2(d\cdot u+\sum_{i<j}Q_{ij}u_iu_j)\bmod4$. Asserts the count $2^n\prod_{k=1}^n(2^k+1)$ ($6,60,1080,36720,2423520$) and that the kept exponent vectors are distinct.
2. Computes all fidelity ratios $|\langle s|\psi\rangle|^2/F^n$ in floats; prints the maximum and its multiplicity (expected $1$, $2^n$ states), and the largest ratio below $1$ with multiplicity (expected $\theta\approx0.686292$, $n(n-1)2^{n-2}$ states for $n\ge2$): an independent check of Lemma A.
3. Keeps $B=\{$ratio $>1-\sqrt3/2-10^{-9}\}$ and $A=\{$ratio $>\frac12-10^{-9}\}$ (justified in Reduction), computes $\mathrm{cap}/(2F^n)$ for all pairs in $A\times B$ with $|g|^2<3/4$ by blocked matrix products, and keeps the top 10 unordered pairs overall and the top 10 with neither state top.
4. Rechecks each listed pair exactly in $\mathbb Q(\sqrt2)$: numerators of $\alpha,\beta,g$ are exact elements of $\mathbb Z[\omega]$ (4 integer coefficients), so $D=|\alpha|^2+|\beta|^2-2\mathrm{Re}(\bar\alpha g\beta)-2F^n(1-|g|^2)$ is an exact $r+s\sqrt2$ with rational $r,s$; it prints the sign of $D$ (violation iff $D>0$) and the ratio to 30 digits.

Expected output: no pair with $D>0$. The overall maximum is at least $1/(1+2^{-n/2})$ (antipodal top pair: $0.6667, 0.7388, 0.8, 0.84978$ for $n=2,\dots,5$) and at least $\theta\approx0.6863$ (the orthogonal pair $\frac{|00\rangle+i|11\rangle}{\sqrt2},\frac{|01\rangle+|10\rangle}{\sqrt2}$ times top letters), so at $n=2$ it is at least $\theta>2/3$. Round 66 reports exactly $0.84978$ at $n=5$, with $0.74394$ the best pair not made of two top states. The script decides the rest. Pairs outside $A\times B$ with $d\ge2$ have ratio at most $\frac1{2(1-t)}\le1$, and pairs with $g=0$ or $d=1$ at most $\frac{1+\theta}2$; the script states this and does not list them. Budget: the largest table is $2^{20}\times32$ int8 (32 MB); the pair stage is $|A|\cdot|B|$ inner products of length 32 in blocks of at most $5\cdot10^6$ entries.

### Script

Note: the "neither state top" list is taken over $A\times B$ only, so it is the best non-top pair among pairs that could matter, not over all pairs.

### Conclusion

**Proved (already in the ledger).** The case $\dim W=2$ of [[S41673]] is [[S41819]] item 1, refereed twice; I re-checked the proof and found no gap. Exact statement as carded:

> For every $n\ge1$ and every 2-dimensional subspace $W=\mathrm{span}(\sigma_1,\sigma_2)$ spanned by two stabilizer states, $\mathrm{cap}_W(|T\rangle^{\otimes n})\le\max\big(\frac2{1+2^{-n/2}},\frac{121}4-20\sqrt2\big)F^n<2F^n$.

No new card is needed. If the coordinator wants the sharp piece separately, the candidate is a lemma whose proof is already in file 19 (Theorem 1.2, case $d\ge2$ with a top state):

> Let $a\in\{|+\rangle,|{+i}\rangle\}^{\otimes n}$ and let $b$ be a stabilizer state with $|\langle a|b\rangle|=2^{-d/2}$, $d\ge1$. Then $\mathrm{cap}_{\mathrm{span}(a,b)}(|T\rangle^{\otimes n})\le\frac{2F^n}{1+2^{-d/2}}$, with equality for $b=|{+i}\rangle^{\otimes d}\otimes|+\rangle^{\otimes n-d}$ when $a=|+\rangle^{\otimes n}$.

Open beyond the brief: whether $\max_{\dim W=2}\mathrm{cap}_W=2F^n/(1+2^{-n/2})$ for every $n\ge5$, i.e. whether non-top pairs always stay below the antipodal top pair (true at $n=5$ by the round-66 sweep; the proof's non-top bounds, up to $1.9657F^n$, are not sharp). `pairs_check.py` prints the data for $n\le5$. Not relevant to [[S41673]], whose 2-dimensional case is closed; the open case of [[S41673]] stays at dimension 3 ([[S42042]]).

Attempts line (for the coordinator; the 2-dimensional case is a sub-case, the card stays open):
`- 2026-12-02 attacks/auto-S41673-dim-two-spans/README.md#01-dim-two **partial**: re-verified the dim-2 proof of [[S41819]] step by step (gap theta=12-8sqrt2, top-pair bound 2F^n/(1+2^{-d/2}), code-state averaging for d=2,3); no new result; independent exact pair check pairs_check.py for n<=5 written, not yet run.`

# 02-dim-three

## S41673, the case $\dim W=3$

Status: **(b)**. Proved: every 3-dimensional stabilizer span that contains two stabilizer states at "distance" $m\le2$, and several delimited families at distance $3,4,5$ and in the far regime (Theorem 3 below). Open: a precisely described remainder (Section 5). No counterexample.

### 1. Setup and cards used

$\psi=|T\rangle^{\otimes n}$, $F=\cos^2(\pi/8)$, $\xi=1/F=4-2\sqrt2$, $\theta=12-8\sqrt2\approx0.68629$, $\sqrt\theta=2\sqrt2-2$. $f(s)=|\langle s|\psi\rangle|^2$. Top states: $\{|+\rangle,|{+i}\rangle\}^{\otimes n}$. For stabilizer states $a,b$ (not parallel) let $G_{ab}=G(a)\cap G(b)$ (signed intersection) and
$$m_{ab}=n-\mathrm{rank}\,G_{ab}\ \ (\ge1);\qquad |\langle a|b\rangle|^2\in\{0,2^{-m_{ab}}\}.$$
$C_{ab}$ is the code of $G_{ab}$, of dimension $2^{m_{ab}}$; it contains $a,b$. For $W=\mathrm{span}(s_1,s_2,s_3)$, $D=D(W)=n-\mathrm{rank}(G(s_1)\cap G(s_2)\cap G(s_3))$; $2^D$ is the dimension of the smallest stabilizer code containing $W$, so $D$ does not depend on the spanning triple. $m(W)$ = the least $m_{ab}$ over non-parallel stabilizer states $a,b\in W$.

Cards used (Statements read in this tree):

- [[S41819]] (refereed): $F_1(n)=F^n$, $F_2(n)=\frac12F^{n-2}=\theta F^n$, and $f(s)\le\theta F^n$ for every non-top $s$ (Theorem 1.1 of its proof file); every 2-dimensional span captures $\le2F^n$ (strictly less: Theorem 1.2 of its proof file).
- [[S42040]] (deprecated as a duplicate of [[S4550]] at $T$, same bound): a code of dimension $2^m$ captures at most $F^{n-m}=\xi^mF^n$.
- [[S42041]] (refereed): $\mathrm{cap}_W\le\xi^{D}F^n$; settles $\dim W=3$ when $D\le6$ ($\xi^6\approx2.586$).
- [[S42042]] (refereed): settles $\dim W=3$ when $W$ contains $a,b$ with $|\langle a|b\rangle|^2=\frac12$, or $D\le6$. Its proof file (`attacks/auto-S41673-three-dim-spans/01-three-dim.md`, Lemma B) proves: $P_Cs=\mu s'$ with $s'$ a stabilizer state of the code $C$.
- [[S41670]] (refereed): any $R$ top states capture at most $\min(1,RF^n)$.
- I could not open S42043 to S42046: their file names are not in this tree's generated indexes and I have no directory listing (no shell). Nothing below depends on them.

### 2. Tools (proved here or cited)

**Lemma 1 (projection size).** Let $C$ be the code of a signed group $G_C$ of rank $n-m$, $s$ a stabilizer state, and $2^{D'}$ the dimension of the code of $G_C\cap G(s)$. Then $\|P_Cs\|^2\in\{0,\ 2^{-(D'-m)}\}$.

Proof. $\|P_Cs\|^2=2^{-(n-m)}\sum_{g\in G_C}\langle s|g|s\rangle$, and $\langle s|g|s\rangle=\epsilon$ if $\epsilon g\in G(s)$ ($\epsilon=\pm1$), else $0$. The $g$ with $\pm g\in G(s)$ form a subgroup $H\le G_C$ and $g\mapsto\epsilon(g)$ is a character of $H$. If it is nontrivial the sum is $0$. Otherwise $H=G_C\cap G(s)$ (signed), of order $2^{n-D'}$, and the value is $2^{(n-D')-(n-m)}$. $\square$

**Lemma 2 (code plus one).** Let $C$ be a stabilizer code of dimension $2^m$, $s\notin C$ a stabilizer state, $P_Cs=\mu s'$ as in Lemma B of [[S42042]]'s proof, $\mu\ge0$ after a phase. If $W\subseteq C+\mathrm{span}(s)$ then
$$\mathrm{cap}_W\le\mathrm{cap}_C+\frac{(\sqrt{f(s)}+\mu\sqrt{f(s')})^2}{1-\mu^2}\le\Big(\xi^m+\frac{(\sqrt{f(s)/F^n}+\mu\sqrt{f(s')/F^n})^2}{1-\mu^2}\Big)F^n .$$

Proof. $r=(s-\mu s')/\sqrt{1-\mu^2}$ is a unit vector orthogonal to $C$ ($s-\mu s'=(I-P_C)s$), and $s\in\mathrm{span}(s',r)$, so $W\subseteq C\oplus\mathrm{span}(r)$ and $\mathrm{cap}_W\le\mathrm{cap}_C+|\langle r|\psi\rangle|^2$. Then $|\langle r|\psi\rangle|\le(\sqrt{f(s)}+\mu\sqrt{f(s')})/\sqrt{1-\mu^2}$, and $\mathrm{cap}_C\le\xi^mF^n$ by [[S42040]]/[[S4550]]. $\square$

Application to $\dim W=3$: take non-parallel $a,b\in W$ with $m=m_{ab}$, $C=C_{ab}$, and $s\in W$ any stabilizer state outside $C_{ab}$ (if there is none, $W\subseteq C_{ab}$ and $D\le m$). Then $W=\mathrm{span}(a,b,s)$, $G_{ab}\cap G(s)$ is the group of $W$'s smallest code, so by Lemma 1
$$\mu^2\in\{0,\ 2^{-(D-m)}\}.$$
If $\mu=0$, $W=\mathrm{span}(a,b)\oplus\mathrm{span}(s)$ orthogonally and $\mathrm{cap}_W<2F^n+F^n$ ([[S41819]], Theorem 1.2 of its proof). Otherwise, with $f\le F^n$ and, for non-top $s$, $f(s)\le\theta F^n$:
$$\frac{\mathrm{cap}_W}{F^n}\le\xi^m+\frac{1+\mu}{1-\mu}\quad\text{(any }s),\qquad \frac{\mathrm{cap}_W}{F^n}\le\xi^m+\frac{(\sqrt\theta+\mu)^2}{1-\mu^2}\quad(s\text{ non-top}).\tag{L2}$$

**Lemma 3 (far triples, Gram).** If $s_1,s_2,s_3$ span $W$, $p=\sum_{i<j}|\langle s_i|s_j\rangle|^2$ and $\tau$ of them are top, then $\mathrm{cap}_W\le\frac{\tau+(3-\tau)\theta}{1-2\sqrt{p/3}}F^n$ (when $p<3/4$).

Proof. $\mathrm{cap}_W=u^*G^{-1}u\le\|u\|^2/\lambda_{\min}(G)$ with $u_i=\langle s_i|\psi\rangle$. $G=I+E$, $E$ Hermitian with zero diagonal and $\|E\|_F^2=2p$. Its eigenvalues sum to $0$, so if $L$ is the largest modulus the other two have squares summing to at least $L^2/2$: $\frac32L^2\le2p$, $L\le2\sqrt{p/3}$. And $\|u\|^2\le(\tau+(3-\tau)\theta)F^n$ by [[S41819]]. $\square$

### 3. Case split

Two facts organise the cases.

- $m_{ab}\le D$ for every pair in $W$ (as $G(W)\subseteq G_{ab}$), and at each vertex $D\le m_{ab}+m_{ac}$ for a spanning triple: $\mathrm{rank}(G_{ab}\cap G_{ac})\ge(n-m_{ab})+(n-m_{ac})-n$ inside $G(a)$, and $G_{ab}\cap G_{ac}=G(W)$.
- If $a,b\in W$ and $D>m_{ab}$, every stabilizer state $s\in W\setminus\mathrm{span}(a,b)$ lies outside $C_{ab}$ (else $W\subseteq C_{ab}$ and $D\le m_{ab}$), so (L2) applies to it with $\mu^2\le2^{-(D-m_{ab})}$.

(L2) is good when some pair is close ($m$ small, $\xi^m$ small) and $D$ is large; Lemma 3 is good when all pairs are far. The danger zone is in between, $m\in\{3,4,5\}$ with $D$ moderate, and spans with top states.

### 4. Proved sub-cases

**Theorem 3.** Let $W$ be spanned by three linearly independent stabilizer states, $D=D(W)$, and $a,b\in W$ non-parallel stabilizer states with $m=m_{ab}$. Call $s$ a *third state* if it is a stabilizer state in $W\setminus\mathrm{span}(a,b)$ (one exists). Then $\mathrm{cap}_W(T^{\otimes n})<3F^n$ in each of the following cases:

1. $m\le2$ (any $D$).
2. $m=3$ and $D\ne7,8$.
3. $m=3$, $D\in\{7,8\}$, and some third state is not top.
4. $m=4$ and $D\ge13$; or $m=4$, $D\ge9$ and some third state is not top.
5. $m=5$, $D\ge14$ and some third state is not top.

Moreover $\mathrm{cap}_W\le3F^n$ in case

6. some spanning triple of stabilizer states with $\tau\le2$ top members has $p=\sum_{i<j}|\langle s_i|s_j\rangle|^2\le c_\tau(1-\theta)^2$, where $c_0=\frac34$, $c_1=\frac13$, $c_2=\frac1{12}$ ($(1-\theta)^2=249-176\sqrt2\approx0.098413$). For instance: no top member and every pair orthogonal or $m\ge6$; one top member and every pair orthogonal or $m\ge7$; two and $m\ge9$.

Proof. Whenever (L2) is used, $\mu=0$ gives $<3F^n$ directly (Section 2), so take $\mu^2=2^{-(D-m)}$; (L2) is increasing in $\mu$, so the smallest admissible $D$ is the worst case. Numbers: $\xi^2=24-16\sqrt2\approx1.372583$, $\xi^3=160-112\sqrt2\approx1.608081$, $\xi^4=1088-768\sqrt2\approx1.883984$, $\xi^5=7424-5248\sqrt2\approx2.207225$ (decimals corrected after the referee; every case below is decided exactly).

1. $m=1$: $C_{ab}$ is a 2-dimensional code containing $a,b$, so $C_{ab}=\mathrm{span}(a,b)\subseteq W$, and it contains the stabilizer state $c$ with $|\langle a|c\rangle|^2=\frac12$ (logical $|+\rangle$ when $a$ is logical $|0\rangle$): [[S42042]](a). $m=2$: $D\le6$ is [[S42042]](b)/[[S42041]]. $D\ge7$: $\mu\le2^{-5/2}=\sqrt2/8$, and (L2, any $s$) gives $24-16\sqrt2+\frac{8+\sqrt2}{8-\sqrt2}=\frac{777-488\sqrt2}{31}\approx2.80203<3$ ($684<488\sqrt2$: $467856<476288$).
2. $D\le6$: [[S42041]]. $D\ge9$: $\mu\le\frac18$, $\xi^3+\frac97\approx2.89377<3$ ($1108<784\sqrt2$: $1227664<1229312$).
3. $D=7$, $\mu=\frac14$, $s$ non-top: $\xi^3+\frac{16}{15}(2\sqrt2-\frac74)^2=\frac{2577-1792\sqrt2}{15}\approx2.84860<3$ ($2532<1792\sqrt2$: $6411024<6422528$). $D=8$, $\mu=2^{-5/2}$: $\xi^3+\frac{32}{31}(\sqrt\theta+\mu)^2\approx1.608060+1.043035=2.651095$.
4. $D\ge13$, $\mu\le2^{-9/2}$, any $s$: $\xi^4+\frac{32+\sqrt2}{32-\sqrt2}\approx1.884035+1.092475=2.976510<3$ (exact: $1109896<784832\sqrt2$; squares $1231869130816<1231922536448$). $D\ge9$, $\mu\le2^{-5/2}$, $s$ non-top: $\xi^4+\frac{417-272\sqrt2}{31}=\frac{34145-24080\sqrt2}{31}\approx2.92706<3$ ($34052<24080\sqrt2$: $1159538704<1159692800$).
5. $\mu\le2^{-9/2}$, $s$ non-top: $\xi^5+\frac{512}{511}(\sqrt\theta+2^{-9/2})^2\approx2.207273+0.762958=2.970231<3$.
6. Lemma 3: $\frac{\tau+(3-\tau)\theta}{1-2\sqrt{p/3}}\le3\iff2\sqrt{p/3}\le\frac{(3-\tau)(1-\theta)}3$, i.e. $p\le\frac{(3-\tau)^2}{12}(1-\theta)^2$, which is $c_\tau(1-\theta)^2$. A non-orthogonal pair has $|\langle s_i|s_j\rangle|^2=2^{-m}$, so the examples follow: $3\cdot2^{-6}\le0.0738$, $3\cdot2^{-7}\le0.0328$, $3\cdot2^{-9}\le0.0082$. $\square$

Remarks. (a) In case 3 at $D=8$ the non-top condition can be weakened: (L2) with $f(s)\le F^n$ and $f(s')\le\theta F^n$ gives $\xi^3+\frac{32}{31}(1+2^{-5/2}\sqrt\theta)^2\approx2.96478<3$, so only a third state $s$ that is top *and* whose projection $s'\propto P_{C_{ab}}s$ is top escapes. (b) Cases 1 and 2 together with [[S42042]] say: **a 3-dimensional counterexample has $m(W)\ge3$, and if $m(W)=3$ then $D\in\{7,8\}$.** (c) Three top states span a $W$ settled by [[S41670]].

### 5. Remaining case

By [[S41670]], [[S42041]], [[S42042]] and Theorem 3, a 3-dimensional counterexample $W$ to [[S41673]] (necessarily $n\ge7$) satisfies all of:

- (R0) $D\ge7$; $W$ is not spanned by top states; $D\le m_{ab}+m_{ac}$ at every vertex of every spanning triple.
- (R1) $m(W)\ge3$.
- (R2) If $m_{ab}=3$: $D\in\{7,8\}$, every third state is top, and for $D=8$ its projection onto $C_{ab}$ is a multiple of a top state. Then $m_{as},m_{bs}\ge D-3\ge4$ for each third state $s$.
- (R3) If $m_{ab}=4$: $D\le12$, and every third state is top when $D\ge9$.
- (R4) If $m_{ab}=5$ and $D\ge14$: every third state is top.
- (R5) No spanning triple meets the Gram condition of case 6.

Typical configurations not excluded: pair distances $(4,4,4)$ with $D\in\{7,8\}$ and no top state; $(5,5,5)$ with $D\in[7,10]$ and no top state (then $p=3/32>0.0738$); $(3,4,4)$ at $D=7$ with a top third state; any far triple containing one or two top states with $p$ above the case-6 threshold.

Why the two tools do not meet. (L2) pays the whole code capture $\xi^mF^n$ for $\mathrm{span}(a,b)$, already $1.884F^n$ at $m=4$ and $2.207F^n$ at $m=5$, against the true pair capture, which is below $2F^n$ but is only bounded through its code. Lemma 3 pays $1/(1-2t)$ with $t=2^{-m/2}$, which is too lossy at $m\le5$ against the fidelity sum $3\theta\approx2.06$. The perturbative bound $c_{ab}+(\sqrt{f_s}+\nu\sqrt{c_{ab}})^2/(1-\nu^2)$ with $\nu=\|P_{\mathrm{span}(a,b)}s\|\le2^{-(D-m)/2}$ (Lemma 1, since $\nu=\mu\|P_{\mathrm{span}(a,b)}s'\|$) replaces $\xi^m$ by the pair capture $c_{ab}$, but the proved pair bounds of [[S41819]] ($\le1.9657F^n$ without top states) are not sharp enough; for instance $m=4$, $D=8$, no top: $1.9657+\frac{16}{15}(\sqrt\theta+\frac14\sqrt{1.9657})^2\approx3.45$.

What would close the danger zone (not proved here):

- A sharp two-state bound without top states, e.g. $c_{ab}\le(1+\theta)F^n$ or anything below $1.5F^n$ at $m\ge4$; with $\nu\le2^{-3/2}$ this would cover most of (R3) and (R4).
- A refined code capture: the induction behind [[S4550]] gives $\mathrm{cap}_C\le\rho\,\xi^mF^n$ ($\rho=2^{-1/2}$) whenever its first step meets a "mixed" qubit, and $\le\frac1{2F}\xi^mF^n$ when the $Z$-free part has rank below $n-m$. The only codes near $\xi^mF^n$ are then close to $\mathbb C^{2^m}\otimes|u\rangle$ with $u$ top, which would let (L2) be run with $\xi^m$ replaced by about $0.88\,\xi^m$ unless $a,b$ factor through top letters. The non-mixed case with non-coordinate $Z$-free part only gains a factor of about $(1+\rho^2)/(1+\rho)\approx0.88$, and I have not proved a uniform bound for it.

### 6. Conclusion and candidate statements

Status **(b)**: proved for a delimited family (Theorem 3), with the remaining case stated precisely (Section 5). No counterexample was found or constructed.

Candidate card 1 (lemma; Section 2, Lemmas 1 and 2):

> Let $C$ be the code of a signed Pauli group of rank $n-m$, $s\notin C$ a stabilizer state, and $2^{D'}$ the dimension of the code of $G_C\cap G(s)$. Then $\|P_Cs\|^2\in\{0,2^{-(D'-m)}\}$, and with $P_Cs=\mu s'$ ($s'$ a stabilizer state of $C$), every subspace $W\subseteq C+\mathrm{span}(s)$ has $\mathrm{cap}_W(T^{\otimes n})\le\mathrm{cap}_C(T^{\otimes n})+\frac{(|\langle s|T^{\otimes n}\rangle|+\mu|\langle s'|T^{\otimes n}\rangle|)^2}{1-\mu^2}$.

Candidate card 2 (theorem; Section 4, Theorem 3, cases 1 to 5):

> Let $W$ be spanned by three linearly independent $n$-qubit stabilizer states, $2^D$ the dimension of its smallest stabilizer code, and $a,b\in W$ non-parallel stabilizer states with $m=n-\mathrm{rank}(G(a)\cap G(b))$. Then $\mathrm{cap}_W(T^{\otimes n})<3F^n$ if $m\le2$; if $m=3$ and $D\notin\{7,8\}$; if $m=3$ and some stabilizer state of $W\setminus\mathrm{span}(a,b)$ is not in $\{|+\rangle,|{+i}\rangle\}^{\otimes n}$; if $m=4$ and $D\ge13$, or $m=4$, $D\ge9$ and such a non-top state exists; if $m=5$, $D\ge14$ and such a non-top state exists.

Candidate card 3 (theorem; Section 2, Lemma 3, and Theorem 3, case 6):

> If $W=\mathrm{span}(s_1,s_2,s_3)$ for stabilizer states of which $\tau\le2$ lie in $\{|+\rangle,|{+i}\rangle\}^{\otimes n}$, and $\sum_{i<j}|\langle s_i|s_j\rangle|^2\le\frac{(3-\tau)^2}{12}(1-\theta)^2$ with $\theta=12-8\sqrt2$, then $\mathrm{cap}_W(T^{\otimes n})\le3F^n$.

Attempts line for [[S41673]]: `- 2026-12-02 attacks/auto-S41673-dim-two-spans/README.md#02-dim-three **partial**: code-plus-one capture (projection size 2^{-(D-m)}) settles 3-dim spans with a pair at m<=2, m=3 unless D in {7,8} with top third states, parts of m=4,5; Gram bound settles far triples; open: m(W)>=3 middle zone (R1-R5), blocked by the code-capture loss xi^m and non-sharp pair bounds.`

### 7. About pairs_check.py

It duplicates computations that already exist: S41819's exact top-two fidelities (its proof file has `verify_line19_certificates.py`, and the referees checked $n=2,3$ exhaustively) and the round-66 exhaustive $n=5$ pair sweep. It adds only an exact $\mathbb Q(\sqrt2)$ recheck of the top pairs. It does not help with dimension 3: enumerating $n=7$ stabilizer states ($2^7\prod_{k=1}^7(2^k+1)\approx8.1\cdot10^{10}$ states) is out of reach on a laptop. It is not needed; removing it loses nothing.
