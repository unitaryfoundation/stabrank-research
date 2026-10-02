# Route 03 (round 24): bounded-multiplicity classes at $k=5$

**Status (2026-09-29): DONE; see Hand-back.** $K=2$ is settled by 02 (refereed by 06), so this file does $K\ge3$: Thm 4.1 (leakage + 2-adic closure, any $K$) Proved; new $K\ge3$ classes (Cors 4.3-4.5) Proved; doubling chain (Prop 3.1) Proved; residual = Question 4.6 (doubling at constant dimension, or deep kernels). No bound for all approximants.

Labels: **Proved** (full proof here, or a one-line reduction to a refereed lemma or to a lemma of 02 that I re-derived), **Sketch**, **Conjecture**, **Refuted**, **Remark**, **Question**.

## Notation (as in 41 / 46 / 02)
- $N=\binom nk$, $\Lambda=\Lambda_k$, $D_k(d)=\binom d{\le k}$, $F=\rho_k/N$; specialise to $k=5$ when stated.
- Pieces $\tau_j=2^{-m_j/2}\omega_j\mathbf 1_{A_j}$, $\omega_j$ a $\mu_4$-valued Clifford phase, $m_j=\dim A_j$. For $f=\sum_jc_j\tau_j$ put $a_j=c_j2^{-m_j/2}$ (raw amplitude): $f(x)=\sum_{j\ni x}a_j\omega_j(x)$. A tuple $a$ with this property is a *representation* of $f$.
- High pieces: $m_j>T$. $U$: a union of $M_U$ flats $F_u$ of dimensions $t_u$, containing all low supports (02's convention). $W=\mathbf 1_{U^c}V_{\rm hi}$.
- Frame (0.1) (37 Thm 1.3, 41): $\sqrt{N\,\mathrm{cap}}\le\sqrt{\lvert\Lambda\cap U\rvert}+\sup_{f\in W}\lVert f\rVert_{1,\Lambda\setminus U}/\lVert f\rVert$.
- Cells (41 §0): for $x\in U^c$, cover set $J(x)$ (high pieces through $x$) plus ratio vector. On a cell $\alpha$, every $f\in W$ equals $\beta_\alpha(f)\,\omega_{j_0}\mathbf 1_\alpha$ with $\beta_\alpha=\sum_{j\in J_\alpha}r^\alpha_ja_j$, $r^\alpha_j\in\mu_4$, for every representation; $\sum_\alpha\lvert\alpha\rvert\lvert\beta_\alpha\rvert^2\le\lVert f\rVert^2$.
- **Multiplicity** $\mu(x)=\lvert J(x)\rvert$. The family is **$K$-bounded** if $\mu\le K$ on $U^c$.
- A cell is **large** if $\lvert\alpha\rvert\ge S$, **small** otherwise. $\pi=1+i$, $v$ = $\pi$-adic valuation on $\Z[i]$ ($v(2)=2$).
- $Y^{(r)}_k(U)$: 02 Def 5.0 (the mod-$2^r$ closure of $U$ on the layer).

## 0. Verdict

1. **Where $K\ge3$ breaks (Proved diagnosis, §3).** 41's $K=2$ proof uses two facts: propagation through a large cell adds amplitude bounds along paths (each cell has one unknown partner), and an unrooted component has a one-dimensional kernel spanned by a **unit** web. At $K\ge3$ both fail: a cell with two unknown partners doubles the bound, and kernels can have dimension $>1$ and large heights. Prop 3.1 (Proved) builds a $K=3$ *doubling chain* (all pieces high, no low pieces, multiplicity exactly $\le3$) where 41's fixed-scale rooting constant is $2^L$. It is harmless: its amplitudes are controlled at the pieces' **own scales**.
2. **Main theorem (Proved, Thm 4.1): leakage plus 2-adic closure, any $K$.** For each component $\mathcal K$ of the large-cell system, let $\Gamma(\mathcal K)$ (the *leakage*) be the best $\ell^2\to\ell^\infty$ norm of a generalised inverse of the weighted large-cell matrix. If $\Gamma\le\sqrt{MD_k(T)}/(KN)$ and each kernel is spanned by $\Z[i]$-webs of 2-adic depth $<2r$ at their nonzero points, then every $\delta$-approximant has $\max(M,M_U)\ge(1-\delta^2)N/(16\,r\,D_{k+r-1}(T))$, with $T=O(K\log M+r+\log S)$. This contains 02 Thm 5.3 ($K=2$, $r=2$) and needs **no rooting language**: rooting mechanisms are just certificates for $\Gamma$.
3. **New unconditional classes at $K\ge3$ (Proved, §4):**
   - (a) *scale-rooted families* (Cor 4.3): every high piece reached by a rooting sequence whose amplitude recursion (Lemma 2.1) gives $\lvert a_j\rvert\le2^{-\eta m_j}\lVert f\rVert$; e.g. all *non-expanding* derivations (Cor 2.2). Bound $\tilde\Omega(n^k)$ for $K=O(1)$; at $k=5$ superquadratic for every $K\le n^{3/5-\epsilon}$.
   - (b) *trivial-kernel components of size $\le n^{\tau}/(CK\log n)$ with arbitrary conditioning* (Cor 4.4): $M\ge n^{5-5\tau-o(1)}$ at $k=5$, superquadratic for $\tau<3/5$. Here raw propagation constants up to $2^{n^\tau/8}$ are allowed; this is the $k=5$ slack at work (at $k=3$ the same needs $\tau<1/3$).
   - (c) *bounded-rank components* (Cor 4.5): rank $\rho$, any kernel: $M\ge n^5/(CK\rho\log n)^{5+O(\rho\log K)}$, superquadratic at $k=5$ while $\rho\log K\le c\log n/\log\log n$.
4. **Exact residual at $K\ge3$ (Question 4.6):** components whose large-cell system is ill-conditioned beyond $2^{-\Theta(T)}$ **or** whose kernel is not spanned by webs of bounded 2-adic depth, and which reach dense layer points. Neither kind is known to exist at bounded multiplicity with dense cells.
5. **Adversaries (§5):** padding by $\{x_i=0\}$ raises multiplicity at layer points to $n-5$; padding by $\{x_i=1\}$ raises it by exactly $5$. So global-multiplicity classes are immune, but any class defined by **layer** multiplicity $\le K$ with $K\ge5+K_0$ is not; all theorems here use multiplicity on all of $U^c$. Random doubled cubes, 01's doubled half-cubes, Miquelian/random blocks, Kerdock, $\Z_4$ ladder: consistent (details §5).
6. **Anatomy (Thm 6.1, Proved from 02 Thm 5.3):** an approximant must have *rich triple intersections*: $\sum_{F}\big(D_k+D_{k+1}\big)(\dim F)\ge c(1-\delta^2)N-CMD_{k+1}(T)$, the sum over the flats $A_i\cap A_j\cap A_l$ of high supports. Padding satisfies this, so it is a necessary condition, not a reduction.
7. **Best exponent at $k=5$:** classes only. $\tilde\Omega(n^5)$ for $K$-bounded scale-rooted families and for bounded-rank components; $n^{5-5\tau}$ for trivial-kernel components of size $n^\tau$. Nothing for all approximants.

Inputs incorporated late (coordinator notes): 01 §3.4-3.5 (pair cells are free below $n^{5/2}$; doubled half-cubes), 02 (closure Lemma 2.2, Lemmas 5.1-5.2, Thm 5.3), referee 06 on 02 (all Correct; Cor 06.1, Remarks 06.2-06.3), 04 Lemma 4.1 (Gauss-sum valuations; not used here). Where my results overlap theirs I say so.

## 1. Counting cells at multiplicity $K$

**Lemma 1.1 (cell count; piece non-shattering). Proved.** Let the family be $K$-bounded off $U$, $M\ge2$ high pieces.
1. The number of cells is at most $(4M)^K$; the number of cells inside one piece $A_j$ is at most $(4M)^{K-1}$.
2. If every cell of $A_j$ is small, then $\lvert A_j\setminus U\rvert<(4M)^{K-1}S$. So every high piece with $2^{m_j}\ge\lvert U\rvert+(4M)^{K-1}S$ has a large cell.
3. The union $Z$ of all small cells has $\lvert Z\rvert<(4M)^KS$.

*Proof.* A cell is determined by its cover set $J$ ($1\le\lvert J\rvert\le K$) and its ratio vector ($\le4^{\lvert J\rvert-1}$ values). The number of $J$ is $\le\sum_{i=1}^K\binom Mi\le M^K$; with $j\in J$ fixed, $\le M^{K-1}$. So (1). (2), (3): each small cell has $<S$ points. $\square$

This is referee 46 §P.4 ("no piece shattering at $K=2$") and 06 Remark 06.2 for general $K$. The dependence $(4M)^K$ is what limits $K$: all thresholds below need $T\gtrsim2K\log_2(4M)$.

**Remark 1.2 (counting gives nothing at $K\ge3$; agrees with 01 §3.4(3)).** A dense layer point at top multiplicity lies in a thin lattice flat (41 Cor 1.1); the number of $K$-fold cover sets is up to $M^K$, and $M^3\ge N$ already at $M=n^{5/3}$. So at $K\ge3$ every superquadratic statement must use amplitudes or conditioning, not incidence. At $K=2$ the pair count $M^2D(T_2)$ is $o(N)$ for $M\le n^{5/2-\epsilon}$ (01 Lemma 3.4.1), and 02 removed it entirely.

## 2. Amplitude recursion at the pieces' own scales

41 Lemma 3.2 bounds amplitudes by $\kappa_j\lVert f\rVert/\sqrt S$ with one global $S$. Here each bound is carried separately, so that propagation from large pieces into small ones is cheap.

**Definition 2.0 (rooting sequence).** A *rooting sequence* is an ordering $j_1,j_2,\dots,j_p$ of some high pieces together with numbers $A_{j_s}>0$ such that each $j_s$ satisfies one of:
- (a) *private root:* $A_{j_s}$ has a cell $\alpha$ with $J_\alpha=\{j_s\}$, and $A_{j_s}=\lvert\alpha\rvert^{-1/2}$;
- (b) *rigid root:* two distinct cells $\alpha_1,\alpha_2$ with $J=\{j_s,l\}$ and different ratios, and $A_{j_s}=2\min(\lvert\alpha_1\rvert,\lvert\alpha_2\rvert)^{-1/2}$;
- (c) *propagation:* a cell $\alpha$ with $J_\alpha=\{j_s\}\cup J'$, $J'\subseteq\{j_1,\dots,j_{s-1}\}$, and $A_{j_s}=\lvert\alpha\rvert^{-1/2}+\sum_{i\in J'}A_i$.

(Holonomy roots, 41 Lemma 3.2(d), can be added verbatim; I do not need them.)

**Lemma 2.1 (amplitude recursion). Proved.** For every $f\in W$, every representation $a$ of $f$ and every $j$ in a rooting sequence, $\lvert a_j\rvert\le A_jB(f)\le A_j\lVert f\rVert$, where $B(f)^2=\sum_{\alpha\text{ used}}\lvert\alpha\rvert\lvert\beta_\alpha(f)\rvert^2$.

*Proof.* Induction on $s$, using only $\lvert\beta_\alpha\rvert\le B/\sqrt{\lvert\alpha\rvert}$ for each used cell. (a) $\lvert a_j\rvert=\lvert\beta_\alpha\rvert$. (b) as 41 Lemma 3.2(b): $\lvert a_l\rvert\le(\lvert\beta_1\rvert+\lvert\beta_2\rvert)/\sqrt2$ and $\lvert a_j\rvert\le\lvert\beta_1\rvert+\lvert a_l\rvert$, both $\le2B\min\lvert\alpha_i\rvert^{-1/2}$. (c) $r^\alpha_ja_j=\beta_\alpha-\sum_{i\in J'}r^\alpha_ia_i$ with unit $r$'s. $\square$

Nothing here is new except the bookkeeping: 41 took $\lvert\alpha\rvert\ge S$ for all cells and got $A_j\le\kappa_j/\sqrt S$. What matters now is that $A_j$ can be compared with the piece's own scale $2^{-m_j/2}$.

**Normalised form.** Put $\hat A_j=2^{m_j/2}A_j$ (a bound on the normalised coefficient $\lvert c_j\rvert/\lVert f\rVert$) and let $e_\alpha=m_j-\log_2\lvert\alpha\rvert\ge0$ be the co-density of the cell in $A_j$. Rule (c) reads
$$\hat A_j\ =\ 2^{e_\alpha/2}+\sum_{i\in J'}2^{-(m_i-m_j)/2}\hat A_i. \tag{2.1}$$
Call a propagation step **non-expanding** if $\sum_{i\in J'}2^{-(m_i-m_j)/2}\le1$.

**Corollary 2.2 (non-expanding derivations). Proved.** Suppose every propagation step in a rooting sequence is non-expanding and every cell used has co-density $\le e_0$ (in the piece being rooted). Then $\hat A_j\le(p+2)2^{e_0/2}$ for all $j$, i.e. $\lvert a_j\rvert\le(p+2)2^{e_0/2}2^{-m_j/2}\lVert f\rVert$.

*Proof.* Roots have $\hat A\le2\cdot2^{e_0/2}$. By (2.1) and non-expansion, $\hat A_{j_s}\le2^{e_0/2}+\max_{i<s}\hat A_i$. Induct. $\square$

In particular, if $e_0\le(1-2\eta)T-2\log_2(M+2)$ then $\lvert a_j\rvert\le2^{-\eta m_j}\lVert f\rVert$ for every piece of the sequence (all have $m_j>T$, $p\le M$).

*Special cases.*
- $\lvert J'\rvert=1$ with $m_i\ge m_j$ (a pair cell propagating into a smaller or equal piece) is non-expanding.
- $\lvert J'\rvert=K-1$ with every $m_i\ge m_j+2\log_2(K-1)$ is non-expanding. So **propagation that descends in dimension by $2\log_2(K-1)$ per step is free at any $K$**.
- Pair steps into *larger* pieces are expanding in normalised terms but additive in raw terms ($A_j=\lvert\alpha\rvert^{-1/2}+A_i$), which is 41's regime. The two regimes can be mixed in (2.1)/rule (c); Cor 2.2 is only the cleanest sufficient condition.

## 3. Where $K\ge3$ breaks, and a doubling chain

**3.0 The two places.** 41's $K=2$ argument (and 02 Thm 5.3, which reuses it) needs:
- (P) *additive propagation* (41 Lemma 4.2): each large cell used has exactly one unknown piece, so errors add along paths ($\kappa\le2M+2$);
- (W) *unit kernel webs* (41 Lemma 4.3): an unrooted component has a one-dimensional kernel spanned by $g\in\mu_4^{\mathcal K}$, so the web has $\lvert H\rvert\le2$ and 2-adic valuation $\le2$ at its nonzero points (the input to 02 Lemma 5.2 with $r=2$); and a point where $H=0$ is "silent" because $a\vert_{\mathcal K}=a_{j_0}g+O(M\lVert f\rVert/\sqrt S)$.

At $K\ge3$, a large cell with two unknown pieces gives $a_j=-\sum_{i\in J'}r_ia_i+\beta$, so (P) becomes multiplicative ($\kappa_j\le1+\sum\kappa_i$, up to $K^{\rm depth}$); and the kernel of the large-cell system can have any dimension and heights up to $K^{\rho/2}$ ($\rho$ = rank), so (W) fails. This matches 06's (A) and (B). There is no third place: Lemma 1.1 keeps (C) (shattering of pieces) under control for bounded $K$.

**Proposition 3.1 (doubling chain; $K=3$). Proved.** Let $b>T$ and $L\ge1$. Take coordinates $x_B$ ($\lvert B\rvert=b$) and fresh coordinates $w_t,u_t,v_t$ ($0\le t\le L$). Define flats recursively: $G_{-1}=\F_2^B\times\{0\}$, and for $t\ge0$
$$H_t=G_{t-1}\cup(G_{t-1}+e_{w_t}),\quad A_t=H_t\cup(H_t+e_{u_t}),\quad A'_t=H_t\cup(H_t+e_{v_t}),\quad G_t=(H_t+e_{u_t})\cup(H_t+e_{v_t}).$$
Phases: $\omega_t\equiv1$; $\omega'_t(x)=(-1)^{x_{w_t}(1+x_{v_t})}$ for $t\ge1$ and $\omega'_0(x)=-(-1)^{x_{v_0}}$. Then with $U=\emptyset$:
1. all $2L+2$ pieces are flats of dimension $m_t=b+2+2t>T$ (Clifford phases, quadratic at most), and every point lies in at most $3$ supports;
2. the cells and their rows are exactly: $H_0$ (pair $\{0,0'\}$, row $a_0-a'_0$); $D_t=G_{t-1}+e_{w_t}$, $t\ge1$ (pair, row $a_t-a'_t$); $H_{t-1}+e_{u_{t-1}}$ and $H_{t-1}+e_{v_{t-1}}$ for $1\le t\le L$ (triples, rows $a_{t-1}+a_t+a'_t$ and $a'_{t-1}+a_t+a'_t$); and the private cells $H_L+e_{u_L}$, $H_L+e_{v_L}$ (rows $a_L$, $a'_L$). All cells are large (size $\ge2^{b}$);
3. the large-cell system has trivial kernel, and the vector $a_t=a'_t=(-2)^{L-t}\varepsilon$ gives $f$ with $\lVert f\rVert^2=2^{m_L}\lvert\varepsilon\rvert^2$ and $\lvert a_0\rvert=2^L\lvert\varepsilon\rvert$. So 41's propagation (Lemma 3.2(c), fixed $S$) certifies only $\kappa_0\approx2^L$, while Lemma 2.1 with actual cell sizes gives $\hat A_t\le\sqrt2\,(L-t+1)$: every step is exactly non-expanding (two partners, each $2$ dimensions larger).

*Proof.* (1) $e_{w_t},e_{u_t},e_{v_t}$ are fresh, so each union is a flat of one more dimension; $G_t=e_{u_t}+(\vec H_t\oplus\langle e_{u_t}+e_{v_t}\rangle)$ is a flat of dimension $\dim H_t+1$. Hence $\dim G_t=\dim G_{t-1}+2$, $\dim A_t=\dim G_{t-1}+2=b+2+2t$.
Coordinates: $H_t\subseteq\{x_{u_s}=x_{v_s}=0\ (s\ge t),\ x_{w_s}=0\ (s>t)\}$; $G_t$ lies in the same set for $s>t$ and has exactly one of $x_{u_t},x_{v_t}$ equal to $1$; and $A_s\subseteq H_s\cup G_s$. A point of $G_{t-1}$ has one of $x_{u_{t-1}},x_{v_{t-1}}$ set, so it is not in $A_s$ for $s\le t-2$ (those need both zero) nor for $s\ge t+1$ (it has $x_{w_s}=0$, so it is not in $D_s$; it is not in $G_{s-1}$, $s-1\ge t$, nor in $G_s$). It is in $A_t\cap A'_t$ ($G_{t-1}\subseteq H_t$) and in exactly one of $A_{t-1},A'_{t-1}$. Points of $D_t$ have $x_{w_t}=1$, so they lie only in $A_t,A'_t$. Points of $H_L+e_{u_L}$ lie only in $A_L$. So multiplicity $\le3$ and the cover sets are as listed. Since $H_t=G_{t-1}\sqcup D_t$ and $A_t=H_t\sqcup(H_t+e_{u_t})$, the listed sets partition $\bigcup A_t$.
Ratios: on $H_t$ ($t\ge1$), $x_{v_t}=0$ so $\omega'_t=(-1)^{x_{w_t}}$: $-1$ on $D_t$, $+1$ on $G_{t-1}$. On $H_t+e_{v_t}$, $x_{v_t}=1$ so $\omega'_t=1$. On $H_0$, $\omega'_0=-1$; on $H_0+e_{v_0}$, $\omega'_0=1$. On $G_{t-1}\subseteq\{x_{w_t}=0\}$ both $\omega_t,\omega'_t$ are $1$. So all rows are as stated (with the convention row $=\sum_{j\in J}(\omega_j/\omega_{j_0})a_j$). Sizes: every listed set has size $\ge\lvert G_{-1}\rvert=2^b\ge S$ once $S\le2^b$.
(3) From the top: $a_L,a'_L$ are fixed by private rows; $a_{t-1}=-(a_t+a'_t)+\beta$, $a'_{t-1}=-(a_t+a'_t)+\beta'$. So the kernel is trivial. For the stated vector, pair rows vanish ($a_t=a'_t$), triple rows vanish ($(-2)^{L-t+1}+2(-2)^{L-t}=0$), and only the two top private cells carry $\beta=\varepsilon$, each of size $2^{m_L-1}$. Normalised recursion: $\lvert\alpha\rvert=2^{m_{t-1}-1}$ for the triple cells, so (2.1) reads $\hat A_{t-1}=\sqrt2+2\cdot2^{-1}\hat A_t$. $\square$

*Reading.*
- The raw large-cell matrix has $\sigma_{\min}\lesssim2^{-L}$ in raw coordinates, and 41's rooting pays $2^L$. But the family is well-conditioned at the pieces' own scales. **Exponential raw propagation is not by itself an obstruction at $K\ge3$; it is compensated whenever the partners are larger.** This is why Thm 4.1 below is stated with the leakage $\Gamma$ (which sees the true amplitudes) rather than with propagation constants.
- The same chain read *upwards* halves amplitudes (a rigid bottom root at $H_0$ would propagate up with factor $\tfrac12$).
- **06 Remark 06.3 (a unit system with $\le3$ entries per row forcing a web of 2-adic depth $2L$) is not realised by this chain.** The kernel web with $g_t=(-2)^{L-t}$ would need the two top private cells to be small or inside $U$; they are the halves of the largest pieces, of size $2^{m_L-1}$, and covering them by low flats costs $2^{m_L-1-T}$ flats. If only the top rows are dropped, the web has value $\pm1$ (valuation $0$) on the top cells, so 02 Lemma 5.2 certifies it cheaply. Realising depth $2L$ needs the *small* end of a doubling chain to be exposed and the *large* end killed, which flat geometry resists here. I do not have a general proof of this (Question 4.6).
- The family has no dense cells at all, so it is harmless for the trivial reason (sparse term of 41 Thm 3.3). It is a test of proof mechanisms, not of capture. Pockets could be carved into $A_0$ by extra pieces; that changes nothing above.

## 4. Main theorem: leakage plus 2-adic closure (any $K$)

**Definitions 4.0.**
- The **large-cell hypergraph** has the high pieces as vertices and one hyperedge $J_\alpha$ for each large cell $\alpha$. Its components are $\mathcal K$. Every large cell meeting $\bigcup_{\mathcal K}A_j$ has $J_\alpha\subseteq\mathcal K$.
- $R_{\mathcal K}$: rows = large cells of $\mathcal K$, columns = $\mathcal K$, entries $r^\alpha_j\in\mu_4$ (zero if $j\notin J_\alpha$). $W=\mathrm{diag}(\sqrt{\lvert\alpha\rvert})$. For every $f\in W$ and every representation $a$: $\lVert WR_{\mathcal K}a_{\mathcal K}\rVert^2=\sum_{\alpha}\lvert\alpha\rvert\lvert\beta_\alpha(f)\rvert^2\le\lVert f\rVert^2$ (cells are disjoint).
- **Leakage:** $\Gamma(\mathcal K)=\min\{\lVert Q\rVert_{2\to\infty}:\ WR_{\mathcal K}\,Q\,WR_{\mathcal K}=WR_{\mathcal K}\}$ (generalised inverses; $\lVert Q\rVert_{2\to\infty}$ = largest row norm). $\Gamma=0$ if $\mathcal K$ has no large cell.
- **Webs:** for $g\in\Z[i]^{\mathcal K}$, $H_g=\sum_{j\in\mathcal K}g_j\omega_j\mathbf 1_{A_j}$ on all of $\F_2^n$.
- **Depth condition $\mathrm{Dp}(r)$:** $\ker R_{\mathcal K}\subseteq\mathbb C^{\mathcal K}$ is spanned by vectors $g\in\Z[i]^{\mathcal K}$ with $v(H_g(x))\le2r-1$ at every $x\notin U$ where $H_g(x)\ne0$. (Sufficient: height $\lVert g\rVert_\infty\le2^{r-1}/K$, since then $\lvert H_g(x)\rvert\le2^{r-1}$.)

**Theorem 4.1 (leakage + closure). Proved** (from 41 Lemma 4.4, refereed; 02 Lemmas 5.1, 5.2, refereed Correct by 06; I re-derived 5.2 and the filtration step of 5.1). Assume:
- the family is $K$-bounded off $U$; $U$ is covered by $M_U$ flats of dimension $\le T$ and contains every support of dimension $\le T$;
- $S\ge N^2/(MD_k(T))$ and $T+1\ge2k+2\lceil\log_2((4M)^KS)\rceil+2r$;
- every component satisfies $\Gamma(\mathcal K)\le\sqrt{MD_k(T)}/(KN)$ and $\mathrm{Dp}(r)$.

Then $N\,\mathrm{cap}(V;D^n_k)\le16\,r\,M'D_{k+r-1}(T)$ with $M'=\max(M,M_U)$. So every $\delta$-approximant in this class has
$$M'\ \ge\ \frac{(1-\delta^2)N}{16\,r\,D_{k+r-1}(T)} .$$

*Proof.* By (0.1) it suffices to bound $\lVert f\rVert_{1,\Lambda\setminus U}$ for $f\in W$. Fix $f$ and a representation $a$. Split $\Lambda\setminus U$ into four parts.
1. *Uncovered points:* $f=0$.
2. *Points in large cells.* On $\alpha$, $\lvert f\rvert=\lvert\beta_\alpha\rvert$. By Cauchy–Schwarz, $\sum_\alpha\lvert\beta_\alpha\rvert\lvert\alpha\cap\Lambda\rvert\le\lVert f\rVert(\sum_\alpha\lvert\alpha\cap\Lambda\rvert^2/\lvert\alpha\rvert)^{1/2}\le\lVert f\rVert(N\cdot N/S)^{1/2}\le\sqrt{MD_k(T)}\lVert f\rVert$.
3. *Certified points:* $Y=Y^{(r)}_k(U)$. $\lVert\mathbf 1_Yf\rVert_1\le\sqrt{\lvert Y\rvert}\lVert f\rVert$, and $\lvert Y\rvert\le M_U\sum_{i<r}D_{k+i}(T)$ (02 Lemma 5.1).
4. *The rest:* $y\in\Lambda\setminus(U\cup Y)$ in a small cell. For each component $\mathcal K$ take $Q$ attaining $\Gamma(\mathcal K)$ and write $a_{\mathcal K}=a^0+a^p$ with $a^p=Q\,WR_{\mathcal K}a_{\mathcal K}$; then $WR_{\mathcal K}a^0=0$, so $a^0\in\ker R_{\mathcal K}$, and $\lvert a^p_j\rvert\le\Gamma\lVert f\rVert$. Write $a^0=\sum_i\lambda_ig^{(i)}$ in a spanning set as in $\mathrm{Dp}(r)$.
   - If some $g^{(i)}$ (of some component through $y$) has $H_{g^{(i)}}(y)\ne0$: $H=H_{g^{(i)}}$ vanishes on every large cell (its value there is $\omega_{j_0}(R_{\mathcal K}g)_\alpha=0$) and off $\bigcup_{\mathcal K}A_j$, so $E=\mathrm{supp}H\setminus U$ lies in the small cells: $\lvert E\rvert<(4M)^KS$ (Lemma 1.1). All pieces of $\mathcal K$ have dimension $\ge T+1$, so $\hat H\in(1+i)^{T+1}\Z[i]$ (41 Lemma 4.4). With $v(H(y))\le2r-1$ and $T+1\ge2k+2\lceil\log_2\lvert E\rvert\rceil+2r$, 02 Lemma 5.2 puts $y\in Y$. Contradiction; so this case does not occur.
   - Hence every web of every component through $y$ vanishes at $y$ ("silent"), and $f(y)=\sum_{\mathcal K}\sum_i\lambda_iH_{g^{(i)}}(y)+\sum_{j\ni y}a^p_j\omega_j(y)$ gives $\lvert f(y)\rvert\le K\Gamma_{\max}\lVert f\rVert\le\sqrt{MD_k(T)}\lVert f\rVert/N$. Summing over $\le N$ points: $\le\sqrt{MD_k(T)}\lVert f\rVert$.

So $\sqrt{N\mathrm{cap}}\le\sqrt{M_UD_k(T)}+2\sqrt{MD_k(T)}+\sqrt{\lvert Y\rvert}$ (the first term is $\lvert\Lambda\cap U\rvert\le M_UD_k(T)$, 04 Lemma 2.1). Squaring with $(\sum_1^4x_i)^2\le4\sum x_i^2$: $N\mathrm{cap}\le4(3+r)M'D_{k+r-1}(T)\le16rM'D_{k+r-1}(T)$. $\square$

*Remarks.*
- Multiplicity enters only twice: $\lvert f(y)\rvert\le K\Gamma$ at silent points, and $\lvert E\rvert<(4M)^KS$. So $K$ may grow with $n$ as long as $T\gtrsim2K\log_2(4M)$.
- No rooting language is needed: rooting mechanisms (41 Lemma 3.2, Lemma 2.1 here) are certificates for $\Gamma$ (Cor 4.2-4.3). Conversely $\Gamma$ is the exact quantity: it is the best bound on the part of the amplitudes not explained by exact kernel webs.
- The certified set $Y$ is global and depends only on $U$: all webs of all components are paid for once (02's key point, unchanged).
- The only place where Clifford structure enters is 41 Lemma 4.4 (divisibility), used inside 02 Lemma 5.2.

**Corollary 4.2 ($K=2$; recovers 02 Thm 5.3 up to the constant). Proved.** At $K=2$, 41 Lemmas 4.2-4.3 give $\Gamma(\mathcal K)\le(2M+2)/\sqrt S$ for every component and $\mathrm{Dp}(2)$ (kernels are $0$ or spanned by a $\mu_4$-web, $\lvert H\rvert\le2$). With $S\ge4(2M+2)^2N^2/(MD_k(T))$, Thm 4.1 gives $M'\ge(1-\delta^2)N/(32D_{k+1}(T))$.
*Proof.* Rooted components: 41 Lemma 4.2 bounds every representation by $\kappa B(f)/\sqrt S$ with $B(f)=\lVert WR_{\mathcal K}a\rVert$; so $\ker R_{\mathcal K}=0$ on them (adding a kernel vector keeps $B$ and would break the bound), and the left inverse on the image, extended by $0$, has row norms $\le\kappa/\sqrt S$. Unrooted components: 41 Lemma 4.3.1, $a=a_{j_0}g+e$ with $\lvert e\rvert\le M B/\sqrt S$; the map $WRa\mapsto a-a_{j_0}g$ is a generalised inverse with $\lVert\cdot\rVert_{2\to\infty}\le M/\sqrt S$. $\square$

**Corollary 4.3 (scale-rooted families, any $K$). Proved.** Suppose every high piece lies in a rooting sequence (Def 2.0) inside its component that uses only large cells and gives $A_j\le2^{-\eta m_j}$ (e.g. Cor 2.2 with $e_0\le(1-2\eta)T-2\log_2(M+2)$). Let $T\ge\max\big(\eta^{-1}\log_2(KN),\ 2k+2\lceil\log_2((4M)^KS)\rceil+2\big)$ and $S=N^2$. Then $M'\ge(1-\delta^2)N/(16D_k(T))$.
- $K=O(1)$: $T=O(\log n)$ and $M'=\Omega(n^k/\log^kn)$.
- **$k=5$:** $T\approx2K\log_2(4M)+O(\log n)$, so $M'\ge n^{2+\epsilon}$ as long as $K\le n^{3/5-\epsilon'}$. Multiplicity up to $n^{0.59}$ is allowed.

*Proof.* Lemma 2.1 gives $\lvert a_j\rvert\le A_j\lVert WRa\rVert$ for every representation; as in Cor 4.2 the kernel is trivial and $\Gamma\le\max A_j\le2^{-\eta T}\le1/(KN)\le\sqrt{MD_k(T)}/(KN)$. $\mathrm{Dp}(1)$ holds vacuously. Apply Thm 4.1 with $r=1$. $\square$

**Lemma 4.3a (integral conditioning). Proved.** Let $R$ be a matrix with entries in $\mu_4\cup\{0\}$, at most $K$ nonzero entries per row and at most $c$ per column, of rank $\rho\ge1$. Then
1. $\sigma^+_{\min}(R)\ge(Kc)^{-(\rho-1)/2}$;
2. $\ker R$ is spanned by vectors in $\Z[i]^{\rm cols}$ with entries of modulus $\le K^{\rho/2}$.

*Proof.* (1) $\prod_{i\le\rho}\sigma_i^2=e_\rho(R^\ast R)=\sum_{I,J}\lvert\det R_{J,I}\rvert^2$ by Cauchy–Binet (sum over $\rho$-sets of rows $J$ and columns $I$); some $\rho\times\rho$ minor is a nonzero Gaussian integer, so the product is $\ge1$. Each $\sigma_i\le\lVert R\rVert\le\sqrt{\lVert R\rVert_1\lVert R\rVert_\infty}\le\sqrt{Kc}$. (2) Choose $\rho$ independent rows and pivot columns (an invertible block $B$). For each non-pivot column $l$, Cramer's rule gives the kernel vector with $g_l=\det B$, $g_{\rm pivots}=-\mathrm{adj}(B)R_{\cdot,l}$, other entries $0$; all entries are $\rho\times\rho$ minors of $R$, of modulus $\le(\sqrt K)^\rho$ by Hadamard (rows have norm $\le\sqrt K$). These $\mathrm{cols}-\rho$ vectors are independent and span $\ker R$. $\square$

**Corollary 4.4 (trivial-kernel components of bounded size; arbitrary conditioning). Proved.** Suppose every component of the large-cell hypergraph has trivial kernel (the large cells determine all amplitudes; no rooting pattern is required) and at most $s$ pieces. Take
$$\log_2S\ =\ 2\log_2(KN)+s\,K\log_2(4M),\qquad T\ \ge\ 2k+2K\log_2(4M)+2\log_2S+4 .$$
Then $M'\ge(1-\delta^2)N/(16D_k(T))$.
- **At $k=5$ with $T=n^\tau$:** components of size $s\le n^\tau/(3K\log_2(4M))$ (for $n$ large) are allowed, with raw conditioning as bad as $\sigma^+\approx2^{-sK\log_2(4M)/2}=2^{-\Omega(n^\tau)}$, and $M'\ge c\,n^{5-5\tau}$: **superquadratic for every $\tau<3/5$.** (At $k=3$ the same argument needs $\tau<1/3$; this is where the $k=5$ slack is used.)

*Proof.* Rank $\rho=\lvert\mathcal K\rvert\le s$, columns of $R_{\mathcal K}$ have $\le(4M)^{K-1}$ entries (Lemma 1.1). With $Q=(WR)^+$ (a generalised inverse), $\lVert Q\rVert_{2\to\infty}\le\lVert Q\rVert_{2\to2}=1/\sigma^+(WR)\le1/(\sqrt S\,\sigma^+(R))\le(K(4M)^{K-1})^{s/2}/\sqrt S\le1/(KN)$ by Lemma 4.3a(1) and $W\ge\sqrt S$. Trivial kernel gives $\mathrm{Dp}(1)$. Thm 4.1 with $r=1$ ($S\ge N^2$ holds). $\square$

**Corollary 4.5 (bounded-rank components, any kernel). Proved.** Suppose every component has $\mathrm{rank}\,R_{\mathcal K}\le\rho$. Put $r=\lceil((\rho+2)\log_2K+1)/2\rceil$, $\log_2S=2\log_2(KN)+\rho K\log_2(4M)$ and $T\ge2k+2K\log_2(4M)+2\log_2S+2r+2$. Then $M'\ge(1-\delta^2)N/(16\,r\,D_{k+r-1}(T))$.
- $K,\rho=O(1)$: $M'=\Omega(n^k/\mathrm{polylog})$.
- **At $k=5$:** superquadratic while $(4+r)\log_2T\le(3-\epsilon)\log_2n$, i.e. roughly $\rho\log_2K\cdot\log\log n\le c\log n$ for $K,\rho\le n^{o(1)}$.

*Proof.* Lemma 4.3a(2): kernel spanned by Cramer vectors of height $\le K^{\rho/2}$, so $\lvert H_g(x)\rvert\le K^{1+\rho/2}$ and $v(H_g(x))\le2\log_2\lvert H_g(x)\rvert\le(\rho+2)\log_2K\le2r-1$: $\mathrm{Dp}(r)$. $\Gamma\le1/(\sqrt S\sigma^+(R))\le1/(KN)$ as in Cor 4.4 (rank $\rho$). Thm 4.1. $\square$

**What these corollaries buy against the obstacles of §3.0.**
- (P) *Non-additive propagation* is tolerated up to raw propagation constants $2^{\Theta(T)}$ (Cor 4.4, 4.5), and without limit when the propagation is non-expanding at the pieces' own scales (Cor 4.3). At $k=5$, $T$ can be as large as $n^{3/5-\epsilon}$, so **doubling chains of length up to $n^{3/5-\epsilon}/(CK\log n)$ are harmless even when they are genuinely ill-conditioned**. 06's obstacle (A) is therefore reduced to doubling at *comparable dimension* over *more than $n^{3/5}$ steps* inside one component.
- (W) *Kernel depth* is tolerated up to 2-adic depth $2r$ with cost $D_{k+r-1}(T)$; at $k=5$ this allows $r$ up to about $\log n/\log\log n$ when $T$ is polylogarithmic.

**Question 4.6 (the exact $K\ge3$ residual).** Is there a $K$-bounded family ($K=3$ suffices) in which some component reaching $\Omega(N)$ dense layer points either
- (i) has leakage $\Gamma(\mathcal K)>2^{-cT}$ for every admissible $S$ (ill-conditioning at comparable dimensions over $\gtrsim T$ steps), or
- (ii) has a kernel not spanned by webs of 2-adic depth $O(1)$ at their nonzero points off $U$ (06 Remark 06.3 realised by flats)?

Neither is known at bounded multiplicity. The known exponentially ill-conditioned families (Haar chains, the $\Z_4$ ladder, Kerdock clusters) all have multiplicity growing with the depth; Prop 3.1 shows that the natural bounded-multiplicity doubling mechanism grows the dimensions and so is non-expanding. **A proof that $K$-bounded flat systems cannot double at constant dimension over $\gg T$ steps would give an unconditional $K$-bounded class theorem at $k=5$.**

**Remark 4.7 (flat-cost form; the free low-weight shell). Proved.** In Thm 4.1 the flats covering $U$ may have any dimensions $t_u$: the proof uses $U$ only through $\lvert\Lambda\cap U\rvert\le\sum_uD_k(t_u)$ and $\lvert Y\rvert\le\sum_u\sum_{i<r}D_{k+i}(t_u)$ (02 Lemma 5.1). So $M_UD_k(T)$ and $M_U\sum_{i<r}D_{k+i}(T)$ may be replaced by these sums. In particular one may always add the shell $\{\lvert x\rvert\le k-1\}$ to $U$, as $\binom n{k-1}$ coordinate flats of dimension $k-1$: it has no layer points, and its closure cost is $\binom n{k-1}\sum_{i<r}2^{k-1}=O_k(rn^{k-1})=o(N/\mathrm{polylog})$. **So every multiplicity hypothesis in this file need only hold at points of weight $\ge k$** (outside the low supports). This matters for the adversaries below (cube families have huge multiplicity near $0$).

## 5. Adversary checks (task item 3)

**Padding (43).** Precisely:
- Adding $\mathcal H_0=\{x_i=0\}$ ($n$ pieces) puts every point of weight $w$ into $n-w$ extra supports: every layer point gets multiplicity $\ge n-5$. Adding $\mathcal H_1=\{x_i=1\}$ puts a weight-$w$ point into $w$ extra supports: **layer multiplicity rises by exactly $5$**, while points of weight $\ge K$ (which cannot all be put into a cheap $U$: $\lvert\Lambda_w\rvert$ for $w\approx n/2$ is not covered by $o(2^n)$ low flats) reach multiplicity $\ge K$.
- Hence every class defined by multiplicity $\le K$ **on all of $U^c$** (all theorems here, 41 §4, 46 Cor 46.2, 02 Thm 5.3) is immune: padding leaves the class. But a class defined only by **layer** multiplicity $\le K$ with $K\ge K_0+5$ is **not** immune: $\mathcal H_1$-padding of a layer-multiplicity-$K_0$ approximant stays inside it and shatters every cell (43 Prop 2.1). So on a layer-multiplicity class with $K\ge6$ (at $k=5$) cell-based charges are vacuous, in the sense of 43 Cor 3.3. This is why Thm 4.1 needs the global bound: it enters through Lemma 1.1 (cell count) and $\lvert E\rvert<(4M)^KS$.
- Thm 4.1 itself is cell-based (large cells), but its hypothesis is not monotone, so 43 Cor 3.3 does not apply.

**Random doubled subcubes (41 Prop 2.1) at $k=5$.** Cubes of dimension $m=n^{1/2-\epsilon}$ need $M_0\approx n^{5/2+5\epsilon}\log n$ pieces to cover $\Lambda_5$ (01 §3.5 agrees), so in the range $M\le n^{2+\epsilon}$ they cover only $M m^5=o(N)$ layer points: **not an adversary at $k=5$**. For the family itself: multiplicity at weight-$\ge5$ points is $\Theta(\log n)$ (a weight-$w$ point is in the cubes containing its support), so it is $K$-bounded off the shell of Remark 4.7 with $K=O(\log n)$; each pair $g_i,g'_i$ is rigidly rooted at its own scale (two ratio levels of size $\approx2^{m-1}$ on $Q_i\setminus\bigcup_{i'\ne i}Q_{i'}$), so Cor 4.3 applies with $\eta\approx\tfrac12$. Consistent with its capture $2^{-\Omega(m)}$.

**01's doubled random half-cubes ($O(\log n)$ pieces shattering all of $\Lambda_k$).** Multiplicity $\le2M=O(\log n)$ everywhere. Each $Q_i$ minus the others is almost all of $Q_i$ (a point with $\approx n/4$ ones in $S_i$ lies in another $S_j$ with probability $2^{-\Omega(n)}$), split into two ratio levels: rigid roots, $A_j\le2^{1-(n/2-2)/2}$. Cor 4.3 applies (with $K=O(\log n)$, $T=O(\log n\log\log n)$): consistent. **So dense-cell shattering of the whole layer is harmless for Thm 4.1 as soon as multiplicity is bounded**, exactly as 01 predicted.

**Miquelian planes (43 Thm 4.2) / random blocks (43 Prop 4.4) at $k=5$.** No $5$-design with the needed intersection pattern is known; the random-block version has multiplicity $\Theta(\log n)$ at weight-$\ge5$ points (so it is in the class of Remark 4.7 with $K=O(\log n)$). Every shield has a large private cell (root (a)); each block $g_S$ has the large cell $\F_2^S\setminus(\text{other blocks})$ with cover set $\{g_S,h_S\}$, a pair step into a *smaller* piece ($\dim h_S=\dim g_S+2$), which is non-expanding. Cor 4.3 applies. (The unshielded $K=2$ version is 02 Thm 5.3's instance; 01 §3.4(1) notes pair cells are free below $n^{5/2}$ anyway.)

**Kerdock clusters.** $\mu$ phases on one $d$-flat have multiplicity $\mu$ on the whole flat. In the class only if $\mu\le K$; then all joint level sets have $\ge2^{d-3(\mu-1)}$ points (40 Lemma 3.1), so for $d\ge3\mu+\log_2S$ all cells are large, the component has rank $\le\mu$, and Cor 4.5 applies with $\rho=\mu$. Unbounded-$\mu$ clusters (the round-21 quadratic amplifiers) are outside every bounded-$K$ class; single-flat clusters are handled separately (04 Thm 4.2, polylog).

**$E(6)\le7$ gadget and tensor powers.** Multiplicity $7^t$ on a $6t$-flat, exact web of value $8^t$ at a point (2-adic depth $6t$). With $K\ge7^t$ the threshold $T\gtrsim2K\log M$ exceeds the dimension $6t$, so the gadget consists of *low* pieces and is paid by coverage. Consistent.

**$\Z_4$ ladder (47 Prop 2.1).** $2m$ full-support phases, $\lambda_{\min}=2^{-m}$, multiplicity $2m$. In the class iff $2m\le K$; then its component has trivial kernel and size $2m$, and Cor 4.4 applies ($\sigma^+\ge(Kc)^{-(2m-1)/2}$ is consistent with $2^{-m}$ in normalised terms). Its exponential ill-conditioning is the prototype for Question 4.6(i), but it needs multiplicity equal to the depth.

**Haar / double Haar chains.** Multiplicity equals the chain length $L$. In the class iff $L\le K$; then Cor 4.4 applies with $s=L$. Their bounded-multiplicity analogue is exactly Prop 3.1, which is non-expanding.

**The doubling chain (Prop 3.1).** Closed by Cor 4.3 (and trivially by sparseness). It shows that 41's fixed-$S$ constants ($2^L$) are an artefact.

## 6. Anatomy of a cheap approximant (task item 4)

**Theorem 6.1 (rich $(K+1)$-fold intersections). Proved** (Thm 4.1 in the flat-cost form of Remark 4.7). Fix $K\ge2$, $r\ge1$, $T$, $S$ as in Thm 4.1. Let $\mathcal T_{K+1}$ be the set of nonempty flats $A_{j_0}\cap\dots\cap A_{j_K}$ over $(K+1)$-sets of high pieces, and put $U=(\text{low supports})\cup\{\lvert x\rvert\le k-1\}\cup\bigcup\mathcal T_{K+1}$. The family is $K$-bounded off $U$. If every component of the resulting large-cell system satisfies $\Gamma\le\sqrt{MD_k(T)}/(KN)$ and $\mathrm{Dp}(r)$, then a $\delta$-approximant has
$$\sum_{F\in\mathcal T_{K+1}}\ \sum_{i<r}D_{k+i}(\dim F)\ \ge\ \frac{(1-\delta^2)N}{8}-C_k\,r\,M\,D_{k+r-1}(T)-O_k(rn^{k-1}).$$
For $K=2$ the hypotheses hold automatically (Cor 4.2, $r=2$): **every approximant with $M\le n^{2+\epsilon}$ at $k=5$ has $\sum_{F\in\mathcal T_3}(D_5+D_6)(\dim F)\ge(1-\delta^2)N/9$ (for $n$ large), the sum over triple intersections of high supports.** This is 06 Cor 06.1 without its dimension restriction.

*Proof.* Thm 4.1 with $\lvert\Lambda\cap U\rvert\le MD_k(T)+\sum_{\mathcal T}D_k(\dim F)$ and $\lvert Y\rvert\le(M+\binom n{k-1})\sum_{i<r}D_{k+i}(\max(T,k-1))+\sum_{\mathcal T}\sum_{i<r}D_{k+i}(\dim F)$; rearrange (constants absorbed in $C_k$). The shell has no layer points. $\square$

**What this says, and what it does not.**
- At $k=5$ with $M\le n^{2+\epsilon}$, route 05 Cor 1.3 already forces $\Omega(N)$ layer points into pieces of dimension $\ge n^{3/5-\epsilon}$. Thm 6.1 adds: **the triple intersections of high supports must be $D_6$-rich**, and, for each $K\ge3$, either the $(K+1)$-fold intersections are $D_{4+r}$-rich or some component off them violates the leakage bound or the depth condition, i.e. contains an ill-conditioned (below $2^{-cT}$) or 2-adically deep $K$-bounded web reaching dense layer points (Question 4.6).
- It is **not** a statement "$\Omega(N)$ layer points have multiplicity $\ge3$": the cost of a flat $F$ is $D_{k+1}(\dim F)$, not $\lvert F\cap\Lambda\rvert$. A pointwise statement would need the closure of the set of multiplicity-$\ge3$ points, and that set is not covered by few flats in general.
- **It is not a reduction.** $\mathcal H_0$-padding (§5) makes all triple intersections of dimension $\ge n-3$ and puts every layer point in $n-5$ supports at cost $n$ pieces, so any harmless family can be made to satisfy Thm 6.1's conclusion and every multiplicity-type anatomy ("multiplicity $\ge f(n)$ at $\Omega(N)$ layer points" for any $f\le n-5$). Also the number of triples ($\le M^3=n^{6+3\epsilon}$) exceeds $N$, so the richness condition is satisfiable by counting alone (Remark 1.2). Anatomy of this kind is a necessary condition, like 40 Cor 2.2$^\ast$ and 41 Cor 3.4.
- The content that survives padding is in Question 4.6: a cheap approximant needs, somewhere, a mechanism outside the proved classes, i.e. one of (a) unbounded multiplicity at points of weight $\ge5$ in a way that cannot be absorbed into $U$ cheaply, (b) a $K$-bounded component with leakage above $2^{-cT}$, (c) a $K$-bounded component with a 2-adically deep kernel.

## Hand-back

**Main results.**
1. **Proved: Theorem 4.1 (leakage + 2-adic closure, any multiplicity $K$).** For a family that is $K$-bounded off $U$: if every component of the large-cell hypergraph has leakage $\Gamma\le\sqrt{MD_k(T)}/(KN)$ (a generalised-inverse norm, i.e. amplitudes determined by large cells up to exact kernel webs) and its kernel is spanned by $\Z[i]$-webs of 2-adic depth $<2r$, then $\max(M,M_U)\ge(1-\delta^2)N/(16rD_{k+r-1}(T))$ with $T=O(K\log M+r+\log S)$. It uses 41 Lemma 4.4 and 02 Lemmas 5.1-5.2 (refereed by 06) and contains 02 Thm 5.3 as Cor 4.2. Multiplicity enters only through the cell count $(4M)^K$ (Lemma 1.1) and the factor $K$ at silent points.
2. **Proved: three new $K\ge3$ classes.**
   - Cor 4.3, *scale-rooted families*: amplitudes certified at the pieces' own scale ($\lvert a_j\rvert\le2^{-\eta m_j}\lVert f\rVert$, e.g. by non-expanding derivations, Cor 2.2). $\Omega(n^k/\log^kn)$ for $K=O(1)$; at $k=5$ superquadratic for $K\le n^{3/5-\epsilon}$.
   - Cor 4.4, *trivial-kernel components of size $\le n^\tau/(3K\log_2 4M)$, arbitrary conditioning* (raw $\sigma^+$ down to $2^{-\Omega(n^\tau)}$): $M\ge cn^{5-5\tau}$ at $k=5$, superquadratic for $\tau<3/5$ (needs $\tau<1/3$ at $k=3$).
   - Cor 4.5, *bounded-rank components, any kernel*: $n^k/\mathrm{polylog}$ for $K,\rho=O(1)$; superquadratic at $k=5$ while $\rho\log K\lesssim\log n/\log\log n$.
   - Lemma 4.3a (Proved): integral conditioning $\sigma^+\ge(Kc)^{-(\rho-1)/2}$ and Cramer kernel heights $\le K^{\rho/2}$ for $\mu_4$-systems.
3. **Proved: diagnosis of $K\ge3$ (§3).** Exactly two things break: additive propagation (P) and unit kernel webs (W). Prop 3.1: a $K=3$ doubling chain (all pieces high, $U=\emptyset$) on which 41's rooting constant is $2^L$, while its amplitudes are $O(L)$ at their own scales (each step is exactly non-expanding). Exponential *raw* propagation is not an obstruction. 06 Remark 06.3's deep unit system is not realised by this chain (its large end has large private cells).
4. **Proved: Remark 4.7 (free low-weight shell).** $U$ may always include $\{\lvert x\rvert\le k-1\}$ at cost $O(rn^{k-1})$, so multiplicity hypotheses need only hold at weight $\ge k$. This brings 41 Prop 2.1, 01's half-cubes and 43's random blocks inside bounded-$K$ ($K=O(\log n)$) classes, where Cor 4.3 closes them.
5. **Proved: Theorem 6.1 (anatomy).** An approximant must have $D_{k+r-1}$-rich $(K+1)$-fold intersections of high supports, or a component violating the leakage/depth conditions. At $K=2$ this is unconditional: $\sum_{\text{triples}}(D_5+D_6)(\dim F)\ge N/9$ when $M\le n^{2+\epsilon}$, $k=5$. It is **not** a reduction: padding satisfies it, and it does not give "multiplicity $\ge3$ at $\Omega(N)$ layer points".
6. **Padding, precisely (§5):** global-multiplicity classes are immune; layer-multiplicity classes with $K\ge6$ are not ($\mathcal H_1$ adds exactly $5$ at layer points and shatters all cells).
7. **Superseded parts of my brief:** task item 2 ($K=2$ with low pieces, no Conj 4.7) is fully done by 02 (Thm 4.1 proves Conj 4.7; Thm 5.3 gives $\tilde\Omega(n^k)$). My own partial result there (a dimension-window version of Cor 46.2 at $T_{\rm lo}=n^{3/5-\epsilon}$) is strictly weaker and is not written up.

**Best exponent at $k=5$.** Classes only. $\tilde\Omega(n^5)$ for: $K=2$ (02); $K$-bounded scale-rooted families (Cor 4.3, any $K\le n^{o(1)}$; superquadratic up to $K\le n^{0.59}$); bounded-rank components (Cor 4.5). $n^{5-5\tau}$ for trivial-kernel components of size $n^\tau$ with arbitrary conditioning (Cor 4.4). **No bound for all approximants; nothing transfers to $T$.**

**Next step.**
1. **Question 4.6(i), the one real obstacle:** can a $K$-bounded arrangement of flats (say $K=3$) contain a component whose large-cell system is ill-conditioned below $2^{-cT}$ *at comparable dimensions* over $\gg T$ steps, and still reach dense layer points? A **"no doubling at constant dimension"** lemma for bounded-multiplicity flat systems (Prop 3.1 is the model: flats force the partners to be larger) would give an unconditional $K$-bounded class theorem at $k=5$. Try: in a cell with cover set $\{j\}\cup J'$ of size $\ge3$, bound $\sum_{i\in J'}2^{-(m_i-m_j)/2}$ via the sizes of the three-fold intersections (the doubling in Prop 3.1 needed $\lvert A_{t+1}\rvert=4\lvert A_t\rvert$).
2. Question 4.6(ii): does 06 Remark 06.3's depth-$2L$ unit system have a flat realisation with multiplicity $\le3$ and no large private cells at the large end?
3. Referee: Thm 4.1 (especially the silent-point step and the use of 02 Lemma 5.2 with multi-dimensional kernels), Lemma 4.3a, Prop 3.1.

**Needs from other routes.** 04: whether its Gauss-sum valuation lemma (04 Lemma 4.1) improves the depth condition $\mathrm{Dp}(r)$ (webs on $d'$-flats have valuation $\ge2d'/k$, which could bound the depth of kernel webs from below and help decide Question 4.6(ii)). 05: none. 01: check Remark 4.7's shell cost against your §3.4 numbers.


