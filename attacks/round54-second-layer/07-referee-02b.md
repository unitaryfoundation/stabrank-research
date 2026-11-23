# Referee B of line 02 (round 54): exact cancellation, slope 3/4

Status: DONE. **The argument survives every test.** Verdicts: S35820 Correct; S35821,
S35822, S35823 Correct with fixes (all fixes outside the Statements, none affects the
result). $\chi(D^n_2)\ge\frac34n-O(\sqrt{n\log n})$ holds, NORM-BASED through S2303(2).
No new card (no corrected statement needed).

Referee: B (independent of referee A; did not read 06-referee-02.md).
Object: R/attacks/round54-second-layer/02-exact-cancellation.md and cards
S35820-S35823 in cards-02/.

## 0. Inputs read

`00-brief.md`; `02-exact-cancellation.md` in full; cards S35820-S35823 (`cards-02/`);
ledger cards S2303, S34250, S33801, S0316, S0317, S0318, S0321, S35500, S35655; INDEX rows
for S0030, S0031, S0319-S0373, S33532-S33535, S34250-S34256. Not read: `06-referee-02.md`.

## 1. Tests

Notation as in the route file: $A_t$ support, $V_t$ direction, $F_{tu}=A_t\cap A_u$,
$\psi_{tu}=u/t$ on $F_{tu}$, Inv and rad as in Section 1.0 there.

### Test (v) first: exact small cells against the R5 move (Lemma 2)

Lemma 2 makes falsifiable predictions at small sizes: if an optimal decomposition has an
R5 pair, then $\gamma(a,b)\ge2+\gamma(a',b')$, resp. $\chi(D^n_2)\ge2+\chi(D^{n-3}_2)$.
Known values: $\gamma(1,b)=\gamma(2,b)=\lceil b/2\rceil$ (S0318), $\gamma(3,3)=3$
(S0321), $\gamma(3,4)=\gamma(4,4)=4$ (S0372), $\gamma(3,5)=\gamma(3,6)=5$ (S0323);
$\chi(D^n_2)=1,2,2,2,3$ for $n=2,\dots,6$ and $\{5,6\}$ at $n=7,8$ (S0371).

- $\gamma(3,3)=3<2+\gamma(1,3)=4$: prediction "no R5 pair in either optimal
  decomposition". The two decompositions (S0318, S0321) are
  $\frac12(u\otimes u+v\otimes v)-|111,111\rangle$ and
  $\frac12(u\otimes v+v\otimes u)+|111,111\rangle$, $u=\mathbf 1_{\mathrm{Odd}_3}$,
  $v=-i\cdot i^{|x|}\mathbf 1_{\mathrm{Odd}_3}$ (this is $(-1)^{\binom{|x|}2}$ on odd
  strings). For the two dimension-4 terms, $\psi(x,y)=-i^{|x|+|y|}$, $\beta$ = dot product
  on $\mathrm{Even}_3^2$, whose radical is $0$ ($111\notin\mathrm{Even}_3$). So Inv $=0$.
  The third term is a point. No R5 pair. Prediction holds.
- $\chi(D^5_2)=2<2+\chi(D^2_2)=3$. The decomposition
  $\delta_{5,2}=\frac12(\mathbf 1_E-i^{|x|}\mathbf 1_E)$, $E=\mathrm{Even}_5$, has
  $\beta$ = dot product on $E$, radical $E\cap\{0,1^5\}=0$. No R5 pair. Holds.
- $\chi(D^6_2)=3<2+\chi(D^3_2)=4$. The decomposition
  $\frac12(\mathbf 1_E-i^{|x|}\mathbf 1_E)-|1^6\rangle$: radical $\{0,1^6\}$ but
  $\kappa_{1^6}=i^6(-1)^{|y_0|}=-1$ on even $y_0$, so Inv $=0$. No R5 pair. Holds.
- $\gamma(4,4)=4$, decomposition $\frac14(u+f)^{\otimes2}$ expanded,
  $f=-i\cdot i^{|x|}\mathbf 1_{\mathrm{Odd}_4}$: $t=u\otimes u$, $t'=u\otimes f$ have
  Inv $=\mathrm{Even}_4\oplus0\ni1111\,0000$, an R5 pair; $X^{\otimes4}\otimes I$ fixes
  $t,t'$ and negates $f\otimes u,f\otimes f$. Running the proof of Lemma 2(b):
  $\frac12(I-Q)\phi=\frac12f\otimes W_4$, then $\langle00|_{12}f=W_2$, giving
  $\frac12W_2\otimes W_4$; bound $4\ge2+\gamma(2,4)=4$. Tight, consistent.
- $\gamma(3,6)=5<2+\gamma(3,4)=6$ but $=2+\gamma(1,6)$: prediction "every R5 pair of an
  optimal decomposition of $\psi_{3,6}$ has $|v\cap B_2|\le1$". Not checkable by hand
  here; consistent with S0365 (drop on the right block equal to 1).

No cell contradicts Lemma 2. Theorem 4 and Theorem 6 are vacuous at these sizes
($D_W(2)\ge2+12\sqrt{64\cdot7}>250$), so (v) can only test Lemmas 1, 2, 3, 5.

The Fourier step of Theorem 4 run on the $D^5_2$ decomposition (as a consistency check of
Lemma 3, not of the bound): $t=\mathbf 1_E$, information set $\{1,2,3,4\}$, $\tau=\{1,2,3\}$,
$W=\{11110,11101\}$ ($c=3$, $D=1$). On $W$: $\frac12-\frac12i^{|x|}=\frac12-\frac12=0$.
$\psi|_W\equiv1$, so Inv$(\psi|_W)=V_W$, dim $1\le\dim\mathrm{Inv}\,\psi+c=3$ (Lemma 3(a));
rad $=V_W$; $\hat g$ is supported on a coset of $V_W^\perp=\{0\}$, one point (Lemma 3(c),
Parseval: $|\mathrm{supp}\,\hat g|=2^D/|\mathrm{rad}|=1$). Correct.

### Test (i): the basis decomposition of $\delta_{n,2}$

$T=\{|\mathbf 1_\tau\rangle:|\tau|=2\}$, $K=\binom n2$, all $d_t=0$. Lemma 5:
$\binom n2\ge\lfloor n/2\rfloor\lceil\frac12\lceil n/2\rceil\rceil$, true. No term has
$d_t\ge3$, so Theorem 4 says nothing; no two terms share a Pauli with nonzero $X$-part
($V_t=0$), so there are no R5 pairs and $T_{Q,\lambda}=\emptyset$ for every $Q$ with
$|v|\ge3$; Lemma 2(a) reads $\binom n2\ge\chi(D^{n-3}_2)$, true. In Corollary 6.1 the loop
stops at $j=0$ as soon as $\binom n2\ge g(n)$ ($g(n)=\Theta(n^{4/3}\log^{-1/3}n)$).
Nothing is over-claimed.

### Test (ii): the pair decomposition of $W_a\otimes W_b$

$W_a=\sum_p W_2^{(p)}\otimes|0\rangle$ over a pairing of $B_1$ (plus one $|e_i\rangle$ if
$a$ is odd), same on $B_2$; $T$ = all products, $K=\lceil a/2\rceil\lceil b/2\rceil$,
$d_t\le2$, $V_t=\mathrm{span}(e_{p_1}+e_{p_2},e_{q_1}+e_{q_2})$. Two distinct terms share
at most one pair, so $V_t\cap V_u$ has only weight-2 vectors: no R5 pair. Lemma 5:
$\sum(d_t+1)\le3K$ and $3\lceil a/2\rceil\lceil b/2\rceil\ge a\lceil b/2\rceil$, true.
Theorem 6: the hypothesis $K<\Phi(a,b)$ fails for large $a,b$ ($K\approx ab/4$), so no
step is triggered. Variant: the expanded square $\frac14(u+f)^{\otimes2}$ of the $W_4$
identity (test (v)) is R5-loaded and the move is tight there.

### Test (iii): a staircase for one weight-2 point

$n\ge5$, $s=|\mathbf 1_\tau\rangle$, $|\tau|=2$, $F=\mathrm{Even}_n\ni\mathbf 1_\tau$,
chain $\{\mathbf 1_\tau\}=F_0\subset\dots\subset F_{n-1}=F$, $F'_j=F_j\setminus F_{j-1}$
($\dim F'_j=j-1$, direction $V_{F_{j-1}}$); S35655(a):
$s=\tilde s-\sum_{j=1}^{n-1}\tilde s\mathbf 1_{F'_j}$, $\tilde s=\mathbf 1_F$ ($n$ terms,
one of dimension $n-1$). Embed in $\delta_{n,2}$:
$T=\{|\mathbf 1_{\tau'}\rangle:\tau'\ne\tau\}\cup\{\tilde s\}\cup\{\tilde s\mathbf 1_{F'_j}\}$.

- Inv of $\tilde s$ against piece $j$: the ratio is the constant $1$ on $F'_j$, so
  Inv $=V_{F_{j-1}}$, dim $j-1$. Pieces $j\ge4$ are R5 partners of $\tilde s$ (Lemma 1).
  Theorem 4 does not apply to $\tilde s$. Correct.
- Small pieces ($j\le3$) are lonely only if no other term shares a weight-$\ge3$ Pauli;
  they have $d\le2<3$, so Theorem 4(a) is not invoked. Piece $j\ge4$ is stabilized by
  every signed stabilizer of $\tilde s$ with $X$-part in $V_{F_{j-1}}$ (translation by
  $v\in V_{F_{j-1}}$ fixes $F'_{j'}$ for all $j'\ge j$ and fixes $\tilde s$), so it has
  R5 partners too (the later pieces and $\tilde s$). Correct.
- Run the move: take $v\in V_{F_3}$ of weight $\ge3$ ($\dim V_{F_3}=3$, Lemma 1) and $Q$
  the signed stabilizer of $\tilde s$ with $X$-part $v$, $\lambda=1$. $T_{Q,1}\supseteq
  \{\tilde s\}\cup\{\text{pieces }j\ge4\}$ ($n-3$ terms; basis states are never fixed by
  a Pauli with $v\ne0$). Lemma 2(a): $|T|=\binom n2-1+n\ge(n-3)+\chi(D^{n-3}_2)$. True,
  and it shows the move discards the whole aligned tail, as the route file says (1.7.1).
- Theorem 4 itself on $\tilde s$ with the face $W=F\cap\{x_\sigma=\mathbf 1\}$,
  $\sigma$ three information coordinates: the identity on $W$ is
  $1-\sum_{j:F'_j\cap W\ne\emptyset}1=0$ pointwise (the $F'_j$ partition $F\setminus
  F_0$); all pieces have $\psi$ constant, rad $=V_{F'_j\cap W}$, i.e. the transforms are
  concentrated, and $s$ in S2303 would be $\sum_j2^{\dim(F'_j\cap W)}=|W|=2^{D}$. The
  uncertainty bound is then empty, as it must be. Consistent.

### Test (iv): concentrated cancellation without alignment (the decisive test)

I tried to build a vanishing identity on a face $W$ ($\dim W=D$ large) of a term $t$ with
few terms and no R5 partner of $t$. Outcome: impossible, and every attempt is forced into
one of the following cases, each closed by a proved step.

1. *Two terms.* By [[S34251]] (refereed) $c t+c'u$ vanishes on all of $F_{tu}$ (then
   $u\propto t$ on $F_{tu}$, Inv $=V_F$, an R5 pair once $D_F\ge3$), on at most half of it,
   or on exactly $\frac12+2^{-h-1}$ with a common group of codimension $2h$, i.e.
   $\dim\mathrm{Inv}=D_F-2h$. Inv $\le2$ forces $h\ge(D_F-2)/2$, fraction
   $\le\frac12+2^{-D_F/2}$. Extremal example: $t=\mathbf 1_F$, $u=(-1)^{x_1x_2+\dots}$
   of full rank. Two lonely terms never cancel on "most" of a high-dimensional overlap.
2. *Large radical in weight-$\le2$ directions.* Impossible: a 3-dimensional subspace of
   $\mathbb F_2^n$ has $\sum_{v}|v|=4m$ over its 8 vectors, $m$ the support size; all
   weights $\le2$ force $m\le3$ and then $111$ is in it (Lemma 1, re-checked). The largest
   weight-$\le2$ invariance groups are $\mathrm{span}(e_1+e_2,e_2+e_3)$ and
   $\mathrm{span}(e_1,e_2)$, dimension 2; with Lemma 3(a),(b) this gives rad $\le3+c$ on
   every piece, i.e. at most $2^{3+c}$ phases per piece. The adversary gains a constant.
3. *Many low-dimensional traces.* Pieces with $\dim P_u\le2$ are cheap in $s$ ($\le4$
   phases each) but every $x\in W$ must lie in some $P_u$ ($c_t\ne0$), so
   $K-1\ge2^{D-2}$. No gain.
4. *Pieces that are aligned on $P_u$ but not on $F_{tu}$.* Lemma 3(a): restriction to a
   subflat of codimension $c'$ raises Inv by at most $c'$. I re-proved it: for
   $v\in\mathrm{Inv}(\psi|_P)$, $\kappa_v=1$ and $\beta(v,\cdot)$ kills $V_P$; the map
   $v\mapsto\beta(v,\cdot)\in\mathrm{Ann}(V_P)$ ($\dim c'$) has kernel inside
   $\mathrm{Inv}\,\psi$. Since $P_u=F_{tu}\cap W$, $c'\le c$. No gain beyond $2^c$.
5. *General case.* Then the identity is exactly the input of S2303(2) after the Walsh
   transform. Conversely, I checked the converse direction, which shows Theorem 4 is
   sharp up to the factor $2^{c+3}$: if $\delta_0=\sum_{j\le s}a_jh_j$ on
   $\mathbb F_2^D$ with full-support phases $h_j$, inverting the transform gives
   $1=\sum_ja'_jg_j$ with $g_j$ stabilizer functions whose transforms $h_j$ have full
   support, so rad$(g_j)=0$ (Parseval count $|\mathrm{supp}\,\hat g|=2^D/|\mathrm{rad}|$),
   hence Inv $=0$ relative to the constant: a lonely $t$ with $K-1=s$. So lonely
   high-dimensional terms exist exactly at the cost $\mathrm{fs}(|0^D\rangle)$, and a
   counterexample to Theorem 4 is a counterexample to S2303(2).

Conclusion of (iv): Theorem 4 is equivalent, up to the constant $2^{c+3}$, to the
full-support uncertainty principle S2303(2); it cannot be broken without breaking S2303.
The CZ-linked Kerdock family (route file 1.7.3) is one instance of case 5.

### Re-derivation of the pieces Theorem 4 rests on

- [[S34250]](a), direction "Inv $\Rightarrow$ common Pauli" (the one Theorem 6 needs):
  for $v\in V_t\cap V_u$, $t(x+v)/t(x)=\kappa_t(-1)^{\ell_t(x)}$ on $A_t$ ($\ell_t$
  affine), same for $u$; $v\in\mathrm{Inv}\,\psi_{tu}$ says the two agree on $F_{tu}$, so
  the linear parts agree on $V_t\cap V_u$ and extend to one $w\in\mathbb F_2^n$; the
  constants then match at a point of $F_{tu}$, giving one $Q=\alpha X^vZ^w$ with $Qt=t$,
  $Qu=u$; $Q^2t=t$ forces $Q^2=I$, so $Q$ is Hermitian. Checked.
- Ratio form: $u/t=i^{L_u}i^{-L_t}(-1)^{q_u-q_t}=i^{L_u\oplus L_t}(-1)^{q'}$ on
  $F_{tu}$, a phase function $\kappa i^{L}(-1)^q$; $D_v\psi(y_0+w)=\kappa_v
  (-1)^{\beta(v,w)}$, $\beta=B_q+\ell\otimes\ell$ symmetric. Checked.
- Lemma 3(b), (c): $\kappa$ is a $\pm1$ character on rad (from $D_{2v}=1$ and
  $D_{u+v}=\kappa_u\kappa_v$); $|\hat g(\xi)|^2=2^{\dim P}\sum_{v\in\mathrm{rad}}
  \kappa_v(-1)^{\xi\cdot v}$; Parseval gives $|\mathrm{supp}\,\hat g|=2^D/|\mathrm{rad}|$.
  Checked, including the $i$-linear part (the base point is taken in $P$).
- Lemma 3(d): $i^{(a\cdot u\bmod2)}=i^{a\cdot u}(-1)^{\sum_{j<k}a_ja_ku_ju_k}$, so
  stabilizer phases are $\mathbb Z_4$-quadratic phases in the sense of S2303(2) (Section 4
  of `round31-argon/01-sinha-lovitz-mod3-lit.md`, which allows $m_j\in\mathbb Z_4^n$ and
  complex coefficients); affine changes of variables preserve the class (parity of a sum
  lifts to $\mathbb Z_4$ as linear plus twice quadratic). Checked.
- Faces: (a) three coordinates of an information set fixed to 1 (codimension exactly 3,
  nonempty, weight $\ge3$); (b) $d_t\ge3$ puts two information coordinates in one block
  (codimension 2, two 1s in a block). Checked.

## 2. Induction of Theorem 6 (S35823)

I checked the induction adversarially; it holds as written.

1. *What is inducted on.* Strong induction on $a+b$ of the numerical statement
   $\gamma(a,b)\ge\Phi(a,b)$, $1\le a,b\le m$, $E=E(m)$ fixed. At each level a fresh
   optimal decomposition $T$ of $W_a\otimes W_b$ is taken. The projected family is used
   only through $\gamma(a',b')\le|T|-|T_{Q,1}|\le K-2$; it is never re-entered into the
   argument. So nothing about its shape matters: terms killed beyond $t,u$ (larger
   $T_{Q,1}$), terms mapped to $0$, terms that become proportional, all only strengthen
   the inequality; no term is created (each image is one stabilizer state or $0$).
2. *Form of the remaining object.* $\langle0_{S'}|\frac12(I-Q)(W_a\otimes W_b)=
   \frac12W_a\otimes W_{b-2}$ exactly: $Q(W_a\otimes W_b)$ is supported on
   $\{e_i+e_j+v\}$, whose restriction to $S'\subseteq v\cap B_2$ is $(e_j)_{S'}+11\ne0$
   for every $j$, so it is killed entirely, not partially. An unweighted W product, as the
   induction needs. Re-checked on the $(4,4)$ example of test (v).
3. *Can the move be cheaper than claimed?* The move always removes $\ge2$ terms ($t\ne u$
   both in $T_{Q,1}$) and exactly two coordinates of one block, chosen by $v$, not by the
   prover. Potential drops (with $a\ge b$): shrink $b$: exactly $2$; shrink $a$ with
   $a-2\ge b$: $1$; shrink $a$ with $b>a-2$: $2-\frac{a-b}2\le2$. Re-computed. The
   adversary's best is to force moves on the smaller block, where gain equals drop; this
   is what sets the coefficient $1$ on $\min$, and the base (W law) sets $\frac12$ on
   $\max$. No cheaper move exists inside the argument.
4. *Is a move always available when $K<\Phi$?* $K<\Phi\le\frac32M$; Lemma 5 needs
   $\sum_t(d_t+1)\ge M\lceil\mu/2\rceil$ (re-proved: each $i\in B_{\mathrm{big}}$ is
   served by $\ge\lceil\mu/2\rceil$ terms by S0030, a flat of dimension $d$ contains at
   most $d+1$ of the affinely independent $e_i$). If all $d_t\le D_W(K)$ then
   $M\lceil\mu/2\rceil\le K(D_W(K)+1)<\frac32M(D_W(\frac32M)+1)\le\frac12M\mu$, a
   contradiction since $\mu>E(m)$. The high term has $d_t>D_W(K)\ge3$, and Theorem 4(b)
   needs only that $T$ is a decomposition with nonzero coefficients (optimal: yes).
5. *Entries stay admissible.* $\mu>E\ge9$ gives $a',b'\ge\mu-2\ge8$, $\le m$. Base case
   $\min\le E$: $\Phi\le\frac12\max\le\lceil\max/2\rceil\le\gamma$ (restrict the smaller
   block to $e_1$). Checked.
6. *Transfer.* $\frac12(I-Z_{B_1})\delta_{n,2}=W_{|B_1|}\otimes W_{|B_2|}$ (odd weight in
   $B_1$ with total weight 2 means one 1 in each block); a Pauli projector sends stabilizer
   states to stabilizer states or $0$. With $m=n$: $\frac12\lceil n/2\rceil+\lfloor n/2
   \rfloor\ge\frac34n-\frac14$. Checked.

Corollary 6.1 / the last sentence of S35823 (spanning sets, $\ge\frac23n-C_0$): the
iteration applies Corollary 4.1 to a spanning set $T_j$, but Theorem 4 is stated for
decompositions with all $c_u\ne0$. Fix (one line): replace $T_j$ by the support
$T'_j\subseteq T_j$ of one representation of $\delta_{n-3j,2}$ (merging proportional
terms); Lemma 5 applies to $T'_j$, $|T'_j|\le|T_j|<g(n-3j)$, so $T'_j$ has a term of
dimension $>D_2(|T'_j|)$ and an R5 pair, and Lemma 2(a) yields $T_{j+1}$ with
$|T_{j+1}|\le|T'_j|-2\le|T_j|-2$. The conclusion is unchanged.

## 3. Constants

- Theorem 4: pieces need at most $2^{\dim\mathrm{rad}}\le2^{3+c}$ phases, so
  $s=2^{c+3}(K-1)$ and $D\le12\sqrt{s\log_2(2s)}$ (S2303(2) with $|\mathrm{supp}\,
  \delta_0|=1$). Face (a): $c=3$, $s=64(K-1)$, $2s=128(K-1)$:
  $d_t\le3+12\sqrt{64(K-1)\log_2(128(K-1))}\le3+12\sqrt{64K\log_2(128K)}
  =3+96\sqrt{K\log_2(128K)}$. **Correct** (matches the S35822 title). Face (b): $c=2$,
  $s=32(K-1)$: $D_W(K)=2+12\sqrt{32K\log_2(64K)}$. **Correct**; it is below the title's
  threshold, so the title's uniform threshold is valid for both targets.
- $E(m)$: need $\frac32M\,(D_W(\frac32M)+1)\le\frac12M\mu$ with
  $D_W(\frac32M)+1=3+12\sqrt{48M\log_2(96M)}$ ($32\cdot\frac32=48$,
  $64\cdot\frac32=96$), i.e. $\mu\ge9+36\sqrt{48M\log_2(96M)}$; $M\le m$ and monotonicity
  give $E(m)=9+36\sqrt{48m\log_2(96m)}$. **Correct.** The chain is strict where needed
  ($K<\frac32M$, $D_W+1>0$) and uses $\frac12M\mu\le M\lceil\mu/2\rceil$.
- Sizes. $E(m)<m$ iff roughly $62208\log_2(96m)<m$: threshold $m\approx1.7\cdot10^6$
  (route file: "$\approx2\cdot10^6$", fine). The $D^n_2$ bound with $E(n)$ beats
  $\lfloor n/2\rfloor+1$ only for $n\gtrsim3.2\cdot10^7$ (about $1.5\cdot10^7$ if
  $E(\lceil n/2\rceil)$ is used, which Theorem 6 allows since $a,b\le\lceil n/2\rceil$).
  Not an error; worth stating on the card next to "asymptotic only".
- Corollary 6.1: Lemma 5 at layer 2 gives $\lfloor n/2\rfloor\lceil\frac12\lceil n/2\rceil
  \rceil\ge\frac12\lfloor n^2/4\rfloor\ge(n^2-1)/8$; $K(D_2(K)+1)\approx96K^{3/2}
  \sqrt{\log_2K}$, so $g(m)=\Theta(m^{4/3}\log^{-1/3}m)$. **Correct.** $C_0=\frac23m_0$
  is absolute but astronomically large.

## 4. Per-card verdicts

**S35820 (non-aligned pieces are Fourier-spread): Correct.** (a), (b), (c) re-proved
independently (Section 1, "Re-derivation"); (d) of the route file (codimension-$c$ support
gives $2^c$ full-support phases) also checked. No fix.

**S35821 (R5 move on W products): Correct with fixes.** Projection, restriction and the
weight lemma re-proved and run on the $(4,4)$ example (tight) and on $\gamma(3,3)$ (no R5
pair, as predicted). Fix (Description or History; the Statement need not be superseded):
the clause $|T|\ge2+\min(\gamma(a-2,b),\gamma(a,b-2))$ uses $\gamma$ at a negative entry
when $a\le1$ or $b\le1$; read it with $\gamma:=0$ there, or restrict the min to blocks of
size $\ge2$ (for $a\le1$ the bound is $2+\gamma(a,b-2)$). Every use has $a,b\ge10$.

**S35822 (no lonely high-dimensional terms): Correct with fixes.** The reduction to
S2303(2) is exact; I found no counterexample and showed (test (iv), item 5) that Theorem 4
is equivalent to S2303(2) up to the factor $2^{c+3}$, so it cannot fail unless S2303 does.
Constants correct. Fix (Description): "Kerdock families ... are pairwise R5-free, so they
need $\Omega(n^2/\log n)$ terms" overstates; correct form: a decomposition of
$\delta_{n,2}$ in which some member of a Kerdock family has no R5 partner among *all*
terms has $K=\Omega(n^2/\log n)$. Not a duplicate: [[S4103]](3) treats only terms on one
common flat; the Walsh step is what handles partial pieces.

**S35823 (slope three quarters): Correct with fixes.** Induction, step check, threshold
chain, base case and transfer all verified (Sections 2, 3). Fixes: (1) the proof of the
last sentence (spanning sets, $\frac23n-C_0$) must first pass to the support of one
representation with nonzero coefficients before invoking S35822 (one line, conclusion
unchanged; the Description's "S35822 on arbitrary spanning sets" should say so); (2) add
to the Description that the $D^n_2$ bound beats $\lfloor n/2\rfloor+1$ only from
$n\approx3\cdot10^7$ ($\approx1.5\cdot10^7$ with $E(\lceil n/2\rceil)$).

Not checked: S2303 itself (relied on its refereed status; only its Section 4 statement
was compared with the use), S0030 (refereed, Lean-proved), and the reduction S35825 / open
card S35824 (outside this brief; I re-computed only the step check of S35825(a), which is
correct).

## 5. Hand-back

Referee B, line 02, file `attacks/round54-second-layer/07-referee-02b.md`. No counterexample; the argument survives every test. No new card (ids S36000-S36029 unused).
1. Verdicts: S35820 Correct; S35821, S35822, S35823 Correct with fixes. Every fix is outside the Statements and none changes a result. R2 holds: $\chi(D^n_2)\ge\frac34n-O(\sqrt{n\log n})$ and $\gamma(m,m)\ge\frac32m-O(\sqrt{m\log m})$, NORM-BASED through S2303(2).
2. Test (iv), the decisive one: Theorem 4 is equivalent to S2303(2) up to the factor $2^{c+3}$. Inverting the Walsh transform of any full-support decomposition of $\delta_0$ gives a lonely term with $K-1=s$, so the bound is sharp in form and cannot fail unless S2303 fails. All escape routes are closed by proved steps: two terms (S34251 caps lonely cancellation at $\frac12+2^{-D_F/2}$); weight-$\le2$ radicals (Lemma 1: at most dimension 2); many small traces (covering forces $K\ge2^{D-2}$); pieces aligned only after restriction (Lemma 3(a), re-proved).
3. Exact small cells agree with what Lemma 2 predicts. $\gamma(3,3)=3$, $\chi(D^5_2)=2$ and $\chi(D^6_2)=3$ each force "no R5 pair", and the known decompositions have Inv $=0$. At $\gamma(4,4)$ the move is tight. Tests (i)-(iii) (basis, pairs, staircase of a weight-2 point) never claim more than the truth; staircases are R5-loaded, and the move discards the whole aligned tail.
4. Induction of Theorem 6: the induction runs on the numbers $\gamma$, starting from a fresh optimal decomposition at each level. The projected family enters only through $\gamma(a',b')\le K-2$, so terms that are killed, zeroed or merged only help, and no terms are created. The remaining object is exactly $\frac12W_a\otimes W_{b-2}$. The potential drops are $2$, $1$ and $2-\frac{a-b}2$, all recomputed. A move always exists when $K<\Phi$.
5. Constants recomputed and correct: $E(m)=9+36\sqrt{48m\log_2(96m)}$, $D_2=3+96\sqrt{K\log_2(128K)}$, $D_W=2+12\sqrt{32K\log_2(64K)}$. Thresholds: $\gamma$ beats the W law from $m\approx1.7\cdot10^6$; the $D^n_2$ bound beats $\lfloor n/2\rfloor+1$ only from $n\approx3\cdot10^7$ (about $1.5\cdot10^7$ with $E(\lceil n/2\rceil)$).
6. Fixes:
   - S35823: for the spanning-set form ($\frac23n-C_0$), pass first to the support of one representation with nonzero coefficients before invoking S35822 (one line).
   - S35822 Description: the Kerdock sentence should say "if some member has no R5 partner among all terms".
   - S35821: read $\gamma$ at a negative entry as $0$ (only matters for $a\le1$ or $b\le1$).
   - S35823 Description: state the size thresholds.
7. Not checked: the proof of S2303 itself (refereed; only its statement was matched to the use), S0030, and S35824/S35825 (only the step check of S35825(a) was recomputed; it is fine).
