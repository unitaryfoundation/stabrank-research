# Referee 08 on route 03 (bounded-multiplicity classes at $k=5$)

**Status (2026-09-29): DONE.** Route 03 has no Wrong and no Gap items. Thm 4.1, Cors 4.2-4.5, Lemma 4.3a, Prop 3.1 and Thm 6.1 are Correct, with cosmetic fixes to Cors 4.4 and 4.5. Remark 4.7 is Correct in flat-cost form, but it is vacuous if combined with the $\max(M,M_U)$ form. New: Thm 08.1 (nonlinear leakage), Cor 08.2 (mixed classes), Remark 08.3, Check 08.4. Nothing transfers. See Hand-back.

Inputs read: 00-brief; REPORT (route 03 entry, referee 06 entry); 03-multiplicity (all); 02-schur §§2, 4, 5 (Lemma 2.1, 2.2, Lemma 4.0, Lemmas 5.1, 5.2, Thm 5.3); 06-referee-02 (all, incl. Remarks 06.2, 06.3, Cor 06.1); round 23 41-shattered §§0-4 (frame (0.1), Lemma 3.2, Thm 3.1, 3.3, Lemmas 4.2, 4.3, 4.4). I re-derived every item below myself. Notation as in 03. $v$ = the $(1+i)$-adic valuation, $v(2)=2$.

## Verdict table

| Item | Verdict |
|---|---|
| Lemma 1.1 (cell count $(4M)^K$, per piece $(4M)^{K-1}$, small-cell mass $<(4M)^KS$) | **Correct** |
| Remark 1.2 (counting gives nothing at $K\ge3$) | **Correct** (arithmetic checked) |
| Def 2.0 / Lemma 2.1 (amplitude recursion with actual cell sizes) | **Correct** |
| Normalised form (2.1) | **Correct** |
| Cor 2.2 (non-expanding derivations) and its "in particular" | **Correct** |
| Cor 2.2 special cases | **Correct** |
| §3.0 diagnosis (P), (W) | **Correct** (agrees with 06 §5.3 (A), (B); (C) is handled by Lemma 1.1 for $K\le n^{o(1)}$ and by the $T$ condition beyond) |
| Prop 3.1 (doubling chain, $K=3$) | **Correct** (all cells, rows, ratios, dimensions and the explicit vector re-derived) |
| Prop 3.1 "Reading" (06.3 not realised by the chain) | **Correct as a Remark**; the general claim is correctly left open |
| Defs 4.0 (hypergraph, $R_{\mathcal K}$, leakage $\Gamma$, webs, $\mathrm{Dp}(r)$) | **Correct**; $\Gamma$ is attained (norm on a closed affine subspace) |
| **Thm 4.1** (leakage + 2-adic closure, any $K$) | **Correct.** Silent-point step with factor $K$: correct. Use of 02 Lemma 5.2 with kernel dimension $>1$: correct (the certificate is applied web by web, the closure set is global). One overstatement in the Remarks ("$\Gamma$ is the exact quantity"): $\Gamma$ can be replaced by a smaller, nonlinear leakage $\gamma^\ast$ (Thm 08.1) |
| Cor 4.2 ($K=2$, recovers 02 Thm 5.3 with constant 32) | **Correct**, with one clarification (the rooting constant must be measured by the component's own large cells; automatic in 03's hypergraph, §5.1) |
| Cor 4.3 (scale-rooted families; $k=5$: superquadratic for $K\le n^{3/5-\epsilon}$) | **Correct** (exponent arithmetic checked) |
| Lemma 4.3a (integral conditioning; Cramer heights $\le K^{\rho/2}$) | **Correct** |
| Cor 4.4 (trivial-kernel components of size $s$; $n^{5-5\tau}$) | **Correct after a cosmetic fix**: with $s\le n^\tau/(3K\log_2 4M)$ the required $T$ can reach $\frac43n^\tau$, not $n^\tau$. Use $s\le n^\tau/(5K\log_2(4M))$, or allow $T\le2n^\tau$. Exponent $5-5\tau$ and threshold $\tau<3/5$ unaffected |
| Lemma 4.3a(2) used in Cor 4.5; $\mathrm{Dp}(r)$ with $r=\lceil((\rho+2)\log_2K+1)/2\rceil$ | **Correct** |
| Cor 4.5 (bounded-rank components) main bound | **Correct** |
| Cor 4.5 $k=5$ range "$\rho\log K\cdot\log\log n\le c\log n$" | **Cosmetic fix**: the exact condition is $(4+r)\log_2T\le(3-\epsilon)\log_2n$ with $T\asymp\rho K\log n$, i.e. $\rho\log K\cdot\log(\rho K\log n)\le c\log n$. It matches 03's wording only when $K,\rho\le\mathrm{polylog}\,n$; for $K=n^{\delta}$ it fails unless $\rho\delta^2\log n=O(1)$ |
| Question 4.6 | **Correctly posed**; it is the exact residual of Thm 4.1 (see §4.5 for the precise form with $\gamma^\ast$) |
| Remark 4.7 (free low-weight shell) | **Correct in the flat-cost form in which it is stated.** It must NOT be combined with the $M'=\max(M,M_U)$ form of Thm 4.1 / Cors 4.3-4.5: that form becomes vacuous ($M_U\ge\binom n{k-1}\approx n^4/24\gg n^{2+\epsilon}$). No other bad interaction (§6) |
| §5 adversary checks (padding, random subcubes, half-cubes, random blocks, Kerdock, $E(6)$, $\Z_4$ ladder, Haar, doubling chain) | **Correct / consistent**, with two small corrections: Haar chains should be sent to Cor 4.5 (not 4.4, whose trivial-kernel hypothesis is not checked); the "random subcubes are not an adversary at $k=5$" argument covers only $m=n^{1/2-\epsilon}$; the variant $m=n^{3/5+\epsilon'}$ does fit into $M\le n^{2}$ and covers the layer, but Cor 4.3 + Remark 4.7 still close it (§8.2, new check) |
| Thm 6.1 (anatomy: rich $(K+1)$-fold intersections) | **Correct**; at $K=2$ it holds for every approximant (it is a necessary condition, not a class theorem), and 03's own caveat that it is not a reduction is right |
| Exponent claims at $k=5$ (Cor 4.3: $K\le n^{3/5-\epsilon}$; Cor 4.4: $n^{5-5\tau}$; Cor 4.5: $n^5/\mathrm{polylog}$) | **Correct** (modulo the two cosmetic fixes above) |
| Transfer to all approximants / to $T$ | **None.** Every class is destroyed by padding (§9) |

No Wrong and no Gap verdicts. New here (all Proved in this file): **Thm 08.1** (capture form of Thm 4.1 with the nonlinear leakage $\gamma^\ast$ and the actual small-cell mass in the $T$ condition, flat-cost $U$); **Cor 08.2** (mixed classes: each component may satisfy a different certificate); **Remark 08.3** (the shell cost at $k=5$, explicitly); **Check 08.4** (doubled subcubes at $m=n^{3/5+\epsilon'}$).

## 1. Lemma 1.1 (cell count). Correct

- A cell off $U$ is determined by its cover set $J$ ($1\le\lvert J\rvert\le K$) and the ratio vector $(\omega_l/\omega_{j_0})_{l\in J\setminus j_0}\in\mu_4^{\lvert J\rvert-1}$. So #cells $\le\sum_{i=1}^K\binom Mi4^{i-1}\le M^K4^{K-1}\le(4M)^K$ (for $M\ge2$, $\sum_{i\le K}\binom Mi\le M^K$).
- Per piece: $\sum_{s=0}^{K-1}\binom{M-1}s4^s\le\sum_s\binom{K-1}s(4M-4)^s=(4M-3)^{K-1}\le(4M)^{K-1}$, using $\binom{M-1}s\le(M-1)^s/s!\le\binom{K-1}s(M-1)^s$ for $s\le K-1$. (06 Remark 06.2 has the weaker $2(4M)^{K-1}$; either is fine.)
- (2) $\lvert A_j\rvert\le\lvert A_j\cap U\rvert+\lvert A_j\setminus U\rvert<\lvert U\rvert+(4M)^{K-1}S$. (3) immediate.
- The multiplicity bound must hold at every point of $U^c$ (not only on the layer): the count is over cover sets of all cells off $U$. 03 uses it that way.

Remark 1.2: $M^3\ge N\approx n^5/120$ at $M\approx n^{5/3}$; $M^2D(T_2)=o(N)$ for $M\le n^{5/2-\epsilon}$. Correct.

## 2. Lemma 2.1, (2.1), Cor 2.2. Correct

- **Lemma 2.1.** For a used cell $\alpha$, $\lvert\alpha\rvert\lvert\beta_\alpha\rvert^2\le B(f)^2$. (a) $\lvert a_j\rvert=\lvert\beta_\alpha\rvert\le B\lvert\alpha\rvert^{-1/2}$. (b) $\beta_{\alpha_s}=a_j+r_sa_l$ (after normalising by $\omega_j$), $\lvert r_1-r_2\rvert\ge\sqrt2$, so $\lvert a_l\rvert\le(\lvert\beta_1\rvert+\lvert\beta_2\rvert)/\sqrt2\le B\min\lvert\alpha_i\rvert^{-1/2}$ and $\lvert a_j\rvert\le\lvert\beta_1\rvert+\lvert a_l\rvert\le2B\min\lvert\alpha_i\rvert^{-1/2}$. (c) $r^\alpha_ja_j=\beta_\alpha-\sum_{J'}r^\alpha_ia_i$. Induction. The bound holds for **every** representation, since it uses only the $\beta_\alpha(f)$. Nothing requires the cells to be large; largeness enters only in Cor 4.3.
- **(2.1).** $A_j=\lvert\alpha\rvert^{-1/2}+\sum A_i$ times $2^{m_j/2}$: $\hat A_j=2^{(m_j-\log_2\lvert\alpha\rvert)/2}+\sum_i2^{(m_j-m_i)/2}\hat A_i$. Correct.
- **Cor 2.2.** Roots: private $\hat A=2^{e/2}$, rigid $\hat A=2\cdot2^{e/2}$ ($e$ = co-density of the smaller of the two cells in the rooted piece). A non-expanding step gives $\hat A_{j_s}\le2^{e_0/2}+\max_{i<s}\hat A_i$. So $\hat A\le(p+1)2^{e_0/2}$, and 03's $(p+2)$ is safe.
- **"In particular."** Need $\log_2(p+2)+e_0/2\le(\tfrac12-\eta)m_j$. With $p\le M$, $m_j>T$ and $e_0\le(1-2\eta)T-2\log_2(M+2)$: $\log_2(M+2)+e_0/2\le(\tfrac12-\eta)T<(\tfrac12-\eta)m_j$ for $\eta\le\tfrac12$. Correct.
- **Special cases.** $\lvert J'\rvert=K-1$, all $m_i\ge m_j+2\log_2(K-1)$: $\sum2^{-(m_i-m_j)/2}\le(K-1)/(K-1)=1$. Correct.

## 3. Prop 3.1 (doubling chain). Correct

Re-derived in full.
- **Flats and dimensions.** $G_{t-1}\subseteq\{x_{w_t}=0\}$, so $H_t=G_{t-1}\cup(G_{t-1}+e_{w_t})$ is a flat of dimension $\dim G_{t-1}+1$; likewise $A_t$, $A'_t$ ($e_{u_t},e_{v_t}$ fresh), and $G_t=(H_t+e_{u_t})\cup(H_t+e_{u_t}+(e_{u_t}+e_{v_t}))$ with $e_{u_t}+e_{v_t}\notin\vec H_t$. So $\dim G_t=\dim G_{t-1}+2$, $\dim G_{-1}=b$, $m_t=b+2+2t$. The phases are $(-1)^{\text{quadratic}}$ on flats: stabilizer states.
- **Cover sets.** I checked each claimed cell by coordinates (for $s>t$ the points of $G_{t-1}$ and $D_t$ have $x_{u_{s-1}}=x_{v_{s-1}}=0$ and $x_{w_s}=0$, so they avoid $A_s$; for $s\le t-2$ they have $x_{u_{t-1}}$ or $x_{v_{t-1}}$ set, which $A_s$ forbids). The cells are:
  - $H_0$: $\{0,0'\}$, ratio $\omega'_0=-1$, row $a_0-a'_0$, size $2^{b+1}$;
  - $D_t=G_{t-1}+e_{w_t}$ ($t\ge1$): $\{t,t'\}$, $\omega'_t=(-1)^{1\cdot(1+0)}=-1$, row $a_t-a'_t$, size $2^{b+2t}$;
  - $H_{t-1}+e_{u_{t-1}}$: $\{t-1,t,t'\}$, all phases $1$ ($x_{w_t}=0$), row $a_{t-1}+a_t+a'_t$;
  - $H_{t-1}+e_{v_{t-1}}$: $\{(t-1)',t,t'\}$; $\omega'_{t-1}=1$ there ($x_{v_{t-1}}=1$; for $t-1=0$, $-(-1)^1=1$), row $a'_{t-1}+a_t+a'_t$;
  - $H_L+e_{u_L}$, $H_L+e_{v_L}$: private.
  They partition $\bigcup_t(A_t\cup A'_t)=H_0\cup\bigcup_{t\ge1}D_t\cup\bigcup_{t\le L}G_t$. Multiplicity $\le3$. All cells have size $\ge2^b$.
- **Kernel trivial**, top-down. **The vector** $a_t=a'_t=(-2)^{L-t}\varepsilon$ kills every pair row and every triple row ($(-2)^{L-t+1}+2(-2)^{L-t}=0$), and $f=\varepsilon$ on the two private cells, each of size $2^{m_L-1}$. So $\lVert f\rVert^2=2^{m_L}\lvert\varepsilon\rvert^2$ and $\lvert a_0\rvert=2^L\lvert\varepsilon\rvert$. Correct.
- **Normalised recursion.** Triple cell $H_{t-1}+e_{u_{t-1}}$ has size $2^{m_{t-1}-1}$ (co-density $1$ in $A_{t-1}$), and the partners have $m_t=m_{t-1}+2$: weights $\tfrac12+\tfrac12=1$, exactly non-expanding. $\hat A_L=\sqrt2$, $\hat A_{t-1}=\sqrt2+\tfrac12(\hat A_t+\hat A'_t)$, so $\hat A_t\le\sqrt2(L-t+1)$. Consistency: $\lvert c_0\rvert/\lVert f\rVert=2^L2^{(m_0-m_L)/2}=1$. Correct.
- So Cor 4.3 closes the chain ($e_0=1$, $\hat A\le\sqrt2(M+1)$), as 03 says. It is also sparse (all cells $\ge2^b$ with $b>T$).

*Reading.* I agree with the point that raw exponential propagation is not an obstruction when partners grow. The claim that 06 Remark 06.3 "is not realised by this chain" is correct for this chain (the top private cells are large). The general claim is labelled open. Fine.

## 4. Theorem 4.1. Correct

### 4.1 Definitions
- Every large cell $\alpha$ meeting $A_j$ has $j\in J_\alpha$ (points of a cell have the same cover set), so the hyperedge $J_\alpha$ lies in $j$'s component. Hence the rows of $R_{\mathcal K}$ are exactly the large cells meeting $\bigcup_{\mathcal K}A_j$, and $\lVert WR_{\mathcal K}a_{\mathcal K}\rVert^2=\sum_{\alpha\in\mathcal K}\lvert\alpha\rvert\lvert\beta_\alpha(f)\rvert^2\le\lVert f\rVert^2$ (disjoint cells). Correct.
- **Every** coefficient vector $a$ on the high pieces is a representation of some $f\in W$ (namely $f=\sum a_j\omega_j\mathbf 1_{A_j\setminus U}$). This is what makes "bound for every representation of every $f$" equivalent to a statement about the linear map $WR_{\mathcal K}$, and it is used implicitly in Cors 4.2-4.3 (§5.1).
- $\Gamma(\mathcal K)$ is a minimum of a norm over the closed affine space of generalised inverses, so it is attained. The convention $\Gamma=0$ for components without large cells is consistent: then $R_{\mathcal K}$ has no rows, $Q$ is the empty map, $a^p=0$, and $\ker R_{\mathcal K}=\mathbb C^{\mathcal K}$.
- **$\mathrm{Dp}(r)$ is automatic for components with no large cell** (take the unit vectors $e_j$: $H=\omega_j\mathbf 1_{A_j}$ has $v=0$). Then Step 4 puts all their layer points in $Y$, which is 02's point-gadget certificate. Worth saying explicitly.
- The sufficient condition "height $\le2^{r-1}/K$" is right: $\lvert H\rvert\le2^{r-1}$, and $v(z)\le\log_2N(z)=2\log_2\lvert z\rvert$ for $z\in\Z[i]\setminus0$, so $v\le2r-2$.

### 4.2 The four parts
1. Uncovered points: $f=0$. Correct.
2. Large cells: $\sum_\alpha\lvert\alpha\cap\Lambda\rvert^2/\lvert\alpha\rvert\le(\max_\alpha\lvert\alpha\cap\Lambda\rvert)\sum_\alpha\lvert\alpha\cap\Lambda\rvert/S\le N^2/S\le MD_k(T)$. Correct (crude, fine).
3. $Y=Y^{(r)}_k(U)\subseteq\Lambda\setminus U$; Cauchy–Schwarz and 02 Lemma 5.1. Correct.
4. The rest, below.

### 4.3 Hard point 1: the use of 02 Lemma 5.2 when $\dim\ker R_{\mathcal K}>1$. Correct
Fix a spanning set $\{g^{(i)}\}\subseteq\Z[i]^{\mathcal K}$ as in $\mathrm{Dp}(r)$, chosen once per component (independent of $f$). For each web $H=H_{g^{(i)}}$:
- $H$ vanishes on every large cell of $\mathcal K$ (value $\omega_{j_0}(R_{\mathcal K}g)_\alpha=0$), on every large cell of other components (no piece of $\mathcal K$ covers it), and off $\bigcup_{\mathcal K}A_j$. So $E=\mathrm{supp}H\setminus U$ lies in the union $Z$ of small cells, $\lvert E\rvert<(4M)^KS$.
- $\hat H\in(1+i)^{T+1}\Z[i]$: 41 Lemma 4.4 is stated for $\Z[i]$-combinations of $\mu_4$ Clifford phases on flats of dimension $\ge m$. Correct with $m=T+1$.
- 02 Lemma 5.2 with $m=T+1$, $a=\lceil\log_2\lvert E\rvert\rceil\le\lceil\log_2((4M)^KS)\rceil$: its hypothesis $m\ge2k+2a+2r$ is exactly 03's $T$ condition.
- Output: every $y\in E\cap\Lambda$ with $v(H(y))\le2r-1$ lies in $Y^{(r)}_k(U)$, **a set that depends on $U$ only**. So the number of webs, the dimension of the kernel and the number of components never enter the cost. This is the point of 02 (06 §4.3), and it carries over verbatim.

The dichotomy at $y\in(\Lambda\setminus(U\cup Y))$ in a small cell is then: either some spanning web of some component through $y$ is nonzero at $y$ (impossible: $\mathrm{Dp}(r)$ bounds its valuation, so $y\in Y$), or all spanning webs of all components through $y$ vanish at $y$. **The coefficients $\lambda_i$ of $a^0$ are never bounded and need not be**: the kernel part contributes $\sum_i\lambda_iH_{g^{(i)}}(y)=0$ at silent points whatever the $\lambda_i$. So a higher-dimensional kernel is harmless, exactly as 06 §5.3 anticipated; only the size of $a^p$ matters.

### 4.4 Hard point 2: the silent-point step and the factor $K$. Correct
- Fix one representation $a$ of $f$. For each component $\mathcal K$ (separately) $a_{\mathcal K}=a^0+a^p$, $a^p=QWR_{\mathcal K}a_{\mathcal K}$, $WR_{\mathcal K}a^0=WR-WRQWR$ applied to $a_{\mathcal K}$ $=0$. And $\lvert a^p_j\rvert\le\lVert Q\rVert_{2\to\infty}\lVert WR_{\mathcal K}a_{\mathcal K}\rVert\le\Gamma(\mathcal K)\lVert f\rVert$.
- $f(y)=\sum_{j\ni y}a_j\omega_j(y)$, grouped by components. At a silent $y$: $f(y)=\sum_{j\ni y}a^p_j\omega_j(y)$. Since $y\notin U$, at most $K$ high pieces cover $y$ (possibly from different components; each uses its own $Q$). So $\lvert f(y)\rvert\le K\max_{\mathcal K}\Gamma(\mathcal K)\lVert f\rVert$. Correct.
- Summing over $\le N$ layer points gives the fourth term. (One could sum only over layer points in small cells outside $Y$; see Thm 08.1.)
- Assembly: $\sqrt{N\mathrm{cap}}\le\sqrt{M_UD_k(T)}+2\sqrt{MD_k(T)}+\sqrt{\lvert Y\rvert}$, and $4(3M'D_k(T)+M'\sum_{i<r}D_{k+i}(T))\le4(3+r)M'D_{k+r-1}(T)\le16rM'D_{k+r-1}(T)$. Correct.

### 4.5 Role of the leakage, and a sharper form
$\Gamma$ enters only through $\max_j\lvert a^p_j\rvert$, where $a^p$ is **some** vector with $a_{\mathcal K}-a^p\in\ker R_{\mathcal K}$. Linearity of $a\mapsto a^p$ is never used. So 03's Remark "$\Gamma$ is the exact quantity" is slightly overstated: the exact quantity is the nonlinear leakage below, which is $\le\Gamma$ (equal when $\ker R_{\mathcal K}=0$).

**Definition 08.0.** $\gamma^\ast(\mathcal K)=\max\{\mathrm{dist}_{\ell^\infty}(a,\ker R_{\mathcal K}):\ a\in\mathbb C^{\mathcal K},\ \lVert WR_{\mathcal K}a\rVert\le1\}$.

It is finite: both $\mathrm{dist}_{\ell^\infty}(\cdot,\ker R)$ and $a\mapsto\lVert WRa\rVert$ are norms on $\mathbb C^{\mathcal K}/\ker R$ ($\ker WR=\ker R$). $\gamma^\ast\le\Gamma$ since $a-QWRa\in\ker R$. If $\ker R=0$, both equal the largest row norm of $(WR)^+$.

**Theorem 08.1 (capture form of Thm 4.1; flat-cost $U$, nonlinear leakage, actual small-cell mass). Proved.** Let $V$ be spanned by $M$ stabilizer states; fix $T$, $S\ge1$, $r\ge1$ and $U\supseteq$ (all supports of dimension $\le T$), $U\subseteq\bigcup_uF_u$ with flats of any dimensions $t_u$. Suppose every point of $U^c$ lies in $\le K$ high supports. Let $Z$ be the union of the small cells (size $<S$) off $U$, and suppose $T+1\ge2k+2\lceil\log_2\lvert Z\rvert\rceil+2r$ and $\mathrm{Dp}(r)$ holds for every component. Then
$$\sqrt{N\,\mathrm{cap}(V;D^n_k)}\ \le\ \sqrt{\textstyle\sum_u\lvert F_u\cap\Lambda\rvert}\ +\ \frac N{\sqrt S}\ +\ \sqrt{\textstyle\sum_u\sum_{i<r}D_{k+i}(t_u)}\ +\ K\,\gamma^\ast_{\max}\,\lvert\Lambda\cap Z\rvert,$$
with $\gamma^\ast_{\max}=\max_{\mathcal K}\gamma^\ast(\mathcal K)$ over components meeting $\Lambda\cap Z$.

*Proof.* Frame (0.1) with $\lvert\Lambda\cap U\rvert\le\sum_u\lvert F_u\cap\Lambda\rvert$. Parts 1-3 of 03's proof as in §4.2, with Lemma 5.1's cover bound for $\lvert Y\rvert$. Part 4: $y\in(\Lambda\cap Z)\setminus Y$. For each component choose $a^0\in\ker R_{\mathcal K}$ with $\lVert a_{\mathcal K}-a^0\rVert_\infty\le\gamma^\ast\lVert WR_{\mathcal K}a_{\mathcal K}\rVert\le\gamma^\ast\lVert f\rVert$ (a minimiser exists; it may depend nonlinearly on $a$, which is harmless since $f$ is fixed). §4.3 applies verbatim: $\lvert E\rvert\le\lvert Z\rvert$, so every spanning web vanishes at $y$, and $\lvert f(y)\rvert\le K\gamma^\ast\lVert f\rVert$. Sum over $\Lambda\cap Z$. $\square$

*Remarks.* (i) Thm 4.1 is the special case $\lvert Z\rvert\le(4M)^KS$ (Lemma 1.1), $\gamma^\ast\le\Gamma$, $\lvert\Lambda\cap Z\rvert\le N$. So $K$ enters the $T$ condition only through the **actual** small-cell mass; the $(4M)^K$ is a worst case. (ii) Only layer points in small cells need $\mathrm{Dp}(r)$; the hypothesis can be restricted to $x\in\Lambda\cap Z$. (iii) The exact residual of the method (the precise form of Question 4.6) is: components meeting $\Lambda\cap Z\setminus Y$ with $\gamma^\ast>\sqrt{MD_k(T)}/(K\lvert\Lambda\cap Z\rvert)$, or with a spanning set violating $\mathrm{Dp}(r)$ at such points.

## 5. Corollaries 4.2-4.5 and Lemma 4.3a

### 5.1 Cor 4.2 ($K=2$). Correct, one clarification
- **Components.** 03's hypergraph has an edge for every large cell, so rigid pairs are edges too; 41's components use agreeing edges only. A 03-component is a union of 41-components glued by rigid pairs. Every 41-component touching a rigid pair is rooted (41's definition, 46 §4.2). So a 03-component is either entirely rooted, or a single unrooted 41-component. Good.
- **Rooted components.** 41 Lemma 4.2 is stated with $B(f)$ over all large cells. Every cell its proof uses (large private cells, rigid levels, agreeing levels, holonomy cycles) has $J_\alpha\subseteq\mathcal K$ in 03's hypergraph, so the bound holds with $B_{\mathcal K}=\lVert WR_{\mathcal K}a_{\mathcal K}\rVert$. This is the clarification: without it $\Gamma(\mathcal K)$ would not be bounded. Then, by §4.1 (every $a$ is a representation), $\ker R_{\mathcal K}=0$ and the Moore–Penrose inverse has row norms $\le(2M+2)/\sqrt S$.
- **Unrooted components.** Kernel $=\mathrm{span}(g)$, $g\in\mu_4^{\mathcal K}$, $g_{j_0}=1$ (41's normalisation). The map $WRa\mapsto a-a_{j_0}g$ is well defined on the image precisely because $g_{j_0}=1$ ($a\mapsto a+\lambda g$ changes $a-a_{j_0}g$ by $\lambda(1-g_{j_0})g=0$). Extended by $0$ on the orthogonal complement it is a generalised inverse, with row norms $\le M/\sqrt S$ by 41 Lemma 4.3.1 (whose path bound uses only agreeing levels in $\mathcal K$). $\mathrm{Dp}(2)$: $\lvert H\rvert\in\{1,\sqrt2,2\}$ or $0$ off $U$, $v\le2\le3$.
- Parameters: $\Gamma\le(2M+2)/\sqrt S\le\sqrt{MD_k(T)}/(2N)$ iff $S\ge4(2M+2)^2N^2/(MD_k(T))$. Bound $N/(16\cdot2\cdot D_{k+1}(T))$. Correct; constant $32$ vs 02's $30$.

### 5.2 Cor 4.3 (scale-rooted). Correct
- By §4.1, "every representation obeys $\lvert a_j\rvert\le A_j\lVert WR_{\mathcal K}a\rVert$" applied to $a\in\ker R_{\mathcal K}$ gives $a=0$: trivial kernel. The rooting sequence of a piece of $\mathcal K$ uses only cells with $J_\alpha\subseteq\mathcal K$, so $B\le\lVert WR_{\mathcal K}a_{\mathcal K}\rVert$. Then $\Gamma=$ largest row norm of $(WR)^+$ $\le\max_jA_j\le2^{-\eta T}$.
- $2^{-\eta T}\le1/(KN)$ iff $T\ge\eta^{-1}\log_2(KN)$. $S=N^2\ge N^2/(MD_k(T))$. $r=1$, $\mathrm{Dp}(1)$ vacuous. Correct.
- **Exponent arithmetic at $k=5$.** Suppose $M\le n^{2+\epsilon}$. Then $T=2K\log_2(4M)+O(\log n)+\eta^{-1}\log_2(KN)\le(4+2\epsilon)K\log_2n+O(\eta^{-1}\log n)$. With $K\le n^{3/5-\epsilon'}$: $T\le n^{3/5-\epsilon'}\log^{O(1)}n$ and $D_5(T)\le T^5$, so $M'\ge(1-\delta^2)N/(16T^5)\ge c(1-\delta^2)n^{2+5\epsilon'}/\log^{O(1)}n$, contradicting $M'\le n^{2+\epsilon}$ for $\epsilon<5\epsilon'$ (with $M_U\le M$, $U$ = low supports). So superquadratic for $K\le n^{3/5-\epsilon'}$: **correct**. For $K=O(1)$: $T=O(\log n)$, $M=\Omega((1-\delta^2)n^5/\log^5n)$. Correct.
- Caveat on the class: "high", "large", the rooting and $e_0$ are all relative to $T,S$, which depend on $M$ and $K$. The class must be read as "for the $T,S$ prescribed by $M,K$". This is standard (02 Thm 5.3 is the same) and not a gap.

### 5.3 Lemma 4.3a. Correct
1. Cauchy–Binet: $\prod_{i\le\rho}\sigma_i^2=e_\rho(R^\ast R)=\sum_{\lvert I\rvert=\lvert J\rvert=\rho}\lvert\det R_{J,I}\rvert^2\ge1$ (a nonzero minor lies in $\Z[i]$). $\sigma_i\le\lVert R\rVert_2\le\sqrt{\lVert R\rVert_1\lVert R\rVert_\infty}\le\sqrt{cK}$. So $\sigma_\rho\ge(Kc)^{-(\rho-1)/2}$. Correct.
2. Pivot block $B=R_{I,P}$ invertible; for each non-pivot column $l$, $g_l=\det B$, $g_P=-\mathrm{adj}(B)R_{I,l}$: $R_Ig=0$, and $\ker R=\ker R_I$. By Cramer each entry of $g_P$ is $\pm$ a $\rho\times\rho$ minor of $R_I$ (replace one column of $B$ by $R_{I,l}$). Rows of a minor have $\le K$ unit entries, so Hadamard gives $\le K^{\rho/2}$. The $\mathrm{cols}-\rho$ vectors are independent (support pattern on non-pivots) and span. Correct.

### 5.4 Cor 4.4. Correct after a cosmetic fix
- Rank $=\lvert\mathcal K\rvert\le s$ (trivial kernel); column counts $c\le(4M)^{K-1}$ (Lemma 1.1); $\ker WR=\ker R$ and $\sigma^+(WR)\ge\sqrt S\sigma^+(R)$ (for $a\perp\ker$, $\lVert WRa\rVert\ge\sqrt S\lVert Ra\rVert$). With $Q=(WR)^+$: $\lVert Q\rVert_{2\to\infty}\le1/\sigma^+(WR)\le(K(4M)^{K-1})^{(s-1)/2}/\sqrt S\le(4M)^{Ks/2}/\sqrt S=1/(KN)$ (using $K\le4M$). Correct.
- $T$ condition: $2k+2\lceil K\log_2(4M)+\log_2S\rceil+2\le2k+2K\log_2(4M)+2\log_2S+4$. Correct.
- **Fix.** At $T=n^\tau$ the requirement is $T\ge2k+4+4\log_2(KN)+2(s+1)K\log_2(4M)$. With 03's $s\le n^\tau/(3K\log_2(4M))$ this can be $\approx\frac43n^\tau$ (take $s=1$ and $K\log_2 4M=n^\tau/3$). Use $s\le n^\tau/(5K\log_2(4M))$ (then $2(s+1)K\log_2 4M\le\frac45n^\tau$) or take $T=2n^\tau$. The exponent is unaffected: $M'\ge c(1-\delta^2)N/T^5=c'(1-\delta^2)n^{5-5\tau}$, superquadratic iff $\tau<3/5$; at $k=3$, $3-3\tau>2$ iff $\tau<1/3$. Correct.
- Note: "arbitrary conditioning" is meaningful because Lemma 4.3a makes conditioning automatic for small components. The price is that $S=2^{\Theta(sK\log M)}$ is huge, so "large cell" is a strong requirement and components are computed at that scale.

### 5.5 Cor 4.5. Correct; cosmetic fix to the $k=5$ range
- $\lvert H_g(x)\rvert\le K\cdot K^{\rho/2}$, $v\le2\log_2\lvert H\rvert\le(\rho+2)\log_2K\le2r-1$ with $r=\lceil((\rho+2)\log_2K+1)/2\rceil$. $\Gamma\le1/(\sqrt S\sigma^+(R))\le(4M)^{K\rho/2}/\sqrt S=1/(KN)$. $T$ condition with $+2r$. Correct.
- **Range at $k=5$.** $M'\ge(1-\delta^2)N/(16rD_{4+r}(T))$ with $T\asymp\rho K\log n$. Superquadratic iff $(4+r)\log_2T+\log_2r\le(3-\epsilon)\log_2n$, i.e. $\rho\log K\cdot\log(\rho K\log n)\lesssim\log n$. For $K,\rho\le\mathrm{polylog}\,n$ this is 03's "$\rho\log K\lesssim\log n/\log\log n$". For $K=n^\delta$ it needs $\rho\delta^2\log n=O(1)$, so the corollary is really a $K\le2^{O(\sqrt{\log n})}$ statement. §0's "$n^5/(CK\rho\log n)^{5+O(\rho\log K)}$" is right.

## 6. Remark 4.7 (free low-weight shell). Correct in flat-cost form; one misuse to avoid

The shell $\Sigma=\{\lvert x\rvert\le k-1\}$ is covered by the $\binom n{k-1}$ coordinate flats $\{x:\mathrm{supp}\,x\subseteq S\}$, $\lvert S\rvert=k-1$, of dimension $k-1$. I checked each hypothesis of Thm 4.1 / Thm 08.1 against $U'=U\cup\Sigma$.
1. **"$U$ contains every support of dimension $\le T$".** Unaffected: $U'\supseteq U$. The frame (0.1) only needs $U'\supseteq$ low supports.
2. **"$U$ covered by $M_U$ flats of dimension $\le T$".** Holds ($k-1\le T$), but with $M_{U'}=M_U+\binom n{k-1}$. **This is the one bad interaction:** in the form $M'=\max(M,M_U)\ge(1-\delta^2)N/(16rD_{k+r-1}(T))$ the conclusion becomes vacuous, since $\binom n4\approx n^4/24\gg n^{2+\epsilon}$ at $k=5$. Remark 4.7 itself is stated in flat-cost form and is right; but every application of Cors 4.3-4.5 to a family that needs the shell (§5 of 03: doubled subcubes, random blocks) must use the flat-cost bound below, not $M'$. 03's §5 does not say this explicitly.
3. **Layer mass of $U'$.** $\Sigma\cap\Lambda=\emptyset$, so $\lvert\Lambda\cap U'\rvert=\lvert\Lambda\cap U\rvert$. (Using $D_k(k-1)=2^{k-1}$ per shell flat would cost $2^{k-1}\binom n{k-1}$; the exact count $0$ is what the frame needs.)
4. **Closure bound.** 02 Lemma 5.1 accepts any cover: the shell adds $\binom n{k-1}\sum_{i<r}D_{k+i}(k-1)=r2^{k-1}\binom n{k-1}$.
5. **Lemma 5.2 hypotheses.** $E=\mathrm{supp}H\setminus U'$ only shrinks; the divisibility input (41 Lemma 4.4) is about $H$ on all of $\F_2^n$ and does not see $U$. Monotone in the right direction.
6. **Cells, $\Gamma$, $\mathrm{Dp}$.** Cells are recomputed off $U'$; they only lose shell points, at most $\lvert A_j\cap\Sigma\rvert\le D_{k-1}(m_j)$ per piece. There is no monotonicity claim to check: the hypotheses are simply verified with $U'$. In every application of 03 §5 the cells used for rooting have size $\approx2^{m_j-1}$ and are unaffected. (In principle a cell of size just above $S$ could drop below $S$; then it is small, and it is counted in $Z$ of Thm 08.1. Nothing breaks.)
7. **Multiplicity.** Now required only on $U'^c$, i.e. at weight $\ge k$ (and off $U$). This is the gain.

**Remark 08.3 (shell cost, explicit). Proved.** Under the hypotheses of Thm 4.1 with $U'=U\cup\Sigma$ ($U$ covered by $M_U$ flats of dimension $\le T$),
$$(1-\delta^2)N\ \le\ N\,\mathrm{cap}\ \le\ 16\,r\,\max(M,M_U)\,D_{k+r-1}(T)\ +\ 4r\,2^{k-1}\binom n{k-1}.$$
*Proof.* 03's assembly with $\lvert\Lambda\cap U'\rvert\le M_UD_k(T)$ and $\lvert Y\rvert\le M_U\sum_{i<r}D_{k+i}(T)+r2^{k-1}\binom n{k-1}$, and $(\sum_1^4x_i)^2\le4\sum x_i^2$. $\square$

At $k=5$ the shell term is $64r\binom n4\approx\frac{8}{3}rn^4$, versus $N\approx n^5/120$: it is at most $(1-\delta^2)N/2$ as long as $r\le(1-\delta^2)n/640$. For $r=O(\log n)$ and $\delta\le1/2$ this is automatic; at the round's goal $\delta=n^{-O(1)}$ it is automatic. So the shell is free at $k=5$ in exactly the sense 03 claims ($O(rn^{k-1})=o(N/\mathrm{polylog})$ needs $r=o(n/\mathrm{polylog})$).

Could one take a larger shell $\{\lvert x\rvert\le w\}$, $w\ge k$? It contains layer points ($w\ge k$), so $\lvert\Lambda\cap U'\rvert=N$: useless. And multiplicity at weight exactly $k$ cannot be escaped this way. Remark 4.7 is the maximal free enlargement of this kind.

## 7. Theorem 6.1 (anatomy). Correct

- $U=(\text{low supports})\cup\Sigma\cup\bigcup\mathcal T_{K+1}$: a point of $U^c$ in $\ge K+1$ high supports lies in some $(K+1)$-fold intersection, so the family is $K$-bounded off $U$. The flats of $\mathcal T_{K+1}$ can have any dimension up to $n$; by Remark 4.7 / Thm 08.1 the dimensions of $U$'s flats only enter the cost. Correct.
- Assembly: $N(1-\delta^2)\le4\big(\lvert\Lambda\cap U\rvert+2MD_k(T)+\lvert Y\rvert\big)$ with $\lvert\Lambda\cap U\rvert\le MD_k(T)+\sum_FD_k(\dim F)$ and $\lvert Y\rvert\le M\sum_{i<r}D_{k+i}(T)+r2^{k-1}\binom n{k-1}+\sum_F\sum_{i<r}D_{k+i}(\dim F)$. Since $D_k\le\sum_{i<r}D_{k+i}$, $\sum_F\sum_{i<r}D_{k+i}(\dim F)\ge(1-\delta^2)N/8-C_krMD_{k+r-1}(T)-O_k(rn^{k-1})$. Correct.
- **$K=2$ is unconditional:** with $U$ as above every family is $2$-bounded off $U$, and Cor 4.2 needs no further hypothesis (41 Lemmas 4.2-4.3 hold for any $U\supseteq$ low supports, 06 §4.3). So **every** approximant at $k=5$ with $M\le n^{2+\epsilon}$ has $\sum_{F\in\mathcal T_3}(D_5+D_6)(\dim F)\ge(1-\delta^2)N/9$ for $n$ large (when $1-\delta^2\ge n^{-1+\epsilon''}$, so that $M D_6(T)$ and $n^4$ are $o((1-\delta^2)N)$). This is a true statement about all approximants, but it is a necessary condition.
- 03's three caveats are right: it is not a pointwise multiplicity statement; $\mathcal H_0$-padding satisfies it at cost $n$ pieces ($\binom n3$ triple intersections of dimension $n-3$, each costing $D_6(n-3)\ge N$); and $M^3\gg N$ allows richness by counting alone. **Not a reduction.**

## 8. The §5 adversary checks

### 8.1 Item by item
- **Padding. Correct.** $\{x_i=0\}$: a weight-$w$ point lies in $n-w$ of them. $\{x_i=1\}$: in $w$ of them, so layer multiplicity rises by exactly $5$ at $k=5$, and the cover set of $x$ contains $\mathrm{supp}\,x$, so all cells are singletons (43 Prop 2.1). A layer-multiplicity-$(K_0+5)$ class is therefore not immune, and a class with multiplicity bounded on all of $U^c$ is (padding expels it: all points of weight in $[K+1,n]$ get multiplicity $>K$, and covering $\Lambda_w$, $w\approx n/2$, by $o(2^{n-T})$ flats of dimension $\le T$ is impossible). Right that 43 Cor 3.3 does not apply to Thm 4.1: its hypothesis is not monotone.
- **Random doubled subcubes, $m=n^{1/2-\epsilon}$. Correct.** Covering $\Lambda_5$ needs $M_0\approx n^{5/2+5\epsilon}\log n$; at $M\le n^{2+\epsilon}$ they cover $Mm^5\le n^{4.5-4\epsilon}=o(N)$ layer points. But the argument does not cover larger $m$; see 8.2.
- **01's doubled half-cubes. Correct.** Multiplicity $\le2M=O(\log n)$ everywhere; $Q_i\setminus\bigcup_{j\ne i}Q_j$ has size $2^{n/2}-O(M2^{n/4+o(n)})$, two ratio levels: rigid roots, co-density $\le2$. Cor 4.3 with $K=O(\log n)$, $T=O(\log n\log\log n)$.
- **Random blocks / Miquelian at $k=5$. Plausible (not re-derived in detail).** The mechanism described (private large cell for each shield, then a pair step from $h_S$ into the smaller $g_S$, weight $2^{-1}\le1$) is non-expanding, so Cor 4.3 applies if the stated cell sizes hold. I did not re-check the random-block construction's multiplicity at weight $\ge5$.
- **Kerdock clusters. Correct.** $\mu\le K$ phases on a $d$-flat, isolated: cells are the nonempty joint level sets of $\mu-1$ ratios, each $\ge2^{d-3(\mu-1)}$ (40 Lemma 3.1), all large once $d\ge3\mu+\log_2S$; rank $\le\mu$; Cor 4.5 with $\rho=\mu$.
- **$E(6)$ gadget. Correct**, with one addition. As 03 says, if the gadget is low it is paid by coverage. If it is made high by tensoring with a free flat, its pieces form a component of rank $\le7^t$, and Cor 4.5 applies whenever $7^t\le K$ and $7^t\log K\log T\lesssim\log n$ (e.g. $t\le c\log\log n$). The depth-$6t$ web is then paid by $r\approx3t$, which is within Cor 4.5's $r=\lceil((\rho+2)\log_2K+1)/2\rceil$.
- **$\Z_4$ ladder. Correct.** $2m\le K$, $U=\emptyset$, all cells large for $n\ge6m+\log_2S$ (40 Lemma 3.1). Then $\ker R=0$ because (see the next item) all cells large and the pieces are independent ($\lambda_{\min}=2^{-m}>0$). Cor 4.4 with $s=2m$.
- **Haar / double Haar chains. Correct after a clarification.** 03 sends them to Cor 4.4 without checking the trivial-kernel hypothesis. It holds, by the following one-liner. *If every cell off $U$ meeting $\bigcup_{\mathcal K}A_j$ is large, then $\ker R_{\mathcal K}=\{a:\sum_{j\in\mathcal K}a_j\omega_j\mathbf 1_{A_j\setminus U}=0\}$* (a function constant-times-phase on each cell vanishes iff every $\beta_\alpha$ vanishes). For Haar chains with $U=\emptyset$ and all pieces high, every shell is large and the pieces are linearly independent, so the kernel is trivial. (Alternatively Cor 4.5 with $\rho\le L$.)
- **Doubling chain. Correct** (§3).

### 8.2 Check 08.4: doubled subcubes at $m=n^{3/5+\epsilon'}$ (new test; Proved)
At $k=5$ take 41 Prop 2.1's construction with $m=n^{3/5+\epsilon'}$ ($0<\epsilon'<1/10$) and $M_0=\lceil Cn^5\log n/m^5\rceil=\Theta(n^{2-5\epsilon'}\log n)$. This **is** in the $M\le n^2$ budget and covers $(1-o(1))N$ layer points, so 03's "not an adversary at $k=5$" does not dispose of it. It is still closed by Cor 4.3 plus Remark 4.7:
- *Multiplicity.* At a weight-$w$ point ($w\ge5$) it is $2\,\mathrm{Bin}(M_0,\approx(m/n)^w)$, mean $\le2C\log n$ and decreasing in $w$ by a factor $n^{-(2/5-\epsilon')}$ per unit of weight. Chernoff and a union bound over the $\binom nw$ points of each weight give $K=O(\log n)$ at all points of weight $\ge5$, w.h.p. At weight $\le4$ the multiplicity is polynomially large, so **the shell $\Sigma$ is needed** here.
- *Rigid roots.* W.h.p. $\lvert S_i\cap S_{i'}\rvert\le2m^2/n=2n^{1/5+2\epsilon'}$ for all pairs, so $\lvert Q_i\cap\bigcup_{i'\ne i}Q_{i'}\rvert\le M_02^{2n^{1/5+2\epsilon'}}$ and $\lvert Q_i\cap\Sigma\rvert\le m^4$, both $\ll2^{m-3}$. The two levels of $(-1)^{x_{a_i}}$ on the rest of $Q_i$ are cells with cover set $\{g_i,g'_i\}$, each of size $\ge2^{m-2}$ (co-density $\le2$). Lemma 2.1(b): $\lvert a\rvert\le4\cdot2^{-m/2}\lVert f\rVert\le2^{-m/4}\lVert f\rVert$.
- *Parameters.* $\eta=1/4$, $S=N^2\le2^{m-2}$, $T=O(K\log M+\log n)=O(\log^2n)<m$.
- *Conclusion* (Remark 08.3, no low pieces): $N\mathrm{cap}\le16MD_5(T)+64\binom n4$, i.e. $\mathrm{cap}=O(1/n)$. Consistent with the true capture $2^{-\Omega(m)}$ (private mass after re-basing, as in 41 Prop 2.1). Note that the shell term puts a floor $O(r/n)$ on capture bounds from this route; that is harmless for $\delta$-approximants.

## 9. Strongest correct statements; transfer

**Corollary 08.2 (mixed classes). Proved.** Fix $K,M,r,S,T$ with $S\ge N^2/(MD_k(T))$ and $T+1\ge2k+2\lceil\log_2((4M)^KS)\rceil+2r$, and let the family be $K$-bounded off $U$ ($U$ as in Thm 4.1, or with the shell as in Remark 08.3). Suppose **each** component satisfies **one** of:
1. no large cell;
2. scale-rooted (Cor 4.3) with $A_j\le2^{-\eta m_j}$ and $T\ge\eta^{-1}\log_2(KN)$;
3. trivial kernel and $\lvert\mathcal K\rvert\le s$, with $\log_2S\ge2\log_2(KN)+sK\log_2(4M)$;
4. rank $\le\rho$, with $\log_2S\ge2\log_2(KN)+\rho K\log_2(4M)$ and $2r\ge(\rho+2)\log_2K+1$;
5. $K=2$-type: every point of $\bigcup_{\mathcal K}A_j\setminus U$ lies in $\le2$ high supports (then 41 Lemmas 4.2-4.3 apply to $\mathcal K$ as in §5.1), with $S\ge4(2M+2)^2N^2/(MD_k(T))$ and $r\ge2$.

Then Thm 4.1's conclusion holds (with Remark 08.3's extra term if the shell is used).
*Proof.* Thm 4.1's hypotheses on $\Gamma$ and $\mathrm{Dp}(r)$ are per component, and $r$ enters only through the global $T$ condition and $\lvert Y\rvert$. Case 1: §4.1 ($\Gamma=0$, unit vectors). Cases 2-4: the proofs of Cors 4.3-4.5 give $\Gamma\le1/(KN)$ and $\mathrm{Dp}(r)$ component by component. Case 5: §5.1; the 41 lemmas only use large cells inside $\mathcal K$ and multiplicity $\le2$ on $\mathcal K$'s pieces. $\square$

**The strongest class statements certified from route 03** (all Proved, Correct after the fixes above):
- **Thm 08.1** (umbrella): $\sqrt{N\mathrm{cap}}\le\sqrt{\lvert\Lambda\cap U\rvert}+N/\sqrt S+\sqrt{\sum_u\sum_{i<r}D_{k+i}(t_u)}+K\gamma^\ast_{\max}\lvert\Lambda\cap Z\rvert$ under $\mathrm{Dp}(r)$ and $T+1\ge2k+2\lceil\log_2\lvert Z\rvert\rceil+2r$.
- **At $k=5$, superquadratic classes** (each with multiplicity counted only at weight $\ge5$ off the low supports, via Remark 08.3):
  - scale-rooted, $K\le n^{3/5-\epsilon}$: $M\ge n^{2+5\epsilon-o(1)}$; $K=O(1)$: $n^5/\log^5n$ (Cor 4.3);
  - trivial-kernel components of size $\le n^\tau/(5K\log_2 4M)$: $n^{5-5\tau}$, $\tau<3/5$ (Cor 4.4, fixed);
  - rank-$\rho$ components: $n^5/\mathrm{polylog}$ for $K,\rho=O(1)$; superquadratic while $\rho\log K\log(\rho K\log n)\lesssim\log n$ (Cor 4.5, fixed);
  - any mixture (Cor 08.2); and $K=2$ (02 Thm 5.3 / 06 Cor 06.1).
- **For all approximants:** only Thm 6.1 (rich triple intersections), a necessary condition that padding satisfies.

**Transfer: none.**
- Every class above requires multiplicity $\le K$ off a set $U$ whose flat cost is $o(N)$. Adding the $n$ pieces $\{x_i=0\}$ (or $\{x_i=1\}$) to any family puts all points of weight in $[k,n-K-1]$ (resp. $[K+1,n]$) into $>K$ high supports. Any $U$ absorbing them contains $\Lambda$ (resp. $\Lambda_w$ for all $w\ge K+1$), so $\lvert\Lambda\cap U\rvert=N$ (resp. $U$ costs $\gg N$). So padding expels every family from every class, while being a $\delta$-approximant is monotone under adding pieces. By 43 Cor 3.3 no argument of this shape reaches all approximants.
- Thm 6.1 is valid for all approximants but is satisfied by padding at cost $n$, so it gives no lower bound.
- Hence nothing here gives $\chi_\delta(D^n_5)$ for all approximants, and nothing transfers to $\ket T^{\otimes m}$. 03 says this itself (§0.7, Hand-back), correctly.

## Hand-back

**Verdicts on route 03.** No Wrong items and no Gaps. Everything was re-derived independently.
- **Correct:** Lemma 1.1; Remark 1.2; Def 2.0, Lemma 2.1, (2.1), Cor 2.2 and its special cases; §3.0; **Prop 3.1** (cells, ratios, dimensions, the vector $(-2)^{L-t}\varepsilon$, and $\hat A_t\le\sqrt2(L-t+1)$ all checked); **Thm 4.1**; Cor 4.2; **Cor 4.3**; **Lemma 4.3a**; Cor 4.5's main bound; Remark 4.7 (in its flat-cost form); **Thm 6.1**; the §5 checks.
- **Thm 4.1, the hard points:**
  - The silent-point step with the factor $K$ is right: off $U$ at most $K$ high pieces cover $y$. Each piece's $a^p$ comes from its own component's generalised inverse. The kernel part contributes exactly $0$ at silent points, whatever its coefficients.
  - The use of 02 Lemma 5.2 when $\dim\ker>1$ is right. The certificate is applied to each spanning web separately, and it lands in the single set $Y^{(r)}_k(U)$, which depends only on $U$. So kernel dimension and the number of webs never enter the cost.
  - $\Gamma$ is attained, and $\Gamma=0$ for components with no large cell is consistent ($\mathrm{Dp}$ is then automatic through unit vectors).
- **Fixes (cosmetic):**
  1. Cor 4.4: $s\le n^\tau/(3K\log_24M)$ can force $T\approx\frac43n^\tau$. Use $s\le n^\tau/(5K\log_24M)$ or $T=2n^\tau$. The exponent $n^{5-5\tau}$ and $\tau<3/5$ are unchanged.
  2. Cor 4.5's $k=5$ range: the right condition is $\rho\log K\cdot\log(\rho K\log n)\lesssim\log n$. This is 03's wording only for $K,\rho\le\mathrm{polylog}$.
  3. The Remark "$\Gamma$ is the exact quantity" is overstated: the nonlinear leakage $\gamma^\ast\le\Gamma$ suffices (Thm 08.1).
  4. Cor 4.2: the rooting constant must be measured by the component's own large cells. This is automatic in 03's hypergraph, but should be said.
  5. §5: Haar chains need the trivial-kernel check. It holds because all cells are large and the pieces are independent (§8.1 one-liner), or use Cor 4.5.
  6. §5: "random subcubes are not an adversary at $k=5$" only covers $m=n^{1/2-\epsilon}$ (see Check 08.4).
- **Remark 4.7 interaction (the question asked).** It is harmless for the hypotheses:
  - "$U$ contains every support of dimension $\le T$" is untouched;
  - the closure bounds accept any cover;
  - Lemma 5.2's support condition only improves;
  - cells are recomputed, and nothing needs monotonicity.
  
  The one misuse to avoid: combined with the form $M'=\max(M,M_U)$ it is **vacuous**, since $M_U\ge\binom n4\gg n^{2+\epsilon}$. Every application must use the flat-cost form, Remark 08.3: $N\mathrm{cap}\le16r\max(M,M_U)D_{k+r-1}(T)+4r2^{k-1}\binom n{k-1}$. At $k=5$ the shell costs $\approx\frac83rn^4\le(1-\delta^2)N/2$ for $r\le(1-\delta^2)n/640$.
- **Exponent arithmetic at $k=5$: correct.**
  - Cor 4.3 is superquadratic for $K\le n^{3/5-\epsilon'}$ (it gives $n^{2+5\epsilon'-o(1)}$).
  - Cor 4.4 gives $n^{5-5\tau}$, superquadratic iff $\tau<3/5$ (versus $\tau<1/3$ at $k=3$).
  - Cor 4.5 gives $n^5/\mathrm{polylog}$ at bounded $K,\rho$.

**New (Proved here).**
- **Thm 08.1:** the capture form of Thm 4.1.
  - $U$ is in flat-cost form (any dimensions).
  - $\Gamma$ is replaced by the nonlinear leakage $\gamma^\ast(\mathcal K)=\max\{\mathrm{dist}_\infty(a,\ker R):\lVert WRa\rVert\le1\}$.
  - $(4M)^KS$ is replaced by the actual small-cell mass $\lvert Z\rvert$, and $N$ by $\lvert\Lambda\cap Z\rvert$ in the silent term.
  - So $K$ enters only through $\lvert Z\rvert$ and the factor $K$ at silent points.
- **Cor 08.2 (mixed classes):** each component may satisfy a different certificate: no large cell, scale-rooted, small trivial-kernel, bounded rank, or locally $K=2$.
- **Remark 08.3:** the explicit shell cost.
- **Check 08.4:** doubled subcubes with $m=n^{3/5+\epsilon'}$ fit in $M\le n^2$ and cover the layer, and they are closed by Cor 4.3 plus the shell ($K=O(\log n)$ at weight $\ge5$, rigid roots at co-density $\le2$, $\mathrm{cap}=O(1/n)$). This is the one family in 03's §5 where the shell is genuinely needed at $k=5$.
- **One-liner (§8.1):** if all cells of a component are large, then $\ker R_{\mathcal K}$ is exactly the space of linear dependencies of the restricted pieces $\mathbf 1_{U^c}\tau_j$.

**Strongest correct statements.**
- Thm 08.1 (umbrella) and Cor 08.2.
- At $k=5$ these give superquadratic, indeed often $n^5/\mathrm{polylog}$, bounds for:
  - $K$-bounded scale-rooted families ($K\le n^{3/5-\epsilon}$);
  - small trivial-kernel components ($n^{5-5\tau}$);
  - bounded-rank components;
  - any mixture of these;
  - $K=2$.
- In every case multiplicity is counted only at weight $\ge5$ off the low supports.
- For all approximants there is only Thm 6.1, a necessary condition (rich triple intersections) that padding satisfies.

**Best exponent at $k=5$.** Classes only: $n^5/\mathrm{polylog}$ for bounded $K$ with scale-rooting or bounded rank, and $n^{5-5\tau}$ for size-$n^\tau$ trivial-kernel components. **No bound for all approximants. Nothing transfers to $T$:** padding by $n$ hyperplanes expels every family from every class, while being an approximant is monotone (43 Cor 3.3).

**Next step.**
- Question 4.6, in the sharpened form of Thm 08.1 Remark (iii):
  - (i) a $K$-bounded ($K=3$) component meeting dense layer points with $\gamma^\ast>2^{-cT}$, i.e. doubling at comparable dimensions over $\gg T$ steps;
  - (ii) a flat realisation of 06 Remark 06.3's deep web with no large cells at its large end.
- A "no doubling at constant dimension" lemma for $K=3$ flat systems is the concrete target. It would bound $\sum_{i\in J'}2^{-(m_i-m_j)/2}$ at triple cells through the sizes of triple intersections.

**Needs from other routes.** None for the verdicts. For (ii): 04's valuation lemma (Gauss sums on $d'$-flats have $v\ge2d'/k$) could give lower bounds on web depth. It needs its own referee first.

