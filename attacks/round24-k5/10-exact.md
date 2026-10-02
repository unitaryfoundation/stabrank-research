# Route 10: the exact problem at $k=5$

**Status:** 2026-09-29 DONE; see Hand-back (§5). Exact residual = deep layer points; new exact classes; deep chain; Q 4.4 localised to upper cones; $\rho_2(\mathbf 1_{\Lambda_k})=\tilde\Omega(n^k)$ refutes a conjecture in `writeup/dicke`. Nothing unconditional.

Goal: $\chi(D^n_5)\ge n^{2+\epsilon}$ for the EXACT rank. By Prop 07.1 (coordinator-verified) this gives $\chi(\ket T^{\otimes m})=\Omega(m^{2+\epsilon})$.

Labels: **Proved** (full proof here, or a one-line reduction to a refereed round-24 item), **Sketch**, **Conjecture**, **Refuted**, **Question**. Notation as in 02/04/07: $\Lambda=\Lambda_k$, $N=\binom nk$, $D_k(d)=\binom d{\le k}$, $\varpi=1+i$, $v=v_\varpi$ ($v(2)=2$), $R=\mathbb Z[i]_{(\varpi)}$, $\mathrm{cl}_k$ = 02 Def 2.0, $Y^{(r)}_k(U)$ = 02 Def 5.0, $a_N=\lceil\log_2N\rceil$.

## 0. Summary

1. **Exact reformulation (§1, Proved).** In the exact setting the only object is ONE function: the high part $f_H$, which equals $\mathbf 1_{\Lambda\setminus U}$ off $U$. All closure theorems apply to any $\mathbb Q(i)$-combination $G$ of the high pieces with $G=\mathbf 1_\Lambda$ off $U$, and pointwise. The residual is the set of **deep points**: $y\in\Lambda\setminus U$ at which every integral high web vanishing off $U\cup\Lambda$ has valuation $>\frac2k(T+1-a_N)-3$ (Thm 10.1, Cor 10.2).
2. **Dictionary (§2, Proved).** Leakage, near-kernels, conditioning, silent points, rooting constants, doubling errors and GPC all become vacuous. What survives of each class theorem is a **depth bound**. New exact classes (all $\Omega((n/\log n)^5)$ unless stated): multiplicity $\le2$ off $U\cup\{\lvert x\rvert\le4\}$ (depth $\le2$ by a propagation argument, no silent points); triangularisable off-$U$ systems (depth $0$, any multiplicity, any conditioning: the doubling chain of 03 is depth $0$); off-$U$ incidence F$_2$-independent (depth $0$); components with Hadamard log-multiplicity $\le\frac25(T-a_N)-3$ at some $T\le n^{3/5-\epsilon}$ (superquadratic).
3. **Depth is cheap and can be decorative (§3.2, Proved).** A $K=3$ *deep chain* of $2L+1$ independent high Clifford pieces (real phases) represents the indicator of a $T$-flat with unique coefficients of depth exactly $2L$. This realises 06 Remark 06.3 by flats (the depth half of 03 Q 4.6(ii): bounded multiplicity does not bound depth; the chain itself reaches no layer points), and **refutes any "depth $\le C\log M$" statement** for independent families. So no argument of the form "cheap $\Rightarrow$ shallow" can work; depth must be charged **pointwise at layer points**.
4. **Q 4.4 (§3.3).** Three certification rates, all Proved: XOR separators (rate $2/k$, cost $D_k$; 04), integer polynomials mod $2^r$ (rate $1$ additive, cost $\sum_{i<r}D_{k+i}$; 02), product separators (rate $1$, no counting; 07). The free shell forces separators of degree $\ge k$, but only through $x^{\mathrm{supp}\,y}$, which is product type; the $k/2$ loss sits entirely in separating $y$ from the low set **inside its upper cone** $C_y=\{z\ge y\}$ (Prop 10.9). The pointwise full-rate constraints (blocking) are cheap to satisfy, so they give no count (Remark 10.10). **Q 4.4 stays open**; no interpolation beats 04 in the useful range (Prop 10.8).
5. **F$_2$ shadow (§3.6, Proved): $\rho_2(\mathbf 1_{\Lambda_k})\ge N/D_k(a_N+k)=\Omega_k((n/\log n)^k)$.** This **refutes the conjecture $\rho_2(\mathbf 1_{\Lambda_2})=\Theta(n)$ in `writeup/dicke` (Remark rem:noevidence)**: the shadow is $\tilde\Theta(n^2)$ at $k=2$. The $n/2$ cap of Thm F2cap is a cap on the derivative recursion only; the closure lemma escapes it because it is a global degree/dimension count, not a one-term-per-step recursion.
6. **Other places (§3.5).** At odd primes all Clifford Gauss sums are units, so reduction mod $p\equiv1\ (4)$, Galois conjugation and the rationality bound carry no geometric information. The 2-adic place is the only one that sees Clifford geometry.
7. **Best exact exponent at $k=5$:** classes only; nothing unconditional. $\Omega((n/\log n)^5)$ for the depth-$O(1)$ classes above; $n^{2+5\epsilon}$ for depth $\le\frac25(T-5\log_2n)-3$ at some $T\le n^{3/5-\epsilon}$ (04 Cor 4.3(b)).

## 1. Exact reformulation

**Setting.** $\chi=\chi(D^n_5)$ is attained by $\mathbf 1_\Lambda=\sum_{l\le M}b_l\tau_l\mathbf 1_{A_l}$ with $\tau_l$ $\mu_4$-valued Clifford phases (global phases in $b_l$). For a rank-attaining decomposition the pieces are independent, so $b$ is unique and lies in $\mathbb Q(i)^M$ (07 §2.1). Fix $T$; $L$ = pieces of dimension $\le T$, $H$ = the rest.

**Definition 10.0.** $U$ is any union of flats containing every low support; we always allow adding the shell $\Sigma=\{\lvert x\rvert\le k-1\}$ (03 Remark 4.7). Its closure cost is $h_\Sigma(k)=D_{k-1}(n)=O(n^{k-1})=o(N)$ (monomials $x^S$, $\lvert S\rvert\le k-1$, are a basis of functions of degree $\le k$ restricted to $\Sigma$, since $x^S$ with $\lvert S\rvert=k$ vanishes there). An **exact high web** is $G=\sum_{h\in H}g_h\tau_h\mathbf 1_{A_h}$ with $g\in\mathbb Z[i]^H$. Put
$$\mathcal W_T=\{G\ \text{exact high web}:\ G=0\ \text{on}\ \F_2^n\setminus(U\cup\Lambda)\},\qquad \nu_T(y)=\min\{v(G(y)):G\in\mathcal W_T\}\in\mathbb Z_{\ge0}\cup\{\infty\}.$$
The **depth** of a solution is $e(b_H)=\max(0,-\min_Hv(b_h))$, and $e^\ast_T=\min e(g)$ over all $g\in\mathbb Q(i)^H$ with $\sum g_h\tau_h\mathbf 1_{A_h}=\mathbf 1_\Lambda$ off $U$ (the **off-$U$ system**).

**Lemma 10.0 (exact split). Proved.**
- (a) $f_H=\sum_Hb_h\tau_h\mathbf 1_{A_h}$ equals $\mathbf 1_\Lambda$ on $\F_2^n\setminus U$, exactly.
- (b) $\varpi^{e^\ast_T}\cdot(\text{best solution})\in\mathcal W_T$ with value $\varpi^{e^\ast_T}$ at every $y\in\Lambda\setminus U$; hence $\nu_T(y)\le e^\ast_T\le e_H(T)$ (04's depth) for all $y\in\Lambda\setminus U$.
- (c) The off-$U$ system has a solution over $\mathbb Q(i)$ (namely $b_H$) and its solution set is $b_H+\ker$, where $\ker$ = exact restricted dependences (04 §4 last remark). $e^\ast_T$ can be strictly smaller than $e_H(T)$.

*Proof.* (a) low pieces vanish off $U$. (b) scale any solution of depth $e^\ast$. (c) linear algebra over $\mathbb Q(i)$. $\square$

**Theorem 10.1 (pointwise exact closure). Proved.** Let $y\in\Lambda\setminus U$, $G\in\mathcal W_T$, $a=\lceil\log_2\lvert\Lambda\setminus U\rvert\rceil\le a_N$.
1. *(XOR rate, 04 Thm 4.2 pointwise.)* If $v(G(y))\le\frac2k(T+1-a)-3$, then $y\in\mathrm{cl}_k(U)$.
2. *(Integer rate, 02 Lemma 5.2.)* If $v(G(y))\le2r-1$ and $T+1\ge2k+2a+2r$, then $y\in Y^{(r)}_k(U)$.
3. *(Product rate, 07 Prop 07.3.)* If some flat $\Phi\ni y$ of codimension $c$ has $\Phi\cap U=\emptyset$, then $v(G(y))\ge T+1-c-a$ whenever $G(y)\ne0$; in particular $c\ge T+1-a-\nu_T(y)$.

*Proof.* In all three, $\mathrm{supp}\,G\setminus U\subseteq\Lambda\setminus U$, so 02 Lemma 2.1 gives $p_2$, a product of $a$ affine indicators, with $p_2(y)=1$ and $p_2=0$ on $(\Lambda\setminus U)\setminus y$.
1. Take $p_1$ of degree $\le k$, $p_1\vert_U=0$, $p_1(y)=1$ (exists if $y\notin\mathrm{cl}_k(U)$). Then $\sum_xG(x)p_1(x)p_2(x)=G(y)$. Each high term is $g_h$ times a sum over the flat $A_h\cap\{p_2=1\}$ (dimension $d'\ge T+1-a$) of $\tau_h\frac12(1-(-1)^{p_1})$, of valuation $\ge\lceil2d'/k\rceil-2$ (04 Lemma 4.1, 07 §1). Contradiction.
2. Verbatim 02 Lemma 5.2 with $E=\mathrm{supp}\,G\setminus U$ and $m=T+1$ (41 Lemma 4.4: $\hat G\in\varpi^{T+1}\mathbb Z[i]$).
3. $\sum_xG(x)\mathbf 1_\Phi(x)p_2(x)=G(y)$, and each high term is $g_h$ times an untwisted Clifford sum over a flat of dimension $\ge T+1-c-a$, of valuation $\ge T+1-c-a$ (41 Lemma 4.4). $\square$

**Corollary 10.2 (the exact residual). Proved.** Let $\mathrm{Deep}_T=\{y\in\Lambda\setminus U:\nu_T(y)>\frac2k(T+1-a_N)-3\}$. Then
$$N\ \le\ \lvert\mathrm{Deep}_T\rvert+h_U(k)\ \le\ \lvert\mathrm{Deep}_T\rvert+\sum_{\text{low}}D_k(d_l)+D_{k-1}(n).$$
At $k=5$: if $\chi(D^n_5)\le n^{2+\epsilon}$ then for **every** $T\le n^{3/5-\epsilon'}$ ($\epsilon'>\epsilon/5$), all but $o(N)$ layer points are deep at scale $T$: $\lvert\mathrm{Deep}_T\rvert\ge N(1-o(1))$.

*Proof.* Points of $\Lambda\setminus(U\cup\mathrm{Deep}_T)$ lie in $\mathrm{cl}_k(U)$ by Thm 10.1(1); $\lvert\mathrm{cl}_k(U)\cap\Lambda\rvert\le h_U(k)$ (02 Lemma 2.2), and $h_U(k)$ is subadditive over the cover (flats and the shell). At $k=5$, $MD_5(T)\le n^{2+\epsilon}T^5/100=o(N)$. $\square$

*Reading.* This is 04 Cor 4.3(c) made pointwise: not "some high coefficient is deep" but "almost every layer point is deep". The decorative chains of §3.2 show why the pointwise form is the right one.

**Remark 10.2a (small exceptional rows). Proved.** Thm 10.1 also holds for exact high webs vanishing off $U\cup\Lambda\cup D$ for any finite $D$, with $a=\lceil\log_2\lvert(\Lambda\cup D)\setminus U\rvert\rceil$, at every $y\in\Lambda\setminus(U\cup D)$ (same proof: $p_2$ isolates $y$ in $(\Lambda\cup D)\setminus U$). So a solution of the off-$U$ system with a polynomial set $D$ of rows dropped certifies all layer points outside $D$.

## 2. Dictionary: the round-24 class theorems in the exact setting

Standing facts in the exact setting (all Proved, one line each):
- (X1) **No leakage.** $f_H=\mathbf 1_{\Lambda\setminus U}$ off $U$ exactly (Lemma 10.0). 04 Thm 7.1's leakage term, 04 Prop 1.2's junk dichotomy and 05's angle term are identically trivial.
- (X2) **No near-kernels, no conditioning.** Only one function is involved, not a subspace $W$. Any solution of the off-$U$ system may be used (Lemma 10.0(c)), so exact restricted dependences (05's (E2), 03's kernels) are a *freedom*, not an obstruction: $e^\ast_T$ is a minimum over the kernel coset. Archimedean size of coefficients never enters (Thm 10.1 is purely 2-adic).
- (X3) **No shattering.** $\mathrm{supp}\,G\setminus U\subseteq\Lambda$ for every $G\in\mathcal W_T$, so $\lvert E\rvert\le N$ always. 06's obstacle (C) (piece shattering, $K\approx n$) and the padding barrier (43 Cor 3.3) do not arise: they concern cell-based bounds on subspaces, whereas Thm 10.1 uses no cells.
- (X4) **No silent points.** $G=\varpi^{e^\ast}$ at every point of $\Lambda\setminus U$ for the scaled solution: it never vanishes on the layer.

So each class theorem reduces to a **depth bound** for the off-$U$ system, fed into Thm 10.1(1) (cost $h_U(5)$) or 10.1(2) (cost $h$ of $Y^{(r)}$). The depth bounds:

**Proposition 10.3 (exact $K=2$: depth $\le2$). Proved.** Suppose every point of $\F_2^n\setminus U$ lies in at most two high supports ($U$ may include the shell $\Sigma$ and any flats covering the triple points, as in Cor 06.1). Then $e^\ast_T\le2$. Consequently, at $k=5$ with $T=a_N+12$,
$$M+M'\ \ge\ \frac{N-D_4(n)}{D_5(a_N+12)}\ =\ \Omega\Big(\Big(\frac n{\log n}\Big)^5\Big),$$
$M'$ the number of extra flats of dimension $\le T$ in $U$.

*Proof.* Rows of the off-$U$ system have $\le2$ unknowns with unit coefficients and right side in $\{0,1\}$. Let $\Gamma$ be the graph on $H$ with an edge for each 2-row. In a component, fix a spanning tree and a root $r$; propagation along tree edges ($g_{h'}=\tau_{h'}(x)^{-1}(c-\tau_h(x)g_h)$) gives $g_h=u_hg_r+w_h$ with $u_h\in\mu_4$, $w_h\in\mathbb Z[i]$. Every other row reads $\alpha g_r=\beta$ with $\beta\in\mathbb Z[i]$ and $\alpha=$ a unit (1-row) or a sum of two units (non-tree 2-row), so $\alpha\in\{0\}\cup\mu_4\cup\mu_4(1\pm i)\cup\mu_42$ and $v(\alpha)\le2$ when $\alpha\ne0$. The system is consistent. If all $\alpha=0$, put $g_r=0$; otherwise $g_r=\beta/\alpha$ has $v\ge-2$. Then all $v(g_h)\ge-2$. For the count: Thm 4.2 (as Thm 10.1(1) with $G=\varpi^2g$) needs $T\ge a_N-1+\frac52(2+3)$, and $h_U(5)\le(M+M')D_5(T)+D_4(n)$. $\square$

*Comparison.* 02 Thm 5.3 / Cor 06.1 needed $T=C_k\log n$ with $C_k\approx15k$, 41's rooted/unrooted analysis and the silent-point bound. In the exact setting none of these is needed, and $T=5\log_2n+O(1)$.

**Proposition 10.4 (block peeling). Proved.** Suppose the columns of the off-$U$ system can be ordered in blocks $C_1,\dots,C_s$ with row sets $X_1,\dots,X_s$ (points off $U$) such that the rows $X_j$ involve only columns in $C_1\cup\dots\cup C_j$ and the square block $B_j=E[X_j,C_j]$ is nonsingular. Then
$$e^\ast_T\ \le\ \max_{\text{dependency paths }j_1\to\dots\to j_q}\ \sum_{i}v(\det B_{j_i})\ \le\ \max_{\text{paths}}\sum_i\sum_{x\in X_{j_i}}\log_2\mu_{C_{j_i}}(x),$$
where $\mu_C(x)$ is the number of pieces of $C$ through $x$. In particular a **triangular peeling** (each $B_j$ is $1\times1$: a point off $U$ where exactly one not-yet-determined piece passes) gives $e^\ast_T=0$ and $e_H(T)=0$.
*Proof.* Solve block by block: $g_{C_j}=B_j^{-1}(\mathbf 1_\Lambda\vert_{X_j}-E[X_j,C_{<j}]g_{C_{<j}})$, and $B_j^{-1}=\mathrm{adj}(B_j)/\det B_j$ with $\mathrm{adj}$ integral. Hadamard: $\lvert\det B_j\rvert^2\le\prod_{x\in X_j}\mu_{C_j}(x)$ and $v(z)\le2\log_2\lvert z\rvert$ for $z\in\mathbb Z[i]\setminus0$. For $1\times1$ blocks $\det B_j$ is a unit, and the forced values coincide with $b_H$. $\square$

*Consequences at $k=5$ (all Proved via Thm 4.2).*
- **03 Cor 4.3 (scale-rooted families), exact form:** a rooting sequence is a block peeling whose blocks are $1\times1$ (private cells and one-unknown propagation steps: $\det$ a unit) or $2\times2$ rigid roots (two ratio levels of a pair: $\det=\tau(1-u)$ with $u\in\mu_4\setminus1$, $v(\det)\le2$). So depth $\le2\times$(number of rigid roots on a dependency path); with private roots only, depth $0$ and $M\ge(N-D_4(n))/D_5(a_N+8)$. No scale condition, no bound on $K$, no large-cell requirement: the peeling may use cells of any size.
- **03 Prop 3.1 (doubling chain)** has raw amplitudes $(-2)^{L-t}$: integral, depth $0$. The obstacle "non-additive propagation" (06 (A)) is **archimedean only** and disappears in the exact setting.
- **03 Cor 4.4 / 4.5 (trivial kernel or bounded rank, arbitrary conditioning), exact form:** a component of rank $\rho$ and multiplicity $\le K$ has depth $\le\rho\log_2K$ (Prop 10.4 with one block). Superquadratic at $k=5$ if every component has $\rho\log_2K\le\frac25(T+1-a_N)-3$ for some $T\le n^{3/5-\epsilon}$, i.e. rank up to about $n^{3/5-\epsilon}/(2.5\log_2K)$. No kernel hypothesis, no conditioning hypothesis, cost $D_5(T)$ instead of 03's $D_{k+r-1}(T)$.
- Caveat: components here are components of the hypergraph of **all** off-$U$ cells. To use only large-cell components (as 03 does) one drops the small-cell rows via Remark 10.2a, but then layer points in small cells are not certified. In 03 those were handled by leakage; in the exact setting they need $\nu_T$ directly (Sketch; not pursued).

**Proposition 10.5 (Smith form and the F$_2$ test). Proved.** Let $E$ be the off-$U$ evaluation matrix of the high pieces over the DVR $R$, with elementary divisors $\varpi^{a_1},\dots,\varpi^{a_\rho}$ ($a_1\le\dots\le a_\rho$, $\rho=$ rank over $\mathbb Q(i)$). Then
1. $e^\ast_T\le a_\rho\le\sum_ia_i\le v(\det E[X,C])$ for every nonsingular $\rho\times\rho$ minor;
2. $a_i=0$ for $i\le\rho_2:=\mathrm{rank}_{\F_2}(E\bmod\varpi)$, the $\F_2$-rank of the restricted indicators $\mathbf 1_{A_h\setminus U}$. **If the restricted indicators have no $\F_2$-dependence beyond the $\mathbb Q(i)$-ones ($\rho_2=\rho$), then $e^\ast_T=0$** and $M\ge(N-D_4(n))/D_5(a_N+8)$.
3. The number of positive $a_i$ is $\rho-\rho_2$, but $a_\rho$ is not bounded by $\rho-\rho_2$ (§3.2: $\rho-\rho_2=1$, $a_\rho=2L$).

*Proof.* Smith normal form over a DVR: $E=P\,\mathrm{diag}(\varpi^{a_i},0)\,Q$ with $P,Q$ invertible over $R$. The target $t=\mathbf 1_{\Lambda\setminus U}$ is in the column space, so $P^{-1}t=(s_1,\dots,s_\rho,0,\dots)$ with $s\in R^\rho$, and $g=Q^{-1}(s_i\varpi^{-a_i},0)$ solves $Eg=t$ with $v(g)\ge-a_\rho$. The gcd of the $\rho\times\rho$ minors has valuation $\sum a_i$. Mod $\varpi$ the matrix is the 0/1 incidence matrix ($\mu_4\equiv1$), whose rank is the number of $a_i=0$. $\square$

*Remaining items of the dictionary (Proved as remarks).*
- **04 Thm 4.2, Props 07.2-07.3:** native to the exact setting; Thm 10.1 is their pointwise form.
- **04 Thm 7.4 (GPC ladder):** GPC is a capture hypothesis; its exact replacement is the depth profile $e^\ast_T>\frac25(T+1-a_N)-3$ for all $T\le n^{3/5-\epsilon}$, and pointwise Cor 10.2. **No dimension ladder is forced exactly:** if no piece has dimension in $(T_1,T_2]$ then $H,U,e^\ast$ are the same at $T_1$ and $T_2$, and nothing is contradicted.
- **05 Cor 3.3 / WHC:** conditioning is irrelevant for the exact rank (the chain tiling 04 Prop 3.1 is an exact decomposition with $\lambda_{\min}\approx2^{-n}$ and depth $0$). The exact content of "$2^{-T}$-deep ill-conditioning" is 2-adic depth, not an eigenvalue.
- **41 Lemma 4.4 / 04 Lemma 4.1** are the only places where Clifford structure enters, exactly as in the approximate setting.

| Theorem | Hypotheses that become vacuous | Exact residual hypothesis | Exact conclusion ($k=5$) |
|---|---|---|---|
| 02 Thm 5.3, Cor 06.1 ($K=2$) | silent points, rooting, leakage | multiplicity $\le2$ off $U$ | $\Omega((n/\log n)^5)$, $T=a_N+12$ (Prop 10.3) |
| 03 Thm 4.1 | $\Gamma$, kernel spanning | depth $e^\ast_T$ | Thm 10.1 |
| 03 Cor 4.3 (scale-rooted) | scale condition, $\eta$, $K$ | triangular peeling | depth 0, $\Omega((n/\log n)^5)$ |
| 03 Cor 4.4, 4.5 | kernel, conditioning, $\sigma^+$ | $\rho\log_2K$ per component | superquadratic for $\rho\log_2K\lesssim\frac25n^{3/5-\epsilon}$ |
| 04 Thm 4.2 | none (already exact) | depth $e_H(T)$ | pointwise form Thm 10.1 |
| 04 Thm 7.1, 7.4 | leakage, GPC | depth profile | no ladder forced |
| 05 Cor 3.3, WHC | $\lambda_{\min}$, band, (E1), (E2) | 2-adic depth | as 04 |

## 3. Attacking the deep residual

### 3.1 Cramer, Smith and Hadamard: what they give (task 2(a))
Props 10.4-10.5 are the Cramer/determinant structure: all coefficients of a rank-attaining decomposition are ratios of $\{0,\pm1,\pm i\}$-minors with the common denominator $\det E[X,C]$, and the high depth is at most the largest elementary divisor of the off-$U$ matrix.

**Corollary 10.6 (what a cheap decomposition must look like 2-adically). Proved.** If $\chi(D^n_5)\le n^{2+\epsilon}$, then for every $T\le n^{3/5-\epsilon'}$:
1. the off-$U_T$ system has a positive elementary divisor $\varpi^{a}$ with $a>\frac25(T+1-a_N)-3$; in particular the restricted high indicators $\mathbf 1_{A_h\setminus U_T}$ are $\F_2$-dependent beyond their $\mathbb Q(i)$-dependences;
2. every nonsingular basis minor $E[X,C]$ of it has $\sum_{x\in X}\log_2\mu_C(x)>\frac25(T+1-a_N)-3$;
3. it is not block-peelable with blocks of total determinant valuation $\le\frac25(T+1-a_N)-3$ along every path; in particular it is not triangularly peelable, and at $K=2$ it is impossible (Prop 10.3).
*Proof.* Contrapositives of Props 10.3-10.5 with Thm 10.1(1) and Cor 10.2's count. $\square$

These are necessary conditions of size $\approx\frac25T\le\frac25n^{3/5}$, against $\le M\log_2M\approx n^{2+\epsilon}\log n$ available (Hadamard over all rows). So they do not contradict cheapness by counting alone. The next subsection shows that no *geometric* depth bound (in terms of multiplicity, dimensions or overlap pattern, rather than rank) can close the gap.

### 3.2 The deep chain: depth is cheap and realisable at multiplicity 3

**Proposition 10.7 (deep chain). Proved.** Let $T,L\ge1$. In $\F_2^{T}\times\F_2^{1+2L}$ with extra coordinates $c_0,a_1,c_1,\dots,a_L,c_L$, put $H_0=\F_2^T\times\{0\}$ and, writing "later bits $0$" for all extra coordinates not mentioned,
- $X_t=\{c_0=\dots=c_{t-1}=1,\ a_1,\dots,a_{t-1}\ \text{free},\ a_t=0,\ \text{later bits }0\}$ ($1\le t\le L$), $\dim X_t=T+t-1$; $Y_t=X_t+e_{a_t}$;
- $P_0=H_0\sqcup X_1$; for $1\le t<L$: $Q_t=X_t\sqcup Y_t$ and $P_t=Q_t\sqcup X_{t+1}$; and $P_L=Q_L=X_L\sqcup Y_L$ (as sets);
- phases $\omega_{P_t}\equiv(-1)^t$ and $\omega_{Q_t}(x)=(-1)^{t+x_{a_t}}$.

Then all $2L+1$ states are Clifford states on flats of dimension $\ge T+1$, every point lies in at most $3$ supports, they are linearly independent, and
$$\mathbf 1_{H_0}\ =\ \omega_{P_0}\mathbf 1_{P_0}+\sum_{t=1}^L2^{-t}\big(\omega_{P_t}\mathbf 1_{P_t}+\omega_{Q_t}\mathbf 1_{Q_t}\big)$$
is the **unique** representation; its depth is exactly $2L$.

*Proof.* Each set is a flat: $X_{t+1}=X_t+e_{c_t}+\langle e_{a_t}\rangle$, $Q_t=X_t+\langle e_{a_t}\rangle$, $P_t=X_t+\langle e_{a_t},e_{c_t}\rangle$, $P_0=H_0+\langle e_{c_0}\rangle$; dimensions $\dim Q_t=T+t$, $\dim P_t=T+t+1$ ($t<L$). Phases are $\pm(-1)^{\text{linear}}$.
Cover sets, from the coordinate description ($P_t$ = "$c_0..c_{t-1}=1$, $a_{\le t}$ and $c_t$ free, later bits 0"; $Q_t$ = same with $c_t=0$):
- $H_0$: only $P_0$.
- $X_s$ ($s\ge1$; $a_s=0$, $c_s=0$): in $P_{s-1}$ (its free $c_{s-1}=1$), $P_s$, $Q_s$; not in $P_{s-2}$ or $Q_{s-1}$ (they need $c_{s-1}=0$), not in $P_{s+1},Q_{s+1}$ (they need $c_s=1$).
- $Y_s$ ($a_s=1$): in $P_s,Q_s$ only ($P_{s-1}$ needs $a_s=0$).
Values of the right side: on $X_s$, $(-1)^{s-1}2^{-(s-1)}+2\cdot(-1)^s2^{-s}=0$; on $Y_s$, $(-1)^s2^{-s}(1-1)=0$; on $H_0$, $1$. Independence: a vanishing combination has coefficient $0$ at $P_0$ (row $H_0$), and the rows $X_1,Y_1$ give $h_{P_1}+h_{Q_1}=0=h_{P_1}-h_{Q_1}$; induct. So the representation is unique, with $v(2^{-L})=-2L$. $\square$

*Consequences (all Proved).*
1. **06 Remark 06.3 is realised by flats at $K=3$, all pieces high.** The chain's equations are exactly 06's unit system ($g(p_{t-1})=g(p_t)+g(p'_t)$, $g(p_t)=g(p'_t)$). Every integral web of the chain supported on $H_0$ has value in $2^L\mathbb Z[i]$ there. The only large private cell is the root $H_0$. So 03 Q 4.6(ii) has a positive answer as far as depth goes (not as far as dense layer points go: the chain carries none): bounded multiplicity does not bound depth; only rank does (Prop 10.4 gives $\le(2L+1)\log_23$, true value $2L$).
2. **No "log-depth" law.** For independent Clifford families with integral target the depth can be $M-1$. (Hadamard, $M=2^d$ phases on a flat: $2\log_2M$; $E(6)^{\otimes t}$: $\approx2.14\log_2M$; the chain: $M-1$.)
3. **Depth is decorative.** Any piece $\tau\mathbf 1_{H_0}$ of any decomposition (with $2L+1$ spare directions) can be replaced by its chain times an extension of $\tau$, at cost $2L$ extra pieces, making the high depth at every threshold below $\dim H_0$ at least $2L$. So statements of the form "cheap decompositions are shallow at some scale" are false for non-minimal decompositions, and 04 Cor 4.3(c) ("cheap $\Rightarrow$ deep") cannot be turned into a contradiction by bounding depth globally. What decoration does *not* do cheaply is make **layer points** deep: a decorated base $H_0$ carries at most $D_5(\dim H_0)$ layer points, exactly as if it were a low piece. This is why Cor 10.2 is stated pointwise.
4. **Consistency with Thm 10.1:** the chain represents $\mathbf 1_{H_0}$ with $U=\emptyset$; Prop 07.2 requires depth $\ge T+1-\log_2\lvert H_0\rvert=1$; true depth $2L$.

**Conjecture 10.7a (sublinear depth for optimal decompositions).** There are $C,\theta<\frac3{10}$ such that every **rank-attaining** decomposition of $\mathbf 1_{\Lambda_5}$ with $M$ terms has $e_H(T)\le CM^\theta$ at every threshold $T$.

**Proposition 10.7b (the conjecture implies the goal). Proved.** Conj 10.7a implies $\chi(D^n_5)\ge n^{2+\eta}$ for some $\eta=\eta(\theta)>0$; the log form ($e_H\le C\log M$) implies $\chi(D^n_5)=\Omega((n/\log n)^5)$.
*Proof.* If $M=\chi\le n^{2+\eta}$, take $T=n^{3/5-\eta}$: Cor 4.3(c) (with 07's constant) forces $e_H(T)>\frac25(T+1-a_N)-3\ge\frac15n^{3/5-\eta}$, while Conj 10.7a gives $e_H\le Cn^{(2+\eta)\theta}$; since $2\theta<3/5$ this is a contradiction for $\eta$ small. Log form: Thm 4.2 at $T=a_N+\frac52(C\log M+3)=O(\log n)$. $\square$

*Status of 10.7a.* The chain (Prop 10.7) shows it fails for non-optimal decompositions, so any proof must use optimality in an essential way (e.g. an exchange argument: a deep sub-web whose weighted sum has lower rank could be replaced). I have no counterexample among optimal decompositions; all known optimal decompositions of small Dicke/W states have pieces of bounded dimension or depth $O(\dim)$ on single flats. It is a clean exact target but I rate it **as hard as the goal** (it is an exact-rank statement about optimal decompositions, of the same type as 05's WHC).

### 3.3 Question 4.4: where the $k/2$ loss sits (task 2(b))

**Proposition 10.8 (the integer rate does not help in the useful range). Proved.** Thm 10.1(2) certifies depth $e\le2r-1$ at cost $h^{(r)}:=\sum_u\sum_{i<r}D_{5+i}(t_u)$ and needs $T+1\ge10+2a_N+2r$. For a cheap decomposition ($M\le n^{2+\epsilon}$) it forces, at scale $T$, depth $e^\ast_T\ge2r_T$ with $r_T=\max\{r:MrD_{4+r}(T)<N/2,\ 2r\le T-9-2a_N\}$. Since $D_{4+r}(T)\ge(T/(4+r))^{4+r}$, $r_T\le\frac{(3-\epsilon)\log_2n}{\log_2(T/(4+r_T))}+O(1)=O(\log n/\log\log n)$ for $T\ge\log^2n$, whereas Thm 10.1(1) forces $e^\ast_T>\frac25(T+1-a_N)-3$. The first is larger only for $T\le2a_N+O(\log n/\log\log n)$, where both are $O(\log n)$. $\square$
So the two counting-friendly closures (XOR: cheap count, rate $2/k$; integer mod $2^r$: rate $1$, count exponential in $r$) do not interpolate to anything better than 04 at the scales that matter ($T$ up to $n^{3/5}$).

**Proposition 10.9 (cone reduction: the loss is inside the upper cone). Proved.** Let $y\in\Lambda\setminus U$, $S=\mathrm{supp}\,y$, $C_y=\{x:x_S=1\}$ (the upper cone; a flat of codimension $k$ through $y$, disjoint from the shell $\Sigma$), $U_y=U\cap C_y$. Let $G\in\mathcal W_T$ and $a$ as in Thm 10.1.
1. If some product $p_1=\prod_{j\le r_1}\ell_j\prod_{j\le r_2}\frac12(1-(-1)^{q_j})$ on $C_y$ (affine $\ell_j$, quadratic $q_j$) vanishes on $U_y$ and equals $1$ at $y$, then $v(G(y))\ge T+1-a-k-r_1-2r_2$ (if $G(y)\ne0$).
2. If $\kappa(y)$, the least degree of an $\F_2$-polynomial on $C_y$ vanishing on $U_y$ with value $1$ at $y$, is $\ge3$, then still $v(G(y))\ge\lceil\frac2{\kappa(y)}(T+1-a-k)\rceil-2$.
3. $\kappa(y)\le k$ whenever $y\notin\mathrm{cl}_k(U)$; $\kappa(y)=0$ iff $U_y=\emptyset$; $\kappa(y)\le1$ iff $y\notin\mathrm{aff}(U_y)$; and $\kappa(y)\le m(y):=\#\{\text{low flats meeting }C_y\}$.

*Proof.* Test $G$ against $x^S\,p_1\,p_2$ ($p_2$ as in Thm 10.1). It vanishes on $U\setminus C_y$ (by $x^S$), on $U_y$ (by $p_1$) and on $(\Lambda\setminus U)\setminus y$ (by $p_2$), so the sum is $G(y)$. A high term is a sum over the flat $A_h\cap C_y\cap\{p_2=1\}\cap\bigcap\{\ell_j=1\}$, of dimension $\ge T+1-a-k-r_1$, of $\tau_h$ times $2^{-r_2}\sum_{\pm}(-1)^{\text{quadratic}}$: Clifford sums, valuation $\ge$ dimension (41 Lemma 4.4), minus $2r_2$ (07 Prop 07.3). In (2) use $\frac12(1-(-1)^q)$ with $\deg q=\kappa$ and 04 Lemma 4.1 on a flat of dimension $\ge T+1-a-k$. (3): restrict a separating polynomial of degree $\le k$ to $C_y$; a flat of $U$ meeting $C_y$ meets it in a flat not containing $y$, which lies in an affine hyperplane of $C_y$ missing $y$; multiply these. $\square$

*Reading.*
- The shell forces separators of degree $\ge k$ ($\mathrm{cl}_{k-1}(\Sigma)=\F_2^n$ by Möbius inversion), but it is absorbed by the **product** $x^S$ at additive cost $k$. **The $k/2$ loss of 04 occurs only at layer points whose cone set $U_y$ admits no small Clifford separator**, i.e. is not contained in a small union of hyperplanes and quadrics missing $y$.
- *Exact class (Proved):* if every $y\in\Lambda\setminus U$ has a cone separator of Clifford width $w(y)=r_1+2r_2\le w$, then every exact decomposition with $e_H(T)\le T-a_N-k-w$ has $\Lambda\subseteq U$, so $M\ge N/D_k(T)$. At $k=5$ with $w\le\frac12n^{3/5-\epsilon}$ this is superquadratic for depth up to $\frac12n^{3/5-\epsilon}$, i.e. **the full rate**: Q 4.4 is closed for "cone-sparse" low sets (e.g. each cone meets at most $w$ low flats, or at most $2$ in quadric position).

**Remark 10.10 (cheap low sets defeat small separators; Sketch).** The class above is not robust.
- *Mirror shell.* $B_2(1^n)=\{\lvert x\rvert\ge n-2\}$ is covered by $\binom n2/D_2(T)$ flats of dimension $T$ through $1^n$. In cone coordinates centred at $y$ it is the radius-2 ball around the antipode, and any quadric vanishing on it vanishes identically (Möbius around the antipode). So $\kappa(y)\ge3$ for **every** $y$, at cost $O(n^2/T^2)$ low flats. It is still killed by the width-3 product $\prod_{j\le3}(1-x_{i_j})$ ($i_j\notin S$), so the Clifford width stays $\le k+3$.
- *Generic flats through $1^n$.* $m$ random $T$-flats through $1^n$ impose $\approx mD_2(T)$ conditions on quadrics in the cone; for $m\gtrsim wn^2/T^2$ no product of $<w$ affine/quadric indicators should cover them while missing $y$, for all $y$ at once (union bound over $y$ and separator shapes). At $T=n^{3/5}$ and $w\approx T$ this costs $m\approx n^{7/5}\ll n^{2+\epsilon}$ flats.
- Hence (heuristically) a cheap adversarial $U$ removes every width-$o(T)$ Clifford separator at every layer point, and only XOR-type separators (rate $2/k$) remain. **Any closure of Q 4.4 must use test functions that are not of the form separator $\times$ isolator**, i.e. it must use more of the high pieces than "they are Clifford on high flats". By 07's duality such test functions exist iff the depth is large, so Q 4.4 is equivalent to computing the minimal depth, as 07 said.
- Whether the low set of an actual cheap decomposition can have this shape is a different question: the flats through $1^n$ must carry nonzero coefficients that cancel against high pieces at heavy weights. Not analysed.

### 3.4 Multi-level peeling (task 2(c))

**Proposition 10.11 (the two top levels). Proved.** Let $G=\sum_Hg_h\tau_h\mathbf 1_{A_h}$ with $g_h\in\mathbb Z[i]$ and $G=\varpi^e\mathbf 1_\Lambda$ off $U$, $e\ge2$. Let $J_j=\{h:v(g_h)=j\}$. On $A_h$ write $\tau_h\equiv i^{\lambda_h}\pmod 2$ with $\lambda_h$ an affine $\F_2$-function (the parity of the $\mathbb Z_4$-linear part), and for $h\in J_0$ write $g_h\equiv i^{\beta_h}\pmod2$, $\beta_h\in\F_2$. Then:
1. $O_0:=\{x:\#\{h\in J_0:x\in A_h\}\ \text{odd}\}\subseteq U$, and $\mathbf 1_{O_0}\in\mathrm{RM}(n-T-1,n)$, so $O_0=\emptyset$ or $\lvert O_0\rvert\ge2^{T+1}$.
2. $O_1:=\sum_{h\in J_0}\mathbf 1_{A_h\cap\{\lambda_h+\beta_h=1\}}+\sum_{h\in J_1}\mathbf 1_{A_h}$ (over $\F_2$) vanishes off $U$, and $\mathbf 1_{O_1}\in\mathrm{RM}(n-T,n)$, so $O_1\cap U=\emptyset$ forces $O_1=\emptyset$, else $\lvert O_1\rvert\ge2^T$.
3. At level $2$ the digit of $G$ involves $\frac12\#\{h\in J_0:x\in A_h\}\bmod2=\sum_{h<h'\in J_0}\mathbf 1_{A_h\cap A_{h'}}(x)$ (Lucas), i.e. pairwise intersections, which may have any dimension. So no Reed–Muller degree bound survives from level 2 on.

*Proof.* Mod $\varpi$ all units are $1$, giving (1); $O_0\subseteq U$ because $G\equiv0$ off $U$. Mod $\varpi^2=2$: $i^b\equiv1+b\varpi$ (as $i-1=i\varpi$), $g_h\equiv\varpi$ for $h\in J_1$, and the integer $\#\{h\in J_0:x\in A_h\}$ is even off $U$ by (1), hence $\equiv0\bmod\varpi^2$. So off $U$, $G\equiv\varpi\cdot O_1(x)\pmod{\varpi^2}$, and $e\ge2$ gives (2); each $A_h\cap\{\lambda_h+\beta_h=1\}$ is a flat of dimension $\ge T$. (3) is Lucas' theorem for $\binom c2$ with $c$ even. $\square$

*Verdict on 2(c).* Peeling layers is the digit-by-digit form of testing against $\F_2$-polynomials, and by 07's duality it cannot beat the optimal test function. It is exact and cheap for two levels, and there it adds structure (the top two layers are $2^T$-rich subsets of $U$ or empty), but from level $2$ the carries are intersections of high pieces, which is exactly the 2-adic content that Thm 4.2 handles by testing instead. In a class where all nonempty intersections of $\le K$ high supports off $U$ are themselves of dimension $>T''$ and multiplicity is $\le K$ (no carries past level $2\log_2K$), digit-level closure via 02 Lemma 2.2 should work, but the codimension accumulated in carry products is only bounded by (sum of levels), which gives a rate worse than 04's for large depth. **Sketch**, not pursued; the deep chain belongs to this class (its pairwise intersections $X_t$ have dimension $\ge T$), so the class is not trivially shallow.

### 3.5 Other primes, Galois conjugation, rationality (task 2(d))

**Proposition 10.12. Proved.**
1. Every Clifford sum $\sum_{x\in A}\tau(x)$ over a $d$-flat is $0$ or has absolute value $2^{(d+r)/2}$ ($r$ the radical dimension), so it is a unit at every odd prime $\mathfrak p$ of $\mathbb Z[i]$. The same holds for sums against products of affine indicators. Hence no divisibility statement of the type of 41 Lemma 4.4 exists at odd places, and Thm 10.1 has no odd-prime analogue.
2. For a fixed rank-attaining decomposition, all but finitely many $\mathfrak p\mid p\equiv1\ (4)$ have the $b_l$ $\mathfrak p$-integral, and reduction gives a decomposition over $\F_p$ with $\le\chi$ terms. So $\chi\ge\limsup_p\chi_{\F_p}(\mathbf 1_\Lambda)$. But the $\F_p$-rank has no 2-adic structure (2 is invertible, e.g. $\delta_0=2^{-d}\sum_\xi(-1)^{\xi\cdot x}$ with no penalty), so every lower bound in this file disappears mod $p$. No leverage.
3. Complex conjugation maps Clifford states to Clifford states, so $\bar b$ decomposes $\mathbf 1_\Lambda$ too; averaging gives a real decomposition with $\le2\chi$ terms and depth $+2$ at most. Nothing gained.
4. The rationality bound (`writeup/dicke`, $\chi\ge$ number of $\mathbb Q(i)$-independent entries) gives $1$ for $\mathbf 1_\Lambda$.

*Reading.* By the product formula, a deep 2-adic denominator of $b_l$ is balanced by archimedean size or odd denominators, which are geometrically invisible. **The 2-adic place is the only place at which Clifford geometry constrains exact decompositions**, and all exact tools must be 2-adic. (Round 21 found the same from the archimedean side: its archimedean route was negative, and its exact tools were mod-4 sieves, which are 2-adic.)

### 3.6 The $\F_2$ shadow: the closure lemma escapes the $n/2$ cap (task 2(e))

For $f:\F_2^n\to\F_2$ let $\rho_2(f)$ be the least number of affine indicators summing to $f$ over $\F_2$ (`writeup/dicke`, §"The $\F_2$ shadow is capped at $n/2$").

**Theorem 10.13. Proved.** For every $k\ge1$, with $N=\binom nk$ and $T=a_N+k$,
$$\rho_2(\mathbf 1_{\Lambda_k})\ \ge\ \frac{N}{D_k(a_N+k)}\ =\ \Omega_k\Big(\Big(\frac n{\log n}\Big)^k\Big).$$
At $k=2$: $\rho_2(\mathbf 1_{\Lambda_2})\ge(1-o(1))\,n^2/(4\log_2^2n)$.

*Proof.* Let $\mathbf 1_\Lambda=\sum_{t\le r}\mathbf 1_{A_t}$ over $\F_2$. Call $A_t$ low if $\dim A_t\le T$, let $U$ be the union of the low $A_t$, and $O$ the odd cover of the high ones. Then $\mathbf 1_O=\mathbf 1_\Lambda+\sum_{\rm low}\mathbf 1_{A_t}$, so $O\setminus U=\Lambda\setminus U$, of size $\le N$. A flat of dimension $>T$ is orthogonal to $\mathrm{RM}(T,n)$, so $\mathbf 1_O\perp\mathrm{RM}(T,n)$. 02 Lemma 2.2 with $D=T=k+a_N$ gives $\Lambda\setminus U\subseteq\mathrm{cl}_k(U)$, hence $N\le h_U(k)\le\#\mathrm{low}\cdot D_k(T)$. $\square$

**Consequences.**
- **Correction to `writeup/dicke`, Remark rem:noevidence.** The remark conjectures $\rho_2(\mathbf 1_{\Lambda_2})=\Theta(n)$ and concludes that "if anything the $\F_2$ shadow points against a quadratic $\chi(D^n_2)$". Theorem 10.13 **refutes** this: $\rho_2(\mathbf 1_{\Lambda_2})=\tilde\Theta(n^2)$ (upper bound $\binom n2$). The shadow is quadratic up to $\log^2$. (The proved parts of the remark, $\rho_2(\mathbf 1_{\Lambda_2})\ge\lceil(n-1)/2\rceil-1$ and $\rho_2(\mathbf 1_{\{\lvert x\rvert\equiv2\ (4)\}})\le\lfloor n/2\rfloor+1$, stay correct; the second is consistent because that pocket has size $2^{n-2}$ and Lemma 2.2 needs $T\ge n$.)
- **Relation to $\chi$.** A decomposition with all $b_l\in R$ (depth $0$) reduces mod $\varpi$ to $\mathbf 1_\Lambda=\sum_{v(b_l)=0}\mathbf 1_{A_l}$, so it has $\ge\rho_2(\mathbf 1_\Lambda)$ terms. This is 04 Cor 4.3(a) in shadow form.
- **Why the $n/2$ cap does not bite.** Thm F2cap caps the *derivative recursion* $\rho_2(f)\ge\min_t(t+\lvert\mathrm{supp}\,D_{V_t}f\rvert)$, because $D_V\mathbf 1_{\Lambda_k}=0$ for the pair space $V$. That recursion loses one term per derivative, like all the projection methods of the barriers section (efficiency principle, 2-design cap, moving frame, description length), which cap stabilizer-preserving-map arguments at $O(n)$. The closure lemma is not of that kind: it is a single duality statement ($\mathbf 1_O\perp\mathrm{RM}(T)$) plus a global dimension count ($h_U(k)$ over the cover) plus an isolating product of $a_N$ affine forms, and it is layer-sensitive through the monomials $x^S$, $\lvert S\rvert=k$. No derivative is taken, so $D_V\mathbf 1_\Lambda=0$ is irrelevant.
- **Does it bite the multi-level version?** No: Thm 4.2, 02 Lemma 5.2 and Thm 10.1 are also single duality statements. The only barrier for the exact rank is the one identified above: the depth, i.e. that $\mathbf 1_\Lambda$ is invisible modulo $\varpi^e$ for a depth-$e$ decomposition (at level $0$ its shadow is a dependence, Prop 10.11(1), not a representation).

## 4. Tests against exact constructions (task 3)

| Construction | Pieces / depth | What §§1-3 say | Verdict |
|---|---|---|---|
| mod-4 sieve, $\chi(D^n_k)\le2$ for $n\le k+3$ | full-cube phases, coefficients $\frac14$ (depth $4$) | $n\le8$ at $k=5$; Thm 10.1 needs $T\ge a_N+12>n$: vacuous | consistent |
| sieve on subcubes: $\mathbf 1_{\Lambda_5\cap\F_2^8}=\frac14\sum_ji^{-5j}i^{j\lvert x\rvert}-\sum_{\lvert x\rvert=1}\delta_x$ (12 pieces, 56 points) | dimension $8$: low | coverage; any covering of $\Lambda_5$ by 8-cubes gives $\chi\le(12/56+o(1))N$ | consistent (the paper's $c^\ast_5\le1/64$ is better) |
| global sieve: $\mathbf 1_{\Lambda_5}=\frac14\sum_ji^{-5j}i^{j\lvert x\rvert}-\mathbf 1_{\Lambda_1}-J$, $J=\mathbf 1_{\{\lvert x\rvert\equiv1\ (4),\ \lvert x\rvert\ge9\}}$ | 4 high pieces of depth $4$ | $\lvert\chi(D^n_5)-\chi(J)\rvert\le n+4$ (Proved, both directions); by Thm 10.1 at $T\ge a_N+18$ the junk $J$ must be removed by low flats or by **deep** high pieces | reformulation: the exact problem is equivalent to decomposing the heavy junk $J$ |
| $S(3,7,n)$ + sieve, $\chi(D^n_3)\le\binom n3/14$ | dimension $7$ | low, coverage | consistent |
| hypertiles, $c^\ast_5\le1/64$ | bounded dimension | low, coverage | consistent |
| chain tiling (04 Prop 3.1) | depth $0$ | $x_0\in\mathrm{cl}_k(U)$ (closure-paid) | consistent |
| doubling chain (03 Prop 3.1) | raw amplitudes $(-2)^{L-t}$ | depth $0$ (Prop 10.4) | the archimedean obstacle disappears |
| Kerdock clusters, $E(6)^{\otimes t}$ gadgets isolating $y$ on a flat missing $U$ | depth $\ge\dim$ (Prop 07.2) | Thm 10.1(3): $\nu(y)\ge d+1-a$; cost $7^{d/6}$ per point | consistent; deep but expensive |
| deep chain (Prop 10.7) | depth $2L$, $K=3$ | target is a flat; Prop 07.2 needs depth $\ge1$ | consistent; shows depth is cheap |
| padding by $n$ hyperplanes | — | not available in exact form for free; if used with nonzero coefficients, (X3) makes shattering irrelevant | consistent |

*The junk reformulation (Proved).* $\frac14\sum_{j\in\mathbb Z_4}i^{-5j}i^{j\lvert x\rvert}=\mathbf 1_{\{\lvert x\rvert\equiv1\ (4)\}}$, and $i^{j\lvert x\rvert}$ is a product state, so $\mathbf 1_{\Lambda_5}+\mathbf 1_{\Lambda_1}+J$ has rank $\le4$; $\mathbf 1_{\Lambda_1}$ is a sum of $n$ points. Hence $\chi(J)\le\chi(D^n_5)+n+4$ and conversely. The four sieve pieces are the only natural high pieces with shallow coefficients I know; they leave the heavy junk, and removing heavy junk cheaply is exactly what needs deep webs.

**No cheap exact decomposition of a large part of $\Lambda_5$ with high pieces was found.** Every construction I could build or find either uses pieces of bounded dimension (coverage-bounded) or leaves junk at weights $\ge9$ whose removal is the original problem.

## 5. Hand-back

**Main results.**
1. **Proved: exact reformulation.** Thm 10.1 (pointwise exact closure at three rates: XOR $2/k$ with cost $h_U(k)$; integer mod $2^r$ with cost $\sum_{i<r}D_{k+i}$; product/Clifford separators at full rate with no count) and Cor 10.2: the exact residual is the set of **deep layer points** $\mathrm{Deep}_T$; a cheap decomposition has $\lvert\mathrm{Deep}_T\rvert=N(1-o(1))$ at every $T\le n^{3/5-\epsilon}$.
2. **Proved: dictionary (§2).** Leakage, near-kernels, conditioning, silent points, rooting constants, shattering and GPC are all vacuous exactly (X1-X4). New exact classes with $\Omega((n/\log n)^5)$ at $k=5$: multiplicity $\le2$ off $U$ (Prop 10.3: depth $\le2$, $T=a_N+12$); peelable off-$U$ systems with private roots (Prop 10.4: depth $0$; 03's doubling chain has depth $0$); off-$U$ incidence $\F_2$-independent (Prop 10.5). Superquadratic: components with $\rho\log_2K\lesssim\frac25n^{3/5-\epsilon}$ (no kernel or conditioning hypothesis).
3. **Proved: the deep chain (Prop 10.7).** $2L+1$ independent Clifford pieces, multiplicity $3$, all high, representing a flat indicator with unique coefficients of depth $2L$. It realises 06 Remark 06.3 by flats, refutes any log-depth law for non-optimal families, and shows depth is decorative. **Conjecture 10.7a** (depth $\le CM^\theta$, $\theta<3/10$, for **rank-attaining** decompositions of $\mathbf 1_{\Lambda_5}$) implies the goal (Prop 10.7b, Proved); I rate it as hard as the goal.
4. **Proved: Q 4.4 localised (Props 10.8, 10.9).** The integer rate never beats 04 in the useful range. The $k/2$ loss sits only at layer points whose upper cone $C_y$ meets the low set in a configuration with no small Clifford (affine/quadric) separator; for "cone-sparse" low sets the full rate holds (depth up to $T-a_N-k-w$). **Sketch (Remark 10.10):** cheap low sets ($\approx n^{7/5}$ flats through $1^n$ at $T=n^{3/5}$) kill all width-$o(T)$ separators, so Q 4.4 cannot be closed by separator choice; it is equivalent to computing the minimal depth (07's duality).
5. **Proved: multi-level peeling** gives exactly two usable levels (Prop 10.11); from level 2 on, carries are intersections of high pieces. Sketch beyond.
6. **Proved: odd primes, Galois conjugation and the rationality bound carry no information** (Prop 10.12); the 2-adic place is the only one that sees Clifford geometry.
7. **Proved: $\rho_2(\mathbf 1_{\Lambda_k})\ge N/D_k(a_N+k)=\Omega_k((n/\log n)^k)$ (Thm 10.13).** This **refutes the conjecture $\rho_2(\mathbf 1_{\Lambda_2})=\Theta(n)$ in `writeup/dicke` (Remark rem:noevidence)**, which needs correcting: the $\F_2$ shadow of $\Lambda_2$ is $\tilde\Theta(n^2)$. The $n/2$ cap (Thm F2cap) is a cap on the derivative recursion only; the closure lemma is a single duality plus a global count, and none of the paper's barriers applies to it.
8. **Proved (reformulation):** $\lvert\chi(D^n_5)-\chi(J)\rvert\le n+4$ for the heavy junk $J=\mathbf 1_{\{\lvert x\rvert\equiv1\ (4),\ \lvert x\rvert\ge9\}}$.

**Best exact exponent at $k=5$.** Classes only; nothing unconditional, so nothing transfers to $T$ yet.
- $\Omega((n/\log n)^5)$: depth $O(1)$ at some $T=5\log_2n+O(1)$; in particular multiplicity $\le2$ off the low supports (Prop 10.3), private-root peelable systems (Prop 10.4), $\F_2$-independent restricted high incidence (Prop 10.5), 2-integral decompositions (Thm 10.13 / 04 Cor 4.3(a)).
- $n^{2+5\epsilon}$: depth $\le\frac25(T-5\log_2n)-3$ at some $T\le n^{3/5-\epsilon}$ for arbitrary low sets (04), or depth $\le T-5\log_2n-5-w$ for cone-width-$w$ low sets (Prop 10.9).

**Next step.**
1. **Referee** Prop 10.3 (propagation, $v(\alpha)\le2$), Prop 10.7 (the cover-set bookkeeping), Prop 10.9, Thm 10.13; and relay the correction of rem:noevidence to the paper.
2. **Attack the exact residual through optimality**, not through depth alone (the deep chain shows depth alone is cheap): an exchange lemma for rank-attaining decompositions, of the form "a high sub-web of depth $e$ whose weighted sum is supported on few layer points can be replaced by fewer pieces", would give Conj 10.7a.
3. **Data (needs computation, outside the no-Bash rule for agents):** compute the high depth $e_H(T)$ of known rank-attaining decompositions of small $D^n_k$ and $W$-type states (e.g. the optimal decompositions behind $\chi(D^6_3)=2$, $\chi(D^7_3)=3$, $\chi(T^{\otimes 6})=6$, $\chi(T^{\otimes7})\le9$ images under Prop 07.1) to test whether optimal decompositions are $O(\log M)$-deep.
4. Q 4.4: decide whether the adversarial low sets of Remark 10.10 can occur as the low set of a genuine exact decomposition (they must cancel heavy junk).

**Needs from other routes.** A referee; any explicit rank-attaining decomposition with high pieces (for item 3); from 03, whether small-cell layer points can be handled pointwise via $\nu_T$ (the caveat after Prop 10.4).

