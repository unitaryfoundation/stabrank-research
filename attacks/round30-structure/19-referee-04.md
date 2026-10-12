# Round 30 route 19: independent referee of route 04 (mixed two-ancilla lifts)

Status (2026-10-10, done): no card Wrong. S1680 Correct; S1684 Correct (frontmatter fix);
S1681, S1682, S1683 Correct after fix (Statements corrected in `cards-04/` before first build).
All $\varphi=\mathbf 1$ computations of route 04 reproduced exactly by independent code; History
lines for S1546 and S1330 corrected (Section 9). Ledger untouched.

## 1. Scope and reading list

Read: brief (harness, row 04), `04-mixed-lifts.md` in full, cards S1680 to S1684, context cards
S1546, S1540, S1541, S1543, S1545, S1320, S1321, S1330, S0662, S0663, S0921, S0373, S0381, route 50's
file (Sections 0, verdicts); route 04 scripts `r30_04_lib`, `_mixed`, `_zsearch`, `_fast`, `_fast2`,
`_par`, `_comb`, `_k3c` (audited: hash matches re-checked exactly; $G_c$ orbit reduction valid since
$G_c$ acts on parity tuples and every orbit meets the representatives; plane assembly in `_k3c`
imposes all $7$ planes; one latent hazard in `r30_04_zsearch.py`: a scaled allowed value
$>255$ would raise and a negative index would wrap; with $D_n\le4$ in the $\varphi=\mathbf 1$ runs it
is not hit, and the complex runs use `_par` residues, not that table) and their logs, local and on
the box. Independent code: Section 7.

## 2. S1680 Walsh form: own proof

Conventions: stabilizer states unnormalised, entries in $\{0\}\cup\mu_4$ times one scalar; pieces
$r_l$ have $\mu_4$ entries on their supports.

(i) $W=(I\otimes\sqrt{2}^kH^{\otimes k})(I\otimes\mathrm{diag}\,\varphi)$. A full-support stabilizer state
$\varphi$ on $k$ qubits is $\lambda i^{\ell(y)}(-1)^{q(y)}$ ($\ell$ linear, $q$ quadratic), so $\mathrm{diag}\,\varphi$
is $\lambda$ times a product of $S$, $Z$, $CZ$: a Clifford. Hence $W$ sends stabilizer states to
scalar multiples of stabilizer states, and $(W\tilde t)(\cdot,0)=\sum_y\varphi(y)\tilde t(\cdot,y)=\Phi_\varphi\tilde t$.
(ii) ($\Rightarrow$) $W\tilde s_l=\kappa s''$ with $s''$ a $\{0\}\cup\mu_4$ state; its slice $0$ is $\sigma_lr_l/\kappa$ with
$\{0\}\cup\mu_4$ entries while $r_l$ has $\mu_4$ entries on its support, so $\sigma_l/\kappa\in\mu_4$ and
$W\tilde s_l=\sigma_ls'_l$, $s'_l(\cdot,0)=r_l$. Then $W\tilde t=\sum\gamma_l\sigma_ls'_l$; slice $0$ gives
$c=\sum_l\gamma_l\sigma_lr_l$, so $\gamma_l\sigma_l=x_l$ by independence, $t'=\sum x_ls'_l=W\tilde t$ is $W$ of $0/1$.
($\Leftarrow$) $W^{-1}b(x,y)=2^{-k}\varphi(y)^{-1}\sum_z(-1)^{z\cdot y}b(x,z)$ maps $s'_l$ to $\kappa_l\tilde s_l$
($\kappa_l\in\mathbb Q(i)^\times$, entries lie in $2^{-k}\mathbb Z[i]$); $\tilde t=W^{-1}t'=\sum_lx_l\kappa_l\tilde s_l$ has $\le M$ terms,
$\Phi_\varphi(\kappa_l\tilde s_l)=s'_l(\cdot,0)=r_l\ne0$ and $\Phi_\varphi\tilde t=c$. **Correct.**
(iii) Slices: restriction of a stabilizer state on $n+k$ qubits to $\{y\text{-register}=z\}$ is $0$ or a
stabilizer state, and two nonzero restrictions to parallel cosets differ by $\mu P$ (S0373(1),(2)
iterated over the $k$ ancilla qubits). Count of options: the Pauli orbit of a stabilizer ray modulo
phases has $4^n/2^n=2^n$ elements, times $4$ phases, plus $0$: $1+4\cdot2^n=129$ at $n=5$. **Correct.**
(iv) $b_z=(W\tilde t)(\cdot,z)=\Phi_{\varphi_z}\tilde t$; $b_z-c=\sum_y\varphi(y)((-1)^{z\cdot y}-1)\tilde t(\cdot,y)
=-2\sum_{z\cdot y=1}\varphi(y)\tilde t(\cdot,y)\in2\mathbb Z[i]^{2^n}$. **Correct.** $B_z$ and the column
condition are definitions applied to the column $\tilde t(x,\cdot)$. **Correct.**
(v) Description claim, $\varphi=\mathbf 1$, $z\ne0$: $b=p-m$ with $p+m=c_0$, $p,m\in[0,2^{k-1}]$, so
$b=c_0-2m$, $m\in[\max(0,c_0-2^{k-1}),\min(c_0,2^{k-1})]$, i.e. $|b|\le\min(c_0,2^k-c_0)$, $b\equiv c_0$ (2),
and every such $b$ occurs. $k=2$: $B(0)=B(4)=\{0\}$, $B(1)=B(3)=\{\pm1\}$, $B(2)=\{0,\pm2\}$. Parseval
$\sum_z|b_z(x)|^2=2^k\sum_y\tilde t(x,y)^2$ gives $\sum_{z\ne0}b_z^2=4c-c^2$ at $k=2$. **Correct.** Checked by
`r30_19_bz.py` for $k=1..4$ and for entries $\{0..e\}$ ($k=2$, $e=2,4$: $|b|\le\min(c,4e-c)$, the same
sets as for $0/1$ lifts on $k=3,4$ ancillas): $0$ mismatches.
(vi) The reduction of non-full-support $\varphi$ (route 50 Lemma 0.1(b)): restricting $\tilde t$ and its
terms to $\mathbb F_2^n\times\mathrm{supp}\,\varphi$ keeps $0/1$, keeps term count, and the restricted
functional has full support on the flat $\mathrm{supp}\,\varphi$ (relabel ancillas). Fine.

Verdict S1680: **Correct** (Statement precise; nothing to fix).

## 3. S1681 scope hypothesis and lossless-lift coverage

(a) *Lossless lift of a rank-6 $c$ with contracted span $V$ is a lift in V.* Let $\tilde t$ be $0/1$ with
$\Phi_\varphi\tilde t=c$ and $\chi(\tilde t)=\chi(c)=6$. By S1320(3) a rank-attaining decomposition
$\tilde t=\sum_{l\le6}b_l\tilde s_l$ maps onto $c=\sum_lb_l\sigma_ls''_l$ with $s''_l$ a basis of a rank-attaining span
$V'$ of $c$. If $V'=V$: the $s''_l$ are $6$ independent stabilizer states in $V$; by S0663 at $L=1$
$\Sigma(V)$ is the $6$ pieces up to $\mu_4$ ($6L=6$ rays, $2(L-1)=0$ extra), so after reindexing
$\Phi\tilde s_l\in\mathbb Q(i)^\times r_l$, each piece once. That is exactly the object S1681 excludes.
So: **every lossless lift of a rank-6 $c$ whose contracted rank-attaining span is $V$ has exactly 6
terms contracting onto nonzero multiples of the 6 pieces. Confirmed.** $V'=V$ is automatic iff
$V$ is the unique rank-attaining span of $c$ (true for the S0381-type vectors, which are generic
integral vectors with unbounded values; not established for the small-valued vectors of
$V\cap D_\varphi^{\rm atoms}$, so the residual is real). S1681's Statement says "whose contracted decomposition lies in $V$":
honest. The residual (lifts into another rank-attaining span $V'\ne V$ of $c$) is correctly left open.
(b) *The "Consequently" sentence.* A lift with $\le6$ terms all contracting into $V$: nonzero
contractions are multiples of pieces; if they are not $6$ distinct pieces then $c$ lies in a span of
$\le5$ stabilizer states, $\chi(c)\le5$; otherwise it is a lift in V, $c\in V\cap D_\varphi^{\rm atoms}$
(S1540(1)), and the search leaves $e^{\min}\le2$ or $\mathrm{UB}\le5$. Correct. **But** the final clause
"none is lossless in the sense of S1321" is false as written: S1321's "lossless" is
$\chi(\tilde t)=\chi(c)$, and the lifts found (e.g. $c\otimes\delta_0$ for deep $0/1$ $c$, found by route 04
and by me) are lossless in that sense, with $\chi(c)\le5$. Intended: none is a lossless lift of a
vector with $\chi(c)=6$ (and $e^{\min}(V,c)\ge3$). **Fix needed (Statement + title).**
(c) *Non-full-support $\varphi$.* The Statement says "$\varphi$ any stabilizer state on 2 ancillas" but the
search covers the $6$ full-support classes; the Description's reduction (S0921/S1543) gives
$\chi(c)\le5$, not "no lift with UB $\ge6$". The literal Statement is still true: such $c$ take values in
$\lambda D$ with $\lambda\in\mu_4$, $D\in\{\{0,1\},\{0,1,2\},\{0,\pm1\},D_{\pm i}\}$, and my
`r30_19_phis.py` finds no deep vector with UB $\ge6$ in any of these (trials 1,2,3: max UB $5$; UB is
$\mu_4$-invariant since the block-constant range is). Description to say so.
(d) *Classes of $\varphi$:* `r30_19_phis.py`: $128$ full-support stabilizer functionals with $\mu_4$
entries, $6$ classes (sizes $4,16,24,48,12,24$), one per route-04 name. **Confirmed.** Conjugation
is legitimate because $V$ is real (pieces $\pm1$), so $\bar c\in V$ with the same depth and UB.
(e) The scope "both chains = trials 1, 2 of `build(4,1,Random(1),rand)`" is stated; for complex
$\varphi$ only vectors with UB $\ge6$ were searched, which suffices for the Statement.

## 4. S1682 per-z tuples and block twists

Logic: the parity set depends only on $c\bmod2L_B$ ($x'=x+2n$, $n\in\mathbb Z[i]^M$, options have $\mathbb Z[i]$
entries) and is invariant under $c\mapsto\mu c$; the common twists $g$ with $gc\equiv c$ (2) form the
group $G_c$ and each gives the tuple $(gr_l)_l$ in the set. Reproduced independently (Section 7):
sizes and the count $64$ on both chains. Statement precise after removing the unlogged
"$>2\cdot10^6$ integral solutions" sentence (one vector, run aborted at the cap; now in the
Description). Kind `computation`, Computed honestly. The Description's "$|G_c|=64$": checked
directly (`r30_19_gc.py`: $|G_c|=64$ for all $2840$ and $840$ deep vectors, counting operators
$\mu X^aZ^b$), consistent with exactly $64$ twist tuples per class. Verdict: **Correct after fix**.

## 5. S1683 twist lemma: own derivation

$b_z=\sum_lx_l\mu_zQ_zr_l=\mu_zQ_zc$ ($\mu_0Q_0=1$ since $s'_l(\cdot,0)=r_l$), so $|b_z(x)|=|c(x+\alpha_z)|$.
Parseval on the ancillas, $|\varphi|=1$, $\tilde t$ $0/1$: $\sum_z|b_z(x)|^2=2^k\sum_y\tilde t(x,y)$.
(a) $\varphi=\mathbf 1$: right side $2^kc(x)$, $c(x)\in\{0..2^k\}$; summing over $x$, $2^k\|c\|^2=2^k\sum_xc(x)$, so
$\sum c(c-1)=0$ with $c\in\mathbb Z_{\ge0}$: $c$ is $0/1$. No diagonality or connectivity needed. **Correct.**
(b) $\alpha_z=0$: $b_z(x)=g_x(z)c(x)$, $g_x(z)=\mu_z(-1)^{\beta_z\cdot x}$, defined for every $x$. For $x\in A_l$,
$z\mapsto s'_l(x,z)=r_l(x)g_x(z)$ is the restriction of $s'_l$ to the flat $\{x\}\times\mathbb F_2^k$, nonzero
everywhere, hence a full-support stabilizer state; its Walsh transform $\hat g_x$ is a stabilizer
state with $\sum|\hat g_x|^2=1$, so modulus $2^{-r_x/2}$ on a flat of size $2^{r_x}$. $W^{-1}$ gives
$\varphi(y)\tilde t(x,y)=c(x)\hat g_x(y)$; for $c(x)\ne0$, $0/1$ forces $|c(x)|^2=2^{r_x}$. Parallel restrictions
of $s'_l$ differ by $\mu X^aZ^w$ on the ancillas, so $|\hat g_{x'}|$ is a translate of $|\hat g_x|$, $r_x=r_{x'}$
on $A_l$; a connected overlap graph makes $r_x=r$ on $\bigcup A_l\supseteq\mathrm{supp}\,c$. Gaussian
integers of norm $2^r$ are $(1+i)^r\mu_4$, so $c=(1+i)^ru$, $u$ unit-supported, $u\in V$. **Correct.**
Chain consequence: $0/1$ or unit-supported vectors of a two-strand chain span have $\chi\le2L+3$
(S0921, refereed), $<M=4L+2$. Overlap graph of two-strand chain pieces: $u^0,u'^0$ on $G_0$; $B^0_a$
meets $G_0$ in $F^0_a$; $u'^1_a$ and $B^1_a$ meet $B^0_a$ in $T^1_a$; and so on up the strands:
connected. **Correct.** Wording issue as in S1681: "no twist lift is lossless" should read "no twist
lift contracts onto a vector of rank $M$" (twist lifts of $0/1$ $c$, e.g. $c\otimes\delta_0$, are lossless
in S1321's sense). `uses:` should also list S0373 (restrictions/slices) and S0662 (cited).

## 6. S1684 three-ancilla plane quotients: own derivation

(1) Choose $A\in GL_k(\mathbb F_2)$ with $A(U^\perp)=\{0\}^j\times\mathbb F_2^{k-j}$. Relabelling the ancillas by $A$
is a CNOT circuit (Clifford), so $\tilde t\circ A^{-1}=\sum\gamma_l\tilde s_l\circ A^{-1}$ keeps $0/1$ and term count.
Summing over the last $k-j$ coordinates is the contraction by $\mathbf 1$ on $k-j$ ancillas: each term
goes to $0$ or $\sigma\cdot$stabilizer (S1320(1)), and it is nonzero because its further contraction by
$\mathbf 1$ on the remaining $j$ ancillas is $\Phi_{\mathbf 1}\tilde s_l=\sigma_lr_l\ne0$. Entries: sums of $2^{k-j}$ bits.
Walsh: for $u\in U=(U^\perp)^\perp$, $u\cdot y$ is constant on cosets $w$, so
$\sum_w(-1)^{u\cdot w}\tilde t_U(x,w)=\sum_y(-1)^{u\cdot y}\tilde t(x,y)=b_u(x)$. **Correct.** The integer-entry version of
S1680 (columns $W\beta$, $\beta\in\{0..e\}^{2^j}$; congruence $b_z\equiv c$ (2); slices) holds verbatim; the card
uses "lift in V ... with entries in" for it, which is clear enough.
(2) For $\varphi=\mathbf 1$ the set "$\{0,1,2\}$-valued two-ancilla lifts in V of $c$" does not depend on $U$, so
one failing $c$ fails every plane. Logic of the $k=3$ exclusion: correct. Computation: Section 7.

## 7. Independent computations

Plan (own code, `scripts/r30_19_lib.py`, `scripts/r30_19_lift.py`; shared with route 04 only the
route-03 builder; cells, relation, coordinates, depth and edge bound from route 50's refereed
independent code `r29_50_lib.py`, `r29_50_dp.py`, `r29_50_dec.py`, which route 04 does not use):
- own option generator ($\mu(-1)^{b\cdot x}r_l(x+a)$, deduped), own stabilizer test (affine support +
  fit of $f=f_0+\sum a_ju_j+2\sum q_{jk}u_ju_k$ mod 4 checked at every point), validated by counting
  stabilizer vectors on 2 and 3 qubits ($240$, $4320$);
- per class: plain meet in the middle over pieces $\{0,1,2\}|\{3,4,5\}$, no $G_c$ reduction, key
  $(\sum X_lo_l-Dc)\bmod 2D$ hashed, every match re-checked exactly; count common twists among
  the parity tuples by generating all $4\cdot32\cdot32$ twists;
- per vector: filter by $B_z(c(x))$ (columns $W\beta$, $\beta\in\{0..e\}^4$), combine the three $z$,
  stabilizer test of every 4-slice $s'_l$, rebuild $\tilde t=W^{-1}t'$, check $0/1$ (or $\le e$) and $\Phi\tilde t=c$.
Validation (`r30_19_test.py`): stabilizer vectors with $\{0\}\cup\mu_4$ entries on $1,2,3$ qubits:
$24,240,4320$ ($=4\times6,60,1080$) as they must be; $|V\cap\{0..4\}^{\rm atoms}|=6104$, $1854$ with
the depth-4 UB histograms $8,72,376,1304,872,208$ and $20,200,432,180,8$ (route 04's, route 47's).
Each piece has $129$ options (asserted). The trivial lift (identity tuple, i.e. $c\otimes\delta_0$) of the
deep $0/1$ vectors is found.

**Chain 1, $\varphi=\mathbf 1$, all $2840$ deep vectors** (`r30_19_lift.py 1 0,0,0,0 1 3 0`, 184 s, log
`logs/r30_19_lift.log`): $64$ classes; per (depth, UB) [count, all $z$ nonempty, lift in V]:
UB2 $[8,4,4]$, UB3 $[72,24,4]$, UB4 $[376,52,16]$, UB5 $[1304,76,4]$, **UB6 $[872,8,0]$, UB7
$[208,0,0]$**: identical to route 04's table (28 lifts, all UB $\le5$). Parity tuple sets per class:
$|T|\in\{128,256,320,416\}$ ($32,8,16,8$ classes), **each with exactly $64$ common twists**.

**Chain 2, $\varphi=\mathbf 1$, all $840$ deep vectors** (113 s, `logs/r30_19_lift2.log`): UB3 $[20,8,8]$,
UB4 $[200,28,4]$, UB5 $[432,20,0]$, **UB6 $[180,0,0]$, UB7 $[8,0,0]$**: identical to route 04. Classes
(up to $\mu_4$): $64$, with (|T|, #common twists, #tuples with a zero option) $=(128,64,0)\times32$,
$(256,64,0)\times8$, $(320,64,64)\times16$, $(416,64,160)\times8$. So S1682's sizes and "exactly 64
common twists" hold on both chains; every class has non-twist tuples without zero options (I did
not re-classify them into strand groupings; route 04's `r30_04_struct.log` shows the block-twist
groupings for four vectors), zero-option tuples occur only in the $320$- and $416$-classes ("the
others include ...": correct as a collective statement).

**Plane test, chain 1** (`r30_19_lift.py 1 0,0,0,0 2 3 6`: two-ancilla lifts in V with entries in
$\{0,1,2\}$, 165 s, `logs/r30_19_plane1.log`): $|V\cap\{0..8\}^{\rm atoms}|=204848$, selected $76592$ deep
vectors with UB $\ge6$ (route 50's edge bound): UB6 $[44392,1268,8]$, UB7 $[32200,208,0]$:
**identical to route 04**. The $8$ vectors with a plane lift (my atom order $F^0_1,F^0_2,N_0,H^1_1,N^1_1,
H^1_2,N^1_2$): $(4,4,0,a)$ with $a\in\{4343,4334,3443,3434,3232,3223,2332,2323\}$, per-$z$ sets of
size $416$ (first four) and $160$ (last four). Route 04's list is the same set after its atom order
under one fixed relabelling of atoms (positions $2\leftrightarrow3$ and $5\leftrightarrow7$; inferred, it
maps all $8$ onto its $8$), and its $|{\rm Sol}|=416,160$ agree.

**Plane test, chain 2** (113 s, `logs/r30_19_plane2.log`): $|V\cap\{0..8\}^{\rm atoms}|=47420$, selected
$14280$: UB6 $[10700,180,0]$, UB7 $[3580,8,0]$: **no plane lift; identical to route 04.**

**$\varphi=(1,1,1,-1)$, chain 1, all $2840$ deep vectors** (122 s, `logs/r30_19_lift_0002.log`): UB2
$[12,8,8]$, UB3 $[168,112,52]$, UB4 $[860,308,88]$, UB5 $[1484,196,32]$, **UB6 $[264,4,0]$, UB7 $[52,0,0]$**:
identical to route 04 ($180$ genuinely mixed lifts in V, none at UB $\ge6$).

**Three-ancilla assembly on the 8 survivors** (`r30_19_k3.py`, own code: per-$z$ set $S$ = parity
tuples with $|b|\le\min(c,8-c)$; ordered plane triples = column-valid ($\{0,1,2\}$-quotient columns)
and all six 4-slice states stabilizer; backtracking over $z=1..7$ with every one of the $7$ planes
valid, then $8$-slice columns $W\beta$, $\beta\in\{0,1\}^8$, and $8$-slice stabilizer tests; log
`logs/r30_19_k3.log`): for each of the $8$, $|S|=416$ or $160$, **$6144$ valid ordered plane
triples (route 04: $6144$), $0$ three-ancilla lifts in V. Confirmed.** (Column-valid triples before
the stabilizer test: $124928$ and $13312$ for a $416$- and a $160$-vector, `r30_19_k3diag.py`.)
Validation: the deep $0/1$ vectors $(0,0,0,0,1,0,1)$, $(0,0,0,0,1,1,0)$ give $71680$ valid plane triples
(route 04's count for its validation vector) and three-ancilla lifts are found (search capped at 3).

## 8. Card hygiene (uses, kind, priority, ASCII, math)

All five: `kind` and `priority` valid, no `lean:` line, ASCII titles, math in `$...$`, `assumes`/
`concludes` empty (none is a reduction), `round:` correct, `proofs:` point to repository files.
Fixes made (frontmatter): S1681 `uses` + S1321 (cited in the Statement); S1683 `uses` + S0373
(restriction of stabilizer states to flats, Pauli relation of parallel slices), + S0662 (cited);
S1684 `uses` + S1541 (depth of chain vectors, used to select $e^{\min}\ge3$). S1680, S1682 complete.
Box log names: route 04's production box logs are `r30_04_h_*.log` (the `g_*` ones are aborted
first attempts, about 150 bytes each); S1681 Evidence corrected. I audited the `h_*` tails: part
sums equal the totals in route file Section 2 ($26192=8747+8709+8736$ etc.), all `[., 0, 0, 0]`.

## 9. History lines for S1546 and S1330

Route 04's draft (Section 6) is accurate in substance but overstates in three places: (i) "No at
$L=1$" is a computation on two specific chains, not on every non-degenerate $L=1$ chain; (ii) "No for
twist lifts" holds for $\varphi=\mathbf 1$ (any twists) or diagonal twists, not for non-diagonal twists
through complex $\varphi$; (iii) the three-ancilla result is also only for lifts in V. It also omits the
residual "lift into another rank-attaining span $V'\ne V$ of $c$". Exact lines to append:

**S1546:** "- 2026-10-10 partly answered by round 30 route 04 (`attacks/round30-structure/04-mixed-lifts.md`;
referee route 19, `attacks/round30-structure/19-referee-04.md`): at $L=1$, on route 47's two chains
(trials 1, 2 of `r29_03_halving.build(4, 1, Random(1), rand)`), no two-ancilla $0/1$ lift through any
functional, of any lift type, whose contracted decomposition lies in $V$ exists for a deep vector with
edge bound $\ge M$ ([[S1681]], via the Walsh form [[S1680]]); likewise with three ancillas through
$\mathbf 1$ ([[S1684]]); for every $L$ and $k$, twist lifts through $\mathbf 1$ or with diagonal twists never
contract onto a vector of rank $M$ ([[S1683]]). Per-$z$ solutions include block twists and zero slices
([[S1682]]), so the twist argument does not cover all lifts. Open: lifts into a rank-attaining span
$V'\ne V$ of $c$, other $L=1$ chains, $k=3$ through other functionals, $k\ge4$, $L\ge2$. Stays `stated`."

**S1330:** "- 2026-10-10 round 30 route 04 (referee route 19, `attacks/round30-structure/19-referee-04.md`):
at $L=1$ on route 47's two chains, no mixed two-ancilla lift (any functional) or three-ancilla lift
through $\mathbf 1$ whose contracted decomposition lies in $V$ reaches a deep vector with edge bound
$\ge M$ ([[S1681]], [[S1684]]); for every $L$ and $k$ twist lifts through $\mathbf 1$ or with diagonal twists
never reach rank $M$ ([[S1683]]). Residual as in [[S1546]]. Stays `stated`; [[S0925]], [[S0627]] unchanged."

## 10. Verdicts and hand-back

| card | verdict | fixes (all in `cards-04/`, before first build) | status |
|---|---|---|---|
| S1680 Walsh form | **Correct** | none | refereed |
| S1681 two ancillas, $L=1$ | **Correct after fix** | Statement: last clause "none is lossless in the sense of S1321" (false: $c\otimes\delta_0$ is lossless with $\chi(c)\le5$) replaced by "no lossless lift of a $c$ with $\chi(c)=6$, $e^{\min}\ge3$ has its contracted rank-attaining decomposition in $V$"; title; `uses` + S1321; Description: vacuity for non-full-support $\varphi$, "modulus $\ge3$" claim restricted to $\varphi=\mathbf 1$ (false for $(1,1,i,i)$, all values of modulus $\le2\sqrt2$), chain scope, box log names | refereed |
| S1682 per-$z$ tuples | **Correct after fix** | Statement: unlogged "$>2\cdot10^6$" sentence moved to Description | refereed |
| S1683 twist lemma | **Correct after fix** | Statement: "no twist lift is lossless" to "no twist lift contracts onto a vector with $\chi(c)=M$"; `uses` + S0373, S0662 | refereed |
| S1684 plane quotients, $k=3$ | **Correct** | `uses` + S1541 (frontmatter only); Evidence: referee runs | refereed |

Adversarial points checked and found harmless: (i) hash collisions in both MITMs only add
candidates, every match is re-checked exactly; (ii) parity sets reused across a class are valid
(depend only on $c\bmod2L_B$, invariant under $\mu_4$); (iii) the per-$z$ set is the same for all
$z\ne0$ only for $\varphi=\mathbf 1$, and both codes recompute it per $z$ in general; (iv) lifts with fewer
than $6$ nonzero contractions or repeated pieces give $\chi(c)\le5$; (v) non-full-support $\varphi$ are
vacuous; (vi) partitioned box runs cover each class exactly once (deterministic Fraction hashes;
part sums equal totals). Genuine limits, now stated in the cards: two specific chains; lifts whose
contracted span is $V$ only; UB is an upper bound (vectors with UB $\le5$ are lossy only through it,
refereed in S1545).

## Hand-back

1. Verdicts: S1680 **Correct**; S1684 **Correct** (`uses` + S1541); S1681, S1682, S1683 **Correct
   after fix** (Statements fixed in `cards-04/`, cards unbuilt). All five set to `refereed`, this
   file added to `referees:`, History lines appended.
2. S1681 fix: its last clause "none is lossless in the sense of S1321" was false as written
   (deep $0/1$ $c$ have the lossless lift $c\otimes\delta_0$, $\chi(c)\le5$); now "no lossless lift of a $c$
   with $\chi(c)=6$, $e^{\min}(V,c)\ge3$ has its contracted rank-attaining decomposition in $V$". Title,
   `uses` (+S1321), Description (non-full-support $\varphi$ vacuous, checked; the "modulus $\ge3$"
   explanation holds only for $\varphi=\mathbf 1$; two-chain scope; box logs are `r30_04_h_*`).
3. S1683 fix: "no twist lift is lossless" to "no twist lift contracts onto a vector with $\chi(c)=M$";
   `uses` + S0373, S0662. Proof re-derived ((a) needs neither diagonality nor connectivity).
4. S1682 fix: the unlogged "$>2\cdot10^6$ integral solutions" sentence moved out of the Statement.
5. Scope of S1681 (asked): a lossless lift of a rank-6 $c$ whose contracted rank-attaining span is
   $V$ has exactly $6$ terms contracting onto multiples of the $6$ pieces (S1320(3) + S0663: $\Sigma(V)$
   is the pieces at $L=1$), so the search covers every such lift; $V'=V$ is automatic only when $V$ is
   the unique rank-attaining span of $c$, not established for these small-valued $c$; the Statement
   says "whose contracted decomposition lies in $V$", honest.
6. Independent code (`scripts/r30_19_lib.py`, `_mitm`, `_comb`, `_lift`, `_k3`, `_phis`, `_bz`,
   `_test`; only route 03's builder and route 50's refereed cell/UB code shared) reproduces exactly:
   $\varphi=\mathbf 1$ tables of both chains (28 and 12 lifts in V, all UB $\le5$; none at UB $\ge6$); parity
   sets $128/256/320/416$ with exactly $64$ common twists in every class; plane test $76592$/$1268+208$/
   $8$ and $14280$/$180+8$/$0$; for the $8$: $6144$ plane triples, no three-ancilla lift; 6 functional
   classes; $\varphi=(1,1,1,-1)$ chain 1 table ($180$ lifts, none at UB $\ge6$). Other complex
   functionals: box logs audited (part sums), re-run only as stated in Section 7.
7. S1546 and S1330: exact History lines in Section 9 (route 04's draft overstated: two chains only,
   twist result only for $\varphi=\mathbf 1$ or diagonal twists, residual $V'\ne V$ omitted). Both stay
   `stated`; no SETTLES.
8. Housekeeping: `scripts/r30_19_stop.py` used twice to stop my own slow `r30_19_k3.py` runs before
   restarting a faster version. No ledger edits.
