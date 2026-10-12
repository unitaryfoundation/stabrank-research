---
route: 50
round: 29
role: referee of route 47 (lossless lifts of two-strand chain vectors)
---

# Route 50: referee of route 47

Status (2026-10-10, done): no card Wrong. S1544 Correct; S1540, S1541, S1542, S1543, S1545
Correct after fixes (applied in `cards-47/`); S1546 well-posed, stays `stated`. One real gap
(S1542 proved for graph lifts, stated for unit-scalar lifts) closed by Lemma 0.1 below; one
Statement false as written (S1541(3) needs $c\in L_V$). S1545 reproduced exactly by own code.

Referee of `attacks/round29-depth/47-lossless-lifts.md` and `cards-47/S1540` to `S1546`. Own code:
`scripts/r29_50_lib.py` (atoms by piece supports, checked against signature classes; exact
relation and coordinates by Fractions; vectorised valuations), `scripts/r29_50_dp.py`
(enumeration of $V\cap D^{\text{atoms}}$, depths), `scripts/r29_50_dec.py` (edge scheme with
traceback; every explicit decomposition checked exactly with `r26_04_amax.is_stabilizer`). Only
route 03's chain builder is shared with route 47 (to get the same chains).

## Verdict table

| card | kind | verdict | status after | section |
|---|---|---|---|---|
| S1540 value sets, unit-scalar lifts lossless | lemma | **Correct after fixes** (naming in Statement (2), title, Description) | refereed | 1 |
| S1541 $L_S=L_B$, no integral coordinate | lemma | **Correct after fixes** (Statement (3): $c\in V$ to $c\in L_V$) | refereed | 2 |
| S1543 one ancilla, every lift type | theorem | **Correct after fixes** (Description only) | refereed | 3 |
| S1542 unit-scalar lifts, any $k$ | theorem | **Correct after fixes** (proof gap closed by Lemma 0.1; naming in Statement, title) | refereed | 4 |
| S1544 product lifts, any $k$ | theorem | **Correct** (Description scope/caveat added) | refereed | 5 |
| S1545 value-set enumeration | computation | **Correct after fixes** (chain counts in Statement) | refereed | 6 |
| S1546 mixed lifts, $k\ge2$ | question | well-posed (title, Description) | stated | 7 |

Ids S1540 to S1546 are free: the ledger holds up to S1487 (brief), and the pending blocks in
`cards-35`, `-37`, `-38`, `-41`, `-44` are S1300s, S1340s, S1360s, S1420s, S1480s (checked by
`ls`). All `uses`/`related` ids exist (ledger or `cards-47/`). My block S1600 to S1619 unused.

## 0. Lift notions after route 46

Route 46 fixed: a *unit-scalar lift* of $c=\sum_l\beta_ls_l$ is a family of stabilizer states
$\tilde s_l$ with $\Phi_\varphi\tilde s_l=s_l$ exactly; a *graph lift* (S1327) is the narrower form
$\tilde s_l(x,y)=s_l(x)\varphi(\Lambda_l(x))^{-1}[y=\Lambda_l(x)]$, $\Lambda_l$ affine,
$\Lambda_l(A_l)\subseteq\mathrm{supp}\,\varphi$; "lossless" (S1321) means $\chi(\tilde t)=\chi(c)$,
which is sufficient but not necessary for a threat to S0925 (a lift with $\chi(\tilde t)=M$ and
$\chi(c)<M$ would also give a deep rank-attaining span, S1320(2)).

**Mismatch in route 47.** S1540(2) and S1542 define "graph lift" by the unit-scalar condition
($\Phi\tilde r_l=r_l$), but the proof of Theorem 3.1 (S1542) uses the graph formula of S1327.
For $k=1$ the two coincide (S1329), for $k\ge2$ route 46 notes they differ in general. The gap
closes by the following lemma, so S1542 is true as stated for every unit-scalar lift.

**Lemma 0.1 (Proved here).** Let $\varphi$ be an unnormalised stabilizer state on $k$ qubits and
$\tilde s=\tau\mathbf 1_A$ a stabilizer state on $n+k$ qubits with $\Phi_\varphi\tilde s=s\ne0$ a
stabilizer state ($\mu_4$ entries). (a) If $\mathrm{supp}\,\varphi=\mathbb F_2^k$, then $\tilde s$ is a
graph lift: $\tilde s(x,y)=s(x)\varphi(\Lambda(x))^{-1}[y=\Lambda(x)]$ with $\Lambda$ affine on
$\mathrm{supp}\,s$. (b) In general, with $P=\mathrm{supp}\,\varphi$, the restriction
$\tilde s\mathbf 1_{\mathbb F_2^n\times P}$ is a stabilizer state with the same contraction, and after an
affine identification $P\cong\mathbb F_2^r$ it is a graph lift through the full-support $\varphi|_P$.
*Proof.* (a) For $x$ in the projection $\pi(A)$ the fibre $A_x=\{y:(x,y)\in A\}$ is a coset of the
fixed subspace $W=\{y:(0,y)\in\mathrm{dir}A\}$, $f=\dim W$. $\Phi\tilde s(x)=\sum_{y\in A_x}\tau(x,y)\varphi(y)$
is a sum over an $f$-flat of a product of two stabilizer phases, again a phase
$i^{\ell}(-1)^q$ ($i^{\ell_1+\ell_2}=i^{\ell_1\oplus\ell_2}(-1)^{\ell_1\ell_2}$). Such a sum is $2^f$
times an overlap $\langle+^f|\psi\rangle$ of normalised stabilizer states, whose square is $0$ or
$2^{-j}$, $j\le f$; so a nonzero value has modulus $2^{f-j/2}\ge2^{f/2}$. Since $s$ has unit values,
$f=0$: $A$ is the graph of an affine $\Lambda$ over $\pi(A)$, every value $\tau(x,\Lambda(x))\varphi(\Lambda(x))$
is nonzero, so $\pi(A)=\mathrm{supp}\,s$ and $\tau(x,\Lambda(x))=s(x)\varphi(\Lambda(x))^{-1}$. (b) $\Phi$ only
reads $y\in P$; the restriction of a stabilizer state to a flat is $0$ or a stabilizer state, and it
is nonzero because its contraction is $s$; an affine bijection $P\to\mathbb F_2^r$ is a Clifford
relabelling and turns $\varphi|_P$ into a full-support state. $\square$

So for a unit-scalar lift $\tilde t=\sum\beta_l\tilde r_l$ ($0/1$), its restriction to
$\mathbb F_2^n\times P$ is again $0/1$, equals $\sum\beta_l\tilde r_l'$ with graph lifts $\tilde r'_l$, and
contracts to the same $c$: the graph-lift proof of S1542 applies. Wording fixed in the cards
("unit-scalar lift", with the lemma cited in the Description), Section 8.

## 1. S1540 (value sets; unit-scalar lifts are lossless)

(1) $c(x)=\sum_y\varphi(y)\tilde t(x,y)$ with $\tilde t(x,y)\in\{0,1\}$: $c(x)\in D_\varphi$. Every lossless
lift through $\varphi$ of any type contracts onto some $c\in V$; $c$ is atom-constant, so
$c\in V\cap D_\varphi^{\text{atoms}}$, a finite set. Correct.
(2) $\chi(\tilde t)\le M$ (M terms) and $\chi(\tilde t)\ge\chi(\Phi\tilde t)=\chi(c)=M$ (S1320(1): images of
a decomposition are a decomposition). So $\chi(\tilde t)=\chi(c)$: lossless in the sense of S1321.
This is S1321(2) itself; the only issue is the name (Section 0).
(3) One-qubit unnormalised stabilizer states are $\lambda(1,u)$, $u\in\mu_4$, and $\lambda\delta_y$.
$D_1=\{0,1,2\}$, $D_{-1}=\{0,\pm1\}$, $D_{\pm i}=\{0,1,\pm i,1\pm i\}$; for $u=\pm i$ the four sums
$a\pm ib$ are distinct, so $\tilde t(x,0)=\mathrm{Re}\,c(x)$, $\tilde t(x,1)=\pm\mathrm{Im}\,c(x)$ are forced,
and $\mathrm{Re}\,c=(c+\bar c)/2\in V$ when $\bar V=V$ (true here: real pieces, rational relation).
**Verdict: Correct after fixes** (Statement (2) "graph lift" to "unit-scalar lift ([[S1321]])",
title likewise; Description: Lemma 0.1, and that S0925's weaker variant is not addressed).

## 2. S1541 ($L_S=L_B$; deep vectors have no integral coordinate)

(1) By S0663 (refereed), $\Sigma(V)$ is the $M$ pieces and the $2(L-1)$ rays
$\sigma^k_a=u'^k_a-B^k_a$, $6L$ rays. Each $\sigma\in L_B$, so $L_S(V)=L_B$. The piece basis is then
lattice-maximal and $e(B',c)\ge e(B,c)$ for every other basis ($L_{B'}\subseteq L_B$), so
$e^{\min}(V,c)=\max(0,-\min_lv(x_l(c)))$ for every $c\in V$. (2) $V$ is the direct sum of the lines
of $u^0,u'^0,B^0_a,u'^L_a$ and the planes $\langle u'^k_a,B^k_a\rangle$, $1\le k\le L-1$; each ray lies in
one summand, so a ray basis has one ray per line and two of the three pairwise
non-proportional rays per plane: $6+2\cdot2(L-1)=4L+2$. Correct.
(3) Re-derived with route 03 Step 2 ($x_{B^L}=0$, $x_{B^{k-1}}=\frac12(e_k(h_k+n_k)-x_{B^k})$,
$x_{u'^k}=\frac12(e_k(h_k-n_k)-x_{B^k})$, $x_{u^0}\pm x_{u'^0}$ from $\alpha_a-X_a$, $\gamma$), all values
integral. If $v(h_L+n_L)\ge2$ on strand $a$: $v(x_{B^{k-1}_a})\ge-2(L-k)$, $v(x_{u'^k_a})\ge-2(L-k)$,
$v(X_a)\ge-2(L-1)$, $v(x_{u^0}),v(x_{u'^0})\ge-2L$; the relation makes $X_b-X_a$ integral; upward
recursion $x_{B^k}=e(h+n)-2x_{B^{k-1}}$ keeps $v(x_{B^k_b})\ge-2(L-1)$ and then $v(x_{u'^k_b})\ge-2L$. So
$\varpi^{2L}c\in L_B$, depth $\le2L$. Hence for depth $\ge2L+1$ both leaves have $v(h+n)\in\{0,1\}$,
$v(x_{B^{L-1}})=-\delta\in\{-1,-2\}$, $v(h-n)=v(h+n)$ (they differ by $2n$), and each step up subtracts
exactly $2$ (the integral part cannot cancel a negative valuation): the card's formulas hold, and
$v(x_{u^0}),v(x_{u'^0})=-\delta-2L\le-3$. In a mixed basis the coordinates are
$(x_{u'}+x_B,-x_B)$ on $(u',\sigma)$ and $(x_{u'}+x_B,x_{u'})$ on $(B,\sigma)$, with
$x_{u'}+x_B=\frac12(e(h-n)+x_B)$ of valuation $v(x_B)-2$. Extra: $\delta_1=\delta_2$ since
$v(X_1)=v(X_2)$.

**Error.** The Statement says $c\in V$. For non-integral $c$ it is false:
$c=\varpi^{-2L-1}u^0$ has $e^{\min}(V,c)=2L+1$ and all other piece coordinates $0$. Fixed to
$c\in L_V$ (the proof uses integrality; every application has $c=\Phi\tilde t$ integral).
**Verdict: Correct after fixes.** Computed support: my depth function (own exact inverse of the
piece matrix, Section 6) reproduces route 47's depth histograms exactly.

## 3. S1543 (one ancilla, every lift type)

*Classes.* $\{0,1,2\}$: $\{1\},\{2\}$. $\{0,\pm1\}$: one class. $D_{\pm i}$: $\mu_4$ and $\varpi\mu_4$.
$(1,1,-1,-1)$: $\{0,\pm1,\pm2\}$, two classes. $(1,i,-1,-i)=i^{y_0}(-1)^{y_1}$, a product state:
$D=\{a+bi:|a|,|b|\le1\}$, classes $\mu_4$ and $\varpi\mu_4$. All as claimed.
*Budget, $L\ge2$.* Every term below is a constant on a flat or one of S1060's glued states.
Root $G_0$: $\gamma\mathbf 1_{G_0}+\sum_a(\alpha_a-\gamma)\mathbf 1_{F^0_a}$, $\le3$. Blocks $T^k_a$,
$1\le k\le L-2$: $h\mathbf 1_H+n\mathbf 1_N$, $\le2$. Pair $(T^{L-1}_a,T^L_a)$: if the leaf has a zero or
$h/n\in\mu_4$ it is one state, pair $\le3$. Otherwise $h,n$ lie in the two classes, so every
nonzero parent value $p$ shares the class of a leaf value $\ell$ (or $p=0$); for a parent cell
$G\in\{H^{L-1},N^{L-1}\}$ the function $p\mathbf 1_{G\times(L-1)}+\ell\mathbf 1_{T^L\times L}$ lives on
$\mathrm{supp}\,B^{L-1}$ resp. $\mathrm{supp}\,\sigma^{L-1}$, a flat cut by the level bit into these two
hyperplane cosets, with $p/\ell\in\mu_4\cup\{0\}$: one state. Residuals $p'\mathbf 1_O$ and
$(\ell'-\ell)\mathbf 1_C$: pair $\le3$. Total $3+4(L-2)+6=4L+1=M-1$. Correct (the argument never
uses $c\in V$: it bounds every atom-constant vector with values in $D$).
*$L=1$ paragraph.* Atoms $F^0_1,F^0_2,N_0,H^1_a,N^1_a$, $M=6$. Write $c|_{G_0}=\gamma\mathbf 1_{G_0}+
\sum_ad_a\mathbf 1_{F^0_a}$, $d_a\in D-D$. $\{0,1,2\}-\{0,1,2\}=\{0,\pm1,\pm2\}$: classes $\{1\},\{2\}$.
$D_i-D_i=\{0,\pm1,\pm i,\pm(1+i),\pm(1-i)\}$: classes $\mu_4,\varpi\mu_4$ ($1-i=-i\varpi$); same for
$D_{-i}$. A leaf of cost $2$ has one value in each class, so $d_a\mathbf 1_{F^0_a\times0}+\ell\mathbf 1_{T^1_a\times1}$
(flat $\mathrm{supp}\,B^0_a$) is one state for the leaf value $\ell$ in the class of $d_a$ (any $\ell$ if
$d_a=0$), plus $(\ell'-\ell)\mathbf 1_C$: strand $\le2$; a leaf of cost $\le1$ plus $d_a\mathbf 1_{F^0_a}$: $\le2$.
Total $1+2+2=5$. For $\{0,\pm1\}$ the route's sentence ("same two classes as $D$") is loose,
since $D$ has one class and $D-D$ two; but every leaf of a $\{0,\pm1\}$-valued vector costs
$\le1$, so the bound holds. For $\{0,\pm1,\pm2\}$, $D-D\ni\pm3$ (a third class): $L=1$ is
rightly excluded for the two-ancilla sets. (3) follows: $\Phi_\varphi\tilde t$ has values in
$\lambda D_u$ or $\lambda\{0,1\}$, and $\lambda^{-1}c\in V$ has the same rank.
**Verdict: Correct after fixes** (Description wording only; Statement unchanged).

## 4. S1542 (unit-scalar lifts, any number of ancillas)

By Lemma 0.1 reduce to graph lifts through a full-support $\varphi$. Then
$\tilde t(x,y)=\varphi(y)^{-1}\sum_{l\in G_y(x)}\beta_lr_l(x)$, $G_y(x)=\{l:x\in A_l,\Lambda_l(x)=y\}$, the
groups through $x$ partition the rays through $x$, and each group sum is
$\varphi(y)\tilde t(x,y)\in\{0\}\cup\mu_4$. By S1541(3) ($c$ integral) every term $\beta_lr_l(x)$ has
$v(\beta_l)<0$: no singleton group.
*Multiplicities, all ray bases (own table).* $\sigma^k_a$ lives on $N^k_a\times k\cup T^{k+1}_a\times(k+1)$.
At $H^k_a$ ($1\le k\le L-1$): from triple $k-1$ the chosen members of $\{B^{k-1},\sigma^{k-1}\}$ (or
the singleton $B^0$ when $k=1$), from triple $k$ those of $\{u'^k,B^k\}$. At $N^k_a$: from triple
$k-1$ those of $\{B^{k-1},\sigma^{k-1}\}$, from triple $k$ those of $\{u'^k,\sigma^k\}$. Leaves: triple
$L-1$ part plus $u'^L$, $\le3$. Level $0$: $F^0_a$ has $u^0,u'^0,B^0_a$, $N_0$ has $u^0,u'^0$. So the
multiplicity is between $2$ and $4$, and $4$ occurs exactly at $H^{k+1}_a$ under
$\{B^k,\sigma^k\},\{u'^{k+1},B^{k+1}\}$ and at $N^{k+1}_a$ under $\{B^k,\sigma^k\},\{u'^{k+1},\sigma^{k+1}\}$
($1\le k\le L-2$), as the route says.
*The multiplicity-4 point.* With $w=v(x_{B^k})<0$: coefficients $x_{u'^k}+x_{B^k}$ (on $B^k$) and
$x_{u'^k}$ (on $\sigma^k$) have valuation $w-2$; $x_{u'^{k+1}}$ (resp. $-x_{B^{k+1}}$ on $\sigma^{k+1}$)
and $x_{B^{k+1}}$ (resp. $x_{u'^{k+1}}+x_{B^{k+1}}$) have valuations $w$ and $w+2$ in some order (both
$v(x_{u'^{k+1}})$ and $v(x_{u'^{k+1}}+x_{B^{k+1}})$ equal $v(x_{B^{k+1}})-2=w$). On $T^{k+1}$,
$B^k=e^{k+1}$ and $\sigma^k=-e^{k+1}$, so the two deepest terms sum to $e^{k+1}x_{B^k}$, valuation $w$.
A $2+2$ split either pairs the two deepest (sum of valuation $w<0$) or pairs a $(w-2)$-term with
a term of valuation $\ge w$ (valuation $w-2<0$): always a non-integral pair. So the only
admissible partition is one group (for multiplicity $2$, $3$, $4$ alike), $c(x)=\varphi(y)\tilde t(x,y)
\in\{0\}\cup\mu_4$, and S0921 gives $\chi(c)\le2L+3<M$. **Verdict: Correct after fixes** (Lemma 0.1
added as proof pointer; "graph lift" to "unit-scalar lift" in Statement and title).

## 5. S1544 (product lifts, any number of ancillas)

Slices $t_y=\sum_l\gamma_lg_l(y)r_l$ are $0/1$ and in $V$; since the pieces are independent,
$x_l(t_y)=\gamma_lg_l(y)$, so each column is $\gamma_l$ times a stabilizer state: one modulus on its
support. At the leaf ($x_{B^L}=0$) $x_B(t_y)=\frac e2(h_y+n_y)$, $x_{u'}(t_y)=\frac e2(h_y-n_y)$. If the
$B=B^{L-1}_a$ column has entries in $\{0,\pm1\}$, then $x_B(c)=\sum_y\varphi(y)x_B(t_y)\in\mathbb Z[i]$,
against S1541(3) ($c=\Phi\tilde t$ is integral, depth $\ge2L+1$). So it is $\pm\frac12$ on
$Y=\{h_y\ne n_y\}=\mathrm{supp}\,g_B$ (a flat) and no slice has leaf values $(1,1)$. Then
$h+n=\sum_{y\in Y}\varphi(y)$ and $h-n=\sum_{y\in Y}\varphi(y)\psi(y)$ with $\psi=(h_y-n_y)_y\propto g_{u'}$,
a $\pm1$ stabilizer state on $Y$. Both are sums of a stabilizer phase over a flat: Gaussian
integers of norm $0$ or $2^j$, i.e. $0$ or $i^a\varpi^j$. $v(h+n)\le1$ by S1541, and
$h-n\equiv h+n\pmod 2$ gives $v(h-n)=v(h+n)=j\in\{0,1\}$. Write $h=\frac{(u+u')\varpi^j}2$,
$n=\frac{(u-u')\varpi^j}2$: $j=0$ needs $u'=\pm u$ ($hn=0$); $j=1$ needs $v(u+u')\ge1$, i.e.
$u'=\pm u$ or $u'=\pm iu$, the latter giving units with $h/n=\pm i$. So each leaf costs one state;
root $\le3$, blocks $T^k_a$ ($1\le k\le L-1$) $\le2$, leaves $1$: $3+4(L-1)+2=M-1$. Correct.
*Scope.* In a ray basis only the leaf columns are used: the column of the triple-$(L-1)$
ray carrying $x_{B^{L-1}}$ must be $\pm x_{B^{L-1}}(t_y)$. That holds for $\{u',B\}$ ($B$ itself) and
$\{u',\sigma\}$ (coefficient $-x_B$ on $\sigma$), not for $\{B,\sigma\}$ (coefficients $x_{u'}+x_B$,
$x_{u'}$). The other triples are free; at $L=1$ there are no triples. The Statement says exactly
this. **Verdict: Correct** (Description: scope remark, S0925 caveat; `uses` + S1060).

## 6. S1545 re-run (own code)

`r29_50_lib.py` builds the chain with route 03's `build` from the same rng stream as
`r29_47_vals.py` (seed, trial loop), then independently: atoms from piece supports
($F^0_a$, $N_0$, $H^k_a=T^k_a\cap\mathrm{supp}\,B^k_a$, leaf split by $u'^L_a$), asserted equal to the
signature classes of all pieces; the relation $w$ (left null vector, Fractions); coordinates
by an exact inverse of $P$ on $M$ rows (asserted $N P=\mathrm{den}\,I$); vectorised $\varpi$-valuations.
`r29_50_dp.py` enumerates $V\cap D^{\text{atoms}}$ by matching strand keys over each $\gamma$
(asserts $w\cdot c=0$), `r29_50_dec.py` evaluates the edge scheme as described in S1545 (root
$Au^0+Bu'^0$, $B$ and block constants in $\{|a|,|b|\le2\}$, glue on $\mathrm{supp}\,B^{k-1}$ or
$\mathrm{supp}\,\sigma^{k-1}$) by a table over (level tuple, incoming difference), and for sampled
vectors rebuilds the decomposition by traceback as explicit vectors on $2^n$ points and checks:
every term is a scalar times a stabilizer state (`r26_04_amax.is_stabilizer` on the support
with $\mu_4$ ratios), the terms sum to $c$ exactly, and their number equals the bound.

| run | $|V\cap D|$ | max depth | max UB | UB $\ge M$ | sampled (UB$\ge M$) | fail |
|---|---|---|---|---|---|---|
| $L=1$, $\{0,1,2\}$, 3 chains | 296, 125, 296 | 4 | 5 | 0 | 300 (0) | 0 |
| $L=2$, $\{0,1,2\}$, 2 chains | 9542, 11642 | 6 | 8, 9 | 0 | 400 (0) | 0 |
| $L=2$, $D_i$, 2 chains | 35343, 46655 | 6 | 8, 9 | 0 | 400 (0) | 0 |
| $L=1$, $\varphi=\mathbf 1$, 2 chains | 6104, 1854 | 4 | 7 | 1456, 236 | 800 (400) | 0 |
| $L=2$, $\varphi=\mathbf 1$, 1 chain | 1408039 | 6 | 11 | 39708 | 600 (300) | 0 |
| $L=1$, $(1,1,1,-1)$, 2 chains | 6104, 4579 | 4 | 7 | 472, 352 | 400 (200) | 0 |
| $L=1$, $(1,1,i,-i)$, 2 chains | 88208, 37421 | 4 | 7 | 21648, 7852 | 400 (200) | 0 |

Every full $(e^{\min},\mathrm{UB})$ histogram that route 47 logged agrees entry by entry (the
$L=2$, $\varphi=\mathbf 1$ one is identical to `logs/r29_47_vals_L2_1111.log`). Of the $39708$
survivors at $L=2$, $35000$ have full depth $6$ ($32528$ with UB $10$, $2472$ with UB $11$); at
$L=1$, $1080$ and $188$ have depth $4$. The $L=3$ runs were not repeated (logs read:
`r29_47_vals_L3_1.log`, `r29_47_vals_L3_i.log`, max UB $11=M-3$, none $\ge M$), nor $\varphi=(1,1,i,i)$.
*Fix.* The Statement's chain counts "$(3,3,2$ chains, resp. $3,2,2)$" are wrong for $\{0,1,2\}$
at $L=2$ (two chains, two sizes listed); now "$(3,2,2$ chains for each set$)$".
**Verdict: Correct after fixes.** The rank side is an upper bound only, as the card says.

## 7. S1546 (question) and the overall conclusion

S1546 is well-posed: such $c$ exist (S0381 with S0663), and a yes has $\chi(\tilde t)=M$ by
definition. The smallest test is meaningful: at $L=1$, $k=2$, $\varphi=\mathbf 1$ the value
reduction leaves $1080$ and $188$ depth-$4$ vectors with edge bound $\ge6$ (Section 6). Its
"Sketch" sentence that a lossless lift decomposes in a ray basis of $V$ with all $v(\gamma_l)<0$
needs the contracted decomposition to span $V$ (true when $V$ is the unique rank-attaining
span of $c$, as in S0381); the Description now says so. Stays `stated`.

**Conclusion checked.** S1330 is answered **No** (i) with one ancilla, for every lift type and
every $L$, and for every $c\in V$ (S1543); (ii) with any number of ancillas, for unit-scalar
(graph) lifts of a ray-basis decomposition of $c$ in $V$ (S1542) and for product lifts in the
piece basis (and $\{u',B\}$, $\{u',\sigma\}$ bases at triple $L-1$) (S1544), when
$e^{\min}(V,c)\ge2L+1$ (all of S1330's $c$ qualify: $e^{\min}(V,c)=2L+2$). Open: mixed lifts with
$k\ge2$ ancillas (S1546). Not addressed by route 47 at all: route 46's weaker variant
($\chi(\tilde t)=M$ with $\chi(c)<M$), which is what S0925 alone would need. **S0925 and S0627
remain open**; no card of route 47 claims either, and none changes their status. No SETTLES.

**Proposed History line for S1330** (ledger card; for the coordinator):
"- 2026-10-10 partly answered by round 29 route 47, refereed by route 50
(`attacks/round29-depth/50-referee-47.md`): No with one ancilla for every lift type and every
$L$ ([[S1543]]: every $c\in V$ with values in a one-ancilla value set has $\chi(c)\le M-1$); No with
any number of ancillas for unit-scalar (graph) lifts of decompositions in $V$ ([[S1542]]) and for
product lifts in the piece basis ([[S1544]]) of vectors with $e^{\min}(V,c)\ge2L+1$. Open: mixed
lifts with $\ge2$ ancillas ([[S1546]]) and the weaker variant $\chi(\tilde t)=M$, $\chi(c)<M$.
Stays `stated`; [[S0925]], [[S0627]] remain open."

## 8. Edits applied in `cards-47/` (old and new Statement text also in each card's History)

- S1540: Statement (2) old "has a graph lift $\tilde t=\sum_l\beta_l\tilde s_l$", new "has a
  unit-scalar lift ([[S1321]]) $\tilde t=\sum_l\beta_l\tilde s_l$"; title "graph" to "unit-scalar";
  Description: naming, Lemma 0.1, S0925 caveat. Status refereed.
- S1541: Statement (3) old "If $c\in V$ has $e^{\min}(V,c)\ge2L+1$", new "If $c\in L_V$ has
  $e^{\min}(V,c)\ge2L+1$"; Description: integrality remark, $\delta_1=\delta_2$, lattice-maximality;
  `uses` + S0101. Status refereed.
- S1542: Statement old "In particular no graph lift of a decomposition in $V$", new "In
  particular no unit-scalar lift ([[S1321]]) of a decomposition in $V$"; title; Description:
  Lemma 0.1 reduction, multiplicity $\ge2$, S0925 caveat; `uses` + S1321; `proofs` + this file.
- S1543: Description only ($\delta_y$ functionals, leaf wording, $L=1$ for $\{0,\pm1\}$, why
  two-class sets need $L\ge2$). S1544: Description (scope, caveat); `uses` + S1060.
- S1545: Statement old "($3,3,2$ chains, resp. $3,2,2$)", new "($3,2,2$ chains for each set)";
  `proofs` + `scripts/r29_47_vals.py`; History with the re-run. Status refereed.
- S1546: title "graph" to "unit-scalar"; Description ("for infinitely many $L$", S0925 variant,
  ray-basis claim qualified); referee pointer. Stays `stated`.
- Route 47's file was not edited. Its Lemma 1.2 / Theorem 3.1 "graph lift" should be read as
  "unit-scalar lift", with Lemma 0.1 here.

## 9. Commands and outputs

All from the repo root; outputs in Section 6.
- `uv run --with numpy python scripts/r29_50_dp.py 4 1 1 3 1 100`
- `uv run --with numpy python scripts/r29_50_dp.py 4 1 1 2 phi:0,0,0,0 200`
- `uv run --with numpy python scripts/r29_50_dp.py 5 2 1 2 i 200`; `... 5 2 1 2 1 200`
- `uv run --with numpy python scripts/r29_50_dp.py 4 1 1 2 phi:0,0,0,2 100`; `... phi:0,0,1,3 100`
- `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_50_dp.py 5 2 1 1
  phi:0,0,0,0 300 > attacks/round29-depth/logs/r29_50_dp_L2_1111.log 2>&1 &` (peak RSS 1.50 GiB):
  `|V cap D|=1408039 max depth 6, max UB 11, UB>=M: 39708`, histogram identical to route 47's,
  `explicit decompositions checked: 600 (300 with UB>=M), failures 0`.
- Read only: `logs/r29_47_vals_L3_1.log`, `logs/r29_47_vals_L3_i.log`, `logs/r29_47_vals_L2_1111.log`.
- Read, not re-run: `scripts/r29_47_phis.py` (all full-support $i^{\ell\cdot y}(-1)^q$, complete) and
  `scripts/r29_47_prod.py` (Computed 4.3: the column test is complete for real columns, since on
  $2$ qubits every $\pm1$ pattern on a flat is a stabilizer phase; supplementary to S1544, whose
  proof does not depend on it).

## Hand-back

1. **No card Wrong.** S1544 Correct; S1540, S1541, S1542, S1543, S1545 Correct after fixes
   (applied in `cards-47/`, old/new Statements in Section 8 and in each History); S1546
   well-posed, `stated`. Six cards set `refereed` with this file as referee.
2. **Gap in S1542 (closed).** Hypothesis = unit-scalar lifts ($\Phi\tilde r_l=r_l$), proof = graph
   form of S1327; these differ for $k\ge2$ (route 46). Lemma 0.1 (Proved here): after restricting
   to $\mathbb F_2^n\times\mathrm{supp}\,\varphi$, a unit-scalar lift through a full-support $\varphi$ has
   $0$-dimensional fibres (nonzero contraction values over $f$-dim fibres have modulus
   $\ge2^{f/2}$), hence is a graph lift. S1540/S1542/S1546 renamed "unit-scalar".
3. **S1541(3) false as written** for non-integral $c$ ($\varpi^{-2L-1}u^0$); fixed to $c\in L_V$.
   $L_S=L_B$ checked against S0663's $6L$ rays; "every ray basis" re-derived (lines + planes).
4. **S1542 multiplicity-4 step re-derived:** occurs only at $H^{k+1}$ / $N^{k+1}$ under
   $\{B^k,\sigma^k\}$; valuations $w-2,w-2,w,w+2$, deepest pair sums to $e\,x_{B^k}$; every 2+2
   split has a non-integral pair; minimum multiplicity is $2$.
5. **S1543:** all value-set classes, the $L\ge2$ budget and the $L=1$ paragraph re-derived (for
   $\{0,\pm1\}$ the "same two classes" phrase is loose but leaves cost $\le1$ anyway; two-class
   sets like $\{0,\pm1,\pm2\}$ fail at $L=1$ since $3\in D-D$). Statement unchanged.
6. **S1544:** proof and scope exact (only the triple-$(L-1)$ leaf column matters).
7. **S1545 reproduced by own code**, histograms identical: $L=2$, $\varphi=\mathbf 1$: $1408039$
   vectors, $39708$ with edge bound $\ge10$ ($35000$ of depth $6$); 3300 explicit decompositions
   rebuilt and verified exactly, 0 failures. Chain-count typo in the Statement fixed.
8. **Conclusion:** S1330 is No for one ancilla (all types, all $c\in V$) and, for $e^{\min}\ge2L+1$,
   for unit-scalar and piece-basis product lifts with any $k$; open for mixed $k\ge2$ lifts
   (S1546). Route 46's weaker S0925 variant ($\chi(\tilde t)=M$, $\chi(c)<M$) is untouched.
   S0925 and S0627 stay open; no SETTLES. Proposed S1330 History line: Section 7.
9. Ids S1540-S1546 free; my block S1600-S1619 unused. Scripts: `scripts/r29_50_lib.py`,
   `r29_50_dp.py`, `r29_50_dec.py`; log `logs/r29_50_dp_L2_1111.log`.
