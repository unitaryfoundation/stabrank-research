# Route 09: ladders, doubling, and the exact/near-kernel split ($k=5$)

**Status:** 2026-09-29, DONE (see Hand-back).
- Merging forces dimension growth $\ge1$ per level, but growth 1 is NOT harmless: a $K=3$ chain has $\Gamma\ge2^{(L-b-1)/2}$.
- New conditioning-free **cell closure** (Lemma 2.1, Thm 2.2) and its **exact local-depth** form (Thm 2.4). They bypass $\Gamma$, kernel webs and kernel depth.
- Residual: (R1) phase-split cells with many covers (exact: locally deep and crowded), and (R2) low $\ge3$-fold intersections.
- Needs a referee.

Agent 09, round 24. Pure reasoning (Read/Write/Edit only). Labels: **Proved**, **Sketch**, **Conjecture**, **Refuted**, **Remark**.

Notation as in 03/02: $N=\binom nk$, $\Lambda=\Lambda_k$, $D_k(d)=\binom d{\le k}$. Pieces $\tau_j=2^{-m_j/2}\omega_j\mathbf 1_{A_j}$, $\omega_j$ a $\mu_4$-valued Clifford phase function on the flat $A_j$ (global phases go into coefficients); $f=\sum_ja_j\omega_j\mathbf 1_{A_j}$. High = dimension $>T'$. $U\supseteq$ low supports. For $Q$ a nonempty set of high pieces, $F_Q=\bigcap_{j\in Q}A_j$ (a flat or empty). For $x\notin U$, $J(x)$ = high pieces through $x$. A **(phase) cell** $\alpha$ = a maximal set of $x\notin U$ with the same $J(x)=J$ and the same ratio vector $(\omega_j/\omega_{j_0})_{j\in J}$; a **support cell** $\sigma_J=\{x\notin U:J(x)=J\}$ (union of the phase cells with cover $J$). Small = size $<S$. $v$ = $(1+i)$-adic valuation, $Y^{(r)}_k(U)$ = 02 Def 5.0.

## 0. Summary

1. **Item 1 (doubling), answered in two halves.**
   - *Proved (Lemma 1.1):* merging (two pieces whose leftovers are both absorbed by the same pair $B,B'$ of next-level pieces, multiplicity $\le3$) forces $\min(\dim B,\dim B')\ge\max(\dim A,\dim A')+1$. So "doubling at constant dimension" is impossible in a pure merging ladder; this answers the literal form of 03 Question 4.6(i).
   - *Proved (Prop 1.2), and this is the bad news:* growth $1$ per level is enough for exponential own-scale ill-conditioning. A $K=3$ merging chain of $2L+2$ flats, all cells large, dims $b+1,\dots,b+L+1$, has leakage $\Gamma\ge2^{(L-b-1)/2}$ and own-scale ratio $2^{L/2}$. So 03 Thm 4.1's leakage hypothesis fails for natural $K=3$ families, and Prop 3.1's "harmless" relied on growth $2$. **The leakage route cannot give a $K=3$ class theorem.**
   - *Sketch (Prop 1.4):* branching (trees) gives only polynomial ill-conditioning ($\le M$); only merging is exponential.
2. **Main result (Lemma 2.1 + Thm 2.2, Proved): cell closure without conditioning.** Every small cell has an exact integral indicator identity (inclusion–exclusion over the high pieces plus the $\mu_4$ level projectors) whose off-$U$ support is the cell itself, with valuation $4(\lvert J\rvert-1)$. With 02 Lemma 5.2 this certifies every small-cell layer point, for any amplitudes. The cost is only the flats covering the **low-dimensional intersections of high pieces**. No leakage, no webs, no rooting, no 2-adic depth, no global multiplicity bound.
   - Cor 2.3 ($k=5$, Proved): families with few minimal low $\ge3$-fold intersections and bounded layer cover size need $M\ge n^{5/2}/\mathrm{polylog}$. This contains 02's $K=2$ class (at exponent $5/2$), 03's doubling chains, the growth-1 chain with any carved pockets, crowded ladders of high pieces, the $\Z_4$ ladder at bounded depth, and Kerdock clusters of bounded size.
3. **Items 2–3 (ladders; exact vs near-kernel), Proved reductions.**
   - Thm 3.1: a **dyadic-gap** form. A small cell is certified as soon as the intersection lattice below its ambient flat has one dyadic gap. So an uncertified cell needs a geometric ladder of sub-intersections at every scale. Crowded dimension ladders of high pieces (04 Thm 7.4) are closed unless they create this.
   - The near-kernel part is localised (§4): it can only live in (R1) small phase cells with many covers inside large support cells (the $\Z_4$ ladder / nested-chain mechanism), or (R2) cells inside low $\ge3$-fold intersections. Padding lands in (R2) through a Hamming ball, whose $k$-closure is everything; that is exactly the barrier.
4. **Best exponent at $k=5$:** $n^{5/2-o(1)}$ for the class of Cor 2.3 (new, conditioning-free). Nothing for all approximants.
5. **EXACT setting (coordinator priority; Thm 2.4, Proved).** In an exact decomposition every cell meeting $\Lambda$ lies inside $\Lambda$ (so it is small), and the cell identity can use the decomposition's own coefficients **restricted to the cover set $J(y)$**. Result: a layer point $y$ off the low intersections is certified at level $r_y=\min\big(2\lvert J(y)\rvert-1,\ \lceil(e_{J(y)}+1)/2\rceil\big)$, where $e_J$ is the 2-adic depth of the coefficients of the pieces through $y$ only. Consequences:
   - exact doubling chains, exact deep webs (06 Remark 06.3) and the growth-1 chain are all certified: at a pocket point the local depth is $0$ even when the global depth is $2L$;
   - this sharpens 04 Cor 4.3(c). A cheap exact decomposition needs either $\ge N/\mathrm{polylog}$ minimal low $\ge3$-fold intersections of high supports, or $\Omega(N)$ layer points that are **locally** deep **and** locally crowded: more than $r_0/2$ high pieces through $y$, with 2-adic depth $\ge2r_0$ among them, where $r_0=(1-2\epsilon-o(1))\log n/\log\log n$ (Cor 2.5). Only the phase-carving (Kerdock / $E(6)$) mechanism at a point has this form.

---

## 1. Doubling: merging forces growth, but growth 1 is not harmless

**Setting.** The doubling of 03 §3 is a row $a_t+a_{t+1}+a'_{t+1}=\beta$ used top-down twice, once from $A_t$ and once from $A'_t$, into the **same** pair $\{t+1,(t+1)'\}$. I call this a *merging step*: two pieces $A,A'$ hand their leftovers to one pair $B,B'$. Branching (one piece handing its leftover to two children) is different; see Prop 1.4.

**Lemma 1.1 (merging forces dimension growth). Proved.** Let $A\ne A'$, $B\ne B'$ be high flats, neither of $B,B'$ containing the other, and suppose every point off $U$ lies in at most $3$ high supports. Put $W=B\cap B'$. Suppose
$$\lvert(A\setminus A')\setminus W\rvert<2^{\dim A-2},\qquad\lvert(A'\setminus A)\setminus W\rvert<2^{\dim A'-2},\qquad\lvert A\cap A'\cap W\cap U\rvert<2^{\max(\dim A,\dim A')-2}.$$
(The leftovers of $A$ and $A'$ outside their common part are, up to a quarter, absorbed by the pair $B,B'$.) Then $\min(\dim B,\dim B')\ge\max(\dim A,\dim A')+1$.

*Proof.* $A\cap A'$ is a proper subflat of $A$ or empty, so $\lvert A\setminus A'\rvert\ge2^{\dim A-1}$, and $\lvert A\cap W\rvert\ge\lvert(A\setminus A')\cap W\rvert>2^{\dim A-2}$. Since $A\cap W$ is a flat, $\lvert A\cap W\rvert\ge2^{\dim A-1}$; likewise $\lvert A'\cap W\rvert\ge2^{\dim A'-1}$. A point of $A\cap A'\cap W$ off $U$ lies in $A,A',B,B'$, i.e. in $4$ supports, so $A\cap A'\cap W\subseteq U$ and it has $<2^{\max-2}$ points. Hence $\lvert W\rvert\ge2^{\dim A-1}+2^{\dim A'-1}-\lvert A\cap A'\cap W\rvert>2^{\max(\dim A,\dim A')-1}$, and as $W$ is a flat, $\lvert W\rvert\ge2^{\max(\dim A,\dim A')}$. $W$ is a proper subflat of $B$ and of $B'$ (neither contains the other), so both have dimension $\ge\dim W+1$. $\square$

*Remarks.*
- If $B\subseteq B'$ then $W=B$ and only $\dim B'\ge\max+1$ follows; nested partners are the Haar-chain regime, where multiplicity grows with depth.
- **Consequence (Proved):** in a width-2 *pure merging ladder* (levels $\{A_t,A'_t\}$, each level's leftover absorbed by the next level's pair as in the lemma) one has $\min(\dim A_{t+1},\dim A'_{t+1})\ge\max(\dim A_t,\dim A'_t)+1$, so the length is $L\le n-T$. **Doubling at constant dimension is impossible in this model.** This is the precise form of 03's observation that Prop 3.1 "forced $\lvert A_{t+1}\rvert=4\lvert A_t\rvert$".
- The lemma does not cover leftovers absorbed by *side* pieces (pieces outside the ladder). Prop 1.4 treats side trees; side merging is again a merging ladder, so the lemma applies to it.

**Proposition 1.2 (growth-1 merging chain: exponential leakage at $K=3$). Proved.** Let $b\ge1$, $L\ge1$. Take coordinates $x_B$ ($\lvert B\rvert=b$) and fresh $u_t,v_t$ ($0\le t\le L$). Put $W_0=\F_2^B\times\{0\}$ and, for $0\le t\le L$,
$$A_t=W_t\cup(W_t+e_{u_t}),\qquad A'_t=W_t\cup(W_t+e_{v_t}),\qquad W_{t+1}=(W_t+e_{u_t})\cup(W_t+e_{v_t}).$$
Phases: $\omega_t\equiv1$, $\omega'_t\equiv1$ for $t\ge1$, and $\omega'_0=-(-1)^{x_{v_0}}$. Take $U=\emptyset$. Then:
1. $\dim W_t=b+t$, $\dim A_t=\dim A'_t=b+t+1$, and every point lies in at most $3$ supports;
2. the cells are $W_0$ (cover $\{0,0'\}$, row $a_0-a'_0$); $W_t+e_{u_t}$ and $W_t+e_{v_t}$ for $t<L$ (covers $\{t,t+1,(t+1)'\}$ and $\{t',t+1,(t+1)'\}$, rows $a_t+a_{t+1}+a'_{t+1}$ and $a'_t+a_{t+1}+a'_{t+1}$); and the private cells $W_L+e_{u_L}$, $W_L+e_{v_L}$. Every cell has size $\ge2^b$;
3. the large-cell system has trivial kernel, and the vector $a_t=a'_t=(-2)^{L-t}\varepsilon$ gives $\lVert f\rVert^2=2^{b+L+1}\lvert\varepsilon\rvert^2$. Hence the leakage (03 Def 4.0) satisfies $\Gamma\ge\lvert a_0\rvert/\lVert f\rVert=2^{(L-b-1)/2}$, and the own-scale ratio is $\lvert c_0\rvert/\lVert f\rVert=2^{L/2}$ ($c_0=2^{(b+1)/2}a_0$).

*Proof.* (1) $W_{t+1}=e_{u_t}+(\vec W_t\oplus\langle e_{u_t}+e_{v_t}\rangle)$ is a flat of dimension $\dim W_t+1$, and $A_t,A'_t$ add one fresh direction to $W_t$. Coordinates: $W_t\subseteq\{x_{u_s}=x_{v_s}=0\ (s\ge t)\}$, and for $t\ge1$ its points have exactly one of $x_{u_{t-1}},x_{v_{t-1}}$ equal to $1$. Take a point $x\in W_{t+1}$, $t+1\le L$. It lies in $A_{t+1},A'_{t+1}$ (they contain $W_{t+1}$), and in exactly one of $A_t,A'_t$ (according to which of $x_{u_t},x_{v_t}$ is $1$). It is not in $A_s,A'_s$ for $s\ge t+2$: those lie in $W_s\cup W_{s+1}$, whose points have one of $x_{u_{s-1}},x_{v_{s-1}}$ (resp. $x_{u_s},x_{v_s}$) equal to $1$, while $x$ has all of these equal to $0$ ($s-1\ge t+1$). It is not in $A_s,A'_s$ for $s\le t-1$: those lie in $W_s\cup W_{s+1}$ with $s+1\le t$, whose points have $x_{u_t}=x_{v_t}=0$. Points of $W_0$ lie only in $A_0,A'_0$, and points of $W_L+e_{u_L}$ only in $A_L$. So the multiplicity is $\le3$. The listed sets partition $\bigcup A_t$, since $A_t=W_t\sqcup(W_t+e_{u_t})$ and $W_{t+1}=(W_t+e_{u_t})\sqcup(W_t+e_{v_t})$.
(2) All ratios are $1$ except on $W_0$, where $\omega'_0=-1$ (there $x_{v_0}=0$); on $W_0+e_{v_0}$, $\omega'_0=+1$. Sizes: $\lvert W_t+e_{u_t}\rvert=2^{b+t}\ge2^b$.
(3) Going top-down, the private rows fix $a_L,a'_L$, and each pair of triple rows then fixes $a_t,a'_t$. So the kernel is trivial, and every generalised inverse $Q$ satisfies $QWRa=a$. For the stated vector: the $W_0$ row gives $a_0-a'_0=0$; each triple row gives $(-2)^{L-t}+2(-2)^{L-t-1}=0$; and $f=\varepsilon$ on the two private cells, each of size $2^{b+L}$. So $\lVert WRa\rVert=\lVert f\rVert$, and $\Gamma\ge\lvert a_0\rvert/\lVert f\rVert$. $\square$

*Reading.*
- In (2.1) of 03 each step has two partners, each **one** dimension larger, so the expansion factor is $2\cdot2^{-1/2}=\sqrt2$. 03 Prop 3.1 had pair cells, which forced growth $2$ and factor $1$. **So "doubling forces dimension growth, hence is harmless" is false: growth $1$ is forced (Lemma 1.1), but it only halves the exponent.**
- 03 Thm 4.1 needs $\Gamma\le\sqrt{MD_k(T)}/(KN)$. This fails as soon as $L\ge b+1+2\log_2(KN)$, which is possible whenever $b\le n/2-O(\log n)$ (dimensions run from $b+1$ to $b+L+1\le n$). The component has size $2L+2\gg T$, so it lies outside 03 Cor 4.4's range, consistently. **03 Question 4.6(i), in its $\Gamma$ form: answered positively (such components exist at $K=3$).**
- *Capture test:* it is harmless. All cells are large (sparse term of 41 Thm 3.3). A pocket can only be carved by $U$: every point of $A_0$ lies in $W_0\cup W_1$, where the cancellation is structural. And a $U$-carved pocket is certified by the closure lemma (Thm 2.1 below, or 02 Cor 2.3 applied to the carved flat). So the ill-conditioning never shows up as large values of $f$ at layer points. This is the prototype of the next section: **conditioning is the wrong quantity; what must be controlled is where cells are small.**
- *Exact version.* The integral web $g_t=g'_t=(-2)^{L-t}$ has value $\pm1$ on the top private cells, which are large and off the layer. So it is not an exact web vanishing off $\Lambda\cup U$ unless the top is killed. If the top is killed by more pieces, the chain continues; if by $U$, it costs $2^{b+L-T}$ low flats. With a pocket $R$ at the bottom normalised to $f=1$ there, the coefficients are $b_t=(-2)^{-t}$: globally deep ($v=-2L$), but **locally** shallow at $R$, since $J(R)=\{0\}$ and $v(b_0)=0$. Thm 2.4 certifies $R$ at $r=1$.

**Proposition 1.4 (branching gives only polynomial ill-conditioning). Sketch.** Suppose the leftover of a piece of amplitude $a$ is absorbed by a side tree: each node's leftover is split between $\le K-1$ children, the tree has depth $D$, and it ends in large private cells. By Lemma 1.1's counting, with no merging the leaf amplitudes are $\ge\lvert a\rvert(K-1)^{-D}$ on leaf cells of total size comparable to the root's leftover. So $\lVert f\rVert^2\ge c\,2^{m}\lvert a\rvert^2(K-1)^{-D}$, while the tree has $\ge(K-1)^D$ nodes. Hence the own-scale ratio is at most $C\,M$: **polynomial**. Exponential own-scale ill-conditioning needs merging. (Sketch: I did not write out the size bookkeeping when leaves have different dimensions.)

---

## 2. Cell closure: certifying small cells without conditioning

The idea: 41/02/03 certify a small-cell point through a **kernel web of the amplitude system**. That web's off-$U$ support can be huge (Prop 1.2), and its depth can be large (06 Remark 06.3). But every small cell has its **own** exact integral identity, built from the supports and phases alone, and that identity's off-$U$ support is the cell itself. Amplitudes never enter.

**Setting 2.0.** Fix $T'$. High pieces have dimension $>T'$; $\mathcal H$ is the set of high pieces. A **low intersection** is a nonempty $F_Q$ with $Q\subseteq\mathcal H$, $\lvert Q\rvert\ge2$, $\dim F_Q\le T'$. It is **minimal** if $F_{Q'}$ is high for every $Q'\subsetneq Q$ with $\lvert Q'\rvert\ge2$. Every low intersection lies in a minimal one. Let
$$U\ \supseteq\ (\text{low supports})\cup\bigcup\{\text{minimal low intersections}\},$$
covered by flats $F_u$ of dimensions $t_u$ (for instance the $M_L$ low supports and the $M_I$ minimal low intersections, all of dimension $\le T'$). Cells are taken off $U$. Let $K_\Lambda$ be the largest $\lvert J\rvert$ over small phase cells that meet $\Lambda$. No global multiplicity bound is assumed.

**Lemma 2.1 (cell identity). Proved.** Let $\alpha$ be a phase cell with cover $J$, base piece $j_0\in J$ and ratio vector $\rho\in\mu_4^{J}$. Put
$$H_\alpha\ =\ \sum_{\substack{S\subseteq\mathcal H\setminus J\\ \dim F_{J\cup S}>T'}}(-1)^{\lvert S\rvert}\prod_{j\in J\setminus j_0}\Big(\sum_{s=0}^3\big(\bar\rho_j\,\omega_j\bar\omega_{j_0}\big)^s\Big)\,\mathbf 1_{F_{J\cup S}}.$$
Then:
- (a) $H_\alpha$ is a $\Z[i]$-combination of functions $\varphi\mathbf 1_F$, where $F$ is a flat of dimension $\ge T'+1$ and $\varphi$ is a $\mu_4$ Clifford phase function on $F$. Hence $\hat H_\alpha\in(1+i)^{T'+1}\Z[i]$.
- (b) Off $U$, $H_\alpha=4^{\lvert J\rvert-1}\mathbf 1_\alpha$.

*Proof.* (a) $\mu_4$ Clifford phase functions on a fixed flat ($i^{\ell(y)}(-1)^{q(y)}$ in affine coordinates, up to a $\mu_4$ constant) form a group under multiplication, and restriction to a subflat preserves them. Each product term restricted to $F_{J\cup S}\subseteq F_J$ is such a function. Divisibility: 41 Lemma 4.4 (= the second part of 04 Lemma 4.1), term by term.
(b) Fix $x\notin U$. For $z\in\mu_4$, $\sum_{s=0}^3z^s=4\cdot[z=1]$, so on $F_J$ the product equals $4^{\lvert J\rvert-1}[\omega_j(x)/\omega_{j_0}(x)=\rho_j\ \forall j]$. Summing over **all** $S\subseteq\mathcal H\setminus J$ gives $\sum_S(-1)^{\lvert S\rvert}\mathbf 1_{F_{J\cup S}}(x)=\mathbf 1_{F_J}(x)\prod_{l\in\mathcal H\setminus J}(1-\mathbf 1_{A_l}(x))=[J(x)=J]$ (low pieces do not matter, since $x\notin U$). A dropped term has $F_{J\cup S}$ nonempty with $\dim\le T'$. If $S=\emptyset$ then $\lvert J\rvert\ge2$ (a single high piece has dimension $>T'$), so $F_J\subseteq U$ and $\alpha\subseteq U$, which is impossible. So $\lvert J\cup S\rvert\ge2$, $F_{J\cup S}$ is a low intersection, it lies in $U$, and the dropped term vanishes at $x$. Hence $H_\alpha(x)=4^{\lvert J\rvert-1}[J(x)=J,\text{ ratios}=\rho]=4^{\lvert J\rvert-1}\mathbf 1_\alpha(x)$. $\square$

**Theorem 2.2 (cell closure). Proved (needs referee).** In Setting 2.0, let $r=2K_\Lambda-1$ and suppose
$$T'+1\ \ge\ 2k+2\lceil\log_2S\rceil+2r .$$
Then every layer point of every small cell lies in $Y^{(r)}_k(U)$, and for every unimodular $\sigma$
$$N\,\mathrm{cap}(V;\psi_\sigma)\ \le\ 3\Big(\sum_uD_k(t_u)+\frac{N^2}S+\sum_u\sum_{i<r}D_{k+i}(t_u)\Big)\ \le\ 3+6r\sum_uD_{k+r-1}(t_u)\quad(S=N^2).$$

*Proof.* Frame (0.1) (37 Thm 1.3, phase-blind): $\sqrt{N\mathrm{cap}}\le\sqrt{\lvert\Lambda\cap U\rvert}+\sup_{f\in W}\lVert f\rVert_{1,\Lambda\setminus U}/\lVert f\rVert$ with $W=\mathbf 1_{U^c}V_{\rm hi}$; here $U$ contains the low supports. Fix $f\in W$. Every point of $\Lambda\setminus U$ is uncovered (then $f=0$), or in a large cell, or in a small cell.
- *Large cells.* On a cell, $f=\beta_\alpha\omega_{j_0}$ with $\sum_\alpha\lvert\alpha\rvert\lvert\beta_\alpha\rvert^2\le\lVert f\rVert^2$ (03 §0). By Cauchy–Schwarz, $\sum_{\lvert\alpha\rvert\ge S}\lvert\beta_\alpha\rvert\lvert\alpha\cap\Lambda\rvert\le\lVert f\rVert(\sum\lvert\alpha\cap\Lambda\rvert^2/\lvert\alpha\rvert)^{1/2}\le\lVert f\rVert N/\sqrt S$.
- *Small cells.* Take $\alpha$ small and $y\in\alpha\cap\Lambda$. Apply 02 Lemma 5.2 (refereed Correct by 06) to $H=H_\alpha$ with $U$ as above and $m=T'+1$ (Lemma 2.1(a)). By Lemma 2.1(b), $E=\mathrm{supp}H\setminus U=\alpha$, so $a=\lceil\log_2\lvert\alpha\rvert\rceil\le\lceil\log_2S\rceil$. Also $v(H(y))=v(4^{\lvert J\rvert-1})=4\lvert J\rvert-4\le2r-1$. The hypothesis $m\ge2k+2a+2r$ holds, so $y\in Y^{(r)}_k(U)$. All of these points lie in the **one** set $Y^{(r)}_k(U)$, so by Cauchy–Schwarz they contribute $\le\sqrt{\lvert Y^{(r)}_k(U)\rvert}\lVert f\rVert$.
- $\lvert\Lambda\cap U\rvert\le\sum_uD_k(t_u)$ (04 Lemma 2.1), and $\lvert Y^{(r)}_k(U)\rvert\le\sum_u\sum_{i<r}D_{k+i}(t_u)$ (02 Lemma 5.1).

Square with $(x+y+z)^2\le3(x^2+y^2+z^2)$. $\square$

*Remarks.*
- **No amplitudes, no rooting, no leakage $\Gamma$, no kernel webs, no 2-adic depth of kernels.** Everything of 03 §§2–4 that concerns amplitude propagation is bypassed. Doubling chains, deep unit systems (06 Remark 06.3) and Prop 1.2 are irrelevant to this bound.
- **Support-small cells cost $r=1$.** If the support cell $\sigma_J$ is small, use $H=\sum_{S:\dim F_{J\cup S}>T'}(-1)^{\lvert S\rvert}\mathbf 1_{F_{J\cup S}}$, which equals $\mathbf 1_{\sigma_J}$ off $U$ (valuation $0$). So $K_\Lambda$ need only be taken over small phase cells that sit inside **large** support cells: these are the cells produced by phase splitting (Kerdock / $\Z_4$-ladder type), not by holes.
- **No global multiplicity bound.** Multiplicity enters only through $K_\Lambda$ (layer points in phase-split cells). Points of huge multiplicity cost nothing unless they create low intersections.
- **$K=2$ check.** If the multiplicity is $\le2$ off the low supports, then every low intersection with $\lvert Q\rvert\ge3$ already lies in $U$, the minimal ones are pairs ($M_I\le\binom M2$), and $K_\Lambda\le2$. So $N\,\mathrm{cap}\le C(M+M^2)D_{k+2}(T')$ and $M=\tilde\Omega(n^{k/2})$. This is 41 Cor 4.8 / 02 Cor 4.2, now with no rooting at all; 02 Thm 5.3 ($\tilde\Omega(n^k)$) is stronger at $K=2$ because its webs also absorb the low pairs.

**Corollary 2.3 ($k=5$: the low-triangle class). Proved.** Let $M_{\ge3}$ be the number of minimal low intersections with $\lvert Q\rvert\ge3$ (with $T'=2k+4\lceil\log_2N\rceil+2r=20\log_2n+4K_\Lambda+O(1)$ and $S=N^2$). A $\delta$-approximant of $D^n_5$ with $M$ pieces satisfies
$$M+\tbinom M2+M_{\ge3}\ \ge\ \frac{(1-\delta^2)N-3}{6\,r\,D_{4+r}(T')},\qquad r=2K_\Lambda-1 .$$
- If $K_\Lambda=O(1)$ and $M_{\ge3}\le N/\log^{C}n$ (with $C$ large enough): $M\ge c\,n^{5/2}/\mathrm{polylog}(n)$.
- If $K_\Lambda\le c\log n/\log\log n$: $D_{4+r}(T')\le n^{2c+o(1)}$, so $M\ge n^{5/2-c-o(1)}$ as long as $M_{\ge3}\le n^{5-2c-\eta}$. **Superquadratic for $c<1/2$.**

*Proof.* Thm 2.2 with $U$ covered by the $\le M$ low supports and the minimal low intersections (at most $\binom M2$ pairs plus $M_{\ge3}$ others), all of dimension $\le T'$, and $D_{k+i}\le D_{k+r-1}$. $\square$

*What the class contains* (each by inspection of low intersections; details in §5): 02's $K=2$ class (at exponent $5/2$); both doubling chains (03 Prop 3.1, Prop 1.2 here) with any $U$-carved pockets; crowded dimension ladders of high pieces whose pairwise intersections are high or pairwise-low; the $\Z_4$ ladder and double Haar chains of depth $\le c\log n/\log\log n$; Kerdock clusters of $\le c\log n/\log\log n$ phases. What it excludes: padding ($M_I$ is superpolynomial, §4.3), deep phase carving ($K_\Lambda$ large), and triangle-rich arrangements.

### 2.4 The exact setting (coordinator priority)

Write an exact decomposition in 04's unnormalised form $\mathbf 1_{\Lambda_k}=\sum_lb_l\omega_l\mathbf 1_{A_l}$ with $b\in\mathbb Q(i)$. Take $U$ as in Setting 2.0. Off $U$ the low pieces vanish, so the high part $f=\sum_{j\in\mathcal H}b_j\omega_j\mathbf 1_{A_j}$ equals $\mathbf 1_{\Lambda\setminus U}$ **exactly**. For $J\subseteq\mathcal H$ put $e_J=\max(0,-\min_{j\in J}v(b_j))$: the 2-adic depth of the coefficients **of the pieces in $J$ only**. For $y\in\Lambda\setminus U$ write $J=J(y)$.

**Theorem 2.4 (exact cell closure with local depth). Proved (needs referee).** Let $r_0\ge1$ and $T'+1\ge2k+2\lceil\log_2N\rceil+2r_0$. Call $y\in\Lambda\setminus U$ **resolved** if
$$\min\Big(2\lvert J(y)\rvert-1,\ \big\lceil(e_{J(y)}+1)/2\big\rceil\Big)\ \le\ r_0 .$$
Then every resolved $y$ lies in $Y^{(r_0)}_k(U)$. Hence
$$\#\{\text{unresolved }y\}\ \ge\ N-2r_0\sum_uD_{k+r_0-1}(t_u).$$

*Proof.*
1. *Cells meeting $\Lambda$ lie in $\Lambda$.* On a phase cell, $f=\omega_{j_0}\sum_{j\in J}b_j\rho_j$, so $f/\omega_{j_0}$ is constant on the cell. At a layer point it equals $1/\omega_{j_0}\ne0$, so $f\ne0$ on the whole cell, and $f=\mathbf 1_{\Lambda\setminus U}$ forces the cell into $\Lambda$. So every cell meeting $\Lambda$ has $\le N$ points, and so does $\Lambda\cap\sigma_J$.
2. *Route A (phases), $r=2\lvert J\rvert-1$.* This is Lemma 2.1 with $E=\alpha\subseteq\Lambda$: $a\le\lceil\log_2N\rceil$ and $v=4\lvert J\rvert-4\le2r-1$.
3. *Route B (the decomposition's own coefficients), $r=\lceil(e_J+1)/2\rceil$.* Put
$$H_y=(1+i)^{e_J}\sum_{j\in J}b_j\omega_j\sum_{\substack{S\subseteq\mathcal H\setminus J\\\dim F_{J\cup S}>T'}}(-1)^{\lvert S\rvert}\mathbf 1_{F_{J\cup S}}.$$
Its coefficients lie in the local ring $\Z[i]_{(1+i)}$ (odd denominators allowed). As in Lemma 2.1(b), off $U$ it equals $(1+i)^{e_J}f\mathbf 1_{\sigma_J}=(1+i)^{e_J}\mathbf 1_{\Lambda\cap\sigma_J}$. So $E=\Lambda\cap\sigma_J$ has $\le N$ points, and $v(H_y(y))=e_J\le2r-1$.

   02 Lemma 5.2 holds verbatim over $\Z[i]_{(1+i)}$: its proof only compares valuations of $\sum_xH P_1p_2$. This is the same extension 04 Thm 4.2 uses. Divisibility $\hat H_y\in(1+i)^{T'+1}\Z[i]_{(1+i)}$ holds term by term (41 Lemma 4.4).
4. *Counting.* $Y^{(r)}$ is increasing in $r$, so all resolved points lie in $Y^{(r_0)}_k(U)$. Then $N\le\lvert\Lambda\cap U\rvert+\lvert Y^{(r_0)}_k(U)\rvert+\#\text{unresolved}$. Use 04 Lemma 2.1 and 02 Lemma 5.1. $\square$

*Why local depth is the right notion.* 04 Thm 4.2 uses the global high depth $e_H(T)$ and needs $T\gtrsim(k/2)e_H$ (the $k/2$ gap, Q 4.4). Route B has **no $k/2$ gap**: the isolating factor is a product of flats (inclusion–exclusion), not a degree-$k$ twist, and the degree-$k$ part is absorbed by the mod-$2^r$ closure at cost $D_{k+r-1}$. It also uses only the coefficients of the $\le\lvert J(y)\rvert$ pieces through $y$. The price is the low intersections in $U$, which 04 Thm 4.2 does not pay.

**Corollary 2.5 ($k=5$, exact). Proved.** Suppose $\mathbf 1_{\Lambda_5}=\sum_{l\le M}b_l\omega_l\mathbf 1_{A_l}$ with $M\le n^{2+\epsilon}$, $\epsilon<1/2$. Take $T'=10\log_2n+2r_0+O(1)$ and $r_0=\lfloor(1-2\epsilon-\eta)\log_2n/\log_2T'\rfloor$. Then (for $n$ large) either
- (a) $M_{\ge3}\ge N/(8r_0D_{4+r_0}(T'))=n^{4+2\epsilon+\eta-o(1)}$ minimal low $\ge3$-fold intersections of high supports exist; or
- (b) at least $N/2$ layer points $y$ are unresolved: $\lvert J(y)\rvert>(r_0+1)/2$ **and** $e_{J(y)}\ge2r_0$.

*Proof.* Thm 2.4 with $\sum_uD_{4+r_0}(t_u)\le(M+M^2+M_{\ge3})D_{4+r_0}(T')$, and $2r_0(M+M^2)D_{4+r_0}(T')\le n^{4+2\epsilon}T'^{r_0+5}\le n^{5-\eta+o(1)}=o(N)$. $\square$

*Reading.* Compared with 04 Cor 4.3(c) ("the high part must be deep at every scale up to $n^{3/5}$"), (b) says where and how. The depth must sit **at the layer points themselves**, carried by the few pieces through each such point. And every such point must be crowded, with $\gtrsim\log n/\log\log n$ high pieces through it. Exact doubling chains, exact carving chains and exact deep unit systems are all resolved (their pocket points have local depth $0$; Prop 1.2, *Exact version*). The survivors are points where many phases on high flats cancel coherently, i.e. phase carving (Kerdock-dual / $E(6)^{\otimes t}$ type: isolating a point on a $d$-flat by Clifford phases needs depth $\ge d$ by 41 Lemma 4.4).

---

## 3. Ladders

### 3.1 Dyadic-gap form: what an uncertified cell must look like

Thm 2.2 pays for **all** low intersections up front. Alternatively, keep only the low supports in $U$ and let the low sub-intersections of a cell's ambient flat go into Lemma 5.2's exceptional set $E$. They cost nothing, provided they are small compared with $2^{d/2}$.

**Theorem 3.1 (dyadic gap). Proved.** Let $U$ be the union of the low supports (dimension $\le T$), and suppose every point off $U$ lies in $\le K$ high supports. For a small phase cell $\alpha$ with cover $J$ and a number $d\le\dim F_J$, put
$$E_d(\alpha)=\alpha\cup\bigcup\big\{F_{J\cup S}\setminus U:\ S\ne\emptyset,\ \dim F_{J\cup S}<d\big\}.$$
If $d\ge2k+2\lceil\log_2\lvert E_d(\alpha)\rvert\rceil+2r$ with $r=2\lvert J\rvert-1$, then $\alpha\cap\Lambda\subseteq Y^{(r)}_k(U)$.
Consequently
$$\sqrt{N\mathrm{cap}}\ \le\ \sqrt{M_LD_k(T)}+\frac N{\sqrt S}+\sqrt{(2K-1)M_LD_{k+2K-2}(T)}+\sqrt{\lvert\Lambda\cap\mathcal B\rvert},$$
where $\mathcal B$ ("ungapped") is the union of the small cells for which no admissible $d$ exists.

*Proof.* Take $H$ = the terms of $H_\alpha$ (Lemma 2.1) with $\dim F_{J\cup S}\ge d$. Then $\hat H\in(1+i)^d\Z[i]$. Off $U$, $H=4^{\lvert J\rvert-1}\mathbf 1_\alpha$ minus the dropped terms, which are supported on the $F_{J\cup S}$ with $\dim<d$. So $\mathrm{supp}H\setminus U\subseteq E_d(\alpha)$. A point $y\in\alpha$ lies in no $A_l$ with $l\notin J$, hence in no dropped term, so $H(y)=4^{\lvert J\rvert-1}$. Apply 02 Lemma 5.2. The capture bound: as in Thm 2.2, with the ungapped layer points bounded by Cauchy–Schwarz. $\square$

**Anatomy of an ungapped cell (Proved from Thm 3.1).** The number of sub-intersections $F_{J\cup S}$ is $\le M^{K-\lvert J\rvert}$. So if $\alpha\subseteq\mathcal B$, then for **every** $d\in[d_0,\dim F_J]$ (where $d_0=2k+2r+2\lceil\log_2S\rceil+4$) some proper sub-intersection of $F_J$ off $U$ has dimension in
$$\Big[\tfrac d2-k-r-2-(K-1)\log_2M,\ d\Big).$$
(If no $d$ is admissible then $\lvert E_d\rvert>2^{(d-2k-2r)/2-1}\ge2S$ for $d\ge d_0$, so the sub-intersections below $d$ have total size $>2^{(d-2k-2r)/2-2}$, and there are at most $M^{K-1}$ of them.)
So the dimensions of the sub-intersections of $F_J$ form a **geometric ladder**, with each rung at least about half the next, from about $\log S$ up to $\dim F_J/2$. For $\lvert J\rvert=1$, $F_J=A_j$ is a single high piece: an ungapped private cell of $A_j$ needs $A_j$ to be cut by other high pieces at every dyadic scale. That is only $\approx\log_2(\dim A_j/\log n)$ rungs, which is cheap for an adversary.

*Comparison with 04 Thm 7.4.* 04's crowded ladder (under GPC) is a ladder of **piece dimensions** with **additive** gaps $(1+\sigma)\log_2M$ across $[C\log n,n^{3/5-2\epsilon}]$. Thm 3.1's is a ladder of **intersection dimensions below one cell**, with **multiplicative** gaps, and it is unconditional (bounded $K$). Neither implies the other.

### 3.2 Crowded ladders are closed unless they create low intersections or phase splitting

Take any family whose high pieces form a crowded dimension ladder in 04's sense (levels at every $g=O(\log n)$ step across $[C\log n,n^{3/5}]$).
- 04 Thm 7.4 requires each level's **lower** supports to cover a $M^{-\sigma}$ fraction of the next level's flat. In Thm 2.2 the pieces of dimension $\le T'=O(\log n)$ are in $U$ at no extra cost, and the higher levels interact only through **high-high intersections**. Those enter Thm 2.2 only if they are low-dimensional.
- **Hence (Proved, from Cor 2.3):** a crowded ladder with $K_\Lambda=O(1)$ whose minimal low $\ge3$-fold intersections number $\le N/\mathrm{polylog}$ captures $\le C(M+M^2)\mathrm{polylog}/N$. At $M\le n^{2.5-\epsilon}$ this is $o(1)$. The ladder structure, its conditioning and its dimension profile play no role.
- **Nested ladders** (36 §3, double Haar): the intersections are the smaller pieces themselves, so there are no low intersections beyond low pieces. But the layer cover size is the nesting depth, so $K_\Lambda$ can be large when the phases split the (large) support cells $A_i\setminus A_{i+1}$ into tiny joint levels. Such ladders fall outside Thm 2.2 through $K_\Lambda$ only. They are closed by re-basing (36 Thm 2.1, 40), which is the known route.
- **Using the $k=5$ range** (task item 2): 05 Cor 1.3 forces $\Omega(N)$ layer points into pieces of dimension $\ge n^{3/5-\epsilon}$. For points in private cells of such pieces, Thm 3.1 then demands a geometric sub-intersection ladder spanning $[C\log n,\tfrac12n^{3/5-\epsilon}]$, i.e. only $\ge(\tfrac35-o(1))\log_2n$ rungs. **The range buys a longer ladder, but a geometric ladder of length $\log n$ costs the adversary only $O(\log n)$ extra pieces per piece. I found no counting argument that turns this into $n^{2+\epsilon}$; the range is not the lever at bounded $K$. The lever is Thm 2.2's count of low intersections.**

---

## 4. Exact kernels, near-kernels, and what is left (task item 3)

### 4.1 The split that works is spatial, not spectral
The task asked whether 02's closure (exact parity) or 04's 2-adic closure can be applied to the **exact** kernel part of a ladder, leaving only the near-kernel part. Answer (Proved, via §2): **yes, and more.**
- The amplitude-space split (exact kernel + generalised inverse, 03 Thm 4.1) is the wrong split. The exact kernel webs of a ladder can have huge off-$U$ support (Prop 1.2: large top cells) and large depth (06.3). The near-kernel part can have exponential leakage (Prop 1.2).
- The spatial split works: **every** small cell carries its own exact identity (Lemma 2.1), whatever the amplitudes. This identity is exact even when the vector $f$ is only a near-kernel vector of the large-cell system. So:

**Proposition 4.1 (what near-kernels can capture). Proved.** In Setting 2.0, for every $f\in W$ (in particular any near-kernel vector of any component, at any conditioning),
$$\lVert f\rVert_{1,\Lambda\setminus U}\ \le\ \Big(\frac N{\sqrt S}+\sqrt{\lvert Y^{(r)}_k(U)\rvert}+\sqrt{\lvert\Lambda\cap\mathcal R\rvert}\Big)\lVert f\rVert,$$
where $\mathcal R$ is the union of the small phase cells with $\lvert J\rvert>K_0$ inside large support cells, and $r=2K_0-1$. So, relative to $U$ (the low supports and low intersections), near-kernel directions capture only through (R1) phase-split cells with more than $K_0$ covers.
*Proof.* Thm 2.2's proof, applied to the cells outside $\mathcal R$ (support-small cells at $r=1$; Remark after Thm 2.2), with the points of $\mathcal R$ bounded by Cauchy–Schwarz. $\square$

### 4.2 The two residuals
After §2, a cheap approximant of $D^n_5$ ($M\le n^{2+\epsilon}$) must have one of:
- **(R1) phase splitting at many covers.** $\Omega(N)$ layer points in small phase cells with $\lvert J\rvert\gtrsim\log n/\log\log n$ inside large support cells. The model is the $\Z_4$ ladder / double Haar chain (depth = multiplicity) and Kerdock clusters. In the exact setting (Cor 2.5(b)) these points must also be locally 2-adically deep.
- **(R2) low-intersection richness.** $\ge N/\mathrm{polylog}$ minimal low $\ge3$-fold intersections of high supports. In the dyadic form (Thm 3.1): $\Omega(N)$ layer points in cells whose ambient flat is cut at every dyadic scale.

Doubling chains (03 Q 4.6(i)), deep unit systems (Q 4.6(ii)) and crowded additive ladders (04 Thm 7.4) are **not** residuals by themselves. They matter only if they produce (R1) or (R2).

### 4.3 Padding lands in (R2), and must
- $\mathcal H_0$-padding ($n$ hyperplanes $\{x_i=0\}$): $F_Q=\{x_Q=0\}$ is low iff $\lvert Q\rvert\ge n-T'$, and the minimal ones are the $\binom n{T'}$ sets with $\lvert Q\rvert=n-T'$. Their union is the Hamming ball $\{\lvert x\rvert\le T'\}\supseteq\Lambda_5$. So $U\supseteq\Lambda$ and Thm 2.2 is vacuous.
- $\mathcal H_1$-padding ($\{x_i=1\}$): the union of the low intersections is the ball of radius $T'$ around $1^n$. It has no layer points, but $\mathrm{cl}_k$ of a Hamming ball of radius $\ge k$ is all of $\F_2^n$ (a degree-$\le k$ polynomial vanishing on such a ball vanishes identically). So $Y^{(1)}_k(U)\supseteq\Lambda$: vacuous again. The E-trick of Thm 3.1 does not help: the ball's intersection with a piece is far too large.
- This is 43 Cor 3.3 in the present language: adding pieces can only add low intersections, and the Hamming-ball closure is everything. **Any extension of Thm 2.2 to all approximants must treat near-full pieces separately.** Their low intersections need $\ge(n-T')/\mathrm{codim}$ pieces, so they sit at points of multiplicity $\gtrsim n/\log n$. That is 47's coset-lemma territory (47 Thm 4.4, conditional on 47.1).

### 4.4 Exact setting: the one open mechanism
In the exact setting, near-kernels vanish (coordinator note: 07 Prop 07.1, exact rank suffices for $T$). Cor 2.5 leaves (R2) and the exact form of (R1): $\Omega(N)$ layer points $y$ with $\gtrsim\log n/\log\log n$ high pieces through $y$ whose coefficients have 2-adic depth $\gtrsim\log n/\log\log n$, and the depth is **local**.
- Known instances: single-flat phase carving. $E(6)^{\otimes t}$: $7^t$ phases through $y$, depth $6t$. Kerdock-dual clusters: $2^{d/2}$ phases, depth $d$ (41 Lemma 4.4). Both need many phases through **one** layer point. The number of such points per cluster is small (single-flat clusters capture polylog, 04 Thm 4.2 / 39 Cor 2.4).
- **Question 4.2 (sharp form of the exact residual).** Can an exact decomposition with $M\le n^{2+\epsilon}$ high pieces have $\Omega(N)$ layer points $y$ with $\lvert J(y)\rvert\ge r_0$ and local depth $e_{J(y)}\ge2r_0$, where $r_0=c\log n/\log\log n$, and few low $\ge3$-fold intersections? Counting: $\sum_y\lvert J(y)\rvert\le\sum_j\lvert A_j\cap\Lambda\rvert$, so the average layer multiplicity is $\ge r_0$ over $N$ points. This needs $\sum_j\lvert A_j\cap\Lambda\rvert\ge r_0N$, which is not forbidden: padding-type near-full pieces do exactly this. So Question 4.2 is really about **deep coherent phases** at many layer points at once, i.e. a multi-point, multi-flat version of $E(h)$. That is 04's GPC in exact form.

---

## 5. Adversary tests (Thm 2.2 / Thm 2.4)

| family | low intersections | $K_\Lambda$ | verdict |
|---|---|---|---|
| 03 Prop 3.1 chain; Prop 1.2 chain | none (all intersections are the $W_t$ and the halves, of dimension $\ge b>T'$) | $\le3$; all cells large | in class; harmless. $U$-carved pockets are certified (Lemma 2.1 with $\lvert J\rvert=1$) |
| $\Z_4$ ladder (47 Prop 2.1), $2m$ full-support phases | none (all supports are $\F_2^n$) | $2m$ | in class iff $2m\le c\log n/\log\log n$; then $\mathrm{cap}\le CM\,\mathrm{polylog}/N$. Consistent with 47 Prop 2.3. Larger $m$: (R1) |
| double Haar chain (37 Prop 4.1), nested ladders (36 §3) | only the pieces themselves; the low ones are in $U$ | nesting depth | (R1) at large depth; closed by re-basing (36). At bounded depth: in class |
| padding $\mathcal H_0$ / $\mathcal H_1$ (43) | Hamming ball of radius $T'$ | $K_0+5$ at layer points ($\mathcal H_1$) | vacuous (§4.3), as it must be |
| $E(6)^{\otimes t}$ gadget (53) | none | $7^t$ | pieces have dimension $6t$ while $T'\ge4\cdot7^t$: low, paid by coverage. As high pieces it is (R1) / exact (b) |
| Kerdock-dual cluster, $\mu$ phases on a $d$-flat | none | $\mu$ | in class iff $\mu\le c\log n/\log\log n$; otherwise (R1). Consistent with single-flat polylog capture |
| random doubled subcubes (41 Prop 2.1) | pair intersections $Q_i\cap Q_{i'}$ have dimension $\approx m^2/n<1$: low pairs; triples lie inside them, so $M_{\ge3}=0$ | $O(\log n)$ on the layer; its cells are support-small or rigid | $\mathrm{cap}\le C(M+M^2)\mathrm{polylog}/N$: consistent (it needs $M\approx n^{5/2}$ to cover $\Lambda_5$ anyway) |
| chain tiling (04 Prop 3.1) | the $B_j$ are disjoint; low $B_j$ are in $U$ | $1$ | $x_0$'s cell $\{x_0\}$ is certified ($x_0\in\mathrm{cl}_k(U)$, since $U\supseteq$ a $T'$-flat minus $x_0$). Consistent |
| two Miquelian planes / random blocks (43) | block intersections are $\le2$-point sets: low pairs | $O(\log n)$ | pairs cost $\le M^2$: consistent (capture tiny) |
| 06 Remark 06.3 deep unit system | whatever its realisation | $\le3$ | irrelevant: Thm 2.2 never uses webs |

No family in the zoo contradicts Lemma 2.1, Thm 2.2, Thm 2.4 or Thm 3.1.

---

## Hand-back

**Main results.**
1. **Lemma 1.1 (Proved): merging forces growth.** If two pieces hand their leftovers to one pair $B,B'$ (multiplicity $\le3$), then $\min(\dim B,\dim B')\ge\max(\dim A,\dim A')+1$. So pure merging ladders cannot double at constant dimension. This is the literal answer to 03 Q 4.6(i).
2. **Prop 1.2 (Proved): growth 1 is not harmless.** A $K=3$ merging chain of $2L+2$ flats (dimensions $b+1,\dots,b+L+1$, all cells large, trivial kernel) has leakage $\Gamma\ge2^{(L-b-1)/2}$ and own-scale ratio $2^{L/2}$. So 03 Thm 4.1's leakage hypothesis fails for natural $K=3$ families, and **no $K\ge3$ class theorem can come from $\Gamma$ alone**. It is harmless for capture: every cell is large, and pockets must be carved by $U$. Prop 1.4 (Sketch): branching trees give only polynomial ill-conditioning; only merging is exponential.
3. **Lemma 2.1 + Thm 2.2 (Proved, needs referee): cell closure without conditioning.**
   - Every small phase cell $\alpha$ has an exact $\Z[i]$ identity $H_\alpha$: inclusion–exclusion over the high supports times $\mu_4$ level projectors. Its terms are Clifford phases on flats of dimension $>T'$, and off $U$ it equals $4^{\lvert J\rvert-1}\mathbf 1_\alpha$.
   - With 02 Lemmas 5.1–5.2 this certifies every small-cell layer point into one set $Y^{(2K_\Lambda-1)}_k(U)$, for arbitrary amplitudes.
   - Result: $N\mathrm{cap}\le3+6r\sum_uD_{k+r-1}(t_u)$, where $U$ covers the low supports **and the minimal low intersections of high supports**, $r=2K_\Lambda-1$, and $T'=2k+4\log_2N+2r$.
   - No leakage, rooting, kernel webs, kernel depth or global multiplicity bound. Support-small cells cost $r=1$.
4. **Cor 2.3 (Proved), $k=5$ class:** $M+\binom M2+M_{\ge3}\ge N/(6rD_{4+r}(T'))$. So families with $K_\Lambda\le c\log n/\log\log n$ and few ($\le n^{5-2c-\eta}$) minimal low $\ge3$-fold intersections need $M\ge n^{5/2-c-o(1)}$. **Superquadratic for $c<1/2$.** It contains both doubling chains, crowded ladders of high pieces, and bounded-depth $\Z_4$ ladders and Kerdock clusters.
5. **Thm 2.4 + Cor 2.5 (Proved, needs referee), EXACT setting (coordinator priority).**
   - Cells meeting $\Lambda$ lie in $\Lambda$. A layer point $y$ is certified at level $r_y=\min(2\lvert J(y)\rvert-1,\lceil(e_{J(y)}+1)/2\rceil)$, where $e_J$ is the 2-adic depth of the coefficients of the pieces through $y$ **only**.
   - This route has no $k/2$ gap, unlike 04 Thm 4.2.
   - Exact doubling chains, exact carving chains and exact deep unit systems (06.3) are all certified: their pocket points have local depth $0$.
   - Cor 2.5 ($k=5$, $M\le n^{2+\epsilon}$): either $\ge n^{4+2\epsilon+\eta-o(1)}$ minimal low $\ge3$-fold intersections exist, or $\ge N/2$ layer points have $>r_0/2$ high pieces through them with local depth $\ge2r_0$, where $r_0=(1-2\epsilon-\eta)\log n/\log\log n$. This sharpens 04 Cor 4.3(c) from "deep at every scale" to "locally deep and locally crowded at most layer points".
6. **Thm 3.1 (Proved): dyadic-gap form.** A small cell is certified as soon as the sub-intersections of its ambient flat have one dyadic gap. So uncertified cells need geometric intersection ladders. With $U$ = the low supports only, this avoids paying for low intersections.
7. **Prop 4.1 (Proved):** near-kernel directions, at any conditioning, capture only through (R1) phase-split cells with many covers. Everything else is certified.
8. **Padding (§4.3, Proved):** it creates a Hamming ball of low intersections, whose $k$-closure is all of $\F_2^n$. Thm 2.2 is vacuous there, as the barrier requires. Near-full pieces must be treated separately (47's coset lemma).

**Answers to the three items.**
- (1) "No doubling at constant dimension": true for pure merging ladders (Lemma 1.1). But the conclusion wanted from it (harmlessness) is false at growth 1 (Prop 1.2). The obstacle is circumvented rather than solved: Thm 2.2 does not look at amplitudes.
- (2) Crowded ladders: closed at bounded $K_\Lambda$ unless they create $\ge N/\mathrm{polylog}$ low $\ge3$-fold intersections (§3.2). The $k=5$ range gives no extra leverage at bounded $K$. Nested ladders escape only through $K_\Lambda$ and are re-basable (36).
- (3) Exact vs near-kernel: the right split is spatial (cells), not spectral. Exact cell identities certify every small cell. Near-kernels are confined to (R1). In the exact setting only locally deep, locally crowded points survive.

**Best exponent at $k=5$.** $M\ge n^{5/2-o(1)}$ for families with bounded (or $o(\log n/\log\log n)$) layer cover size in phase-split cells and $\le N/\mathrm{polylog}$ minimal low $\ge3$-fold intersections (Cor 2.3). The same holds for exact decompositions in the corresponding class (Cor 2.5), which counts toward $\chi(T^{\otimes m})$ for that class via 07 Prop 07.1. Nothing for all approximants.

**Next step.**
1. **Referee** Lemma 2.1, Thm 2.2, Thm 2.4 (short; the only inputs are 02 Lemmas 5.1–5.2, 41 Lemma 4.4, frame (0.1)). Check the claim that dropped low terms vanish off $U$, and the extension of 02 Lemma 5.2 to $\Z[i]_{(1+i)}$ coefficients.
2. **Attack (R2), low $\ge3$-fold intersections.** Try the same cell-identity trick **inside a high pair intersection** $F_{ij}$, treating the triangles $F_{ij}\cap A_l$ as low pieces of the restricted family, to replace the count $M_{\ge3}$ by a coverage count. Also try absorbing the low pairs by 02's $K=2$ webs: that would lift Cor 2.3 from $n^{5/2}$ to $n^5/\mathrm{polylog}$.
3. **Attack (R1) in exact form (Question 4.2):** can $\Omega(N)$ layer points each carry $\gtrsim\log n/\log\log n$ high pieces with local 2-adic depth $\gtrsim\log n/\log\log n$? This is a multi-point, multi-flat exact $E(h)$ problem; single-flat clusters handle only polylog points.
4. **Near-full pieces:** combine Thm 2.2 (for pieces of codimension $>C\log n$) with 47's coset lemma (for near-full pieces), so that the padding-type Hamming balls never enter $U$.

**Needs from other routes.** Agent 10 (exact): Thm 2.4 / Cor 2.5 is the local-depth version of 04 Thm 4.2 with no $k/2$ gap; please check it against your exact webs. Referee of 03: Prop 1.2 here refutes the hope that $K=3$ doubling is harmless in the $\Gamma$ sense (03 Thm 4.1 itself is unaffected). Agent 04/GPC: (R1) in exact form is a multi-point $E(h)$ question.
