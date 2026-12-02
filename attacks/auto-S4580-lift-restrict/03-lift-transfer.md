# 03: the lift-transfer theorem (run 18)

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

## Remarks

- The class strictly contains the spans covered by [[S4545]] after a CNOT frame (independent forms). For
  instance $i^{\ell_1},\dots,i^{\ell_L}$ and all products of two of them, over $L$ forms that are $4$-wise
  independent, are pairwise exact by (b) with $w=2$, although $L$ can exceed $n$, so the forms need not be
  coordinates of any single frame.
- Sanity checks. Characters $(-1)^{T\cdot x}$ lift with $w=1$ over the distinct forms $T\cdot x$, which are pairwise
  independent, so (2) applies; the point function of $\mathbb F_2^\ell$ is the average of all $2^\ell$ of them, and the peak
  bound $2^\ell\le2D(2^\ell)$ holds. In general (2) shows that a point function of $\mathbb F_2^\ell$ inside such a class
  needs $2D(s)\ge2^\ell$, that is $s\ge2^{\Omega(\sqrt\ell)}$ phases.
- Part (1) needs no hypothesis: the only loss in transferring S4545 through a lift is the norm ratio
  $\|u\|^2/\|Ru\|^2$. So the extent ratio of $v$ is at most $2D(s)\inf\{\|u\|^2/\|v\|^2: u\in P,\ Ru=v\}$, over all lifts.
- The point function needs no lift-norm loss only if its lift is already peaked; by note 02 the cheap deltas
  ($2^{\lceil\ell/2\rceil}$ phases) use the weight-3 relations $x_1,x_2,x_1\oplus x_2$ and are not pairwise exact.
