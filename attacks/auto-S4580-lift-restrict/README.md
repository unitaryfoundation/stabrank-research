# auto-S4580-lift-restrict

Agent C, run 17, 2026-12-02. Reserved card ids S43300 to S43339.

## Card

S4580 (priority high): is there $c<\frac12$ with $\tau(V)\le2^{O(s^c)}$ for every span $V$ of $s$ full-support phases,
with $\tau$ the superspace conditioning number of S4547?

## Why this card

- Refereed chains to the goal: S4580 -> S40647 -> S39565 -> S41811 -> S41800, and on via S42218/S42217.
- No open pull request claims it (PRs 95-107 checked). Last attempts 2026-11-25 (one barrier, three partial).
- My previous round (PR 95, S42821) and S42820 show that the known barrier lists (compressed chain S40641,
  two-arm chain S4541) are healed by superspaces built from the same linear forms. This round asks whether
  that mechanism is general.

## Method: lift and restrict

Every full-support phase is a restricted product phase. With $\ell(x)\in\{0,1\}$ the integer lift of a parity,
$i^{\ell}$ is a stabilizer phase, and every $\mathbb Z_4$-quadratic phase is $i^{\sum_jc_j\ell_j(x)}$ for some forms $\ell_j$
and $c_j\in\mathbb Z_4$ (lifts of $x_i$ and $x_i+x_{i'}$ suffice). So with $y_j=\ell_j(x)$, a span of $s$ full-support
phases is the restriction to the linear code $\mathcal C=\{(\ell_j(x))_j\}\subseteq\mathbb F_2^L$ of a span of $s$ product
phases $\prod_ji^{c_jy_j}$ on $\mathbb F_2^L$. Product-phase spans have good superspaces (S4545, S4564:
dimension $s^{O(\log s)}$, Gram at least $\frac12$). Questions:
1. How does restriction to $\mathcal C$ change the Gram matrix of a product-phase basis? The change is a sum over
   dual codewords $T\in\mathcal C^\perp$ supported where two basis phases differ.
2. For which codes (dual distance, number of dual words of each weight inside a support) does the S4545
   superspace survive with Gram at least $\frac14$?
3. Can one choose the lift (the forms $\ell_j$) per span so that the relevant supports avoid short dual words?

Hypothesis (link to the goal): a positive answer for a class of spans gives $\tau\le s^{O(\log s)}$ there, hence
EXT_gamma for the vectors whose rank decompositions fall in that class (S40647). A barrier (a code whose
restriction destroys every product superspace) closes the method on S4580.

## Log

- 2026-12-02 run 17: claimed (draft PR 108). `README.md#01-restriction-formula`: Lemma 1, the exact Gram change under
  restriction is a sum over dual codewords $D_2\subseteq T\subseteq D$, so restriction is exact on pairs whose differing
  forms are independent. `README.md#02-where-restriction-must-fail`: by the peak bound, any class theorem from lift-restrict
  gives exponential full-support rank for deltas in that class, so the failure must sit on dependent forms.
  Proposed class: $k$-wise independent lifts. Next (run 18): test on the $2^{\lceil\ell/2\rceil}$ delta construction, the
  compressed chain and S4541, then try to prove the class bound.
- 2026-12-02 run 18: `README.md#03-lift-transfer`, card S43300 (proved, referee running). The S4545 superspace transfers
  through any lift with loss only the lift's norm ratio $\|u\|^2/\|Ru\|^2$, because restricted product phases are
  stabilizer phases. Lifts that preserve the generators' Gram (pairwise independent difference sets; e.g. $w$-sparse
  lifts over $2w$-wise independent forms) give extent ratio and peak $2^{O(\log^2s)}$, independent of $n$. Next: the
  norm-ratio question for general lifts (minimise $\|u\|$ over lifts of $v$), which is where deltas live.
- 2026-12-02 run 18, later: the fresh referee (`referees.md#04-referee-s43300`) found S43300 Correct. Required fixes applied:
  item 3 is read as "every set of at most $2w$ forms is independent" (recorded in History). Two overclaims are removed
  from the Description and notes 02 and 03: "no single frame", and the claim that the known delta constructions
  leave the class (the peak bound only forces $s\ge2^{\Omega(\sqrt\ell)}$). S43300 is refereed; the result goes to ready.

## Open for a later claim

- The norm ratio for lifts that change the Gram matrix: for $v$ in a span of $s$ full-support phases, is there a lift
  $u$ in a span of $\mathrm{poly}(s)$ product phases with $\|u\|^2\le2^{s^c}\|v\|^2$? By S43300(1) this gives EXT$_c$.
- Do the tensor powers of the two-qubit delta $1+(-1)^{x_1+x_2+x_1x_2}$ admit any Gram-preserving lift?

# 01-restriction-formula

## 01: lifting full-support phases, and the Gram change under restriction to a code (run 17)

### Lift

For a linear form $\ell$ on $\mathbb F_2^n$ read $\ell(x)\in\{0,1\}\subset\mathbb Z$. If $\ell=\sum_{i\in A}x_i$ then
$\ell(x)\equiv\sum_{i\in A}x_i-2\sum_{i<i',\,i,i'\in A}x_ix_{i'}\pmod4$, so $\omega^{\ell(x)}$ ($\omega\in\mu_4$) is a $\mathbb Z_4$-quadratic phase.
Conversely $(-1)^{x_ix_{i'}}=i^{\,x_i+x_{i'}-(x_i\oplus x_{i'})}$ (check the four values), so every $\mathbb Z_4$-quadratic phase
$\theta\,i^{a\cdot x}(-1)^{q(x)}$ is $\theta\prod_j\omega_j^{\ell_j(x)}$ for the forms $\ell_j\in\{x_i\}\cup\{x_i\oplus x_{i'}\}$.

**Lift of a span.** Fix forms $\ell_1,\dots,\ell_L$ and $M:\mathbb F_2^n\to\mathbb F_2^L$, $Mx=(\ell_j(x))_j$, with image the linear code
$\mathcal C$. A product phase $p(y)=\prod_j\omega_j^{y_j}$ on $\mathbb F_2^L$ restricts to the phase $p\circ M$ on $\mathbb F_2^n$. Every
span of $s$ full-support phases is $\{p\circ M: p\in P\}$ for a span $P$ of $s$ product phases, with one fixed $M$ (all
$x_i$ and $x_i\oplus x_{i'}$, $L=n+\binom n2$), or with any smaller set of forms that suffices for the $s$ phases.

### Lemma 1 (restriction formula)

Let $f(y)=\prod_{j=1}^Lf_j(y_j)$ with $f_j:\mathbb F_2\to\mathbb C$, and write $f_j(y)=\alpha_j+\beta_j(-1)^y$. Then
$$\mathbb E_x f(Mx)=\sum_{T\in\mathcal C^\perp}\ \prod_{j\in T}\beta_j\prod_{j\notin T}\alpha_j ,$$
where $T$ runs over the dual code, read as subsets of $[L]$. The term $T=\emptyset$ is $\mathbb E_{y\in\mathbb F_2^L}f(y)$.

Proof. Expand the product: $f(y)=\sum_{T\subseteq[L]}\prod_T\beta\prod_{T^c}\alpha\,(-1)^{1_T\cdot y}$. Since $x\mapsto Mx$ is linear,
$\mathbb E_x(-1)^{1_T\cdot Mx}=\mathbb E_x(-1)^{(M^{\mathsf T}1_T)\cdot x}=[M^{\mathsf T}1_T=0]=[1_T\in\mathcal C^\perp]$. $\square$

**Phases.** Let $p,q$ be product phases with letters $\omega_j,\omega'_j\in\mu_4$ and $f=\bar pq$, so $f_j(y)=\rho_j^{\,y}$ with
$\rho_j=\bar\omega_j\omega'_j$ (up to a global unimodular constant). Split the coordinates by $\rho_j$:
- $\rho_j=1$: $\alpha_j=1$, $\beta_j=0$; so $T$ avoids $E(p,q)=\{j:\rho_j=1\}$;
- $\rho_j=-1$: $\alpha_j=0$, $|\beta_j|=1$; so $T$ contains $D_2(p,q)=\{j:\rho_j=-1\}$;
- $\rho_j=\pm i$: $|\alpha_j|=|\beta_j|=2^{-1/2}$; call this set $D_1(p,q)$, and $D=D_1\cup D_2$.

**Corollary 2.** With $\langle p,q\rangle=\mathbb E\bar pq$ on $\mathbb F_2^L$ and $\langle p,q\rangle_{\mathcal C}=\mathbb E_x\overline{p(Mx)}q(Mx)$,
$$\big|\langle p,q\rangle_{\mathcal C}-\langle p,q\rangle\big|\ \le\ 2^{-|D_1|/2}\cdot\#\{T\in\mathcal C^\perp\setminus\{0\}:\ D_2\subseteq T\subseteq D\}.$$
The set counted is the part of an affine subspace of $K=\{T\in\mathcal C^\perp: T\subseteq D\}$ (fix $T_j=1$ on $D_2$) other than $0$, so
the count is at most $2^{\dim K}$; here $K$ is the space of linear relations among the forms $\ell_j$, $j\in D$, and
$\dim K=|D|-\mathrm{rk}\{\ell_j\}_{j\in D}$. In particular the restriction is exact on the pair
($\langle p,q\rangle_{\mathcal C}=\langle p,q\rangle$) whenever the forms indexed by $D(p,q)$ are linearly independent, or more
generally whenever no relation among them contains $D_2$.

This is the Gauss-sum computation of [[S3505]] in coordinates; for the compressed chain it is the window
computation of S42820, with $D$ the window.

### What restriction does to the S4545 superspace

S4545 builds $W=e_0\otimes W(L_0)\oplus e_1\otimes W(L_1)$ along a decision tree on coordinates, with $e_0=\omega^{y_j}$ and
$e_1=\omega^{y_j}(-1)^{y_j}$. Two basis elements that separate at coordinate $j$ have $\rho_j=-1$, so $j\in D_2$: on $\mathbb F_2^L$
they are orthogonal, and after restriction they stay orthogonal unless a relation among the forms of $D$
contains $j$. So the tree survives restriction exactly when, for every pair of basis phases, no linear relation
among the forms they differ on passes through all their separating coordinates. Next: what the tree's pairs
$D(p,q)$ look like, and which codes satisfy this.

# 02-where-restriction-must-fail

## 02: where restriction must fail - deltas (run 17)

### The peak forces it

By S4547(1), $K_V(x)\le\tau(V)$, where $K_V(x)=\sup_{v\in V}|v(x)|^2/\mathbb E|v|^2$. If $V$ contains the point function
$\delta_0$ of $\mathbb F_2^\ell$ (tensored with anything on other qubits), then $K_V(0)\ge2^\ell$, so $\tau(V)\ge2^\ell$. Let
$\mathrm{fs}(|0^\ell\rangle)$ be the least number of full-support phases whose span contains $\delta_0$ (the full-support
rank; tag full-support; $\Omega(\ell^2/\log\ell)\le\mathrm{fs}(|0^\ell\rangle)\le2^{\lceil\ell/2\rceil}$ per the S42120 attempt notes). Then:

- a positive answer $\tau\le2^{Cs^c}$ to S4580 gives $\mathrm{fs}(|0^\ell\rangle)\ge(\ell/C)^{1/c}$, superquadratic for $c<\frac12$
  (this is why S4580 would settle S39404);
- any lift-restrict theorem "$\tau(V)\le s^{O(\log s)}$ whenever the lift of $V$ has property $\mathcal P$" gives
  $\mathrm{fs}_{\mathcal P}(|0^\ell\rangle)\ge2^{\Omega(\sqrt\ell)}$: deltas built from phases whose lift has $\mathcal P$ are exponentially
  expensive.

So the restriction formula of note 01 must fail badly exactly on spans that contain (near-)deltas, and the
natural property $\mathcal P$ is one that the cheap delta constructions violate.

### Cheap deltas violate independence

The point function is a product, $\delta_0=\prod_{i\le\ell}\frac{1+(-1)^{x_i}}2$, an average of all $2^\ell$ characters. In the
lift, characters are $(-1)^{y_j}$ for single coordinates, and all of them are products of the letters $\pm1$:
$\delta_0$ lies in the span of the $2^\ell$ product phases $(-1)^{T\cdot y}$ on the coordinates $y_i=x_i$, with independent
forms, and there restriction is exact: $\tau=2^\ell=s$, no contradiction. (Correction, run 18: the class bound of
S43300 forces only $s\ge2^{\Omega(\sqrt\ell)}$, so it says nothing about deltas from $2^{\ell/2}$ phases. The next
sentence holds in the regime $s\le2^{c\sqrt\ell}$.) Any delta from that few phases must use lifts that change the Gram: on $\mathbb F_2^L$ the lifted phases span no delta (a product-phase span
has $\tau\le s^{O(\log s)}$ by S4545, so its peak is at most that), and the peak $2^\ell$ appears only after restriction,
through the dual-code terms of Lemma 1.

Proposed property: **the forms used by the span are $k$-wise independent** (dual distance of $\mathcal C$ above $k$).
Question for run 18: is there $k=\mathrm{polylog}(s)$ such that $k$-wise independent lifts have $\tau\le s^{O(\log s)}$?
Test it first on the known cheap deltas ($\mathrm{fs}(|0^\ell\rangle)\le2^{\lceil\ell/2\rceil}$, the construction behind it), on
the compressed chain (independent windows of length up to about $n/\log s$), and on $V_L$ of S4541.

# 03-lift-transfer

## 03: the lift-transfer theorem (run 18)

Normalisation: functions on $\mathbb F_2^m$ carry $\langle f,g\rangle=\mathbb E\bar fg$ and $\|f\|^2=\mathbb E|f|^2$. A phase $w$ is the state
$2^{-m/2}\sum_xw(x)|x\rangle$, so a $\mathbb Z_4$-quadratic phase is a unit stabilizer state, and $\xi(v)$ (S2301) is the least
$(\sum|d_t|)^2$ over $v=\sum_td_t\sigma_t$ with unit stabilizer states $\sigma_t$.

Setting of note 01: forms $\ell_1,\dots,\ell_L$ on $\mathbb F_2^n$ (any finite family, repetitions and dependencies allowed),
$M x=(\ell_j(x))_j$, restriction $R:f\mapsto f\circ M$ from functions on $\mathbb F_2^L$ to functions on $\mathbb F_2^n$.

**Lemma 3 (restricted product phases are stabilizer phases).** If $w(y)=\prod_j\omega_j^{y_j}$ with $\omega_j\in\mu_4$, then $Rw$
is a $\mathbb Z_4$-quadratic phase on $\mathbb F_2^n$, hence a unit stabilizer state.

Proof. $\omega_j=i^{c_j}$ and $Rw(x)=i^{\sum_jc_j\ell_j(x)}$ with $\ell_j(x)\in\{0,1\}$. For $\ell=\sum_{i\in A}x_i$, the identity
$b_1+\dots+b_r\equiv(b_1\oplus\dots\oplus b_r)+2e_2(b)\pmod4$ for bits gives $\ell(x)\equiv\sum_{i\in A}x_i-2e_2(x_A)\pmod4$. So
the exponent is $a\cdot x+2q(x)\bmod4$ with $a\in\mathbb Z_4^n$ and $q$ an $\mathbb F_2$-quadratic form. $\square$

**Theorem 4 (lift transfer).** Let $P$ be the span of $s\ge2$ product phases on $\mathbb F_2^L$, and let
$D(s)=s(1+N_0)^{\lfloor\log_{4/3}s\rfloor}$, $N_0=(\lceil2\log_2(2s)\rceil-1)\binom s2$, the dimension bound of [[S4545]].
1. For every $u\in P$: $\xi(Ru)\le2D(s)\,\|u\|^2$.
2. Let $V=R(P)$ and suppose the Gram matrix is preserved on the generators: $\langle Rp_a,Rp_b\rangle=\langle p_a,p_b\rangle$ for
   generators $p_1,\dots,p_s$ of $P$. Then every $v\in V$ satisfies $\xi(v)\le2D(s)\|v\|^2$, so $\log_2(\xi(v)/\|v\|^2)=O(\log^2s)$,
   and $\sup_{v\in V\setminus0}|v(x)|^2/\|v\|^2\le2D(s)$ for every $x$.

Proof. (1) By [[S4545]] there is $W\supseteq P$ with a basis $w_1,\dots,w_N$ of product phases, $N\le D(s)$, whose Gram matrix
$G_W$ has least eigenvalue at least $\frac12$. Write $u=\sum_td_tw_t$. Then $\|u\|^2=d^*G_Wd\ge\frac12\|d\|^2$, so by
Cauchy-Schwarz $\sum_t|d_t|\le\sqrt N\|d\|\le\sqrt{2N}\|u\|$. Now $Ru=\sum_td_tRw_t$ and each $Rw_t$ is a unit stabilizer state
(Lemma 3), so $\xi(Ru)\le(\sum|d_t|)^2\le2N\|u\|^2$. NORM-BASED.
(2) Every $v\in V$ is $Ru$ with $u=\sum_ac_ap_a\in P$. By sesquilinearity $\|v\|^2=\sum_{a,b}\bar c_ac_b\langle Rp_a,Rp_b\rangle=\|u\|^2$, and
(1) gives the extent bound. For the peak, $|v(x)|=|u(Mx)|\le\sum|d_t|$ since each $|w_t|=1$, so
$|v(x)|^2\le2N\|u\|^2=2N\|v\|^2$. $\square$

**Corollary 5 (when the Gram is preserved).** By Lemma 1 (note 01), $\langle Rp_a,Rp_b\rangle=\langle p_a,p_b\rangle$ holds unless
some nonzero linear relation $\sum_{j\in T}\ell_j=0$ has $D_2(p_a,p_b)\subseteq T\subseteq D(p_a,p_b)$. Hence (2) applies when:
- (a) for every pair $a\ne b$ the forms $\{\ell_j:j\in D(p_a,p_b)\}$ are linearly independent; in particular
- (b) each $p_a$ has at most $w$ letters different from $1$ and every $2w$ of the forms $\ell_j$ are linearly independent
  (the code $\mathcal C=M\mathbb F_2^n$ has dual distance above $2w$), since $D(p_a,p_b)\subseteq\mathrm{supp}\,p_a\cup\mathrm{supp}\,p_b$.

So: **a span of $s$ full-support phases that admits a $w$-sparse lift over a $2w$-wise independent family of forms
has extent ratio at most $2D(s)=2^{O(\log^2s)}$ on every vector, whatever $n$ and $w$.**

### Remarks

- The class contains the spans covered by [[S4545]] after a CNOT frame (independent forms). For
  instance $i^{\ell_1},\dots,i^{\ell_L}$ and all products of two of them, over $L$ forms that are $4$-wise
  independent, are pairwise exact by (b) with $w=2$, although $L$ can exceed $n$, so the forms need not be
  coordinates of any single frame.
- Sanity checks. Characters $(-1)^{T\cdot x}$, $T\ne0$, lift with $w=1$ over the distinct nonzero forms $T\cdot x$, which are
  pairwise independent, and the constant character lifts as the product phase $1$, so (2) applies; the point function of $\mathbb F_2^\ell$ is the average of all $2^\ell$ of them, and the peak
  bound $2^\ell\le2D(2^\ell)$ holds. In general (2) shows that a point function of $\mathbb F_2^\ell$ inside such a class
  needs $2D(s)\ge2^\ell$, that is $s\ge2^{\Omega(\sqrt\ell)}$ phases.
- Part (1) needs no hypothesis: the only loss in transferring S4545 through a lift is the norm ratio
  $\|u\|^2/\|Ru\|^2$. So the extent ratio of $v$ is at most $2D(s)\inf\{\|u\|^2/\|v\|^2: u\in P,\ Ru=v\}$, over all lifts.
- The two-phase delta on two qubits, $1+(-1)^{x_1+x_2+x_1x_2}$, uses the weight-3 relation $x_1,x_2,x_1\oplus x_2$ in its
  natural lift, and that lift is not pairwise exact. Whether its tensor powers ($2^{\lceil\ell/2\rceil}$ phases) admit
  some other Gram-preserving lift is not decided here; the peak bound does not exclude it, since $2D(s)\gg2^\ell$ at
  $s=2^{\lceil\ell/2\rceil}$ (referee remark).
