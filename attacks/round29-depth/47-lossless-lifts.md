# Route 47: lossless 0/1 lifts of two-strand chain vectors (S1330)

Status (2026-10-10, done): S1330 answered **No** for one ancilla (every lift type, every $L$;
Theorem 3.2) and, with any number of ancillas, for graph lifts (Theorem 3.1) and product lifts
(Theorem 3.3) of vectors of depth $\ge2L+1$. Open: mixed lifts with $k\ge2$ ancillas (S1546), where
the value reduction is computed to exclude nothing. No lossless lift found; the 0/1 route stands.
Round 29, route 47. Ids S1540-S1546 used. Cards in `cards-47/`.

## 0. Question
S1330: does a two-strand chain vector c (chi(c) = M = 4L+2, e_min(c) = 2L+2)
admit a lossless 0/1 lift t (0/1, chi(t) = M, contraction to c)?

## 1. Formal search space (definitions)

Notation of route 36 (S1320): $\varphi$ an unnormalised stabilizer state on $k$ ancillas,
$\Phi_\varphi t(x)=\sum_y\varphi(y)t(x,y)$. Value set $D_\varphi=\{\sum_y\varphi(y)b_y:b\in\{0,1\}^{2^k}\}$.
Chain coordinates (route 03 Section 3.1, S0663): atoms $F^0_1,F^0_2,N_0,H^k_a,N^k_a$; values
$\alpha_a,\gamma,h^k_a,n^k_a$; $V=\{\alpha_1-X_1=\alpha_2-X_2\}$, $X_a=\sum_k(-1)^{k-1}2^{-k}e^k_a(h^k_a+n^k_a)$.

**Lemma 1.1 (value reduction; Proved).** If $\tilde t$ is a $0/1$ vector on $n+k$ qubits with
$\Phi_\varphi\tilde t=c$, then $c(x)\in D_\varphi$ for every $x$. Hence every lossless lift (any
kind: graph or not) of a $c\in L_V$ with $\chi(c)=M$ through $\varphi$ forces
$c\in V\cap D_\varphi^{\,\text{atoms}}$, a finite set. *Proof.* $c(x)=\sum_y\varphi(y)\tilde t(x,y)$. $\square$

So for a fixed ancilla functional, S1330 is the question: **does $V\cap D_\varphi^{\text{atoms}}$
contain a vector of rank $M$?** If yes, the lift question still remains (rank of the lift);
if no (every such $c$ has $\chi(c)<M$), no lift through $\varphi$ is lossless, of any type.

**Lemma 1.2 (graph lifts are automatically lossless; Proved).** If $\chi(c)=M$ and
$c=\sum\beta_ls_l$ has a graph lift $\tilde t=\sum\beta_l\tilde s_l$ ($\Phi\tilde s_l=s_l$),
then $\chi(\tilde t)=M$: $\le M$ terms, and $\chi(\tilde t)\ge\chi(\Phi\tilde t)$ (S1320).
So for graph lifts the only issue is $\chi(c)=M$; the $0/1$ condition is a value condition.

**One ancilla.** $\varphi=(1,u)$, $u\in\mu_4$ (or a slice, $\varphi=\delta_y$, then $c$ is
itself $0/1$ and $\chi(c)\le2L+2$ by S0921). $D_1=\{0,1,2\}$, $D_{-1}=\{0,\pm1\}$,
$D_i=\{0,1,i,1+i\}$, $D_{-i}=\overline{D_i}$.
- $u=-1$: $c$ is $\{0,\pm1\}$-valued, unit-supported: $\chi(c)\le2L+3<M$ (S0921). Lossy.
- $u=\pm i$: values have unique representation $a+ib$; $V$ is real (pieces have values
  $\pm1$, the relation is rational), so $\bar c\in V$ and $a=\mathrm{Re}\,c$, $b=\mathrm{Im}\,c$
  are $0/1$ vectors **of $V$**. The lift is forced: $\tilde t=|0\rangle a+|1\rangle b$.
- $u=1$: $c\in V\cap\{0,1,2\}^{\text{atoms}}$; lifts not unique (split the value-1 points).

## 2. Coefficients, depth, and the certification issue

**Lemma 2.1 (Proved).** $L_S(V)=L_B$ (piece lattice): every ray is a piece or
$\sigma^k_a=u'^k_a-B^k_a$ (S0663). Hence $e^{\min}(V,c)=\max(0,-\min_lv(x_l(c)))$ with
$x_l$ the piece coordinates of route 03 Step 2:
$x_{B^{k-1}_a}=\tfrac12(e^k_a(h^k_a+n^k_a)-x_{B^k_a})$, $x_{u'^k_a}=\tfrac12(e^k_a(h^k_a-n^k_a)-x_{B^k_a})$,
$x_{B^L}:=0$, $x_{B^0_a}=X_a$, $x_{u^0}\pm x_{u'^0}$ from $\alpha_a-X_a$ and $\gamma$.

**Lemma 2.2 (deep vectors have no integral coordinate; Proved).** If $e^{\min}(V,c)\ge2L+1$
then, in every ray basis of $V$, every coordinate of $c$ is non-integral.
*Proof.* If $x_{B^{L-1}_a}\in R$ for one strand, the recursion gives
$v(x_{B^{k-1}_a})\ge-2(L-k)$, $v(x_{u'^k_a})\ge-2L$, $v(X_a)\ge-2(L-1)$, so
$v(x_{u^0}),v(x_{u'^0})\ge-2L$; the relation gives $v(X_b)\ge-2(L-1)$ and descending strand $b$
($x_{B^k}=e(h+n)-2x_{B^{k-1}}$) all its coordinates are $\ge-2L$: depth $\le2L$. So both
$x_{B^{L-1}_a}=\frac12e(h^L_a+n^L_a)$ have $v=-\delta_a\in\{-1,-2\}$; then $v(x_{u'^L_a})=-\delta_a$
($h-n\equiv h+n\bmod2$), $v(x_{B^{k-1}_a})=-\delta_a-2(L-k)$ and $v(x_{u'^k_a})=v(x_{B^k_a})-2$
($k<L$), $v(x_{u^0}),v(x_{u'^0})=v(X_a)-2$: all negative. A ray basis takes all singletons
$u^0,u'^0,B^0_a,u'^L_a$ and two of $\{u'^k_a,B^k_a,\sigma^k_a\}$ for $1\le k\le L-1$
(the triples span independent planes); the coordinates are then $x_{u'},x_B$, or
$x_{u'}+x_B,-x_B$, or $x_{u'},x_{u'}+x_B$, and $v(x_{u'^k}+x_{B^k})=v(x_{B^k})-2<0$. $\square$

**Certification (honest).** S0380/S0381 give *existence* of $c\in L_V$ with $\chi(c)=M$ and $V$ the
unique rank-attaining span; no specific $c$ is certified to have $\chi(c)=M$ (no lower-bound tool
reaches rank $14$ on $8$ qubits). This route never needs such a certificate: every result
below is an **upper bound** $\chi(c)\le M-1$ (or a non-existence of lifts) for the whole finite
candidate set, so it excludes lossless lifts of every $c$ with $\chi(c)=M$ at once.

## 3. Theorems: graph lifts (any ancillas) and one-ancilla lifts (any type)

**Theorem 3.1 (no lossless graph lift of a deep vector; Proved).** Let $V$ be a non-degenerate
two-strand chain span, $L\ge1$, $c\in V$ with $e^{\min}(V,c)\ge2L+1$, $c=\sum_l\beta_lr_l$ in a
ray basis. If this decomposition has a graph lift ($\tilde t=\sum\beta_l\tilde r_l$ $0/1$,
$\Phi_\varphi\tilde r_l=r_l$, any $k$, any $\varphi$), then $c$ takes values in $\{0\}\cup\mu_4$, so
$\chi(c)\le2L+3<M$ (S0921). In particular no graph lift is lossless at rank $M$.
*Proof.* Route 36 Lemma 4.1 setting: $\tilde t(x,y)=\varphi(y)^{-1}\sum_{l\in G_y(x)}\beta_lr_l(x)$,
so the pieces through $x$ are partitioned into groups with sums in $\{0\}\cup\mu_4$. By Lemma 2.2
no single term is integral, so no group is a singleton. Multiplicities: piece basis $\le3$;
with $\sigma$'s, $4$ occurs only at $H^{k+1}$ or $N^{k+1}$ under $\{B^k,\sigma^k\}$, with terms of
valuations $w-2,w-2,w,w+2$ ($w=v(x_{B^k})<0$) whose two deepest sum to $\pm e\,x_{B^k}$
(valuation $w$): every 2+2 split has a non-integral pair. So each point carries one group and
$c(x)\in\{0\}\cup\mu_4$. $\square$

**Theorem 3.2 (one ancilla, every lift type; Proved for $L\ge2$).** Let $D\subset\mathbb Z[i]$ be a
value set whose nonzero elements lie in at most two $\mu_4$-classes (true for $D_1=\{0,1,2\}$,
$D_{\pm i}=\{0,1,\pm i,1\pm i\}$, $D_{-1}=\{0,\pm1\}$). Every $c\in V$ with values in $D$ has
$\chi(c)\le M-1$. Hence (Lemma 1.1) no $0/1$ vector on $n+1$ qubits contracts losslessly onto
any $c\in V$ with $\chi(c)=M$, whatever the lift (graph, $\sigma=2$, $\sigma=1\pm i$, doubled flats).
*Proof.* Budget: root block owns $4$ pieces, non-leaf blocks $2$, leaves $1$. Root: $c|_{G_0}=\gamma
\mathbf 1_{G_0}+(\alpha_1-\gamma)\mathbf 1_{F^0_1}+(\alpha_2-\gamma)\mathbf 1_{F^0_2}$, $\le3$. Blocks $T^k_a$,
$k\le L-2$: two cells, both flats, $\le2$. Pair $(T^{L-1}_a,T^L_a)$, budget $3$: if the leaf costs
$\le1$ (values $h,n$ with a zero, equal, or ratio in $\mu_4$), done ($\le2+1$). Otherwise $h,n\neq0$
lie in the two different classes. If both parent cell values equal $p\ne0$, the parent costs $1$
and the leaf $2$. Else some parent cell $G\in\{H^{L-1},N^{L-1}\}$ has value $p$ with $p=0$ or $p$ in
the class of a leaf value $\ell$; write $c|_{T^L}=\ell\mathbf 1_{T^L}+(\ell'-\ell)\mathbf 1_C$ and
$c|_{T^{L-1}}=p\mathbf 1_G+p'\mathbf 1_{O}$; $p\mathbf 1_G+\ell\mathbf 1_{T^L}$ is one state on the flat
$\mathrm{supp}B^{L-1}$ or $\mathrm{supp}\,\sigma^{L-1}$ (Lemma 1.1 of S1060), so the pair costs $\le1+1+1$.
Total $\le3+4(L-2)+6=M-1$. $\square$
*$L=1$ (Proved for the three one-ancilla sets).* Write $c|_{G_0}=\gamma\mathbf 1_{G_0}+\sum_ad_a\mathbf 1_{F^0_a}$,
$d_a=\alpha_a-\gamma\in D-D$. For $D_1,D_{\pm i},D_{-1}$ the nonzero elements of $D-D$ lie in the
same two classes as those of $D$ ($\{1\},\{2\}$, resp. $\mu_4$ and $\varpi\mu_4$). A leaf of cost $2$
has values in both classes, so $d_a\mathbf 1_{F^0_a}+\ell\mathbf 1_{T^1_a}$ (flat $\mathrm{supp}B^0_a$) is one
state for a suitable leaf value $\ell$, plus the residual: strand cost $\le2$; a leaf of cost $\le1$
plus $d_a\mathbf 1_{F^0_a}$ costs $\le2$. Total $\le1+2+2=5=M-1$. $\square$
Theorem 3.2 also covers the two-ancilla functionals $\varphi=(1,1,-1,-1)$ ($D=\{0,\pm1,\pm2\}$)
and $\varphi=(1,i,-1,-i)$ ($D=\{a+bi:|a|,|b|\le1\}$) for $L\ge2$ (two classes, `r29_47_phis.py 2`).

**Theorem 3.3 (product lifts, any number of ancillas; Proved).** Call $\tilde t=\sum_l\gamma_l
g_l\otimes r_l$ (piece basis $r_l$, $g_l$ stabilizer states on $k$ ancillas) a product lift; its
slices $t_y=\sum_l\gamma_lg_l(y)r_l$ are $0/1$ vectors of $V$ and $c=\sum_y\varphi(y)t_y$. If
$e^{\min}(V,c)\ge2L+1$ then $\chi(c)\le M-1$; so no product lift of a deep vector is lossless.
*Proof.* Leaf of strand $a$, $B=B^{L-1}_a$, $u'=u'^L_a$: for a $0/1$ slice with leaf values
$(h_y,n_y)$, $x_B(t_y)=\frac e2(h_y+n_y)$, $x_{u'}(t_y)=\frac e2(h_y-n_y)$. The column
$(x_B(t_y))_y=\gamma_Bg_B$ has nonzero entries of one modulus. Modulus $1$ makes
$x_B(c)=\sum\varphi(y)x_B(t_y)$ integral, against Lemma 2.2. So the entries are $\pm\frac12$ on
$Y=\{y:h_y\ne n_y\}=Y_H\sqcup Y_N$ and $0$ elsewhere (no $(1,1)$ slices), $Y$ is a flat, and
$h+n=\langle\varphi,\mathbf 1_Y\rangle$, $h-n=\langle\varphi,\mathbf 1_{Y_H}-\mathbf 1_{Y_N}\rangle$, where
$h,n$ are the leaf values of $c$; the second vector is $\propto g_{u'}$, a stabilizer state on $Y$.
Sums of a stabilizer state over a flat lie in $\{0\}\cup\mu_4\varpi^j$. Lemma 2.2 gives
$v(h+n)\le1$. If $h=n$ the leaf costs $1$. Else $v(h-n)=v(h+n)=j\in\{0,1\}$ ($h-n\equiv h+n\bmod2$):
$h+n=u\varpi^j$, $h-n=u'\varpi^j$, and integrality of $h,n$ forces $u'=\pm u$ (then $hn=0$) or,
for $j=1$, $u'=\pm iu$ (then $h,n$ are units with $h/n=\pm i$). Every leaf costs $1$, so the
block count gives $\chi(c)\le3+4(L-1)+2=M-1$. $\square$
(Scope: piece basis, and bases in which triple $L-1$ is $\{u',B\}$ or $\{u',\sigma\}$, where the
column at the leaf is still $\pm x_{B^{L-1}}$. Under $\{B^{L-1},\sigma^{L-1}\}$ the leaf columns mix
in parent values; not covered.)

## 4. Computations (Computed; exact integer relation, exact depth, explicit decompositions)

`scripts/r29_47_vals.py m L seed trials rand DSET` builds route 03 chains, enumerates
$V\cap D^{\text{atoms}}$ exactly (meet in the middle over the two strands on the integer relation;
$\gamma$ is free), computes $e^{\min}(V,c)$ by Lemma 2.1 (exact rationals) and an explicit upper
bound on $\chi(c)$: the edge DP (root $A\mathbf 1+Bu^0$, block constants $\beta\in\{a+bi:|a|,|b|\le2\}$,
glue through $\mathrm{supp}B^{k-1}$ or $\mathrm{supp}\,\sigma^{k-1}$; each term is a stabilizer state by
S1060 Lemma 1.1). Validation: `DSET=phi:0` (0/1 vectors) gives $27$ and $15$ vectors at $L=1$
(route 36's counts), max depth $4$, max bound $5=2L+3$ (S1060).

| $L$ ($M$) | $D$ | chains | $|V\cap D|$ | max depth | max DP bound |
|---|---|---|---|---|---|
| 1 (6) | $\{0,1,2\}$ | 3 | 296, 125, 296 | 4 | 5 |
| 1 (6) | $D_i$ | 3 | 783, 255, 783 | 4 | 5 |
| 2 (10) | $\{0,1,2\}$ | 2 | 9542, 11642 | 6 | 9 |
| 2 (10) | $D_i$ | 2 | 35343, 46655 | 6 | 9 |
| 3 (14) | $D_i$ | 2 | 1048575, 283023 | 8 | 11 |
| 3 (14) | $\{0,1,2\}$ | 2 | 210977, 68756 | 8 | 11 |
| 1 (6) | $\{0..4\}$ ($\varphi=\mathbf 1$, $k=2$) | 2 | 6104, 1854 | 4 | **7** (1456, 236 with bound $\ge6$, depth 4) |
| 2 (10) | $\{0..4\}$ | 1 | 1408039 | 6 | **11** (39708 with bound $\ge10$, depth up to 6) |

($|V\cap D_i|=1024^2-1$: the pairs $(a,b)$ of $0/1$ vectors of $V$, as Section 1 predicts.)
Also at $L=1$: $\varphi=(1,1,1,-1),(1,1,i,i),(1,1,i,-i)$ all have depth-$4$ vectors with bound $\ge M$.

**Computed 4.1.** One ancilla: every vector of $V\cap D_u^{\text{atoms}}$ has an explicit decomposition
with $\le M-1$ terms ($L\le3$, all instances), confirming Theorem 3.2 (with room: $M-3$ at $L=3$).
**Computed 4.2.** Two ancillas: the value reduction no longer excludes anything; full-depth
vectors with no decomposition below $M$ found by the DP exist at $L=1,2$. So at $k\ge2$ only the
*structure* of the lift can exclude losslessness (Theorems 3.1, 3.3 do so for graph and product lifts).
**Computed 4.3 (two-ancilla product lifts).** `scripts/r29_47_prod.py 4 1 s 2`, $s=1,3$: all ordered
4-tuples of $0/1$ vectors of $V$ with stabilizer columns ($9596$, $1584$ tuples), four functionals
$\varphi$ with $>2$ classes: every depth-$4$ contraction has bound $\le5$; vectors with bound $\ge6$
have depth $\le2$. Agrees with Theorem 3.3.

## 5. What is settled (scope)

For a non-degenerate two-strand chain span $V$ with $L\ge1$ levels and any $c\in V$:
1. one ancilla, any lift (graph, $\sigma=2$, $\sigma=1\pm i$, doubled flats): $\chi(c)\le M-1$ whenever
   $c$ is a contraction of a $0/1$ vector; no lossless one-ancilla lift exists (Theorem 3.2);
2. any number of ancillas, graph lifts of a ray-basis decomposition, $e^{\min}(V,c)\ge2L+1$: forces
   $c$ unit-supported, so lossy (Theorem 3.1);
3. any number of ancillas, product lifts (piece basis), $e^{\min}(V,c)\ge2L+1$: lossy (Theorem 3.3).
So S1330 is answered **No** for one ancilla (all $L$, all lift types), and for graph and product
lifts with any number of ancillas. Not settled: $k\ge2$ lifts mixing $\sigma_l\ne1$ and cancelling
fibres, and product lifts in ray bases using $\{B^{L-1},\sigma^{L-1}\}$.

## 6. Residual questions

**Question 6.1 (card S1546).** Two ancillas. Is there a $0/1$ vector $\tilde t$ on $n+2$ qubits
with $\chi(\tilde t)=M$ contracting to a $c\in V$ with $e^{\min}(V,c)=2L+2$ and $\chi(c)=M$? Smallest
case $L=1$ ($n=5$, $7$ qubits), e.g. through $\varphi=\mathbf 1$ onto the depth-4 vectors of
Computed 4.2. Necessary local facts (Sketch, from Lemma 2.2): every point of $\bigcup\mathrm{supp}\,\tilde s_l$
is covered by $\ge2$ lifted states; at the two-piece points of levels $<L$ the coordinates have
valuation $\le-3$, which forces (without cancelling fibres) the two fibres to be proportional,
the fibre of $\tilde t$ to be the indicator of a flat $Y_x$, and $c(x)\in\{0\}\cup\mu_4\varpi^j$.
At the leaves ($v=-1,-2$) proportionality is not forced; this is where a lossless mixed lift
would have to live.

## 6b. Claims with labels

| # | claim | label | card |
|---|---|---|---|
| 1.1, 1.2 | value reduction $c\in D_\varphi$; graph lifts of rank-$M$ decompositions are lossless iff $0/1$ | Proved | S1540 |
| 2.1, 2.2 | $L_S=L_B$; deep vectors have no integral coordinate in any ray basis | Proved | S1541 |
| 3.1 | graph lifts, any $k$, depth $\ge2L+1$: $c$ unit-valued, $\chi(c)\le2L+3$ | Proved | S1542 |
| 3.2 | one ancilla, any lift: $\chi(c)\le M-1$ for $c\in V\cap D_u$ | Proved ($L\ge2$ general, $L=1$ for the four sets) | S1543 |
| 3.3 | product lifts, any $k$, depth $\ge2L+1$: leaves cost $1$, $\chi(c)\le M-1$ | Proved (piece basis and $\{u',\cdot\}$ bases) | S1544 |
| 4.1-4.3 | enumerations $L\le3$; two-ancilla value sets unexcluded; two-ancilla product lifts $L=1$ | Computed | S1545 |
| 6.1 | mixed lifts with $k\ge2$ | Question (local picture: Sketch) | S1546 |

Not done: a two-ancilla mixed-lift search (needs the $k=2$ lift menu, Section 6); certified
$\chi(c)=M$ for any specific $c$ (no tool); referee of S1540-S1544.

## 7. Commands and logs

All from the repo root, laptop only (no box use; every job $\le0.15$ GiB).
- `uv run --with numpy python scripts/r29_47_vals.py 4 1 1 2 rand phi:0 3` (validation on $0/1$ vectors)
- `uv run --with numpy python scripts/r29_47_vals.py 4 1 1 3 rand 1 4`; `... 4 1 1 3 rand i 4`
- `uv run --with numpy python scripts/r29_47_vals.py 5 2 1 2 rand 1 4`; `... 5 2 1 2 rand i 4`
- `uv run --with numpy python scripts/r29_47_vals.py 4 1 1 2 rand phi:0,0,0,0 3` (also `phi:0,0,0,2`, `phi:0,0,1,1`, `phi:0,0,1,3`)
- `uv run --with numpy python scripts/r29_47_phis.py 1`; `... r29_47_phis.py 2` (value-set classes)
- `uv run --with numpy python scripts/r29_47_prod.py 4 1 1 2`; `... 4 1 3 2` (two-ancilla product lifts)
- watchdog `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_47_vals.py 6 3 1 2 rand i 5` > `logs/r29_47_vals_L3_i.log`;
  `... r29_47_vals.py 6 3 1 2 rand 1 5` > `logs/r29_47_vals_L3_1.log`; `... r29_47_vals.py 5 2 1 1 rand phi:0,0,0,0 4` > `logs/r29_47_vals_L2_1111.log`.

## Hand-back

1. **S1330 with one ancilla: No, for every $L$, every lift type (Theorem 3.2, S1543).** A contraction
   of a $0/1$ vector through $\varphi$ has values in $D_\varphi$ (S1540); for one ancilla the nonzero
   values lie in two $\mu_4$-classes, and a budget count with S1060's glued flats gives
   $\chi(c)\le M-1$ for **every** $c\in V$ with such values. So no $c$ with $\chi(c)=M$ (deep or not)
   is a one-ancilla contraction of a $0/1$ vector. This covers graph lifts, $\sigma=2$, $\sigma=1\pm i$
   and doubled flats at once, so no backtracking over the 65-option menu is needed. Also covers the
   two-ancilla functionals $(1,1,-1,-1)$, $(1,i,-1,-i)$ for $L\ge2$.
2. **Graph lifts, any number of ancillas (Theorem 3.1, S1542).** If $e^{\min}(V,c)\ge2L+1$, every
   coordinate in every ray basis is non-integral (S1541). In a graph lift that forbids singleton
   groups, and the multiplicities ($\le3$, or $4$ with a non-integral pair split) force one group per
   point. So $c$ is unit-valued and $\chi(c)\le2L+3$ (S0921). No lossless graph lift exists.
3. **Product lifts, any number of ancillas (Theorem 3.3, S1544):** for deep $c$ every leaf of $c$ costs
   one state, so $\chi(c)\le M-1$. Extends S1326 to all $L$ and $k$. (Scope: piece basis and bases
   with $\{u',B\}$ or $\{u',\sigma\}$ at triple $L-1$.)
4. **Computed (S1545).** The enumeration of $V\cap D^{\text{atoms}}$ is exact; depths are exact (S1541:
   $L_S=L_B$); upper bounds come from an edge DP. One ancilla, $L=1,2,3$: every vector has a
   decomposition with $\le M-1$ terms ($\le M-3$ at $L=3$). Two ancillas, $\varphi=(1,1,1,1)$: many
   full-depth vectors are not excluded ($L=1$: 1456 and 236; $L=2$: 39708). Two-ancilla
   *product* lifts at $L=1$: every depth-4 contraction has $\le5$ terms.
5. **Certification:** no specific $c$ is shown to have $\chi(c)=M$. Every result here is an
   upper bound over the whole finite candidate set, so none is needed.
6. **Residual (Question, S1546):** lifts with $k\ge2$ ancillas mixing $\sigma_l\ne1$ and cancelling
   fibres (and product lifts in $\{B^{L-1},\sigma^{L-1}\}$ bases). The value lever is gone there
   (4.2). The local picture (Sketch): two-piece points at levels $<L$ are forced to monomial values
   $\{0\}\cup\mu_4\varpi^j$, while leaves and cancelling fibres are free. A lossless lift would have
   to live there. Smallest test: $L=1$, $k=2$, 7 qubits, $\varphi=\mathbf 1$.
7. **Reading:** for the 0/1 route the one-ancilla and graph/product obstructions are of the same
   kind as S0921/S1060 (unit values on leaves). Depth itself forces them: S1541 turns
   "$e^{\min}\ge2L+1$" into "no integral coordinate", and that is what kills graph and product lifts.
8. Needs: a referee for S1540-S1544 (short; the multiplicity-4 case of S1542 and the $L=1$
   paragraph of S1543 are the delicate steps). Scripts: `scripts/r29_47_vals.py`,
   `scripts/r29_47_prod.py`, `scripts/r29_47_phis.py`.
