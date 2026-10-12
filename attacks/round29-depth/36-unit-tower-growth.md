# Route 36: tower growth for unit-valued targets

Status (2026-10-10, done): (G) refuted as stated (sieve towers: one class, free runs);
carry inheritance refuted; Proved a lossless-contraction lemma (S1320) showing $0/1$ values
trade for qubits, so S0925 is a statement about ranks of $0/1$ lifts; computed that
one-ancilla lifts of $V_4$ and product lifts of two-strand chains ($L\le3$) are lossy.
S0925 open. Cards S1320 to S1330 in `cards-36/`.

Round: attacks/round29-depth. Id block S1320 to S1339. Cards in cards-36/.

## 0. Target and setting
(G): |W_{j+c}| >= (1+delta)|W_j| in the tower normal form of a rank-attaining
decomposition of a 0/1 (unit-valued) target; gives e <= C log2 M and S0925.

## 1. Inputs used (cards)

S0164/S0165/S0169 (classes, carries, tower), S0125 + S0940 (sieve towers, $V_4$),
S0583 ($u'\otimes u'$), S0586 + S1141 (restriction lemmas), S0373 (slices),
S0240 + S0101 (Nakayama form $e^{\min}(V,t)=\min\{e:\varpi^et\in L_S(V)\}$),
S0380/S0381 (generic integral targets), S0921/S1060/S1220 (chain rank counts).

## 2. Two preliminary refutations

**Refuted 2.1 (per-level growth (G)).** In the sieve tower $V_2^{\otimes m}$
(S0125, rigid, so the product basis is lattice-maximal, $L_S=L_B$) the $0/1$ target
$t_2^{\otimes m}=2^{-m}\sum s_{i_1}\otimes\dots\otimes s_{i_m}$ has all $2^m=M$
coefficients of valuation $-2m$: a single class $W_0=\dots=W_{2m-1}=[M]$, depth
$2m=2\log_2M$, every level $1,\dots,2m-1$ free (S0173). Same for $V_4^{\otimes m}$
(S0940; the cell indicator $\mathbf 1_{C_{00}}$ has coefficients $\frac14(1,1,1,1)$).
So no inequality $|W_{j+c}|\ge(1+\delta)|W_j|$ with fixed $c$ holds, even in the
examples that attain the conjectured law $2\log_2M$. (These $0/1$ vectors need not be
rank-attaining in these spans; for $m=2$, $V_2^{\otimes2}$ is rank-attaining for
$t_2\otimes t_2$ for every $n_0\ge4$ by S0581, and the class profile is $(4,4,4,4)$.)
Depth comes from free runs (bounded by $a_{\max}(V_{W_j})$, S0173(1)) and nesting steps;
any growth lemma can only count nesting steps, and the free runs are the single-class law
S0390, open. The only form of (G) compatible with the towers is
"$e\le C\log_2|W_{e-1}|$", which already implies S0925 ($|W_{e-1}|\le M$).

**Refuted 2.2 (carry inheritance).** The top carry $c_{e-1}=t-\sum_{v(b_l)\ge0}b_ls_l$
of a $0/1$ target is not $0/1$. In the second decomposition of S0583,
$a=\frac12(-1)^{x_0x_1}+\frac12(-1)^{x_2x_3}+\delta_{1111}$ (rank-attaining, depth 2),
$g=\varpi^2b$ gives $J_0=\{1,2\}$, $J_1=\emptyset$ ($v(g_3)=2=e$, so $\delta_{1111}$ is in no class), and
$c_1=\frac12((-1)^{x_0x_1}+(-1)^{x_2x_3})$ takes the value $-1$ at $1111$
(values $\{0,\pm1\}$). The gluing step of S1060 needs $\{0,u\}$ values, so it does not
apply to $c_1$. Mod $\varpi$ every integral vector is $0/1$ over $\mathbb F_2$, so the
"mod $\varpi$" version is vacuous; beyond the top level the carries
$c_{j-1}=\varpi c_j-\sum_{J_j}g'_hs_h$ have no value constraint at all.

## 2b. Lossless contraction (the main tool of this route)

Notation. $\varphi\in(\mu_4\cup\{0\})^{2^k}$ an unnormalised stabilizer state on $k$
ancilla qubits; $\Phi_\varphi:\mathbb Q(i)^{2^{n+k}}\to\mathbb Q(i)^{2^n}$,
$(\Phi t)(x)=\sum_y\varphi(y)t(x,y)$. Examples: $\varphi=\delta_{y_0}$ is the slice
(restriction) of S0373/S0586; $\varphi=\mathbf 1$ is the marginal $\sum_yt(x,y)$.

**Lemma 2.3 (Proved).** (1) For every stabilizer state $s$ on $n+k$ qubits,
$\Phi s=0$ or $\Phi s=\sigma s'$ with $s'$ an unnormalised stabilizer state on $n$
qubits and $\sigma\in\mathbb Z[i]\setminus0$. (2) For every stabilizer-spanned $V$ and
$t\in L_V$: $\Phi V$ is stabilizer-spanned, $\Phi t\in L_{\Phi V}$ and
$e^{\min}(\Phi V,\Phi t)\le e^{\min}(V,t)$. (3) If $\chi(\Phi t)=\chi(t)$, then $\Phi$
maps every rank-attaining span $V$ of $t$ isomorphically onto a rank-attaining span of
$\Phi t$, a rank-attaining decomposition $t=\sum b_ls_l$ to the rank-attaining
decomposition $\Phi t=\sum_l(b_l\sigma_l)s'_l$, and
$e^{\min}(V,t)\ge e^{\min}(\Phi V,\Phi t)\ge e^{\min}(\Phi t)$; so $e^{\min}(t)\ge e^{\min}(\Phi t)$.

*Proof.* (1) $\bar\varphi$ is a stabilizer state; pick a Clifford $C$ on the ancilla
with $C^{-T}\varphi\propto\delta_0$, i.e. $\Phi=(\mathrm{id}\otimes\delta_0^T)(\mathrm{id}\otimes C)$
up to a nonzero scalar; $(\mathrm{id}\otimes C)s$ is a stabilizer state and its
$y=0$ slice is $0$ or a stabilizer state (S0373(1), $k$ times). So $\Phi s$ is $0$ or
a scalar multiple of a stabilizer state, hence $\Phi s=\sigma s'$ with $s'$ in the
$\mu_4$ normal form of S0100. $\Phi s(x)$ is a sum of products of elements of
$\mu_4\cup0$, so lies in $\mathbb Z[i]$; at a point of $\mathrm{supp}\,s'$,
$\sigma=\Phi s(x)/s'(x)\in\mathbb Z[i]$. (2) By (1), $\Phi(\Sigma(V))\subseteq
R\,\Sigma(\Phi V)\cup\{0\}$ and these images span $\Phi V$; so $\Phi V$ is
stabilizer-spanned and $\Phi(L_S(V))\subseteq L_S(\Phi V)$. $\Phi$ maps $R^{2^{n+k}}$
into $R^{2^n}$, so $\Phi t\in L_{\Phi V}$. By S0101, $\varpi^et\in L_S(V)$ for
$e=e^{\min}(V,t)$; then $\varpi^e\Phi t\in L_S(\Phi V)$, so
$e^{\min}(\Phi V,\Phi t)\le e$. (3) $\chi(\Phi t)\le\dim\Phi V\le\dim V=\chi(t)=\chi(\Phi t)$,
so $\Phi|_V$ is injective and $\Phi V$ is a $\chi(\Phi t)$-dimensional stabilizer-spanned
space containing $\Phi t$; the images of a basis are a basis. Combine with (2). $\square$

This is S0586 with the restriction replaced by any stabilizer contraction. The point
is the marginal: restrictions of $0/1$ vectors are $0/1$, marginals are not.

**Definition 2.4.** A *lossless $0/1$ lift* of an integral $c$ on $n$ qubits is a
$0/1$ vector $\tilde t$ on $n+k$ qubits with $\Phi_\varphi\tilde t=c$ for some $\varphi$
and $\chi(\tilde t)=\chi(c)$.

**Corollary 2.5 (Proved).** If $c$ has a lossless $0/1$ lift $\tilde t$ then every
rank-attaining span $\tilde V$ of $\tilde t$ satisfies
$e^{\min}(\tilde V,\tilde t)\ge e^{\min}(c)$, hence
$A_{01}(M)\ge\sup\{e^{\min}(c):\ c\ \text{integral},\ \chi(c)=M,\ c\ \text{has a lossless 0/1 lift}\}$.
In particular, if the integral vector of S0381 built on a two-strand chain span with $L$
levels (S0663: unique rank-attaining span, $e^{\min}=(M+2)/2$, $M=4L+2$) had a lossless $0/1$
lift, then $A_{01}(M)\ge(M+2)/2$ at that $M$; for one $L\ge3$ this exceeds $2\log_2M$, and for
all $L$ it refutes S0925 and S0627.

**Corollary 2.6 (Proved; where unit values must enter).** Call a lift of a
decomposition $c=\sum_l\beta_ls_l$ a *graph lift* if $\tilde s_l$ are stabilizer
states with $\Phi\tilde s_l=s_l$ ($\sigma_l=1$) and $\tilde t=\sum\beta_l\tilde s_l$
is $0/1$. If $\chi(c)=M$, a graph lift is a rank-attaining decomposition of the $0/1$
vector $\tilde t$ with *the same coefficient vector*, hence the same valuation classes
$J_j,W_j$ and depth. Therefore any statement about the valuation profile of
rank-attaining decompositions that holds for all $0/1$ targets (for example (G), or
"$e\le C\log_2M$" for every rank-attaining decomposition) also holds for every
rank-attaining decomposition of an integral vector that admits a graph lift. (Reading,
Sketch: a proof of S0925 must therefore contain an obstruction to lifting deep integral
decompositions losslessly; the $0/1$ values can act through the rank of lifts, as in
S0921, S1060, S1220, and not through valuation data alone.)

## 3. Lifts in the smallest deep span: $V_4$ (computations)

$V_4$ (S0940): rigid, 4 qubits, basis $s_l$ = the four characters of $(q_1,q_2)$, all of
full support; $V_4$ = all cell-constant functions; for a cell vector $c$,
$\beta=\frac14Hc$, and $e^{\min}(V_4,c)=-\min_lv(\beta_l)$ ($L_S=L_B$).

**Lemma 3.0 (Proved; one-ancilla lift options).** Let $s=\tau\mathbf 1_{\mathbb F_2^n}$ be a
full-support stabilizer state and $\varphi=(1,\varphi_1)$, $\varphi_1\in\mu_4$. The
stabilizer states $\tilde s=|0\rangle u+|1\rangle v$ on $n+1$ qubits with
$u+\varphi_1v=\sigma s$ ($\sigma\ne0$, up to a global scalar) are exactly: $u=s,v=0$ or
$u=0,v=s/\varphi_1$ ($\sigma=1$); $u=s\mathbf 1_H$, $v=s\mathbf 1_{H^c}/\varphi_1$ for an
affine hyperplane $H$ ($\sigma=1$); $u=s$, $v=s/\varphi_1$ ($\sigma=2$);
$u=s\,i^f$, $v=s\,i^{1-f}/\varphi_1$ with $f$ an affine Boolean function ($\sigma=1+i$).
*Proof.* By S0373(1)(2) $u,v$ are $0$ or stabilizer states and, if both are nonzero,
$v=\mu X^\alpha Z^zu$, so $|\mathrm{supp}\,u|=|\mathrm{supp}\,v|$. Full support of
$u+\varphi_1v$ forces $\mathrm{supp}\,u\cup\mathrm{supp}\,v=\mathbb F_2^n$: either one slice
is $0$, or the supports are complementary hyperplane cosets (values forced:
$u=\sigma s$ there, $v=\sigma s/\varphi_1$ there, a valid pair because $s(x)/s(x+\alpha)$
is an affine sign), or both are full; then $|u(x)|=|v(x)|=1$ and
$u(x)+\varphi_1v(x)\in\{0,2u(x),(1\pm i)u(x)\}$, so either $\varphi_1v=u$ ($\sigma=2$) or
$\varphi_1v(x)/u(x)=\pm i$ pointwise, which with $u,v$ stabilizer is the last family. $\square$

**Computed 3.1.** `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6
scripts/r29_36_lift.py 3` (log `logs/r29_36_lift.log`): for every cell vector
$c=a+\varphi_1b$ with $a,b$ $0/1$ and $\varphi_1\in\{1,-1,i,-i\}$ (all $c$ that a $0/1$
vector on 5 qubits can contract to under $\varphi=(1,\varphi_1)$) with
$e^{\min}(V_4,c)\ge3$, all $65^4$ choices of lift options of Lemma 3.0 were tested
(meet in the middle). Results (3.3).

**Computed 3.3 (one-ancilla lifts of $V_4$).** $\varphi_1=1$ (values $\{0,1,2\}$): $40$
vectors of depth $\ge3$, liftable exactly the $8$ that are already $0/1$ (trivial lift, all
pieces in slice $0$); no vector with a value $2$ lifts. $\varphi_1=-1$: $16$ liftable, all
$\pm$ a $0/1$ vector. $\varphi_1=i$: $192$ tried, $48$ liftable: the trivial ones
($0/1$ or $i$ times $0/1$, depth $4$) and $c=\mathbf 1_A+i\mathbf 1_B$ (cell sets $A,B$,
possibly overlapping; includes $(1+i)\mathbf 1_A$), depth $3$; the first lift found is
always the product lift $\tilde s_l=(|0\rangle\pm|1\rangle)\otimes s_l$ ($\sigma=1\pm i$) with
$a=\mathbf 1_A$, $b=\mathbf 1_B$ whose coefficient vectors satisfy $|\alpha_l|=|\gamma_l|$. $\varphi_1=-i$:
the complex conjugates. So **no one-ancilla lift of $V_4$ keeps depth $4$ except the trivial
ones, and those have $\chi\le3$** (S0589: every $0/1$ vector on $\le4$ qubits has $\chi\le3$).
Ranks of the depth-3 ones: $(1+i)\mathbf 1_A$ has $\chi=\chi(\mathbf 1_A)\le3$ (S0589);
$(0,0,1,i)$ has $\chi\le3$ (3.2); for $(1,i,1+i,1+i)$ the rank-3 search over the first
$3000$ choices of $r_1$ found nothing (incomplete; `... r29_36_rank.py 1 i 1+i 1+i 3000 first`).
Even a lossless one among them would give depth $3<2\log_24$.

**Computed 3.4 (product one-ancilla lifts in two-strand chains).** Product lifts
($\tilde s_l=f_l\otimes s_l$, so $a,b\in V$) of a two-strand chain span need $0/1$ vectors
$a,b\in V$ with $\mu_4$-compatible coefficient vectors and $c=a+\varphi_1b$ with every
coefficient nonzero; losslessness needs $\chi(c)=M$, excluded when route 16's blockwise bound
$\mathrm{UB}(c)<M$. `uv run --with numpy python scripts/r29_36_pairs.py 4 1 1 3` ($L=1$,
$M=6$, three random chains): $27,27,15$ vectors, $80,48,24$ full-coefficient pairs, all with
$\mathrm{UB}<6$. `... r29_36_pairs.py 5 2 1 3` ($L=2$, $M=10$, $a_{\max}=6$): $187$ vectors,
$288$ full pairs each, all with $\mathrm{UB}\le6<10$; profile (seed 1)
$\{(e,\mathrm{UB}):(5,3)^{24},(5,4)^{72},(5,5)^{120},(5,6)^{72}\}$ (identical for seeds 2, 3):
full-coefficient pairs have depth $5=a_{\max}-1$ and lose at least $4$ ranks. ($L=1$: all
depth $3$, $\mathrm{UB}\le4$.)
$L=3$ ($M=14$, $a_{\max}=8$): `uv run --with numpy python -u scripts/run_capped.py --gib 4
--floor 6 scripts/r29_36_pairs.py 6 3 1 2` (log `logs/r29_36_pairs_L3.log`): $1023$ and $325$
vectors, $1568$ and $480$ full pairs, all of depth $7$ and $\mathrm{UB}\le8=(M+2)/2<14$.
So in all $3+3+2$ chains the product lifts lose at least $(M-2)/2$ ranks (by the block
bound), and every full-coefficient pair has the odd depth $a_{\max}-1$. (Only upper bounds on
$\chi(c)$ are used, so these exclusions are rigorous; "full pair" counts are floating-point
filtered, depths exact.)

**Computed 3.2.** `uv run --with numpy python scripts/r29_36_rank.py 0 0 1 i 200`:
the 4-qubit stabilizer rays are enumerated (36720), and $c=\mathbf 1_{C_{10}}+i\mathbf 1_{C_{11}}$
(cell values $(0,0,1,i)$, $e^{\min}(V_4,c)=3$, liftable by 3.1) has $\chi(c)\le3$, e.g.
$c=(1-i)r_4+i\,r_{4016}-r_{17892}$ with $r_4=\delta_{0100}$ (floating residual $10^{-15}$;
the coefficients are in $\mathbb Z[i]$ and the rays have entries in $\mu_4\cup0$, so the
identity is exact).
Method: for each ray $r_1$, rays with proportional images modulo
$\mathrm{span}(c,r_1)$; within a class it suffices to test the first member against each
other one (if all those pairs are degenerate, the whole class lies in
$\mathrm{span}(r_1,r_{m_1})$).

## 4. Where the unit values act (the three approaches of the brief)

**(a) Atoms and carries.** Every element of $V$ is atom-constant, so a $0/1$ target is
$\mathbf 1_U$ for a union $U$ of atoms; this is the only value information in $V$. The
carries (Refuted 2.2) and the classes (Refuted 2.1) carry no trace of it. In a graph
lift the coefficient vector and hence every class and carry valuation is unchanged
(Cor 2.6), while the atoms of the lifted span refine those of $V$. So no argument that
runs on the tower data alone can use the $0/1$ values.

**(b) Dual certificates.** If $\psi$ certifies $e^{\min}(\Phi\tilde V,c)\ge a$ in the sense
of S0240(2), then $\tilde\psi(x,y)=\psi(x)\varphi(y)$ satisfies
$\tilde\psi(\tilde t)=\psi(c)$ and $\tilde\psi(\tilde s)=\psi(\Phi\tilde s)$, so it certifies
$e^{\min}(\tilde V,\tilde t)\ge a$ (this is Lemma 2.3(2) in dual form). The value
$\tilde\psi(\tilde t)=\sum_{(x,y)\in\mathrm{supp}\,\tilde t}\psi(x)\varphi(y)$ is a sum over
the support, as for any $0/1$ target, but it is the pull-back of an arbitrary integral
certificate. So "certificates of $0/1$ targets are sums over supports" adds nothing.

**(c) Separation (S0126).** It is pointwise and holds for every integral target; under a
lift a pair $x,x'$ separated by one piece in $V$ is separated by one piece upstairs at
each pair of lifted points, so it neither gains nor loses.

**Lemma 4.1 (co-grouping; Proved).** In a graph lift ($\tilde s_l(x,y)=s_l(x)\epsilon_l(x)
[y=\Lambda_l(x)]$, $\Lambda_l:A_l\to\mathbb F_2^k$ affine, $\epsilon_l$ a Clifford phase with
$\varphi(\Lambda_l(x))\epsilon_l(x)=1$, so $\Phi\tilde s_l=s_l$) put
$G_y(x)=\{l:x\in A_l,\Lambda_l(x)=y\}$. For every $x$ and $y$ with
$m=\min_{l\in G_y(x)}v(\beta_l)<0$, the number of $l\in G_y(x)$ with $v(\beta_l)=m$ is even.
Consequently, if at a point $x$ exactly two pieces $l,l'$ attain $m(x)=\min_{l\ni x}v(\beta_l)<0$,
then $\Lambda_l(x)=\Lambda_{l'}(x)$; and $E_{ll'}=\{x\in A_l\cap A_{l'}:\Lambda_l(x)=\Lambda_{l'}(x)\}$
is a flat, so it contains the affine hull of all such points.
*Proof.* $\tilde t(x,y)=\sum_{l\in G_y(x)}\beta_ls_l(x)\epsilon_l(x)\in\{0,1\}$ is a
decomposition of an integral value with unit pieces; S0144 at the single point. $E_{ll'}$
is the solution set of an affine equation on the flat $A_l\cap A_{l'}$. $\square$

**Reading (Sketch).** At a multiplicity-2 deep point the two deepest pieces must travel
together. In the sieve pair this forces $\Lambda_1=\Lambda_2$ on the whole flat, so the lift
of the pair is again a sieve pair and nothing is gained. In a chain the pairs
$(B_{F_b},u'_b)$ sit on the protrusion flats $S_b$; if their deep points span $S_b$
affinely they are co-grouped on all of $S_b$, the graph of $\Lambda$ over $S_b$ is a flat on
which $\tilde t$ is a unit-valued function on two cosets, and the edge lemma (S1060 Lemma
1.1) applies upstairs. This is the mechanism by which the rank count could survive every
graph lift. It is **not** proved: (1) deep points of multiplicity $\ge4$ allow a group to
split into two even halves; (2) the non-graph lift options (Lemma 3.0: $\sigma=2$,
$\sigma=1\pm i$, extensions to a doubled flat) change the coefficients and are not covered;
(3) the edge count must then be re-derived for the lifted family, which is not literally a
same-mode chain. Note that Lemma 4.1 itself uses only integrality of $\tilde t$; the $0/1$
values would enter only in the edge lemma upstairs.

## 5. Test cases of the brief

- Sieve pair ($M=2$, $e=2$): $W_0=W_1=\{1,2\}$, one class, one free level. Lifts: by
  Lemma 4.1 every graph lift moves the pair as a unit (all points are 2-deep points).
- $u'\otimes u'$ (S0583, $M=3$, $e=2$): both decompositions have $W_0=W_1$ of size $2$ and
  one shallow piece; in the second the carry takes the value $-1$ (Refuted 2.2).
- Sieve square $t_2\otimes t_2$ in $V_2\otimes V_2$ (rigid): profile $(4,4,4,4)$, one class,
  three free levels; depth $4=2\log_2M$. (G) fails, the target law holds.
- $(10,2)$ witness (S0765): real span, so every class jump is even (S0763(c)); depth $2$,
  $W_0=W_1$. Nothing to test.
- Two-strand chains with generic integral targets (S0663, S0381): depth $(M+2)/2$, so the
  classes grow by $O(1)$ per level (pigeonhole: $|W_{e-1}|\le M=2e-2$); (G) fails, as it
  must for integral targets. The step of the argument that would have to use unit values is
  the losslessness of a lift (Cor 2.5/2.6), equivalently the edge lemma upstairs.

## 6. The precise failure point and the smallest test cases

**Statement of the failure point (Proved as Cor 2.5/2.6 + Lemma 2.3).** $0/1$ values can be
traded for qubits: a contraction with a stabilizer functional maps $0/1$ vectors onto
integral vectors with arbitrary bounded values, never raises $e^{\min}$, and preserves the
coefficient vector of a graph-lifted decomposition. So the class/carry/tower data of
rank-attaining decompositions of $0/1$ targets are exactly those of the integral
decompositions that admit a lossless $0/1$ lift. Reading (Sketch, not a theorem): a proof
of S0925 has to show that deep integral decompositions do not lift losslessly, i.e. it has
to bound the *rank* of the lifted $0/1$ vector from above, as S0921/S1060/S1220 do for
chains; valuation data plus "$t$ is $0/1$" cannot suffice, because (G)-type statements about
the valuation profile transfer verbatim to every graph-liftable integral decomposition.

**Conjecture 6.1 (card S1322).** Integral vectors with a lossless $0/1$ lift have
$e^{\min}(c)\le C\log_2\chi(c)$. **Proved:** S0925 implies it (S1323: map a rank-attaining
span of the lift down by Lemma 2.3(3)), and it implies S0627 (S1324: take $k=0$). It is
the $0/1$ log law with the lifting made explicit.

**What is excluded so far (Computed).** No nontrivial one-ancilla lift of $V_4$ keeps depth
$4$ (3.3); product one-ancilla lifts of two-strand chains at $L=1,2,3$ lose at least
$(M-2)/2$ ranks (3.4).

**Smallest potential counterexamples.** (i) To the $2\log_2M$ law (S0426 in $0/1$ form):
a lossless lift of a depth-$8$ integral vector of a two-strand chain with $L=3$ ($m=6$,
$M=14$, $8>2\log_214\approx7.6$), on $8+k$ qubits; product one-ancilla lifts are excluded
(3.4), non-product one-ancilla lifts (graph splits by hyperplanes of the piece flats,
$\sigma=1\pm i$ phase pairs, $\sigma=2$ doubled-flat extensions; the complete list is the
analogue of Lemma 3.0, see Section 7) are untested. (ii) Towards $A_{01}(4)\ge3$ (open;
S0588 asks for $4$): a lossless lift of a vector of depth $\ge3$ of a 4-dimensional span all
of whose rank-attaining spans are deep; in $V_4$ the one-ancilla candidates are
$c=\mathbf 1_A+i\mathbf 1_B$; the rank of $(1,i,1+i,1+i)$ is the open finite check (3.3), and
$e^{\min}(c)$ would then need all 4-dimensional spans containing $c$.

## 7. One-ancilla lift options for a piece on a flat (for the next search)

**Lemma 7.1 (Proved, same proof as Lemma 3.0).** Let $s$ be a stabilizer state with support
a flat $A$ and $\varphi=(1,\varphi_1)$. The stabilizer states $\tilde s=|0\rangle u+|1\rangle v$
with $u+\varphi_1v=\sigma s$ are, up to scalars: (1) $u=s,v=0$ or $u=0,v=s/\varphi_1$
($\sigma=1$); (2) $u=s\mathbf 1_H$, $v=s\mathbf 1_{A\setminus H}/\varphi_1$, $H$ an affine
hyperplane of $A$ ($\sigma=1$); (3) $u=s$, $v=s/\varphi_1$ ($\sigma=2$), or $u=s\,i^f$,
$v=s\,i^{1-f}/\varphi_1$, $f$ affine on $A$ ($\sigma=1+i$); (4) for a flat
$A'=A\sqcup(A+w)$: $u$ any stabilizer state on $A'$ with $u|_A=s$, and
$v=(-1)^{\mathbf 1_{A+w}}u/\varphi_1$ ($\sigma=2$; the two slices cancel on $A+w$).
*Proof.* Slices have equal or disjoint (parallel) supports (S0373(2)). Disjoint: their union
is $A$, case (2). Equal support $A'$: the ratio $\varphi_1v/u$ takes two values $\{\omega,-\omega\}$
on two cosets of a hyperplane of $A'$ (a Pauli relation), so $u+\varphi_1v$ vanishes exactly
where the ratio is $-1$; support $A$ forces either $A'=A$ with no zero (cases (3), the ratio
$\equiv1$ or $\in\{\pm i\}$) or $\omega=1$ and $A$ a hyperplane of $A'$ (case (4)). $\square$

## 8. Claims with labels

| # | claim | label |
|---|---|---|
| 2.1 | per-level growth (G) | **Refuted** (sieve towers: one class, free runs) |
| 2.2 | top carry of a $0/1$ target is $0/1$ / unit-valued mod $\varpi$ | **Refuted** / vacuous |
| 2.3 | lossless contraction lemma | **Proved** |
| 2.5 | $A_{01}(M)\ge e^{\min}(c)$ for lossless-liftable $c$; S0381 two-strand vectors with a lift would refute S0925 | **Proved** |
| 2.6 | graph lifts preserve the valuation profile | **Proved** |
| 3.0, 7.1 | one-ancilla lift options | **Proved** |
| 3.1-3.3 | $V_4$: no nontrivial one-ancilla lift of depth $4$; depth-3 lifts $\mathbf 1_A+i\mathbf 1_B$ | **Computed** |
| 3.2 | $\chi(\mathbf 1_{C_{10}}+i\mathbf 1_{C_{11}})\le3$ | **Computed** |
| 3.4 | product one-ancilla lifts of two-strand chains $L\le3$ lose $\ge(M-2)/2$ ranks | **Computed** |
| 4.1 | co-grouping of multiplicity-2 deep pairs in graph lifts | **Proved** |
| 4.1R | rank count survives graph lifts of chains | **Sketch** |
| 6 | a proof of S0925 must bound ranks of lifts | **Sketch** (reading) |
| 6(i),(ii) | smallest test cases | **Question** |

## 9. Commands

- `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_36_lift.py 3 > attacks/round29-depth/logs/r29_36_lift.log 2>&1 &`
- `uv run --with numpy python scripts/r29_36_rank.py 0 0 1 i 200` (hits at $r_1$ index $4$)
- `uv run --with numpy python scripts/r29_36_rank.py 1 i 1+i 1+i 3000 first` (no hit, incomplete)
- full run: `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_36_rank.py 1 i 1+i 1+i 36720 first > attacks/round29-depth/logs/r29_36_rank_1i.log 2>&1 &` (started; result in the log, ends with "done: ... found: N")
- `uv run --with numpy python scripts/r29_36_pairs.py 4 1 1 3`, `... 5 2 1 3`
- `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_36_pairs.py 6 3 1 2 > attacks/round29-depth/logs/r29_36_pairs_L3.log 2>&1 &`

## Hand-back

1. **Goal (G) is false as stated (Refuted 2.1, card S1328 with 2.2).** In the sieve towers $V_2^{\otimes m}$ and
   $V_4^{\otimes m}$ the $0/1$ target has one valuation class of size $M$ and depth
   $2\log_2M$ made entirely of free levels; classes never grow. Any growth lemma can count
   only nesting steps; the free runs are the single-class law S0390 (open).
2. **Carries do not inherit $0/1$ values (Refuted 2.2):** $u'\otimes u'$ (S0583) has a
   rank-attaining decomposition whose top carry takes the value $-1$; "mod $\varpi$" is vacuous.
3. **New tool, Proved (Lemma 2.3, card S1320):** contraction with any stabilizer functional
   $\Phi$ never raises $e^{\min}$, and if $\chi(\Phi t)=\chi(t)$ it maps rank-attaining spans
   onto rank-attaining spans. S0586 is the slice case; the marginal case is new and turns
   $0/1$ vectors into integral vectors with arbitrary bounded values.
4. **Consequence, Proved (S1321):** $A_{01}(M)\ge e^{\min}(c)$ for every integral $c$ with a
   *lossless* $0/1$ lift ($\Phi\tilde t=c$, $\chi(\tilde t)=\chi(c)$); graph lifts keep the
   coefficient vector, hence all classes, carries' valuations and depth. A lossless lift of
   the S0381 vector on a two-strand span (S0663) with $L$ levels gives $A_{01}(4L+2)\ge2L+2$;
   for one $L\ge3$ it breaks the $2\log_2M$ law for $0/1$ targets, for all $L$ it refutes
   S0925 and S0627. Reduction S1323: S0925 implies S1322 ("no deep lossless lifts");
   S1324: S1322 implies S0627.
5. **The precise point where unit values act (Sketch, Section 6):** only in the rank of the
   lifted vector (losslessness), never in valuation data. A proof of S0925 must bound the
   rank of $0/1$ lifts of deep integral decompositions from above, as S0921/S1060/S1220 do
   for chains. Co-grouping (Lemma 4.1, Proved, S1327) is the first step: in a graph lift the
   two deepest pieces at a multiplicity-2 deep point share a slice, so protrusion pairs tend
   to travel together and the edge lemma could apply upstairs (Sketch only).
6. **Computed:** one-ancilla lifts of $V_4$ (complete option list, Lemma 3.0 / 7.1, S1329):
   only trivial lifts keep depth $4$, and they have $\chi\le3$; depth-3 lifts exist
   ($\mathbf 1_A+i\mathbf 1_B$, product lifts); $(0,0,1,i)$ and the $(1+i)\mathbf 1_A$ have
   $\chi\le3$, the others (e.g. $(1,i,1+i,1+i)$) are undecided (S1325).
   Product one-ancilla lifts of two-strand chains, $L=1,2,3$ ($M=6,10,14$), lose at least
   $(M-2)/2$ ranks by route 16's block bound (S1326).
7. **Smallest test cases (Question, S1330):** non-product one-ancilla lifts (Lemma 7.1
   options) of the depth-8 vectors of a two-strand chain with $L=3$ ($M=14$, first place where
   $2\log_2M$ could fail); and $\chi(c)$ for $c=(1,i,1+i,1+i)$ in $V_4$ (full rank-3 search,
   about 80 minutes with `r29_36_rank.py`).
8. **Dichotomy:** nothing here refutes S0925; it shows the $0/1$ lever is a rank lever. Next
   step: a lift search with the Lemma 7.1 options on the $L=3$ chain (meet in the middle over
   $14$ pieces needs pruning by Lemma 4.1), or a proof that the edge count of S1060 survives
   graph lifts (Lemma 4.1 plus multiplicity $\ge4$ points).
9. Needs: a referee for S1320/S1321 (short) and S1327; nothing from other routes.
