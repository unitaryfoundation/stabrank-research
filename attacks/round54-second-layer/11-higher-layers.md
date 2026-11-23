# Line 11: the layer-$k$ form of line 02 (round 54, wave 2)

Status: DONE. **Layer-$k$ form proved (NORM-BASED through [[S2303]](2), pending referee):** $\Gamma_k(a)=\chi(W_{a_1}\otimes\cdots\otimes W_{a_k})\ge|a|-\frac12\max_ja_j-E_k(m)$ with $E_k(m)\le12(k-1)+144\sqrt{8km\log_2(16km)}$ (Theorem E); hence $\chi(D^n_k)\ge(1-\frac1{2k})n-12k-576\sqrt{n\log_2(32n)}$, e.g. $\chi(D^n_3)\ge\frac56n-O(\sqrt{n\log n})$ (Corollary F), and $\chi(D^n_k)\ge\max(k,n-k)-582\sqrt{n\log_2(32n)}$ for $\sqrt n\le k\le n-\sqrt n$ (Corollary G). The sketched potential and constant of line 02 are correct and are the ceiling of the method (1.8); the error is better than sketched. Ids S36130-S36134 used, cards in `cards-11/`. Pure reasoning, nothing 2-adic.

## 0 Inputs read

- `00-brief.md`, `00-brief-wave2.md`; `02-exact-cancellation.md` in full (Sections 1.1-1.9, 2); referee `07-referee-02b.md` in full.
- Proposed cards `cards-02/S35821`, `S35822`; round-53 card `cards-09/S35500`.
- Ledger cards [[S2303]], [[S33281]], [[S33801]], [[S0316]], [[S34130]], [[S34250]], `TEMPLATE.md`; INDEX rows S0309-S0316, S0325-S0364, S33280, S33891-S33895, S34100-S34139, S34250-S34256.

## 1 Claims

### 1.0 Conventions

Notation of line 02, Section 1.0: a term $t$ has support $A_t$ (a flat), direction space $V_t$, $d_t=\dim A_t$; for two terms $F_{tu}=A_t\cap A_u$, $\psi_{tu}=u/t$ on $F_{tu}$ (a phase function), $\mathrm{Inv}\,\psi$ and $\mathrm{rad}\,\psi$ as there. A *decomposition* of $\phi$ is a set $T$ of $K$ pairwise non-proportional stabilizer states with coefficients $c_t\ne0$, $\sum c_tt=\phi$; *optimal* if $K=\chi(\phi)$. $\mathcal B(s)=2^{12\sqrt{s\log_2(2s)}}$ as in [[S2303]].

Blocks: $k\ge1$, $a=(a_1,\dots,a_k)$ with all $a_j\ge1$, $[n]=B_1\sqcup\dots\sqcup B_k$, $|B_j|=a_j$, $n=|a|:=\sum_ja_j$, $M(a)=\max_ja_j$,
$$\Psi_a=W_{a_1}\otimes\cdots\otimes W_{a_k}=\sum_{x\in O_a}|x\rangle,\qquad O_a=\{x:|x_{B_j}|=1\ \forall j\},\qquad \Gamma_k(a)=\chi(\Psi_a).$$
If some entry is $0$ put $\Psi_a=0$, $\Gamma_k(a)=0$ (referee 07, fix to S35821). $Z_{B}=\prod_{i\in B}Z_i$. A vector $v\in\mathbb F_2^n$ is *block-even* if $|v\cap B_j|$ is even for every $j$. $a-2e_j$ lowers the $j$-th entry by $2$; $a_{-j}$ deletes it.

Two terms $t\ne u$ of a decomposition are *partners* if $F_{tu}\ne\emptyset$ and $\mathrm{Inv}\,\psi_{tu}\ne0$; by [[S34250]](a) this holds iff some Hermitian (signed) Pauli $Q$ with nonzero $X$-part satisfies $Qt=t$, $Qu=u$. (Line 02 asked for $X$-weight $\ge3$; at the block products the weaker notion suffices, Lemma A(c).)

Functions: $D(x)=2+12\sqrt{8x\log_2(16x)}$ for $x\ge1$ (increasing), and for $k\ge2$
$$\theta_k(m)=(2k-1)^{\frac1{k-1}}\Big(2+\frac{D\big((k-\tfrac12)m\big)}{k-1}\Big),\qquad E_1(m)=0,\quad E_k(m)=E_{k-1}(m)+\theta_k(m)=\sum_{j=2}^k\theta_j(m).$$
Explicitly $D((k-\frac12)m)=2+12\sqrt{(8k-4)m\log_2((16k-8)m)}$; $\theta_2(m)=12+36\sqrt{12m\log_2(24m)}$, $\theta_3(m)=\sqrt5\,(3+6\sqrt{20m\log_2(40m)})$.

### 1.1 Lemma A (the $k$-block move; PROVED; card S36130)

Let $T$ be a finite set of stabilizer states with $\Psi_a\in\operatorname{span}T$, $Q=\alpha X^vZ^w$ a Hermitian Pauli operator, $\lambda\in\{\pm1\}$, $T_{Q,\lambda}=\{t\in T:Qt=\lambda t\}$.
(a) If $|v\cap B_j|$ is odd for some $j$, then $|T|\ge|T_{Q,\lambda}|+\Gamma_k(a)$.
(b) If $|v\cap B_j|\ge2$ for some $j$, then $|T|\ge|T_{Q,\lambda}|+\Gamma_k(a-2e_j)$.
(c) If $T$ is an optimal decomposition and $t\ne u$ are partners, then there is $j$ with $a_j\ge2$ and $|v\cap B_j|\ge2$ for the $X$-part $v\ne0$ of a common signed stabilizer, and $\Gamma_k(a)\ge2+\Gamma_k(a-2e_j)$.
(d) (restriction) For every $j$ and $k\ge2$: $\Gamma_k(a)\ge\Gamma_{k-1}(a_{-j})$; and $\Gamma_1(a_1)=\lceil a_1/2\rceil$ ([[S0030]]).

Proof. $\Pi=\frac12(I-\lambda Q)$ kills $T_{Q,\lambda}$; Pauli projectors and computational-basis bras on a set of qubits map stabilizer states to stabilizer states or $0$ ([[S0373]], item 1). Since $Q|x\rangle=\alpha(-1)^{w\cdot x}|x+v\rangle$, $Q\Psi_a$ is supported on $O_a+v$.
(a) For $y=x+v$, $x\in O_a$: $|y_{B_j}|\equiv1+|v\cap B_j|\equiv0$. So $\frac12(I-Z_{B_j})$ kills $Q\Psi_a$ and fixes $\Psi_a$ ($Z_{B_j}\Psi_a=-\Psi_a$): $\frac12(I-Z_{B_j})\Pi\Psi_a=\frac12\Psi_a$, and $\frac12(I-Z_{B_j})\Pi$ maps $T\setminus T_{Q,\lambda}$ to a spanning set of $\Psi_a$.
(b) Take $S'\subseteq v\cap B_j$, $|S'|=2$. For $x\in O_a$, $x_{S'}$ has weight $\le1$, so $(x+v)_{S'}=x_{S'}+11\ne00$ and $\langle0_{S'}|Q\Psi_a=0$, while $\langle0_{S'}|\Psi_a=\Psi_{a-2e_j}$ (on $[n]\setminus S'$; it is $0$ if $a_j=2$). So $\langle0_{S'}|\Pi\Psi_a=\frac12\Psi_{a-2e_j}$, spanned by the images of $T\setminus T_{Q,\lambda}$.
(c) By [[S34250]](a) there is a Hermitian $Q$ with $Qt=t$, $Qu=u$ and $X$-part $v\in\mathrm{Inv}\,\psi_{tu}\setminus0$. Then $t\in T_{Q,1}$, so (a) would give $\chi(\Psi_a)\le K-1$; hence $v$ is block-even. A nonzero block-even vector has $|v\cap B_j|\ge2$ for some $j$ (so $a_j\ge2$), and (b) with $T_{Q,1}\supseteq\{t,u\}$ gives the inequality.
(d) $\langle e_i|_{B_j}\Psi_a=\Psi_{a_{-j}}$ for any $i\in B_j$. $\square$

Remarks. (i) (c) is the block form of [[S0316]]: every term of an optimal decomposition is a $Z_{B_j}$-eigenvector, so $V_t$ is block-even; we use only the pair form, proved above in two lines. (ii) (b) at $k=2$ is Lemma 2(b) of line 02 and the drop cap [[S0363]]; (a) is the odd case of [[S33801]] transported to blocks. (iii) At $k=1$, (c) says that an optimal decomposition of $W_m$ has no partners at all (the line-02 sanity test 1.7.5 with weight $\ge2$ replaced by weight $\ge1$).
(iv) **Effect on line 02.** In Theorem 4 of line 02 the partner notion "common Pauli of $X$-weight $\ge3$" can be replaced by "$\mathrm{Inv}\ne0$" for optimal decompositions of $W_a\otimes W_b$; the invariance bound drops from $r=2$ to $r=0$ and the constant $2^{c+3}$ to $2^{c+1}$ (Lemma C below). Checked against referee 07's exact cells: in both optimal decompositions of $\gamma(3,3)$ every pair has $\mathrm{Inv}=0$, as (c) requires ($\gamma(3,3)=3<2+\gamma(1,3)$); at $\gamma(4,4)$, $t=u\otimes u$, $t'=u\otimes f$ share $X^{1111}\otimes I$, block-even, and the move is tight.

### 1.2 Lemma B (light subspaces are small; PROVED; in card S36131)

If $w\ge2$ and $U\subseteq\mathbb F_2^n$ is a linear subspace all of whose vectors have weight $\le w$, then $\dim U\le2w-2$. (At $w=2$ this is Lemma 1 of line 02.)

Proof. Let $d=\dim U$ and $m$ the number of coordinates on which $U$ is not identically $0$. Each such coordinate is $1$ on exactly half of $U$, so $2^{d-1}m=\sum_{v\in U}|v|\le w(2^d-1)<w2^d$, i.e. $m\le2w-1$. Always $d\le m$. If $d=m$, $U$ is the full coordinate space on its support and contains the all-ones vector of weight $m$, so $m\le w$ and $d\le w\le2w-2$. Otherwise $d\le m-1\le2w-2$. $\square$

### 1.3 Lemma C (lonely terms have small vanishing faces; PROVED, NORM-BASED via [[S2303]](2); card S36131)

Let $\phi=\sum_{u\in T}c_uu$ be a decomposition with $K$ terms, $t\in T$, $r\ge0$, and suppose $\dim\mathrm{Inv}\,\psi_{tu}\le r$ for every $u\in T\setminus\{t\}$ with $F_{tu}\ne\emptyset$. If $W\subseteq A_t$ is a nonempty subflat of codimension $c$ in $A_t$ with $\phi|_W\equiv0$, then $K\ge2$ and
$$\dim W\le12\sqrt{s\log_2(2s)},\qquad s=2^{c+r+1}(K-1).$$
Applications.
(a) *Block products.* If $T$ is a decomposition of $\Psi_a$ ($k\ge1$ blocks; optimality is not needed here) and $t\in T$ has $d_t\ge k+1$ and no partner, then $d_t\le D(K)=2+12\sqrt{8K\log_2(16K)}$. Hence every term with $d_t>\max(k,D(K))$ has a partner.
(b) *Dicke layer, any decomposition* ($k\ge2$). If $T$ is a decomposition of $\delta_{n,k}$ and $t$ with $d_t\ge k+1$ shares with no other term a signed Pauli of $X$-weight $\ge k+1$, then $d_t\le k+1+12\sqrt{2^{3k}K\log_2(2^{3k+1}K)}$. At $k=2$ this is line 02's $D_2(K)$.

Proof. This is Theorem 4 of line 02 with the invariance bound $r$ as a parameter (its Remark (iii)); I write it out because the constants change.
*Division.* $t=\kappa_ti^{L_t}(-1)^{q_t}$ vanishes nowhere on $A_t\supseteq W$. For $x\in W$, $0=\phi(x)$; dividing by $t(x)$:
$$c_t+\sum_{u\ne t}c_ug_u(x)=0\ (x\in W),\qquad g_u=\psi_{tu}\mathbf 1_{P_u},\quad P_u=A_u\cap W=F_{tu}\cap W.$$
So $K\ge2$. Each $g_u$ is a stabilizer function on $W$ (restriction of $u$ times the phase function $1/t$). $W$ is cut out of $A_t$ by $c$ affine equations, so $P_u$ (if nonempty) is cut out of $F_{tu}$ by the same equations and has codimension $c_u\le c$ in $F_{tu}$.
*Invariance on the piece.* For $v\in\mathrm{Inv}(\psi|_{P})$ ($P=p+V_P\subseteq F=p+V_F$, codimension $c_u$): $D_v\psi(p+w)=\kappa_v(-1)^{\beta(v,w)}=1$ for $w\in V_P$, so $\kappa_v=1$ and $\beta(v,\cdot)$ vanishes on $V_P$; the map $v\mapsto\beta(v,\cdot)|_{V_F}\in\mathrm{Ann}(V_P)$ ($\dim c_u$) has kernel inside $\mathrm{Inv}\,\psi$. So $\dim\mathrm{Inv}(\psi_{tu}|_{P_u})\le r+c$ (= [[S35820]](a)). On $\mathrm{rad}(\psi|_P)$, $v\mapsto\kappa_v$ is a homomorphism to $\{\pm1\}$ with kernel $\mathrm{Inv}(\psi|_P)$, so $\dim\mathrm{rad}(\psi_{tu}|_{P_u})\le r+c+1$ (= [[S35820]](b)).
*Walsh transform.* Identify $W\cong\mathbb F_2^{D}$, $D=\dim W$, by an affine bijection (stabilizer functions pull back to stabilizer functions). For $\xi\in\mathbb F_2^D$, with $\psi'(z)=\psi(p+z)(-1)^{\xi\cdot z}$ on $V_P$ (same $\beta$, $\kappa'_v=\kappa_v(-1)^{\xi\cdot v}$),
$$|\hat g_u(\xi)|^2=\sum_{v,z\in V_P}D_v\psi'(z)=2^{\dim P}\sum_{v\in\mathrm{rad}}\kappa_v(-1)^{\xi\cdot v},$$
which vanishes unless $(-1)^{\xi\cdot v}=\kappa_v$ on $\mathrm{rad}$; that set is a coset of $\mathrm{rad}^\perp$, nonempty since $\kappa$ is a character. So $\hat g_u=2^{D/2}H^{\otimes D}g_u$ is a stabilizer function supported on a flat of codimension $\le r+c+1$ (= [[S35820]](c)). In affine coordinates $z=(z',z'')$ with support $\{z''=0\}$, $z''\in\mathbb F_2^{c'}$, a stabilizer function is $\kappa i^{\ell(z')+2q(z')}\mathbf 1_{z''=0}=\kappa2^{-c'}\sum_{b\in\mathbb F_2^{c'}}i^{\ell(z')+2q(z')+2b\cdot z''}$, a combination of $2^{c'}$ full-support $\mathbb Z_4$-quadratic phases (affine changes of variables preserve that class: parity lifts to $\mathbb Z_4$ as linear plus twice quadratic; referee 07, Section 1).
*Uncertainty.* Transforming the identity, $c_t2^D\delta_0=-\sum_{u\ne t}c_u\hat g_u$, so $\delta_0$ is a combination of at most $s=2^{r+c+1}(K-1)$ full-support $\mathbb Z_4$-quadratic phases, and [[S2303]](2) gives $1=|\mathrm{supp}\,\delta_0|\ge2^D/\mathcal B(s)$, i.e. $D\le12\sqrt{s\log_2(2s)}$.

*Applications.* Let $I$ be an information set of $A_t$ ($|I|=d_t$, the projection $A_t\to\mathbb F_2^I$ bijective).
(a) $|I|\ge k+1$, so by pigeonhole two coordinates $c_1,c_2\in I$ lie in one block $B_j$. $W=A_t\cap\{x_{c_1}=x_{c_2}=1\}$ is nonempty of codimension $2$, and $|x_{B_j}|\ge2$ on it, so $\Psi_a|_W\equiv0$. No partner means $r=0$; so $d_t-2\le12\sqrt{8(K-1)\log_2(16(K-1))}\le D(K)-2$.
(b) $\tau\subseteq I$ with $|\tau|=k+1$; $W=A_t\cap\{x_\tau=\mathbf 1\}$ has codimension $k+1$ and points of weight $\ge k+1$, so $\delta_{n,k}|_W\equiv0$. By [[S34250]](a) the hypothesis says that $\mathrm{Inv}\,\psi_{tu}$ has no vector of weight $\ge k+1$, so $r=2k-2$ by Lemma B; $s=2^{3k}(K-1)$. $\square$

Sharpness (referee 07, test (iv) item 5, unchanged here): inverting the transform of any full-support decomposition of $\delta_0$ with $s$ phases gives a lonely term with $K-1=s$, all pieces with $\mathrm{rad}=0$; so Lemma C is equivalent to [[S2303]](2) up to the factor $2^{c+r+1}$, and (a) cannot be improved beyond the form $\sqrt{K\log K}$ without improving S2303.

### 1.4 Lemma D (reach with all blocks fixed; PROVED; = [[S35500]](a),(b) for $\Psi_a$, reproved)

Let $k\ge2$, $T$ a finite set of stabilizer states spanning $\Psi_a$, and $w\in[k]$. Then
$$\Big\lceil\frac{a_w}2\Big\rceil\prod_{j\ne w}a_j\ \le\ \sum_{t\in T}\Big(\frac{d_t+k-1}{k-1}\Big)^{k-1}.$$

Proof. For $\iota=(i_j)_{j\ne w}\in\prod_{j\ne w}B_j$ apply $\beta_\iota=\bigotimes_{j\ne w}\langle e_{i_j}|_{B_j}$: $\beta_\iota\Psi_a=W_{a_w}$ on $B_w$, and $\beta_\iota t$ is a stabilizer state or $0$, nonzero only if $A_t$ has a point $x$ with $x_{B_j}=e_{i_j}$ for all $j\ne w$ ("$A_t$ realises $\iota$"). The nonzero $\beta_\iota t$ span $W_{a_w}$, so there are at least $\chi(W_{a_w})=\lceil a_w/2\rceil$ of them ([[S0030]]). Summing over the $\prod_{j\ne w}a_j$ tuples, the left side is at most $\sum_tP(t)$, $P(t)$ the number of tuples realised by $A_t$.
*Claim:* a flat $A$ of dimension $\le d$ in $\prod_{b=1}^r\mathbb F_2^{C_b}$ ($C_b$ disjoint blocks) realises at most $(\frac{d+r}r)^r$ tuples. Induction on $r$. For $r=1$: the points $e_i$, $i\in C_1$, are affinely independent, so at most $d+1$ lie in $A$. For $r\ge2$, let $\pi$ be the projection to $\mathbb F_2^{C_r}$, $e=\dim\pi(A)$; at most $e+1$ indices $i\in C_r$ have $e_i\in\pi(A)$, and for each the fibre $A\cap\{y_{C_r}=e_i\}$ is a flat of dimension $d-e$ in the other $r-1$ blocks. So the count is at most $(e+1)(\frac{d-e+r-1}{r-1})^{r-1}\le(\frac{d+r}r)^r$ by AM-GM on $e+1$ and $r-1$ copies of $\frac{d-e+r-1}{r-1}$ (sum $d+r$). With $r=k-1$ and $A$ the projection of $A_t$ to $\bigcup_{j\ne w}B_j$ ($\dim\le d_t$), $P(t)\le(\frac{d_t+k-1}{k-1})^{k-1}$. $\square$

### 1.5 Theorem E (block products: all blocks but the largest at slope one; PROVED, NORM-BASED; card S36132)

For all integers $k\ge1$, $m\ge1$ and all $a\in\{1,\dots,m\}^k$,
$$\Gamma_k(a)=\chi(W_{a_1}\otimes\cdots\otimes W_{a_k})\ \ge\ \Phi_k(a):=|a|-\tfrac12M(a)-E_k(m),$$
with $E_k(m)=\sum_{j=2}^k\theta_j(m)$ as in 1.0. Explicit bounds: $E_2(m)=12+36\sqrt{12m\log_2(24m)}$ and
$$E_k(m)\ \le\ 12(k-1)+144\sqrt{8km\log_2(16km)}\qquad(k\ge2).$$
So $\Gamma_k(m,\dots,m)\ge(k-\frac12)m-12k-144\sqrt{8km\log_2(16km)}$: the error is $O(k+\sqrt{km\log(km)})$, of the order of the square root of the number $km$ of qubits. At $k=2$ this is line 02's Theorem 6 with a smaller error ($E_2$ above against $9+36\sqrt{48m\log_2(96m)}$).

Proof. Induction on $k$, and for fixed $k\ge2$ strong induction on $|a|$; $m$ (hence $E_k(m)$) is fixed throughout.
*$k=1$.* $\Gamma_1(a_1)=\lceil a_1/2\rceil\ge\frac12a_1=\Phi_1(a_1)$ ([[S0030]]).
*$k\ge2$.* Fix $j^*$ with $a_{j^*}=M:=M(a)$ and $j_0\ne j^*$ minimising $a_j$ over $j\ne j^*$.
*Case A (a small block): $a_{j_0}\le\theta_k(m)$.* By Lemma A(d) and the induction hypothesis at $k-1$ (entries still $\le m$, and $M(a_{-j_0})=M$),
$$\Gamma_k(a)\ge\Gamma_{k-1}(a_{-j_0})\ge|a|-a_{j_0}-\tfrac12M-E_{k-1}(m)=\Phi_k(a)+\theta_k(m)-a_{j_0}\ge\Phi_k(a).$$
*Case B: $a_j>\theta_k(m)$ for every $j\ne j^*$* (so for every $j$). Let $T$ be an optimal decomposition, $K=|T|=\Gamma_k(a)$, and suppose $K<\Phi_k(a)$. As $\Phi_k(a)\le kM-\frac12M$, $K<(k-\frac12)M\le(k-\frac12)m$.
Step 1 (a high-dimensional term). Suppose $d_t\le\max(k,D(K))$ for all $t$. Since $\max(k,D)\le k+D-1$, $\frac{d_t+k-1}{k-1}\le2+\frac{D(K)}{k-1}$. Lemma D with $w=j^*$ and monotonicity of $D$ give
$$\tfrac12M\prod_{j\ne j^*}a_j\le K\Big(2+\frac{D(K)}{k-1}\Big)^{k-1}<(k-\tfrac12)M\Big(2+\frac{D((k-\frac12)m)}{k-1}\Big)^{k-1},$$
i.e. $\prod_{j\ne j^*}a_j<\theta_k(m)^{k-1}$, contradicting $a_j>\theta_k(m)$ for the $k-1$ indices $j\ne j^*$. So some $t\in T$ has $d_t>\max(k,D(K))$.
Step 2 (the move). By Lemma C(a) this $t$ has a partner $u$, and Lemma A(c) gives $j$ with $K\ge2+\Gamma_k(a-2e_j)$. Since $a_j\ge\min_ia_i>\theta_k(m)>2$, $a_j\ge3$, so $a'=a-2e_j\in\{1,\dots,m\}^k$ and $|a'|=|a|-2$; by induction $\Gamma_k(a')\ge\Phi_k(a')$. As $M(a')\le M(a)$, $\Phi_k(a')\ge\Phi_k(a)-2$. So $K\ge\Phi_k(a)$, a contradiction.
*Explicit bound.* $(2j-1)^{1/(j-1)}\le3$ (decreasing in $j$, $=3$ at $j=2$) and $\frac2{j-1}\le2$ give $\theta_j(m)\le12+36\frac{\sqrt j}{j-1}\sqrt{8m\log_2(16km)}$ for $2\le j\le k$; and $\frac{\sqrt j}{j-1}\le\frac2{\sqrt j}$, $\sum_{j=2}^kj^{-1/2}\le\int_1^kx^{-1/2}dx<2\sqrt k$. Summing, $E_k(m)\le12(k-1)+144\sqrt k\sqrt{8m\log_2(16km)}$. $\square$

What changed from $k=2$ (checked against line 02 and referee 07): (1) the partner notion (Lemma A(c), via the block parity) and $r=0$ in Lemma C; (2) faces need $d_t\ge k+1$ (pigeonhole over $k$ blocks), still codimension $2$; (3) reach fixes $k-1$ blocks (Lemma D), so the trigger is the *product* of the non-largest blocks, and with the AM-GM count each layer's threshold $\theta_j$ is about $36\sqrt{8m\log}/\sqrt j$, which is why $E_k$ grows only like $\sqrt k$; (4) the base splits into the W law ($k=1$) and the drop of a small block (Case A), which costs $\theta_k$ once per layer and is why $E_k$ is a sum; (5) the potential step is simply $|a'|=|a|-2$, $M(a')\le M(a)$, which covers line 02's three-case check. Referee 07's fixes: optimal decompositions have nonzero coefficients and non-proportional terms, so Lemma C applies directly; $\Gamma=0$ at a zero entry never occurs in a move ($a_j\ge3$).

### 1.6 Corollary F (fixed layer: slope $1-\frac1{2k}$; PROVED, NORM-BASED; card S36133)

For $1\le k\le n$,
$$\chi(D^n_k)\ \ge\ n-\tfrac12\lceil n/k\rceil-E_k(\lceil n/k\rceil)\ \ge\ \big(1-\tfrac1{2k}\big)n-\tfrac12-12(k-1)-576\sqrt{n\log_2(32n)}.$$
In particular $\liminf_n\chi(D^n_k)/n\ge1-\frac1{2k}$ for every fixed $k$, with an error $O(k+\sqrt{n\log n})$ uniform in $k$; and
$$\chi(D^n_3)\ \ge\ \tfrac56n-\tfrac12-E_3(\lceil n/3\rceil),\qquad E_3(m)=12+36\sqrt{12m\log_2(24m)}+\sqrt5\big(3+6\sqrt{20m\log_2(40m)}\big)\le19+185\sqrt{m\log_2(40m)}.$$

Proof. Split $[n]$ into $k$ blocks of sizes $\lfloor n/k\rfloor$ or $\lceil n/k\rceil$ (all $\ge1$). By [[S34130]] $\chi(D^n_k)\ge\Gamma_k(a)$, and Theorem E with $m=M(a)=\lceil n/k\rceil$ gives the first bound. Then $\frac12\lceil n/k\rceil\le\frac n{2k}+\frac{k-1}{2k}$, and $k\lceil n/k\rceil\le n+k-1\le2n$ turns the explicit bound on $E_k(m)$ into $12(k-1)+144\sqrt{16n\log_2(32n)}$. For $E_3$: $12+3\sqrt5<19$, $6\sqrt5\sqrt{20}=60$, $36\sqrt{12}+60<185$. $\square$

Sizes (order of magnitude only). The $k=3$ bound exceeds $\lceil n/2\rceil$ ([[S33280]]) once $m=\lceil n/3\rceil\gtrsim185\sqrt{m\log_2(40m)}$, i.e. $m\gtrsim9\cdot10^5$, $n\gtrsim2.6\cdot10^6$. The layer-2 route $\chi(D^n_3)\ge\chi(D^{n-1}_2)\ge\frac34(n-1)-\frac12-E_2(\lceil\frac{n-1}2\rceil)$ (S33280 with Corollary F at $k=2$) exceeds $\lceil n/2\rceil$ only from $n\approx3\cdot10^6$, and the $k=3$ bound exceeds it from $n\approx1.2\cdot10^6$. So from $n$ of a few million on, Corollary F at $k=3$ is the best known lower bound for $\chi(D^n_3)$. Asymptotic statements, as at $k=2$.

### 1.7 Corollary G (all layers at once; PROVED, NORM-BASED; card S36134)

For all $n\ge1$ and $\lceil\sqrt n\rceil\le k\le n-\lceil\sqrt n\rceil$,
$$\chi(D^n_k)\ \ge\ \max(k,n-k)-582\sqrt{n\log_2(32n)}.$$
So $\chi(D^n_{\lfloor n/2\rfloor})\ge\frac n2-O(\sqrt{n\log n})$, twice the known $\lceil(n-k+1)/2\rceil$ ([[S0311]]) and $\lfloor(n-k)/2\rfloor+2$ ([[S33280]]) in the middle; at $k=\lceil\sqrt n\rceil$, $\chi(D^n_k)\ge n-O(\sqrt{n\log n})$; and for $k\le\sqrt n$ Corollary F gives $n-\frac n{2k}-O(\sqrt{n\log n})$. Every layer $k$ with $\min(k,n-k)\to\infty$ has $\chi(D^n_k)\ge(1-o(1))\max(k,n-k)$.

Proof. Put $k_0=\lceil\sqrt n\rceil\le k$. Restricting $k-k_0$ coordinates to $1$ ([[S0314]], $k-k_0$ times) gives $\chi(D^n_k)\ge\chi(D^N_{k_0})$ with $N=n-k+k_0\in[k_0,n]$. Corollary F at $(N,k_0)$ gives $\chi(D^N_{k_0})\ge N(1-\frac1{2k_0})-\frac12-12(k_0-1)-576\sqrt{N\log_2(32N)}$. Since $N\ge n-k$, $N(1-\frac1{2k_0})\ge(n-k)-\frac{n}{2k_0}\ge(n-k)-\frac12\sqrt n$; with $N\le n$ and $k_0-1\le\sqrt n$,
$$\chi(D^n_k)\ge(n-k)-13\sqrt n-576\sqrt{n\log_2(32n)}\ge(n-k)-582\sqrt{n\log_2(32n)},$$
since $13\le6\sqrt5\le6\sqrt{\log_2(32n)}$. The bit flip $X^{\otimes n}$ (Clifford) gives $\chi(D^n_k)=\chi(D^n_{n-k})$, and $n-k\ge k_0$ gives the bound with $k$ in place of $n-k$. The last sentence: choose $k_0\to\infty$ slowly with $k_0\le\min(k,n-k)$ in the same argument. $\square$

### 1.8 Is the sketched constant right? Method limit, direct route, tests

**The potential is the value of the move game (PROVED; in card S36132).** The proof of Theorem E uses only (i) $\Gamma_k(a)\ge2+\Gamma_k(a-2e_j)$ for one $j$ chosen by the decomposition, not by us; (ii) $\Gamma_k(a)\ge\Gamma_{k-1}(a_{-j})$; (iii) $\Gamma_1(a)=\lceil a/2\rceil$; plus thresholds that only cost $E_k$. The function $h_k(a)=|a|-\frac12M(a)$ satisfies (i) with equality whenever $j$ is not the unique largest block (the decomposition can always choose such a $j$ when $k\ge2$), satisfies (ii) for every $j$ ($h_k(a)-h_{k-1}(a_{-j})$ is $a_j$ for $j\ne j^*$ and $\frac12(M+M')$ for $j=j^*$, $M'$ the second largest entry), and (iii) up to rounding. So no bookkeeping of (i)-(iii) proves more than $h_k+O(1)$: the coefficient $\frac12$ on the largest block and $1$ on the others is forced, and the sketched constant $1-\frac1{2k}$ of line 02, Section 1.8, is the correct one for this method. Beating it needs more than two terms per move (line 12, BM [[S35824]]), a move costing fewer than two coordinates (not by projection plus coordinate restriction: restricting one coordinate $i\in v$ to $0$ keeps the part of $Q\Psi_a$ coming from the strings with $x_i=1$, and restricting it to $1$ keeps a weight-one string of $B_j$ in $Q\Psi_a$ when $|v\cap B_j|\ge2$), or a base better than the W law on the largest block (impossible: $\Gamma_k(M,2,\dots,2)=\lceil M/2\rceil$ since $W_2$ is a stabilizer state).
The same examples show the error cannot be dropped: $\Gamma_k(2,\dots,2)=1$ against $h_k=2k-1$, so $E_k\ge2k-2$ is forced (ours has $E_k\ge\sum_j2(2j-1)^{1/(j-1)}>2(k-1)$); and $\Gamma_3(4,4,4)\le8<10=h_3(4,4,4)$.

**Unbalanced blocks, more blocks.** $n-\frac12M$ is largest for balanced blocks, and $D^n_k$ projects only onto products with $k$ blocks (a weight-$k$ string has at most $k$ odd blocks); the bit flip gives $n-k$ blocks instead. For $\min(k,n-k)\ge\sqrt n$ the additive $12(k-1)$ (forced up to the constant by the size-2 blocks above) makes slicing down to $\sqrt n$ blocks better; that is Corollary G.

**The direct route on $\delta_{n,k}$ loses (remark; SKETCH, not carded).** Without blocks, a move must leave a Dicke state: Lemma C(b) gives partners sharing $X$-weight $\ge k+1$ for terms of dimension above $k+1+O_k(\sqrt{K\log K})$, and [[S33801]] then removes two terms per $k+1$ coordinates; with the reach [[S35500]](c) this iterates to $|T|\ge\frac2{k+1}n-O_k(1)$ for any decomposition (line 02's Corollary 6.1 at $k=2$). Shared Paulis of even $X$-weight $2\le w\le k$ leave skip states ([[S33950]]), not Dicke states. So the block route is strictly better ($\frac2{k+1}<1-\frac1{2k}$ for $k\ge2$): each block carries weight exactly one, so two coordinates suffice to kill $Q\Psi_a$.

**Tests (PROVED, by hand).**
1. $W_4^{\otimes3}=\frac18(u+f)^{\otimes3}$ ($u=\mathbf 1_{\mathrm{Odd}_4}$, $f=-i\,i^{|x|}\mathbf 1_{\mathrm{Odd}_4}$, $W_4=\frac12(u+f)$, referee 07 test (v)), 8 terms. $Q=X^{1111}$ on $B_1$ (block-even) fixes the four terms with $u$ in block 1 and negates the others; Lemma A(b): $8\ge4+\Gamma_3(2,4,4)=4+\gamma(4,4)=8$, tight. In $W_4=\frac12(u+f)$ itself, $\psi=f/u$ has $D_v\psi=i^{|v|}(-1)^{x\cdot v}$ on odd $x$, constant only for $v\in\{0,1111\}$ and then equal to $-1$: $\mathrm{Inv}=0$, no partners, as Remark (iii) of 1.1 requires for $W_m$.
2. Pairing decompositions of $W_4\otimes W_b$ ($2\lceil b/2\rceil$ terms, optimal at $b=4$): terms sharing a pair $p$ of $B_1$ are partners via $X^p$ (block-even, weight 2); Lemma A(b): $4\ge2+\gamma(2,4)=4$, tight. For $W_2\otimes W_b$ all terms share $X^{B_1}$ and Lemma A(b) reads $\lceil b/2\rceil\ge\lceil b/2\rceil+\Gamma(0,b)$, true.
3. Theorem E is vacuous at every computed cell ($\theta_2(1)>90$), as at $k=2$; the exact values above test Lemmas A-D only.

### 1.9 Comparison with the known bounds

| statement | layer $k$ fixed | middle layer $k=n/2$ |
|---|---|---|
| [[S0311]] | $\lceil(n-k+1)/2\rceil$ | $n/4$ |
| [[S33280]] | $\lfloor(n-k)/2\rfloor+2$; $\chi(D^n_3)\ge\lceil n/2\rceil$ | $n/4$ |
| S33280 + line 02 (S35823) | $\frac34(n-k+2)-O(\sqrt{n\log n})$ | $\frac38n-o(n)$ |
| this line, F and G | $(1-\frac1{2k})n-O(k+\sqrt{n\log n})$; $\frac56n$ at $k=3$ | $\frac n2-O(\sqrt{n\log n})$ |

Upper bounds stay polynomial of degree $k$ at fixed $k$ ([[S0310]]); at layer 3, $\chi(D^n_3)\le1+(n-3)\chi(D^{n-1}_2)$ (round 53, S35511). None of the above reaches [[S33281]] (superlinear layer 3).

## 2 Obstruction

**Answer to the task.** The layer-$k$ form holds with the sketched potential and constant, and with a better error than sketched: $\Gamma_k(a)\ge|a|-\frac12M(a)-E_k(m)$, $E_k(m)\le12(k-1)+144\sqrt{8km\log_2(16km)}$ (Theorem E), hence $\chi(D^n_k)\ge(1-\frac1{2k})n-12k-576\sqrt{n\log_2(32n)}$ (Corollary F), $\chi(D^n_3)\ge\frac56n-O(\sqrt{n\log n})$, and $\chi(D^n_k)\ge\max(k,n-k)-582\sqrt{n\log_2(32n)}$ for $\sqrt n\le k\le n-\sqrt n$ (Corollary G). The three $k$-block ingredients: the move (Lemma A: block parity makes *every* shared non-diagonal Pauli a two-coordinate move in one block), the lonely-term lemma (Lemma C: codimension-2 face once $d_t\ge k+1$, invariance bound $r=0$), and reach with $k-1$ blocks fixed (Lemma D, AM-GM count). Line 02's sketch is corrected in two places: the induction drops a small block only below a threshold that *decreases* with $k$ ($\theta_k\lesssim12+72\sqrt{8m\log_2(16km)}/\sqrt k$, instead of "the two smallest blocks above $C\sqrt{m\log m}$"), and the partner notion is weakened from $X$-weight $\ge3$ to any shared non-diagonal Pauli, which also improves the $k=2$ constant.

**Where it stops.** The potential $|a|-\frac12M(a)$ is exactly what the inequalities (i)-(iii) of 1.8 can give, so $1-\frac1{2k}$ is the ceiling of "one guaranteed pair per move plus the W law". The obstruction is line 02's, unchanged by the number of blocks: Lemma A kills only the terms stabilized by one Pauli, and only two are guaranteed. BM ([[S35824]]) transported to blocks would give $\Gamma_k(a)\ge\frac12M+\frac{r+2}2(|a|-M)-o(m)$, but superlinearity at layer $k$ already follows from layer 2 ([[S33280]]: $\chi(D^n_k)\ge\chi(D^{n-k+2}_2)$; [[S33282]]), so no new open statement arises here and none is proposed.

**What a referee should check first.** Lemma A(c) (optimality forces the common Pauli to be block-even, via Lemma A(a)); Case A versus Case B in Theorem E (Case A uses only the $(k-1)$-block statement with the same $m$, Case B the same $k$ at smaller $|a|$); the AM-GM count in Lemma D and the threshold chain in Step 1; the sum bounding $E_k$. Inputs: [[S2303]](2), [[S34250]](a), [[S0030]], [[S34130]], [[S0314]], [[S0373]] (all refereed); line 02's Lemma 3 ([[S35820]]) and [[S35500]](a),(b) are reproved here.

Labels. PROVED: Lemmas A, B, C (NORM-BASED), D; Theorem E, Corollaries F, G (NORM-BASED through Lemma C); the method-limit statement and the tests of 1.8. SKETCH: the direct $\delta_{n,k}$ slope $\frac2{k+1}$ (1.8). OPEN: nothing new (BM is line 02's). Nothing 2-adic; no numerics beyond hand arithmetic.

## Hand-back

Line 11, `attacks/round54-second-layer/11-higher-layers.md`; cards in `cards-11/`, ids S36130-S36134 used, S36135-S36169 free. Pure reasoning, nothing 2-adic; all bounds NORM-BASED through [[S2303]](2).
1. **PROVED (S36132): layer-$k$ W products.** $\chi(W_{a_1}\otimes\cdots\otimes W_{a_k})\ge\sum_ja_j-\frac12\max_ja_j-E_k(m)$ for $a\in\{1..m\}^k$, $E_2=12+36\sqrt{12m\log_2(24m)}$, $E_k\le12(k-1)+144\sqrt{8km\log_2(16km)}$. Potential and constant of line 02's sketch are right; the error is better than sketched (it grows like $\sqrt k$, not like a power of $k$).
2. **PROVED (S36133): $\chi(D^n_k)\ge(1-\frac1{2k})n-\frac12-12(k-1)-576\sqrt{n\log_2(32n)}$**, for all $1\le k\le n$ (via S34130). At $k=3$: $\chi(D^n_3)\ge\frac56n-\frac{39}2-185\sqrt{m\log_2(40m)}$, $m=\lceil n/3\rceil$. Previous best: $\lceil n/2\rceil$ (S33280), or $\frac34n-o(n)$ via layer 2 and S35823. Asymptotic only: it beats both from $n$ of a few million.
3. **PROVED (S36134): middle layers.** $\chi(D^n_k)\ge\max(k,n-k)-582\sqrt{n\log_2(32n)}$ for $\sqrt n\le k\le n-\sqrt n$. Proof: slice down to layer $\lceil\sqrt n\rceil$ with S0314, then apply item 2. This gives $\chi(D^n_{n/2})\ge\frac n2-O(\sqrt{n\log n})$, twice S0311/S33280, and $(1-o(1))\max(k,n-k)$ whenever $\min(k,n-k)\to\infty$.
4. PROVED (S36130): the $k$-block move. In an optimal decomposition, a Pauli with nonzero $X$-part shared by two terms is block-even: an odd block would let $\frac12(I-Z_B)\frac12(I-Q)$ remove a term. So it hits some block in $\ge2$ coordinates and gives $\Gamma_k(a)\ge2+\Gamma_k(a-2e_j)$. This replaces line 02's "$X$-weight $\ge3$", and at $k=2$ it improves S35822's lonely threshold from $s=32(K-1)$ to $8(K-1)$.
5. PROVED (S36131, NORM-BASED): lonely-term lemma for a general invariance bound $r$: $\dim W\le12\sqrt{s\log_2 2s}$ with $s=2^{c+r+1}(K-1)$. It has two forms. Block form: codim-2 face once $d_t\ge k+1$, $r=0$. Dicke form: codim-$(k+1)$ face, partners of $X$-weight $\ge k+1$, $r=2k-2$ (light subspaces have dimension $\le2w-2$).
6. PROVED (Lemma D, no card): reach with $k-1$ blocks fixed, $\lceil a_w/2\rceil\prod_{j\ne w}a_j\le\sum_t(\frac{d_t+k-1}{k-1})^{k-1}$. This is S35500(a),(b) for W products, with the AM-GM count reproved.
7. PROVED (1.8, in S36132): method limit. $h(a)=\sum a_j-\frac12\max a_j$ satisfies every inequality the induction uses: the move, with equality on a non-largest block; block deletion; the W law. So $1-\frac1{2k}$ is the ceiling of "one pair per move plus the W law". The error is necessary: $\chi(W_2^{\otimes k})=1$ and $\chi(W_4^{\otimes3})\le8<10$. Hand tests ($W_4^{\otimes3}$, pairings of $W_4\otimes W_b$) are tight for the move.
8. SKETCH (1.8, not carded): working on $\delta_{n,k}$ directly gives only $\frac2{k+1}n$ (S33801 moves cost $k+1$ coordinates). So the block route loses nothing and the Dicke statements above are the direct ones.
9. OPEN: nothing new. Going past $1-\frac1{2k}$ is line 02's/line 12's problem (BM, S35824). Superlinearity at layer $k$ already follows from layer 2 (S33280, S33282).
Referee priority: Lemma A(c), Cases A/B of Theorem E, the AM-GM count and threshold chain, and the $E_k$ sum.
Cards: `cards-11/S36130-k-block-move-every-shared-nondiagonal-pauli.md`, `cards-11/S36131-lonely-terms-small-faces-general-invariance-bound.md`, `cards-11/S36132-W-products-all-blocks-but-largest-at-slope-one.md`, `cards-11/S36133-dicke-layer-k-slope-one-minus-one-over-2k.md`, `cards-11/S36134-dicke-middle-layers-at-least-max-k-n-minus-k.md`.
