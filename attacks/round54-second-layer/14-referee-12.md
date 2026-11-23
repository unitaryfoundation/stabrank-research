# Referee A of line 12 (round 54): past three quarters

Status: DONE. **Slope one confirmed**: S36170 Correct with fixes (pointers), S36171 Correct with fixes (Description and links), S36172 Correct except the degenerate case $P=\emptyset$ of its rank clause (corrected card S36240), S36173 Correct (wording fix). $\gamma(a,b)\ge a+b-2E_1(m)-4$, $\chi(D^n_2)\ge n-O(\sqrt{n\log n})$ stand, NORM-BASED via [[S2303]](2).

Referee A, independent of the author of `12-past-three-quarters.md` and of referee B (whose file I have not read). No Bash, pure reasoning; every verdict rests on a check written out here.

## 0 Inputs read

- `00-brief.md`, `00-brief-wave2.md`; `02-exact-cancellation.md` in full; its referees `06-referee-02.md`, `07-referee-02b.md`.
- `12-past-three-quarters.md` in full; cards `cards-12/S36170`-`S36173`.
- Sources: `cards-02/S35820`, `S35821`, `S35822`; `cards-06/S35970`; [[S2303]] (statement, exact hypotheses of (2)); `round53-pg/cards-09/S35500`; INDEX rows of [[S0030]], [[S0314]], [[S0316]]-[[S0326]], [[S0339]], [[S0350]], [[S0363]]-[[S0373]], [[S33098]], [[S33190]]-[[S33193]], [[S33280]], [[S32830]]; `ledger/TEMPLATE.md`.

Notation as in the route file: $A_t$, $V_t$, $F_{tu}=A_t\cap A_u$, $\psi_{tu}=u/t$ on $F_{tu}$, $D_v\psi(y_0+w)=\kappa_v(-1)^{\beta(v,w)}$, $\mathrm{rad}=\mathrm{rad}\,\beta$, $\mathrm{Inv}=\{v:D_v\psi\equiv1\}$; $N=V_W\cap\ker\pi_J$, $D_J=\dim\pi_J(W)$.

## 1 S36170 (Theorem 1, block-directed partners)

### 1.1 What a $J$-partner is

I re-derived the direction of [[S34250]](a) that is needed. Let $v\in\mathrm{Inv}\,\psi_{tu}$, $p\in F_{tu}$. On $A_t$, $D_vt(x)=\kappa_{t,v}(-1)^{\lambda_t(x-p)}$ with $\lambda_t$ linear on $V_t$; same for $u$. $D_v\psi_{tu}=D_vu/D_vt\equiv1$ on $F_{tu}$ gives $\kappa_{t,v}=\kappa_{u,v}$ and $\lambda_t=\lambda_u$ on $V_t\cap V_u$, so both extend to one $z\in(\mathbb F_2^n)^*$. Then $X^vZ^z$ (with $(X^vZ^zf)(x)=(-1)^{z\cdot(x+v)}f(x+v)$, say) multiplies $t$ by $(-1)^{z\cdot(p+v)}\kappa_{t,v}$ (the two $(-1)^{\lambda_t(x-p)}$ factors cancel because $z\cdot x=z\cdot p+\lambda_t(x-p)$ on $A_t$) and $u$ by the same constant. Rescale to $Q=\omega X^vZ^z$ with $Qt=t$; then $Qu=u$, $Q^2=I$ on $t\ne0$ forces $Q^2=I$, so $Q$ is Hermitian. Conversely a common $Q$ has $X$-part in $V_t\cap V_u$ and equal derivatives. So:

$u$ is a $J$-partner of $t$ $\iff$ some $v\in\mathrm{Inv}\,\psi_{tu}$ has $|v\cap J|\ge2$ $\iff$ $\pi_J(\mathrm{Inv}\,\psi_{tu})$ contains a vector of weight $\ge2$.

The $Q$ produced has $Qt=t$ and $Qu=u$ (same eigenvalue $+1$), which is what [[S35821]] needs ($t,u\in T_{Q,1}$). **Lemma 0** checked: a subspace of $\mathbb F_2^J$ with all weights $\le1$ is $\{0\}$ or $\{0,e_j\}$ (two distinct $e_i,e_j$ would add to weight 2). Hence for a non-$J$-partner, $\dim\pi_J(\mathrm{Inv}\,\psi_{tu})\le1$.

### 1.2 Face identity, transform, restriction (checked)

$t$ is nowhere zero on $W\subseteq A_t$; dividing $0=\sum_uc_uu(x)$ ($x\in W$) by $t(x)$ gives $c_t+\sum_{u\ne t}c_ug_u=0$ on $W$, $g_u=\psi_{tu}\mathbf 1_{P_u}$, $P_u=A_u\cap W=F_{tu}\cap\{\text{the }c\text{ equations cutting }W\text{ out of }A_t\}$, so $c_u:=\mathrm{codim}_{F_{tu}}P_u\le c$. $K\ge2$ is forced ($c_t\ne0$ and $\phi|_W=0$).

Walsh transform on $V_W$ (base point $w_0\in W$, characters $\xi\in V_W^*$): $c_t2^{\dim W}\delta_0+\sum_uc_u\hat g_u=0$. By [[S35820]](c) (re-proved by both referees of line 02; I re-checked $|\hat g(\xi)|^2=2^{\dim P}\sum_{v\in\mathrm{rad}}\kappa_v(-1)^{\xi(v)}$), $\hat g_u$ is a stabilizer function on $V_W^*$ supported on $\xi_u+\mathrm{rad}_u^\perp$, where $\mathrm{rad}_u=\mathrm{rad}(\psi_{tu}|_{P_u})\subseteq V_{P_u}\subseteq V_W$ and $\perp$ is the annihilator in $V_W^*$ (nonempty because restriction $V_W^*\to\mathrm{rad}_u^*$ is onto).

Restriction to $N^\perp=\mathrm{Ann}(N)$, $\dim N^\perp=\dim V_W-\dim N=\dim\pi_J(V_W)=D_J$ (the kernel of $\pi_J|_{V_W}$ is $N$). The restricted identity is $c_t2^{\dim W}\delta_0|_{N^\perp}=-\sum_uc_u\hat g_u|_{N^\perp}$; the left side is still a nonzero point mass ($0\in N^\perp$). Equivalently (route file Remark (i), checked): $\hat g|_{N^\perp}$ is the transform on $V_W/N$ of the fibre sums $y\mapsto\sum_{z\in y+N}g(w_0+z)$. A stabilizer function restricted to a linear subspace is a stabilizer function on it or $0$: choose coordinates (an invertible linear map, a CNOT circuit) in which $N^\perp$ is a coordinate subspace and apply $\langle0|$ to the other coordinates ([[S0373]]); alternatively, a $\mathbb Z_4$-quadratic phase on a flat restricts to one on a subflat. Its support is $(\xi_u+\mathrm{rad}_u^\perp)\cap N^\perp$; if nonempty it is a coset of $\mathrm{rad}_u^\perp\cap N^\perp=(\mathrm{rad}_u+N)^\perp$, of codimension in $N^\perp$
$$(D-\dim N)-(D-\dim(\mathrm{rad}_u+N))=\dim\mathrm{rad}_u-\dim(\mathrm{rad}_u\cap N),\qquad D=\dim W .$$
Correct as stated.

### 1.3 The codimension estimate $\dim\mathrm{rad}_u-\dim(\mathrm{rad}_u\cap N)\le c_u+2$ (checked line by line)

Write $\psi=\psi_{tu}$ on $F=F_{tu}$, $P=P_u$, $I_P=\mathrm{Inv}(\psi|_P)\subseteq V_P$, base point $y_0\in P$.
1. *$v\in I_P$ gives $\kappa_v=1$ and $\beta(v,\cdot)|_{V_P}=0$*: $D_v\psi(y_0+w)=1$ for $w\in V_P$; $w=0$ gives $\kappa_v=1$, then $(-1)^{\beta(v,w)}=1$.
2. *The kernel $K_0$ of $I_P\to\mathrm{Ann}_{V_F^*}(V_P)$, $v\mapsto\beta(v,\cdot)$, has codimension $\le c_u$ in $I_P$*: the target has dimension $\dim V_F-\dim V_P=c_u$.
3. *$K_0\subseteq\mathrm{Inv}\,\psi\cap V_P$*: for $v\in K_0$, $D_v\psi(y_0+w)=\kappa_v(-1)^{\beta(v,w)}=1$ for all $w\in V_F$, and $K_0\subseteq I_P\subseteq V_P$. (This is the *proof* of [[S35820]](a), not its statement, which only bounds a dimension; the card should say so, fix F1.)
4. *$\dim(K_0\cap\ker\pi_J)\ge\dim K_0-1$*: $\pi_J(K_0)\subseteq\pi_J(\mathrm{Inv}\,\psi)$, of dimension $\le1$ by 1.1 (non-$J$-partner).
5. *$K_0\cap\ker\pi_J\subseteq N$*: it lies in $V_P\cap\ker\pi_J\subseteq V_W\cap\ker\pi_J$.
6. Hence $\dim(I_P\cap N)\ge\dim K_0-1\ge\dim I_P-c_u-1$.
7. *$I_P\subseteq\mathrm{rad}_u$ and $\dim\mathrm{rad}_u\le\dim I_P+1$*: [[S35820]](b) on $P$ ($\kappa$ is a $\pm1$ character of $\mathrm{rad}$ with kernel $\mathrm{Inv}$).
8. $\dim\mathrm{rad}_u-\dim(\mathrm{rad}_u\cap N)\le(\dim I_P+1)-\dim(I_P\cap N)\le c_u+2\le c+2$, using $\mathrm{rad}_u\cap N\supseteq I_P\cap N$.

Every step holds. The estimate is the right one: pieces aligned with $t$ only along $\ker\pi_J$ (for $J=B_1$: along $B_2$) have $\mathrm{rad}_u\subseteq N+(\text{$\le c_u+2$ dims})$, so their fibre sums are spread on $N^\perp$.

### 1.4 Uncertainty step and the constant (checked)

Each nonzero $\hat g_u|_{N^\perp}$ is a stabilizer function on $N^\perp\cong\mathbb F_2^{D_J}$ (linear identification) with support of codimension $c'\le c+2$, hence (route file 02, Lemma 3(d): in coordinates with support $\{w=0\}$, $\mathbf 1_{w=0}=2^{-c'}\sum_b(-1)^{b\cdot w}$) a combination of $2^{c'}\le2^{c+2}$ full-support phases $i^{m\cdot z+2q(z)}$. A full-support stabilizer function $\kappa i^{L}(-1)^q$ with $L$ read in $\{0,1\}$ is of this form ($i^{(\ell\cdot z\bmod2)}=i^{\sum\ell_jz_j}(-1)^{\sum_{j<k}\ell_j\ell_kz_jz_k}$), and the class is preserved by invertible affine changes of variables. So the nonzero function $\delta_0$ on $\mathbb F_2^{D_J}$ is a combination of at most $s=2^{c+2}(K-1)$ $\mathbb Z_4$-quadratic phases: exactly the hypothesis of [[S2303]](2) ($s\ge1$; fewer phases are fine since $\mathcal B$ is nondecreasing). Then $1=|\mathrm{supp}\,\delta_0|\ge2^{D_J}/\mathcal B(s)$, i.e. $D_J\le12\sqrt{s\log_2(2s)}$. Lemma 3(d) is not in the Statement of [[S35820]]; it is proved in route file 02 and in round 53's route file of [[S35611]] (Lemma 1.1(c)), so `uses`/Evidence of S36170 should point there (fix F1).

### 1.5 The W-product application (checked)

$J\subseteq B_1$, $d^J_t=\dim\pi_J(A_t)\ge2$, $c_1,c_2\in J$ in an information set $I$ of the flat $\pi_J(A_t)$ (projection $\pi_J(A_t)\to\mathbb F_2^I$ bijective). Then $A_t\to\mathbb F_2^{\{c_1,c_2\}}$ is onto, so $W=A_t\cap\{x_{c_1}=x_{c_2}=1\}$ is nonempty of codimension exactly 2; every point has $B_1$-weight $\ge2$, so $W_a\otimes W_b$ (block weights $(1,1)$) vanishes on $W$. $\pi_J(W)=\pi_J(A_t)\cap\{y_{c_1}=y_{c_2}=1\}$: "$\subseteq$" is clear, and a point $y$ on the right lifts to $x\in A_t$ with $x_{c_i}=y_{c_i}=1$, i.e. $x\in W$. Two independent coordinates of $I$ fixed: $D_J=d^J_t-2$. With $c=2$: $s=16(K-1)$, $d^J_t\le2+12\sqrt{16(K-1)\log_2(32(K-1))}\le D_1(K)=2+12\sqrt{16K\log_2(32K)}$ (monotone). Correct; the contrapositive is the card's "In particular".

### 1.6 Adversarial tests of Theorem 1

1. *Lifted triple* ([[S35970]]): $t=\mathbf 1_{y=0}$, $u_1=\mathbf 1_{x_1=0}$, $u_2=\mathbf 1_{x_1=1}(-1)^{x\cdot y}$. Common $X$-parts are $(a,0)$ with $a_1=0$ for both pairs. For $J\subseteq\{x_1\}\cup Y$: no $J$-partner, and $D_J=\dim\pi_J(\{y=0\})\le1$. For $J$ containing two of $x_2,\dots,x_D$: both $u_j$ are $J$-partners. Consistent in every case.
2. *Partners invisible to $J$.* $t=\mathbf 1$ on $\mathbb F_2^{J\sqcup Y}$, $1=\sum_ja_jg_j(x_J)$ any full-support expansion on $\mathbb F_2^J$ with $\mathrm{rad}(g_j)=0$, $u_j=g_j(x_J)\otimes\mathbf 1_Y$. Here $\mathrm{Inv}\,\psi_{tu_j}=V_Y$: every $u_j$ is an R5 partner of $t$ once $|Y|\ge3$, so line 02's Theorem 4 is silent, while $\pi_J(\mathrm{Inv})=0$: no $J$-partner, $N=V_Y\supseteq\mathrm{rad}_{u_j}$, codimension $0$ on $N^\perp$, and Theorem 1 returns $|J|\le12\sqrt{4(K-1)\log_2(8(K-1))}$, which is [[S2303]](2) for $\delta_0$ on $\mathbb F_2^J$ (true, and sharp in form). This is exactly the gain the line claims.
3. *Partial pieces aligned only after restriction*: step 2-3 of 1.3 charge them $c_u$. *Pieces aligned along one $J$-coordinate plus $B_2$*: $\pi_J(\mathrm{Inv})=\{0,e_j\}$, charged $1$ (step 4). I found no piece escaping the count.

**Verdict S36170: Correct with fixes** (F1: cite the proof of [[S35820]](a) for $K_0\subseteq\mathrm{Inv}\,\psi\cap V_P$ and route-02 Lemma 3(d) / [[S35611]] route Lemma 1.1(c) for the phase expansion; neither is in a carded Statement).

## 2 S36171 (Theorem 2, slope one)

### 2.1 Is "aligned in $J$" what the move needs? (yes)

[[S35821]]: for a Hermitian $Q$ with $X$-part $v$, $|v\cap B_1|\ge2$, and any $\lambda$, $|T|\ge|T_{Q,\lambda}|+\gamma(a-2,b)$. Re-checked: $\Pi=\frac12(I-\lambda Q)$ kills $T_{Q,\lambda}$ and keeps other terms stabilizer or $0$; $Q(W_a\otimes W_b)$ lives on $\{e_i+e_j+v\}$ ($i\in B_1$, $j\in B_2$), whose restriction to $S'\subseteq v\cap B_1$, $|S'|=2$, is $(e_i)_{S'}+11\ne00$; so $\langle0_{S'}|\Pi(W_a\otimes W_b)=\frac12W_{a-2}\otimes W_b$, the $B_2$-part of $v$ being irrelevant. A $J$-partner with $J\subseteq B_1$ gives $Q$ with $Qt=t$, $Qu=u$ and $|v\cap B_1|\ge|v\cap J|\ge2$, so $\{t,u\}\subseteq T_{Q,1}$ and $K\ge2+\gamma(a-2,b)$. Conversely, a pair $t,u$ in one eigenspace of a $Q$ with $|v\cap B_1|\ge2$ is a $B_1$-partner pair (replace $Q$ by $-Q$ if $\lambda=-1$). So "$B_1$-partner" is *exactly* the hypothesis of the $B_1$-form of the move: nothing is lost and nothing extra is assumed.

### 2.2 Block reach, projected form (checked)

For $i\in B_1$: $\langle e_i|_{B_1}(W_a\otimes W_b)=W_b$, each $\langle e_i|_{B_1}t$ is a stabilizer state or $0$ ([[S0373]], applied $a$ times), nonzero iff $e_i\in\pi_{B_1}(A_t)$; so $\ge\chi(W_b)=\lceil b/2\rceil$ terms have $e_i\in\pi_{B_1}(A_t)$ ([[S0030]]). The $e_i$ are affinely independent in $\mathbb F_2^{B_1}$ ($e_i+e_1$, $i\ne1$, independent), so a flat of dimension $d^{B_1}_t$ contains at most $d^{B_1}_t+1$ of them. Double counting: $\sum_t(d^{B_1}_t+1)\ge a\lceil b/2\rceil$. This is [[S35500]](b) at $k=2$ with $P_1(A_t)\le d^{B_1}_t+1$ (the Description of S35500 already notes the activity form); since $d^{B_1}_t\le d_t$ it is a strengthening of line 02's Lemma 5 with the same proof.

### 2.3 The induction (checked)

$E=E_1(m)$, $\Phi(a,b)=a+b-2E-4$, strong induction on $a+b$ over $\{(a,b):1\le a,b\le m,\ \min(a,b)>E\}$; no separate base is needed (the smallest cells fall in the second case of the step check). WLOG $a\ge b>E$ ($\ge E_1(1)>600$). $T$ optimal (nonzero coefficients, pairwise non-proportional: the hypotheses of S36170), $K=\gamma(a,b)<\Phi(a,b)<a+b\le2a$.
- *Existence.* If all $d^{B_1}_t\le D_1(K)$: $\frac12ab\le a\lceil b/2\rceil\le K(D_1(K)+1)<2a(D_1(2a)+1)$ ($K<2a$ strictly, $D_1$ increasing and positive), so $b<4(D_1(2a)+1)$. Arithmetic: $D_1(2a)=2+12\sqrt{16\cdot2a\log_2(32\cdot2a)}=2+12\sqrt{32a\log_2(64a)}$ and $4(D_1(2a)+1)=12+48\sqrt{32a\log_2(64a)}=E_1(a)\le E_1(m)$. Contradiction with $b>E$. So some $t$ has $d^{B_1}_t>D_1(K)\ (\ge2)$, and S36170 with $J=B_1$ (the *same* block that block reach was run on) gives $u$ and $Q$.
- *Move.* 2.1: $K\ge2+\gamma(a-2,b)$, $a-2\ge b-2\ge1$.
- *Step check.* If $\min(a-2,b)>E$: $(a-2,b)$ is in the range with smaller sum, $\gamma(a-2,b)\ge\Phi(a,b)-2$, so $K\ge\Phi(a,b)$. Otherwise $a-2\le E$ (as $b>E$), so $b\le a\le E+2$ and $\Phi(a,b)\le2(E+2)-2E-4=0<1\le K$. Both contradict $K<\Phi$. When $a\in\{b,b+1\}$ the new pair has $b$ as its larger block; the hypothesis is symmetric, so this is fine.

The induction uses only the number $\gamma(a-2,b)$ of the projected target, never the projected family, so nothing about the image of $T$ matters (merged or zeroed terms only help). I find no gap. The potential falls by exactly 2 per move and each move pays 2 terms, so the bound is $a+b$ up to the $O(E)$ lost at the bottom $(a,b)\approx(E,E)$.

### 2.4 Consequences (checked)

- $\gamma(m,m)\ge2m-2E_1(m)-4$ for $m>E_1(m)$.
- $\frac12(I-Z_{B_1})\delta_{n,2}=W_{|B_1|}\otimes W_{|B_2|}$ ([[S0320]]); $|B_1|=\lfloor n/2\rfloor$, $m=\lceil n/2\rceil$: $\chi(D^n_2)\ge n-2E_1(\lceil n/2\rceil)-4$ when $\lfloor n/2\rfloor>E_1(\lceil n/2\rceil)$. Correct.
- Corollary 2.1: $\langle1|_j\delta_{n,k}=\delta_{n-1,k-1}$ (weight-$k$ strings with $x_j=1$), stabilizer states go to stabilizer states or $0$ ([[S0314]]/[[S0373]]); after $k-2$ steps $\delta_{n',2}$, $n'=n-k+2$; Theorem 2 with blocks $\lfloor n'/2\rfloor,\lceil n'/2\rceil\le n=m$ gives $n'-2E_1(n)-4=n-k-2E_1(n)-2$ under $\lfloor n'/2\rfloor>E_1(n)$. Correct as stated. (For $k>n/2$ the symmetry $\chi(D^n_k)=\chi(D^n_{n-k})$ gives more; not an error.)
- Corollary 2.2 (route file only): correct, $m=\max(a,b)$.

### 2.5 Consistency with known values and upper bounds

- *Upper bounds on $\gamma$.* $\gamma(a,b)\le\lceil a/2\rceil\lceil b/2\rceil$ ([[S0318]]), $\gamma(3k,3l)\le2kl+\gamma(k,l)$ ([[S0319]]), $\gamma(3^j,t3^j)\le ab/4+3t/4$ ([[S0350]]), subadditivity $\gamma(a,b_1+b_2)\le\gamma(a,b_1)+\gamma(a,b_2)$: all are $\ge a+b$ once $\min(a,b)\ge9$, far below the threshold $\min>E_1(m)>600$. The only known values below $a+b$ sit at $\min(a,b)\le6$: $\gamma(4,4)=4$, $\gamma(3,6)=5$, $\gamma(4,5)\le6$, $\gamma(5,5)\le7$, $\gamma(6,6)\le9$, and $\gamma(3,b)\le\frac56b+O(1)$ ($\lambda(3)\le\frac56$, [[S0350]]). None is in range. They do show that the threshold is essential (no bound $a+b-C$ with $C$ absolute can hold at $\min=3$), and the theorem respects this: at $\min(a,b)\le E$ it claims nothing.
- *Unbalanced cells near the threshold.* $b=E_1(m)+1$, $a=m$: the claim is $\gamma\ge m-E_1(m)-3$. Upper bounds there: $\lceil b/2\rceil\lceil m/2\rceil$, $\lceil b/3\rceil\gamma(3,m)\approx\frac{5}{18}bm$, both $\gg m$. No construction with $\gamma(b,m)<m$ at $b\ge4$ is known. Theorem 2 gives no information on $\lambda(b)=\inf_m\gamma(b,m)/m$ for fixed $b$ (for $m\to\infty$, $E_1(m)>b$), so it does not touch $\lambda(3)\le\frac56$ or [[S33193]]'s "rate above $\frac56$ fails at $a=3$": with a block of size 3, block reach gives $\sum_t(d^{B_1}_t+1)\ge2a$ only, i.e. average projection $O(1)$, and no high-projection term is forced. Consistent.
- *Small exact cells, as predictions of the move (Theorem 1 itself is vacuous there, $D_1(2)>160$).* A pair aligned in a block $B$ of an optimal decomposition forces $\gamma\ge2+\gamma(\text{$B$ shrunk by 2})$. $(3,3)$: $3<2+\gamma(1,3)$, so no aligned pair in either block; both decompositions have $\mathrm{Inv}=0$ (referee B of line 02). $(4,4)$: $4=2+\gamma(2,4)$, the expanded $\frac14(u+f)^{\otimes2}$ has aligned pairs, tight. $(3,6)$: $5<2+\gamma(3,4)=6$, so no pair aligned in the 6-block, while $5=2+\gamma(1,6)$ allows the 3-block; this matches [[S0365]] (drop (R) equal to 1). No contradiction.
- *Dicke cells.* $\chi(D^n_2)\le(\frac{19}{240}+o(1))n^2$ and the exact table ($n\le8$, [[S0371]]) are untouched (the bound is $\le0$ there). At higher layers all known upper bounds on $\chi(D^n_k)$ are super-linear; Corollary 2.1 is consistent with them and with the linear lower bounds [[S33280]].

### 2.6 Sizes (recomputed)

$n-2E_1(\lceil n/2\rceil)-4>\lfloor n/2\rfloor+1$ needs, with $x=n/2$, $x>29+96\sqrt{32x\log_2(64x)}$, i.e. $x\approx294912\log_2(64x)$: $x\approx8.6\cdot10^6$, $n\approx1.7\cdot10^7$, as the card says. Against line 02 (with $E(\lceil n/2\rceil)$) the new bound is better iff $\frac n4>2E_1(x)-E(x)+O(1)\approx294\sqrt{x\log_2(64x)}$, i.e. $x\approx3.45\cdot10^5\log_2(64x)$: from about $n\approx2\cdot10^7$. Between $1.5\cdot10^7$ and $2\cdot10^7$ line 02's numbers are better. Asymptotic only; worth one sentence (fix F2).

**Verdict S36171: Correct with fixes** (F2 sizes sentence; F3 `related` add [[S35500]] (block reach is its $k=2$ case in projected form) and, optionally, `uses` add [[S34250]], [[S35820]], which enter through S36170 and S35821). The Statement stands as written: $\gamma(a,b)\ge a+b-2E_1(m)-4$ for $\min(a,b)>E_1(m)$, $\liminf\chi(D^n_2)/n\ge1$, $\liminf\gamma(m,m)/m\ge2$, $\chi(D^n_k)\ge n-k-2E_1(n)-2$. NORM-BASED through [[S2303]](2) only; nothing 2-adic.

## 3 S36172 (Proposition 3, group moves)

- *Group.* Hermitian Paulis square to $I$; $H$ abelian, so elementary abelian; $-I\notin H$ and Hermitian scalars are $\pm I$, so $I$ is the only scalar in $H$. $Q\mapsto\varepsilon(Q)Q$ is a unitary representation, so $\Pi=|H|^{-1}\sum_Q\varepsilon(Q)Q$ is the projector onto $\{\phi:Q\phi=\varepsilon(Q)\phi\ \forall Q\}$, and $\Pi Q=|H|^{-1}\sum_R\varepsilon(R)RQ=\varepsilon(Q)\Pi$ (substitute $R'=RQ$). It equals $\prod_i\frac12(I+\varepsilon(g_i)g_i)$ over generators.
- *Killing.* $Qs=-\varepsilon(Q)s$ gives $\varepsilon(Q)\Pi s=\Pi Qs=-\varepsilon(Q)\Pi s$, so $\Pi s=0$. Other terms: each factor $\frac12(I\pm g_i)$ and then $\langle0_P|$ keep stabilizer states or give $0$ ([[S0373]]). Checked.
- *Target.* For $Q\ne I$, $|X(Q)\cap P|\ge2$ (so $X(Q)\ne0$), $Q(W_a\otimes W_b)$ lives on $\{e_i+e_j+X(Q)\}$, whose $P$-part $(e_i)_P+X(Q)_P$ has weight $\ge1$; so $\langle0_P|\Pi(W_a\otimes W_b)=|H|^{-1}\langle0_P|(W_a\otimes W_b)=|H|^{-1}W_{a-|P|}\otimes W_b$ (strings with $x_P=0$). The images of $T\setminus T_{H,\varepsilon}$ span it: $|T|-|T_{H,\varepsilon}|\ge\gamma(a-|P|,b)$, with $\gamma(0,b)=0$. Correct.
- *Rank.* $Q\mapsto X(Q)_P$ is a homomorphism $H\to\mathbb F_2^P$, injective because $Q\ne I$ has $|X(Q)_P|\ge2$; the image has minimum weight $\ge2$, so its dimension is $\le|P|-1$ **when $P\ne\emptyset$**. For $P=\emptyset$ the hypothesis forces $H=\{I\}$ and the claimed $\mathrm{rank}\,H\le|P|-1=-1$ is false. Degenerate, but the Statement is literally false there; the inequality part is true for all $P$.
- *Relation to [[S33193]](i)* (INDEX row: independent R-side $X$-parts of distance 2 give $\gamma(a,b)\ge\gamma(a,b-m)+k$): the group form is a genuine generalisation (every wrong-sign eigenvector of any element dies, independence of the named terms not needed). The $H=\{I,Q\}$ case is [[S35821]]. Not a duplicate.

**Verdict S36172: Correct with one fix** (F4): the rank clause needs $P\ne\emptyset$ (or read $\mathrm{rank}\,H\le\max(0,|P|-1)$). Since Statements are immutable, I wrote the corrected card `cards-14/S36240-group-moves-on-W-products-nonempty-P.md` (identical except $P\ne\emptyset$ in the rank clause); the coordinator may instead accept S36172 with a History note if the protocol allows degenerate-case notes. Nothing downstream uses $P=\emptyset$ (S36173(b) uses the rank bound only for $\mathrm{rank}\,H\ge2$).

## 4 S36173 (Proposition 4, where the method stops)

**(a)** Induction on $a+b$. If $\min(a,b)\le E$: $L\le\lceil\max/2\rceil\le\max\le a+b-1$. Otherwise, empty move set gives $L=-\infty$; else for the maximising move, $(a_\mu,b_\mu)\in\mathbb Z_{\ge1}^2$ has sum $a+b-p_\mu<a+b$ ($p_\mu\ge1$), and $L(a,b)\le r_\mu+(a+b-p_\mu)+1\le a+b+1$ ($r_\mu\le p_\mu$). Correct (even $L\le a+b-1$). It is a statement about the formal scheme "rate-$\le1$ moves plus the W-law base", nothing more: an argument with a better base (e.g. a proved $\gamma\ge\theta ab$ at small $\min$) or moves across both blocks is not covered. The Description's "whatever potential is used" is accurate only in that sense (fix F5, wording).

**(b)** Checked. Stabilizers of $t=|+\rangle^{\otimes D}|0\rangle^{\otimes D}$: exactly $Q_{a,b}=X^{(a,0)}Z^{(0,b)}$ ($2^{2D}$ commuting elements on disjoint supports); a Hermitian $Q$ with $Qt=\mu t$ has $\mu Q=Q_{a,b}$. With $(Q_{a,b}f)(x,y)=(-1)^{b\cdot y}f(x+a,y)$: $Q_{a,b}u_1=(-1)^{b\cdot y}\mathbf 1_{x_1=a_1}$, proportional to $u_1$ iff $a_1=0,b=0$; $Q_{a,b}u_2=[a_1=0](-1)^{(a+b)\cdot y}u_2$, proportional iff $a_1=0,b=a$ (the $y$-phase must be constant on a support containing every $y$). All three eigenvectors of one $Q$ forces $a=b=0$, $Q=\pm I$, excluded. Cases: $H=\{I\}$ kills nothing ($-\varepsilon(I)=-1$); $H=\{I,Q\}$ kills at most 2 and $|P|\ge2$; $\mathrm{rank}\,H\ge2$ gives $|P|\ge3$ (S36172's rank bound, valid as $P\ne\emptyset$ here). So at most $|P|$ die. The plain padding has the rate-$\frac32$ move ($X^v$, $v_1=0$, $|v\cap P|\ge2$, $\varepsilon=-1$ on $X^v$ kills all three on $|P|=2$), as stated.

Scope remark (no fix needed): (b) refutes every *local* statement "a face of large dimension certifies a group move of rate $>1$ among the terms meeting it"; it says nothing about decompositions of $W_a\otimes W_b$, where the triple cannot occur as is. The route file says this ("must use several faces, the target, or optimality").

**Verdict S36173: Correct** (wording fix F5 in the Description of (a)).

## 5 Other parts of the route file (not carded; brief remarks)

- Remark (ii) of Theorem 1 ($J=[n]$: no shared Pauli of $X$-weight $\ge2$, $s=2^{c+2}(K-1)$): correct by the same count (Lemma 0 gives $\dim\mathrm{Inv}\le1$).
- 1.6.2 (several partners of one term commute, as all lie in $\mathrm{Stab}(t)$): correct; the rate count $\le1+r$ dying over $|P|\ge r+1$ is a statement about what is *certified*, not a theorem about decompositions.
- Q12 and its reduction are SKETCH/OPEN and were not refereed beyond the step check ($|P|\le a/2$ and $a-|P|\le E'$ give $a\le2E'$, $\Phi\le0$: fine).

## 6 Verdicts

- **S36170** (block-directed partners, NORM-BASED): **Correct with fixes** (F1). The codimension estimate $\dim\mathrm{rad}_u-\dim(\mathrm{rad}_u\cap N)\le c_u+2$ is right (Section 1.3, eight steps); the restricted identity on $N^\perp\cong\mathbb F_2^{\dim\pi_J(W)}$ is a nonzero combination of $\le2^{c+2}(K-1)$ full-support $\mathbb Z_4$-quadratic phases, exactly [[S2303]](2); the W-product face gives $D_1(K)=2+12\sqrt{16K\log_2(32K)}$.
- **S36171** (slope one, NORM-BASED): **Correct with fixes** (F2, F3; Description and links only). Block reach on $B_1$ (larger block), S36170 on the same $B_1$, the $B_1$-move of [[S35821]], potential $a+b-2E_1-4$, threshold $E_1(m)=12+48\sqrt{32m\log_2(64m)}$ all check; consistent with every upper bound and small exact value I know. I confirm $\gamma(a,b)\ge a+b-2E_1(m)-4$ ($\min>E_1(m)$), $\gamma(m,m)\ge2m-o(m)$, $\chi(D^n_2)\ge n-O(\sqrt{n\log n})$, $\chi(D^n_k)\ge n-k-2E_1(n)-2$.
- **S36172** (group moves): **Correct except the degenerate case** $P=\emptyset$ of the rank clause (F4); corrected card `cards-14/S36240-group-moves-on-W-products-nonempty-P.md`.
- **S36173** (rate-one cap, single-face barrier): **Correct** (F5 wording).

## 7 Fixes

- **F1 (S36170 proof pointers).** The proof uses (i) the structural content of the *proof* of [[S35820]](a): the kernel $K_0$ of $\mathrm{Inv}(\psi|_P)\to\mathrm{Ann}(V_P)$ has codimension $\le c$ and lies in $\mathrm{Inv}\,\psi\cap V_P$; (ii) route file 02, Lemma 3(d) (= round-53 Lemma 1.1(c) of the [[S35611]] route file): a stabilizer function with support of codimension $c'$ is a combination of $2^{c'}$ full-support $\mathbb Z_4$-quadratic phases. Neither is in a carded Statement. State both in the Description (or Evidence) of S36170 with these pointers; add [[S35611]] to `related`. Both re-proved here (1.3 steps 1-3, 1.4).
- **F2 (S36171 Description, sizes).** Add: the bound beats line 02's $\frac34n-E(\lceil n/2\rceil)$ numerically only from about $n=2\cdot10^7$ (and $\lfloor n/2\rfloor+1$ from $1.7\cdot10^7$, as stated).
- **F3 (S36171 links).** `related` add [[S35500]] (block reach is its $k=2$ case with $P_1(A)\le\dim\pi_{B_1}(A)+1$); optionally `uses` add [[S34250]], [[S35820]] (enter through S36170, S35821).
- **F4 (S36172 Statement).** Rank clause false for $P=\emptyset$; supersede by S36240 (rank clause for nonempty $P$), or keep S36172 with a History note. The inequality part is true for all $P$.
- **F5 (S36173 Description).** "whatever potential is used" should read "for any potential in the formal scheme of (a): rate-$\le1$ moves in one block plus the W-law base at $\min\le E$"; (a) holds even with $a+b-1$.

## Hand-back

Referee A, line 12, file `attacks/round54-second-layer/14-referee-12.md`. One card in `cards-14/`: id S36240 used, S36241-S36269 free. No Bash, pure reasoning; I did not read referee B.
1. **Slope one confirmed.** S36170 and S36171 check line by line. $\gamma(a,b)\ge a+b-2E_1(m)-4$ for $\min(a,b)>E_1(m)=12+48\sqrt{32m\log_2(64m)}$. Hence $\gamma(m,m)\ge2m-o(m)$, $\chi(D^n_2)\ge n-O(\sqrt{n\log n})$ and $\chi(D^n_k)\ge n-k-2E_1(n)-2$. NORM-BASED through [[S2303]](2) only. Asymptotic only: it beats $\lfloor n/2\rfloor+1$ from $n\approx1.7\cdot10^7$, and line 02's numbers only from $n\approx2\cdot10^7$.
2. S36170 **Correct with fixes** (F1, pointers only). The key estimate $\dim\mathrm{rad}_u-\dim(\mathrm{rad}_u\cap N)\le c_u+2$ holds:
   - $K_0=\ker(\mathrm{Inv}(\psi|_P)\to\mathrm{Ann}V_P)$ has codimension $\le c_u$ and lies in $\mathrm{Inv}\,\psi\cap V_P$;
   - a non-$J$-partner has $\dim\pi_J(\mathrm{Inv}\,\psi)\le1$;
   - $\mathrm{rad}$ exceeds $\mathrm{Inv}$ by at most 1.
   
   On $N^\perp\cong\mathbb F_2^{\dim\pi_J(W)}$ the identity is a nonzero combination of $\le2^{c+2}(K-1)$ full-support $\mathbb Z_4$ phases, exactly the input S2303(2) needs. F1: the proof uses the proof of S35820(a) and route-02 Lemma 3(d) (= S35611 route Lemma 1.1(c)), neither of which is in a carded Statement.
3. "Aligned in $J$", $J\subseteq B_1$, is exactly the hypothesis of the $B_1$-form of the move [[S35821]]: two terms in one eigenspace of a $Q$ with $|X(Q)\cap B_1|\ge2$. Block reach (projected form, = S35500(b) at $k=2$) and S36170 are both run on the larger block. The step check at $a-2\le E$ gives $\Phi\le0$.
4. S36171 **Correct with fixes** (F2: size sentence; F3: `related` add S35500). It is consistent with every known upper bound: everything below $a+b$ sits at $\min(a,b)\le6$, e.g. $\gamma(4,4)=4$, $\gamma(3,6)=5$, $\lambda(3)\le\frac56$. At unbalanced cells near the threshold the known upper bounds are $\gg m$. The theorem says nothing about $\lambda(b)$ for fixed $b$. Small cells agree with the move's predictions: none at $(3,3)$; tight at $(4,4)$; at $(3,6)$ only the 3-block, matching S0365.
5. S36172 **Correct except a degenerate case**: $\mathrm{rank}\,H\le|P|-1$ fails for $P=\emptyset$ (then $H=\{I\}$). The corrected card is `cards-14/S36240-group-moves-on-W-products-nonempty-P.md` (PROVED; requires $P$ nonempty). The inequality part holds for all $P$; nothing downstream uses $P=\emptyset$.
6. S36173 **Correct**. (a) is an elementary induction (it even gives $a+b-1$); F5: it covers only the formal scheme of rate-$\le1$ one-block moves plus the W-law base. (b) re-checked: the stabilizers of $t$ are $X^{(a,0)}Z^{(0,b)}$; $u_1$ needs $a_1=0,b=0$; $u_2$ needs $a_1=0,b=a$. So no single $Q$ has all three as eigenvectors, and every group move has rate $\le1$. It is a barrier for local (one-face) lemmas only.
7. No error affecting a result. Q12 (OPEN) and 1.6.1 (SKETCH) were not refereed.
