# Route 04: mixed lifts with two or more ancillas (S1546)

Status (2026-10-10, done): S1546 answered **No at $L=1$, $k=2$** for all six classes of two-ancilla
functionals and every lift type whose contracted decomposition lies in $V$ (complete exact search,
both chains: no lift in $V$ of any deep vector with edge bound $\ge M$), and **No at $L=1$, $k=3$,
$\varphi=\mathbf 1$**. Any $k$: proved only for twist lifts (Lemma 3.1); the per-$z$ solutions contain
block twists, so the Parseval argument does not close in general. No lossless lift; no SETTLES.
Round 30 route 04, ids S1680-S1684 used, cards in `cards-04/`.

## 0. Setup and conventions

Notation of route 47 / S1540. $V$ a non-degenerate two-strand chain span, $L$ levels, $M=4L+2$,
ray basis $(r_l)$ of $V$ with coordinates $x_l(c)$. A *lift in $V$* of $c\in L_V$ through $\varphi$
is $\tilde t\in\{0,1\}^{2^{n+k}}$ with $\Phi_\varphi\tilde t=c$ and a decomposition
$\tilde t=\sum_{l\le M}\gamma_l\tilde s_l$ with $\Phi_\varphi\tilde s_l=\sigma_lr_l$ (every lossless lift of
a $c$ whose unique rank-attaining span is $V$ is one, S1320(3); at $L=1$ the rays are the pieces).

**Lemma 0.1 (Walsh form; Proved).** Let $\varphi$ have full support ($\varphi(y)\in\mu_4$; the
general case restricts to $\mathbb F_2^n\times\mathrm{supp}\,\varphi$ as in route 50 Lemma 0.1(b)).
Put $\varphi_z(y)=\varphi(y)(-1)^{z\cdot y}$ and $(W\tilde t)(x,z)=\sum_y\varphi_z(y)\tilde t(x,y)$, $z\in\mathbb F_2^k$.
$W=2^{k/2}(I\otimes H^{\otimes k})(I\otimes\mathrm{diag}\,\varphi)$ is a scalar times a Clifford; slice
$z=0$ of $W\tilde t$ is $\Phi_\varphi\tilde t$. Then: lifts in $V$ of $c$ through $\varphi$ correspond
exactly to families of stabilizer states $s'_l$ on $n+k$ qubits with $\mu_4\cup\{0\}$ entries and
$s'_l(\cdot,0)=r_l$, such that $t':=\sum_lx_l(c)s'_l$ satisfies $W^{-1}t'\in\{0,1\}^{2^{n+k}}$.
*Proof.* $W\tilde s_l$ is a scalar multiple of a stabilizer state with slice $0$ equal to $\sigma_lr_l$;
stabilizer states have constant modulus on their support and $r_l$ has $\mu_4$ entries, so
$W\tilde s_l=\sigma_ls'_l$ with $s'_l$ as stated, and $W\tilde t=\sum_l\gamma_l\sigma_ls'_l$, $\gamma_l\sigma_l=x_l(c)$
(independence of the $r_l$). Conversely $W^{-1}s'_l$ is a scalar times a stabilizer state, so
$\tilde t=W^{-1}t'$ has $\chi(\tilde t)\le M$ and $\Phi_\varphi\tilde t=t'(\cdot,0)=c$. $\square$
By S0373(1),(2) every nonzero slice $s'_l(\cdot,z)$ is $\mu P r_l$ ($\mu\in\mu_4$, $P$ a Pauli):
$1+4\cdot2^n$ options per slice.

**Lemma 0.2 (pointwise sets; Proved).** $t'(x,z)=b_z(x)$ lies in
$B_z(c(x)):=\{\sum_y\varphi_z(y)\beta_y:\beta\in\{0,1\}^{2^k},\ \sum_y\varphi(y)\beta_y=c(x)\}$, and the whole column
$(b_z(x))_z$ must be $W$ of a $0/1$ column. In particular $b_z\equiv c\pmod 2$ ($b_z-c=-2\sum_{z\cdot y=1}
\varphi(y)\tilde t(\cdot,y)$). For $\varphi=\mathbf 1$, $k=2$: $B_z(0)=B_z(4)=\{0\}$, $B_z(2)=\{0,\pm2\}$,
$B_z(1)=B_z(3)=\{\pm1\}$ for every $z\ne0$, and $\sum_{z\ne0}b_z(x)^2=c(x)(4-c(x))$ (Parseval).

## 0b. Plan

Per $z\ne0$: enumerate all $(o_l)\in\prod_l(\{0\}\cup\{\mu Pr_l\})$ with $\sum_lx_lo_l\in B_z(c)$
pointwise (meet in the middle, key $\bmod 2$). Then combine the $z$'s: each $s'_l$ a stabilizer
state, columns $W$ of $0/1$. Validation: shallow and $0/1$ $c$ must show lifts (e.g. $c\otimes\delta_0$).

## 1. The L = 1, two-ancilla, phi = (1,1,1,1) case

Scripts: `r30_04_lib.py` (chain, coordinates, options, exact stabilizer test), `r30_04_vals.py`
(verbatim copy of the `r29_47_vals` functions, for the box), `r30_04_zsearch.py` (per-$z$ meet in
the middle), `r30_04_mixed.py` (full search), `r30_04_test.py`, `r30_04_diag.py`, `r30_04_rigid.py`,
`r30_04_struct.py`, `r30_04_fast.py` / `r30_04_fast2.py` (class-based complete search), `r30_04_par.py`
(fast parity sets), `r30_04_parcheck.py`, `r30_04_comb.py`, `r30_04_count.py`, `r30_04_phis.py`
(functional classes), `r30_04_k3.py`, `r30_04_k3comb.py`, `r30_04_k3c.py` ($k=3$), `r30_04_stop.py`
(stops this route's own runaway validation job; used once, see `logs/r30_04_k3c.log`).
Checks (`r30_04_test.py 1 1`, `1 2`): stabilizer test gives $240$ vectors on $2$ qubits and $2025$
($=4\cdot315+765$) with first entry in $\{0,1\}$ on $3$ qubits, as it must; each piece has $129$
slice options; $|V\cap\{0..4\}^{\rm atoms}|=6104$, $1854$ (route 47's counts), depths $0,2,4$ only.
Validation of the full search: the $0/1$ depth-$4$ vector $c$ of chain 1 is found with the lift
$c\otimes\delta_{y=0}$ (slices $|t_y|=(4,0,0,0)$), a lift in $V$ that is lossy ($\chi(c)\le5$, S0921).

Observation (Computed, `r30_04_diag.py 1 1 phi:0,0,0,0 12 1`): for the deep vector
$c=(\alpha_1,h_1,n_1|\alpha_2,h_2,n_2|\gamma)=(0,1,4|0,2,3|1)$ the per-$z$ relaxation
"$b=\sum_lx_lo_l$ integral, $b\equiv c\bmod2$, $|b|\le4$" has exactly $128$ solutions, all of the
form $b=\pm Z^\beta c$, each violating $B_z$ at the $4$ points with $c\in\{3,4\}$. Integrality alone
(no parity) has $>2\cdot10^6$ solutions. This suggests:

**Conjecture R (parity rigidity).** For deep $c\in L_V$ ($e^{\min}(V,c)\ge2L+1$), every tuple
$o_l\in\{0\}\cup\mu_4\{Pr_l\}$ with $\sum_lx_l(c)o_l\in c+2\mathbb Z[i]^{2^n}$ is a common twist
$o_l=\mu Qr_l$ (one $\mu\in\mu_4$, one Pauli $Q$, all $l$). Depends only on $c\bmod 2L_B$.

**Conjecture R is false** (Computed, `r30_04_rigid.py`, `r30_04_struct.py 1 1 4`): the parity
tuple set of a deep class has $128$, $256$, $320$ or $416$ elements, of which $64$ are common
twists; the others are *block twists*: different twists on the root pair plus one strand and on
the other strand (grouping $\{u^0,u'^0,B_1,u'_1\},\{B_2,u'_2\}$), and tuples with a zero option
($o_{B_1}=0$, with $\{u^0,u'^0,u'_2\}$, $\{B_2\}$, $\{u'_1\}$ twisted separately), $64$ each. So the
lift is not forced to be a Clifford image of $c\otimes|0\rangle$, and no clean "any $k$" proof
along this line exists (Sections 4, 5).

## 2. Enumeration of lifts

**Method (complete, Computed).** By Lemma 0.2 every $z$-slice tuple of a lift satisfies
$\sum_lx_lo_l\equiv c\pmod2$; this set depends only on $c\bmod2L_B$, so `r30_04_fast.py` computes
it once per class (meet in the middle over all $129^6$ tuples, $|b|\le40$ asserted, which covers
every tuple since $\sum_l|x_l|<40$), filters it by $B_z(c(x))$ for each $z$, combines the three
$z$'s (columns $=W$ of $0/1$ columns, every $s'_l$ through the exact stabilizer test) and rebuilds
$\tilde t=W^{-1}t'$ (checked $0/1$, $\Phi\tilde t=c$). It agrees with the direct search
`r30_04_mixed.py` on the vectors both ran.

**Result, $\varphi=\mathbf 1$, chain 1** (`r30_04_fast.py 4 1 1 1 phi:0,0,0,0 3 0`, 263 s, 128 real
deep classes): $2840$ deep vectors (all of depth $4$), by edge bound UB
$[\#,\ \text{all }z\text{ nonempty},\ \text{lift in }V,\ \text{lifted }c\text{ of constant modulus}]$:
UB 2: $[8,4,4,4]$; UB 3: $[72,24,4,4]$; UB 4: $[376,52,16,4]$; UB 5: $[1304,76,4,4]$;
**UB 6: $[872,8,0,0]$; UB 7: $[208,0,0,0]$.** No deep vector with UB $\ge M=6$ has a lift in $V$.
Lifts in $V$ of deep vectors exist ($28$), all with UB $\le5$, hence lossy; $12$ of them (UB $4$)
have $c$ of non-constant modulus, so "a lift in $V$ forces $c=\lambda\cdot$unit-valued" is false too
(example $c=(0,2,0|0,1,1|2)$-type, UB $3$, slices of sizes $(8,0,8,0)$: in effect a one-ancilla lift).

**Result, $\varphi=\mathbf 1$, chain 2** (241 s, 128 classes): $840$ deep vectors; UB 3: $[20,8,8,4]$;
UB 4: $[200,28,4,4]$; UB 5: $[432,20,0,0]$; **UB 6: $[180,0,0,0]$; UB 7: $[8,0,0,0]$** ($188$ with
UB $\ge6$, route 47's count). No lift in $V$ of a deep vector with UB $\ge M$.
A third chain (trial 3, `r30_04_fast2.py 4 1 1 3 phi:0,0,0,0 3 0`, 59 s) gives the chain-1 histogram
exactly (presumably an isomorphic chain); route 47 and 50 used trials 1, 2 only for $k=2$.

Faster exact driver `r30_04_fast2.py` (parity sets by `r30_04_par.py`: $G_c$-orbit reduction and a
cached group-$B$ table; checked equal to the direct sets on $6$ complex classes by
`r30_04_parcheck.py`; reproduces the chain-2 histogram above exactly, 60 s instead of 241 s, and
again with the independently vectorised combination step `r30_04_comb.py`).

**Result, $\varphi=(1,1,1,-1)$, chain 1** (51 s): $2840$ deep vectors; UB 2: $[12,8,8,8]$; UB 3:
$[168,112,52,32]$; UB 4: $[860,308,88,40]$; UB 5: $[1484,196,32,16]$; **UB 6: $[264,4,0,0]$; UB 7:
$[52,0,0,0]$.** Here genuinely mixed lifts appear (slice sizes such as $(2,5,7,2)$, $(8,4,4,4)$), all
at UB $\le5$.

**Result, $\varphi=(1,1,1,-1)$, chain 2** (45 s): $2120$ deep vectors; UB 2: $[8,8,8,8]$; UB 3:
$[128,96,44,32]$; UB 4: $[712,252,68,36]$; UB 5: $[1068,124,32,16]$; **UB 6: $[200,0,0,0]$; UB 7:
$[4,0,0,0]$.**

**Result, $\varphi=(1,1,-1,-1)$, chain 1** (42 s): $2840$ deep vectors; UB 2: $[8,8,8,8]$; UB 3:
$[144,72,48,32]$; UB 4: $[976,152,56,32]$; UB 5: $[1648,88,16,16]$; **UB 6: $[64,0,0,0]$** (no UB 7).

Complex functionals, deep vectors with UB $\ge6$ only (`r30_04_fast2.py ... 3 6`; classes taken up
to $c\mapsto ic$, which keeps the parity tuple set):
**$\varphi=(1,1,i,i)$, chain 2** (2113 s, 1132 classes): depth 3, UB 6: $[256,0,0,0]$; depth 4, UB 6:
$[2624,0,0,0]$; depth 4, UB 7: $[288,0,0,0]$. No per-$z$ solution at all, so no lift.
**$\varphi=(1,i,-1,-i)$, chains 1 and 2** (box, 2679 s and 2716 s, 352 classes each): $5184$ deep
vectors with UB $\ge6$ (all depth 4, UB 6) on each chain: $[5184,0,0,0]$.
**$\varphi=(1,1,i,i)$, chain 1** (box, 3 parts, $\le7045$ s, $5128$ classes): $26192$ deep vectors with
UB $\ge6$ (depth 3: $2720$; depth 4: UB 6 $18960$, UB 7 $4512$): all $[\cdot,0,0,0]$.
**$\varphi=(1,1,i,-i)$, chain 1** (box, 2 parts, $\le7250$ s, $4536$ classes): $17248$ vectors (depth 3:
$320$; depth 4: UB 6 $14960$, UB 7 $1968$): all $[\cdot,0,0,0]$. **Chain 2** (6969 s, $2136$ classes):
$6280$ vectors (depth 3: $96$; UB 6: $5872$; UB 7: $312$): all $[\cdot,0,0,0]$.
**$\varphi=(1,1,-1,-1)$, chain 2** (box, 304 s, all deep vectors): UB 2: $[8,8,8,8]$; UB 3:
$[144,72,48,32]$; UB 4: $[976,152,32,32]$; UB 5: $[1648,88,16,16]$; **UB 6: $[64,0,0,0]$**.

## 3. Twist lifts (any number of ancillas)

Call a lift in $V$ a *twist lift* if for every $z$ there are $\mu_z\in\mu_4$ and a Pauli $Q_z$ with
$s'_l(\cdot,z)=\mu_zQ_zr_l$ for all $l$ (one twist per $z$, common to all pieces); e.g.
$\tilde t=U(|0^k\rangle\otimes c)$ for suitable Cliffords $U$.

**Lemma 3.1 (Proved).** Let $c\in L_V$, $c\not\equiv0\pmod2$, have a twist lift through a full-support
$\varphi$ on $k$ ancillas. (a) If $\varphi=\mathbf 1$, then $c\in\{0,1\}^{2^n}$. (b) If every $Q_z$ is
diagonal, then $c=\lambda u$ with $u\in(\{0\}\cup\mu_4)^{2^n}$ and $|\lambda|^2=2^r$ for one $r$.
For a two-strand chain span both give $\chi(c)\le2L+3<M$ (S0921 applied to $u=c/\lambda\in V$).
*Proof.* $b_z=t'(\cdot,z)=\mu_zQ_zc$, so $|b_z(x)|=|c(x+\alpha_z)|$ ($Q_z=X^{\alpha_z}Z^{\beta_z}$). As
$|\varphi|=1$, $\sum_z|b_z(x)|^2=\sum_z|\sum_y(-1)^{z\cdot y}\varphi(y)\tilde t(x,y)|^2=2^k\sum_y\tilde t(x,y)$.
(a) For $\varphi=\mathbf 1$ the right side is $2^kc(x)$; summing over $x$ and using
$\sum_x|c(x+\alpha)|^2=\|c\|^2$ gives $\sum_xc(x)^2=\sum_xc(x)$ with $c(x)\in\mathbb Z_{\ge0}$, so $c$ is $0/1$.
(b) Now $b_z(x)=g_x(z)c(x)$, $g_x(z)=\mu_z(-1)^{\beta_z\cdot x}$. For $x\in A_l=\mathrm{supp}\,r_l$,
$z\mapsto s'_l(x,z)=r_l(x)g_x(z)$ is the restriction of the stabilizer state $s'_l$ to the flat
$\{x\}\times\mathbb F_2^k$, so $g_x$ is a full-support stabilizer phase and
$\hat g_x(y)=2^{-k}\sum_z(-1)^{z\cdot y}g_x(z)$ is supported on a flat of size $2^{r_x}$ with modulus
$2^{-r_x/2}$. Inverting $W$: $\varphi(y)\tilde t(x,y)=c(x)\hat g_x(y)$; for $c(x)\ne0$ the $0/1$ column is
nonzero exactly on $\mathrm{supp}\,\hat g_x$, so $|c(x)|^2=2^{r_x}$. For $x,x'\in A_l$ the two parallel
slices of $s'_l$ differ by a Pauli factor, $g_x/g_{x'}=\mathrm{const}\cdot(-1)^{w\cdot z}$, so
$\hat g_x$ is a translate of $\hat g_{x'}$ and $r_x=r_{x'}$; the supports $A_l$ of the pieces overlap in
a connected way ($G_0\supset F^0_a$, $F^0_a\cup T^1_a\supset T^1_a$, ...), so $r_x=r$ on $\mathrm{supp}\,c$.
Then $c(x)\in2^{r/2}\mu_4$ ($r$ even) or $\varpi2^{(r-1)/2}\mu_4$ ($r$ odd). $\square$
(The hypothesis $c\not\equiv0\pmod 2$, true for depth $\ge2L+1$ by S1541, is not used; it is what
makes every $b_z\ne0$ when one tries to derive the twist form from a rigidity statement.)

**Scope.** Lemma 3.1 does not cover lifts with block twists, which exist (Section 1), nor
non-diagonal twists through complex $\varphi$. So it is a lemma about one family, not a proof of S1546.

## 3b. Rank of the lifts

No rank of a lift is ever computed: the search shows that no lift with $\le M$ terms contracting
into $V$ exists for the vectors that matter (UB $\ge M$), which is stronger than $\chi(\tilde t)>M$
for each of them and needs no certificate of $\chi(c)=M$ (as in route 47). For the lifts that do
exist (UB $\le5$), $\chi(\tilde t)\le6$ and $\chi(c)\le5$; they are lossy or of rank $<M$ and are
irrelevant at $L=1$ (their lifted depth $\ge4$ is below $2\log_26$ in any case, S1320(2)).

## 4. General counting (any number of ancillas): what is and is not proved

- **Proved for every $k$:** unit-scalar/graph lifts (S1542), piece-basis product lifts (S1544), one
  ancilla (S1543), and twist lifts (Lemma 3.1: $\varphi=\mathbf 1$ with any Paulis; any $\varphi$ with
  diagonal twists). Lemma 3.1 is the Parseval identity $\sum_z|b_z(x)|^2=2^k\sum_y\tilde t(x,y)$ against
  $|b_z|=|c(\cdot+\alpha_z)|$.
- **Not proved:** lifts with block twists. The per-$z$ tuple sets (Section 1) contain, besides the
  $64$ twists, block twists and tuples with zero slices, for which $\|b_z\|\ne\|c\|$, so the
  Parseval count does not close. A lift-type-independent counting of the kind of S1543 (value
  classes) is impossible at $k\ge2$: every value set $D_\varphi$ with $k\ge2$ leaves full-depth
  vectors with edge bound $\ge M$ (S1545).
- **Where the $k=2$ exclusion comes from (Computed, Section 2):** every deep $c$ with UB $\ge M$
  takes a value $\ge3$ ($\{0,1,2\}$-valued vectors have UB $\le5$, S1543), and there $B_z$ forces
  $|b_z(x)|\le\min(c,4-c)<c(x)$, which the parity tuples of these classes almost never meet.
  For $\varphi=\mathbf 1$ and $k\ge3$ the bound $\min(c,2^k-c)$ no longer bites at $c\le2^{k-1}$, so
  the exclusion must come from the combination (Parseval, stabilizer coupling). Section 5 tests $k=3$.

## 5. Larger k and L (does the exclusion scale?)

- $L\ge2$: the slice-option count is $1+4\cdot2^n=513$ per ray ($n=7$) and $M=10$, so the parity
  search space is $513^{10}$; the meet in the middle used here ($129^3$ per side) does not scale.
  Not attempted; the $L=2$ survivors of S1545 ($39708$) remain open for mixed lifts.
- $k=3$, $\varphi=\mathbf 1$, $L=1$: `r30_04_k3.py` (per-$z$ sets, same for all $7$ nonzero $z$; energy
  filter $\sum_{z\ne0}\|b_z\|^2=8\sum c-\|c\|^2$; exhaustive combination `r30_04_k3comb.py`), and the
  cheaper necessary test of Lemma 5.1.

**Lemma 5.1 (plane quotients; Proved).** Let $\tilde t$ be a $0/1$ lift in $V$ through $\varphi=\mathbf 1$
on $k$ ancillas, and $U\le\mathbb F_2^k$ a subspace of dimension $j$. Then
$\tilde t_U(x,w)=\sum_{y\in w}\tilde t(x,y)$, $w\in\mathbb F_2^k/U^\perp\cong\mathbb F_2^j$, is a lift in $V$ of the
same $c$ through $\mathbf 1$ on $j$ ancillas with entries in $\{0,\dots,2^{k-j}\}$, and its Walsh slices are
the $b_u$, $u\in U$. *Proof.* After an affine relabelling of the ancillas, $\tilde t_U$ is the
contraction of $\tilde t$ by $\mathbf 1$ on $k-j$ ancillas; contractions keep the number of terms and
send $\tilde s_l$ to stabilizer multiples whose remaining contraction is $\sigma_lr_l\ne0$ (S1320);
$\sum_w(-1)^{u\cdot w}\tilde t_U(x,w)=\sum_y(-1)^{u\cdot y}\tilde t(x,y)$ for $u\in U$. $\square$
So for $\varphi=\mathbf 1$: no $2$-ancilla lift in $V$ with entries in $\{0,1,2\}$ $\Rightarrow$ no $3$-ancilla
$0/1$ lift in $V$; entries $\{0,\dots,4\}$ $\Rightarrow$ $k=4$. `r30_04_fast2.py ... emax` runs the $k=2$
search with entries in $\{0..e\}$ (columns $W(\beta)$, $\beta\in\{0..e\}^4$; the parity and slice lemmas
hold verbatim for integer entries).

**Computed ($k=3$, $\varphi=\mathbf 1$, chain 1).** Plane test (`r30_04_fast2.py 4 1 1 1 phi:0,0,0,0 3 6 0 1 2`,
200 s): $76592$ deep vectors of $V\cap\{0..8\}^{\rm atoms}$ with UB $\ge6$ ($44392$ with UB $6$, $32200$
with UB $7$), $64$ classes up to sign; per-$z$ sets nonempty for $1268+208$; a $\{0,1,2\}$-valued
two-ancilla lift in $V$ exists for exactly **$8$** of them, all UB $6$, values in $\{0,2,3,4\}$ (atom
vectors $(4,0,4,4,3,4,3)$, $(4,0,4,4,4,3,3)$, $(4,0,4,3,3,4,4)$, $(4,0,4,3,4,3,4)$, $(4,0,4,3,2,3,2)$,
$(4,0,4,3,3,2,2)$, $(4,0,4,2,2,3,3)$, $(4,0,4,2,3,2,3)$ in the atom order of `r26_04_amax.atoms_of`).
So the $k=2$ mechanism (small Walsh slices at large values) no longer excludes everything at $k=3$:
the plane quotients exist. Exact $3$-ancilla search on these $8$ (`r30_04_k3c.py`: all $6144$
plane triples per vector, every assignment of $\tau_1,\dots,\tau_7$ with all $7$ planes valid, then
$0/1$ columns and $8$-slice stabilizer tests): **no $3$-ancilla lift in $V$** for any of them. Hence
no $3$-ancilla $0/1$ lift in $V$ through $\mathbf 1$ of a deep vector with UB $\ge M$ on chain 1.
Chain 2 (56 s): $14280$ deep vectors with UB $\ge6$ ($10700$ UB 6, $3580$ UB 7), per-$z$ nonempty for
$180+8$, **no plane lift at all**, so no $3$-ancilla lift in $V$ through $\mathbf 1$ either.
Validation of the assembly: on the deep $0/1$ vector $(0,0,0,0,0,1,1)$ of chain 1 ($71680$ plane
triples) it finds $3$-ancilla lifts (the trivial $c\otimes\delta_0$ and many others).

## 6. Verdict and proposed cards

| claim | label | card |
|---|---|---|
| Walsh form of lifts in $V$; per-$z$ congruence $b_z\equiv c$ (2); pointwise sets $B_z$ | Proved | S1680 |
| $L=1$, $k=2$, all $\varphi$: no lift in $V$ of a deep $c$ with UB $\ge M$ | Computed | S1681 |
| per-$z$ parity tuples: $128$-$416$, only $64$ common twists (Conjecture R refuted) | Computed | S1682 |
| twist lifts, any $k$: $\varphi=\mathbf 1$ forces $c$ $0/1$; diagonal twists force $c=\lambda u$ | Proved | S1683 |
| plane quotients (Lemma 5.1); $k=3$, $\varphi=\mathbf 1$, $L=1$: no lift in $V$ at UB $\ge M$ | Proved / Computed | S1684 |
| any $k$, any $\varphi$, any $L$ (the general theorem) | open (Question S1546 stays) | - |

**No lossless lift was found, so no SETTLES file.** S1330, S1322, S1546 stay open; S0925, S0627
untouched. Proposed History line for S1546 (coordinator): "2026-10-10 partly answered by round 30
route 04 (`attacks/round30-structure/04-mixed-lifts.md`): No at $L=1$ with two ancillas for every
functional and every lift type whose contracted decomposition lies in $V$ ([[S1681]], via the Walsh
form [[S1680]]); No at $L=1$ with three ancillas through $\mathbf 1$ ([[S1684]]); No for twist lifts
with any number of ancillas ([[S1683]]). Per-$z$ solutions include block twists ([[S1682]]), so the
twist argument does not give all $k$; $k\ge3$ with other functionals, $k\ge4$, and $L\ge2$ stay
open. Stays `stated`." The same line, shortened, for S1330.

## Hand-back

1. **S1546, smallest case: No.** $L=1$ ($n=5$, $M=6$), two ancillas, all six classes of full-support
   functionals ($\mathbf 1$, $(1,1,1,-1)$, $(1,1,i,i)$, $(1,1,i,-i)$, $(1,1,-1,-1)$, $(1,i,-1,-i)$; smaller
   supports reduce to S0921/S1543), both chains (trial 3 = trial 1): no $0/1$ lift with $\le6$ terms
   contracting onto the pieces exists for any deep vector with edge bound $\ge M$; every $c$ with
   $\chi(c)=6$ is among them. Lifts in $V$ of deep vectors exist only at bound $\le5$ (lossy).
   Computed, complete, exact (S1681). Scope: contracted decomposition in $V$ (automatic when $V$ is
   the unique rank-attaining span of $c$).
2. **Method, lift-type independent (S1680, Proved):** Walsh transform on the ancillas turns a lift into
   stabilizer states $s'_l$ with slice $0=r_l$; each Walsh slice is a tuple of $129$ options per piece
   with $b_z\equiv c\pmod2$ (class-level sets) and pointwise sets $B_z(c(x))$.
3. **Does it scale in $k$?** Plane quotients (S1684, Proved): a $k$-ancilla lift through $\mathbf 1$ gives
   $2$-ancilla lifts with entries in $\{0..2^{k-2}\}$. At $k=3$ this test leaves $8$ deep vectors with
   bound $6$ on chain 1 (none on chain 2); the exact $3$-ancilla assembly excludes all $8$. So
   $k=3$, $\varphi=\mathbf 1$: No as well (Computed). The $k=2$ mechanism (small Walsh slices where
   $c\ge3$) weakens with $k$; $k\ge4$ and complex $\varphi$ at $k=3$ not tested.
4. **Any $k$: only partial (S1683, Proved):** twist lifts (common Pauli twist per Walsh slice, e.g.
   Clifford images of $c\otimes|0\rangle$) force $c$ $0/1$ ($\varphi=\mathbf 1$) or $\lambda\cdot$unit-valued
   (diagonal twists), hence $\chi(c)\le2L+3$.
5. **Why no general proof (S1682, Computed):** the per-$z$ solutions are $128$ to $416$ tuples per
   class, only $64$ common twists; block twists (independent twists on the two strands) and zero
   slices occur, so "all slices are twists" (Conjecture R) is false and Parseval does not close.
6. $L\ge2$ not attempted ($513$ options per ray, $10$ rays); S1545's $39708$ $L=2$ survivors stay open.
7. No lossless lift: no SETTLES; S1330, S1322, S1546 stay `stated` (History line proposed in Section
   6); S0925, S0627 untouched. Cards S1680-S1684 in `cards-04/` need a referee.
8. Housekeeping: one runaway validation job of my own (printing every lift, log 8 MB) was stopped
   with `scripts/r30_04_stop.py` (SIGTERM to `r30_04_k3c.py` only) and its log replaced by a summary.
   Two Writes exceeded 80 lines (`r30_04_fast.py`, `r30_04_fast2.py`).

## 7. Commands (all from the repo root)

Laptop (watchdog form, log `attacks/round30-structure/logs/r30_04_*.log`, each overwritten by the
next run; results transcribed above): `r30_04_test.py 1 1`, `1 2`; `r30_04_mixed.py 4 1 1 1
phi:0,0,0,0 4 3 1 6`; `r30_04_diag.py 1 1 phi:0,0,0,0 12 1`; `r30_04_rigid.py 1 1 phi:0,0,0,0 3 6 3 97`;
`r30_04_struct.py 1 1 4`; `r30_04_fast.py 4 1 1 {1,2} phi:0,0,0,0 3 0`; `r30_04_parcheck.py 1 1
phi:0,0,1,{3,1} {6,5}`; `r30_04_fast2.py 4 1 1 {1,2} phi:0,0,0,2 3 0`, `... 1 1 phi:0,0,2,2 3 0`,
`... 1 2 phi:0,0,1,1 3 6`, `... 1 3 phi:0,0,0,0 3 0`, `... 1 {1,2} phi:0,0,0,0 3 6 0 1 2` (plane test);
`r30_04_k3c.py 1 1 "<8 vectors>"`; `r30_04_count.py 4 1 1 1 phi:0,0,1,3 6`; `r30_04_phis.py 2`.
Box (`~/stabrank-research/logs/r30_04_h_*.log`): `r30_04_fast2.py 4 1 1 1 phi:0,0,1,1 3 6 p 3`
($p=0,1,2$), `... 1 1 phi:0,0,1,3 3 6 p 2` ($p=0,1$), `... 1 2 phi:0,0,1,3 3 6`, `... 1 {1,2}
phi:0,1,2,3 3 6`, `... 1 2 phi:0,0,2,2 3 0`. Peak memory $\le1.6$ GiB per job.
