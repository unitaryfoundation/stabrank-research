# Route 25: the local cross-frame bound (21 Conj 5.3) and family 4.9

**Status (2026-09-27): DONE; see Hand-back.**
- Conj 5.3 as stated is **Refuted**, by a one-piece counterexample.
- Its corrected form is stated as Conj 1.3.
- The hull in 21 Prop 3.4 may be replaced by the hull of $U_1\cap U_2$, with cores in place of block sums (Prop 2.1, Proved).
- Family 4.9 is made explicit on $\Lambda_3$: it covers a constant fraction of the layer, has $M\le8n^{2+\epsilon}$, and every piece is crowded. Its capture is $2^{-\Omega(\sqrt n)}$ (Thm 5.2, Proved). It is **not** a counterexample.
- The right unit is the phase-coherent cluster, not the segment.

Labels: **Proved** (full proof here, or a one-line reduction to a refereed lemma), **Sketch**, **Conjecture**, **Refuted**. Notation as in `21-wild-charge.md` and `10-webs.md`: $N=\binom nk$, $D(d)=\binom d{\le k}$, $F=\rho_k/N$, pieces $\tau=2^{-m/2}\omega\mathbf 1_A$, $\hat F_S$, $\hat P_S$, $\Sigma(R)$ (10 Lemma 1.3). For a global stabilizer frame $Q$ and a piece $\tau$, $R_Q(\tau)$ is the radical of $\bar Q\omega$ on $\vec A$ (21 §0). For a stabilizer phase $\psi$ on a flat $Z$, $\mathrm{rk}(\psi)=\dim Z-\dim R(\psi)$.

## 0. Verdict

1. **Conj 5.3 is false as stated (Prop 1.1, Refuted).** Take one piece that is tame of order $m/2$ for two frames differing by full rank on its support. Then $r_{12}=0$ and the conjecture predicts $\epsilon^2\le\mathrm{poly}\cdot2^{-m/2}$, but $\epsilon=1$. The flaw: $r_{12}$ uses the radical of the *frame difference* $\bar Q_1Q_2$, when the right quantity is the *cross-radical* $R_{Q_1}(\tau_l)$ of each piece. Lemma 3.5 only bounds the cross-radical from below. The corrected statement is Conj 1.3, which is exact for singletons (21 Lemma 2.1).
2. **Intersection-hull cross-frame bound (Prop 2.1, Proved).** In 21 Prop 3.4 the flat $Z$ need only contain $U_1\cap U_2$, not $U_2$. The block sums may be replaced by any subspaces $R^{(i)}$ ("cores") whose dual cosets cover the Fourier supports:
$$\epsilon_{12}^2\ \le\ s_1s_2\,2^{\,\mathrm{rk}_Z-\kappa_1-\kappa_2},\qquad \kappa_i=\mathrm{codim}_{R^{(i)}}\big(R^{(i)}\cap R(\bar Q_1Q_2\vert_Z)\big).$$
This is exact on the counterexample of item 1. It also gives the exact pairwise value $2^{-2d-\mathrm{rk}}$ for thickened coordinate windows, with **no Kraft loss from the thickening**.
3. **Adjacent segments of 4.9 cannot be separated by any bound (Prop 3.1, Proved).** The cross-class cosine is at least the largest cross-pair cosine. At a segment boundary that is $2^{-1-\rho/2}$, a constant. So every "separation" statement (Prop 3.4, Conj 5.3, Conj 1.3) is vacuous there, and not by proof weakness. The interface pieces are tame for *both* frames (Sketch). The segment is the wrong unit.
4. **Cluster-level Gershgorin (Thm 4.1, Proved).** Split the high pieces into phase-coherent clusters, each strictly glued by its own frame (so up to $M$ frames), with Prop 2.1 entries. For thickened coordinate-window chains this gives entries $2^{-d-\mathrm{rk}/2}$. It closes 4.9 as soon as clusters at distance $d\le4$ have relative rank $\ge3$ on their common coordinates. **No frame covering (Conj 5.4) and no global frame is used**, so the closure is indifferent to whether the drift defeats every global frame.
5. **Explicit family 4.9 on $\Lambda_3$ (Thm 5.2, Proved).** The family:
   - $P=n^2/m^2$ random coordinate orderings;
   - sliding windows of width $m=\sqrt n$;
   - drifting quadratic phases with per-step relative rank $\le8$ (compatible);
   - every window thickened by $B=n^\epsilon$ same-phase near-duplicates (so every piece is crowded).

   It covers $\ge\tfrac13$ of $\Lambda_3$ with $M\le8n^{2+\epsilon}$ pieces, and captures $\le n^{O(1)}2^{-\sqrt n}$. So family 4.9 is not an adversary even in covering form, and the mechanism it models (crowded drifting chains) does not amplify.
6. **What remains (§6).** *Creeping drift*: long stretches of consecutive clusters whose relative rank is $\le2$ (rank-1 $\Z_4$ steps, or non-growing rank-2 steps), where the cluster entries sum to $\ge1$ and merging accumulates drift. Conj 6.1 states it. This is strictly smaller than 21's (K) and than Conj 5.3.
7. **Referee 24's requests.**
   - $\rho=2$ adjacent segments: Cor 4.4. They are closed at cluster level iff the drift does not stall at rank $2$.
   - Gauss-weighted crowdedness: §5, where every piece is crowded in both senses.
   - (K$'$) contact priced with Gauss gain between different frames: Cor 4.5.
   - I use 24's proof of Thm 3.6's combination sentence in Thm 4.1(b).

## 1. Conjecture 5.3 as stated is false

Recall 21 Conj 5.3: for global frames $Q_1,Q_2$ and families $C_i$ tame for $Q_i$ with blocks of dimension $\ge r$,
$$\epsilon_{12}^2\le\mathrm{poly}(B_1B_2)\,2^{-(r-r_{12})},\qquad r_{12}=\max_{A_{l_1}\cap A_{l_2}\ne\emptyset}\Big[\dim R\big(\bar Q_1Q_2\vert_{W}\big)+\mathrm{codim}_{A_{l_i}}W\Big],\quad W=A_{l_1}\cap A_{l_2}.$$

**Proposition 1.1 (counterexample). Refuted (the conjecture); the example is Proved.**
- *Setup.* Let $m=4a$ and $A=\F_2^m\times\{0\}\subseteq\F_2^n$, with coordinates $x_1,\dots,x_m$ on $A$. Put
$$\beta_1(x)=\sum_{s=1}^{a}x_{2s-1}x_{2s},\qquad \beta_2(x)=\sum_{s=a+1}^{2a}x_{2s-1}x_{2s},\qquad Q_i=(-1)^{\beta_i}\ \text{(global, depending on $x_1..x_m$ only)}.$$
- *The families.* Let $C_1=C_2=\{\tau\}$ with $\tau=2^{-m/2}\mathbf 1_A$.
- *Tameness.* $\bar Q_1\tau=2^{-m/2}(-1)^{\beta_1}\mathbf 1_A$ has radical $\mathrm{span}(e_{2a+1},\dots,e_{4a})$, of dimension $m/2$. So $C_1$ is $Q_1$-tame with one block of dimension $r=m/2$. Symmetrically, $C_2$ is $Q_2$-tame with one block of dimension $m/2$.
- *The overlap.* The only overlap is $W=A$, with codimension $0$. On it, $\bar Q_1Q_2=(-1)^{\beta_1+\beta_2}$, and $\beta_1+\beta_2$ pairs all $m$ coordinates, so it has full rank $m$ and radical $0$. Hence $r_{12}=0$.
- *Conclusion.* The conjecture predicts $\epsilon_{12}^2\le\mathrm{poly}(1)\,2^{-m/2}$. But $\mathrm{span}(C_1)=\mathrm{span}(C_2)$, so $\epsilon_{12}=1$. $\square$

*Non-degenerate variant (Proved).* Keep $C_1=\{\tau\}$ and let $C_2=\{\tau'\}$ with $\tau'=2^{-(m-1)/2}\mathbf 1_{A'}$, $A'=A\cap\{x_m=0\}$.
- $\tau'$ is $Q_2$-tame of order $m/2+1$ (the pair $x_{m-1}x_m$ of $\beta_2$ dies on $A'$), so still $\ge r=m/2$.
- The overlap is $W=A'$, with codimension $1$ in $A$ and $0$ in $A'$.
- The radical of $\beta_1+\beta_2$ on $A'$ has dimension $1$.
- So $r_{12}\le2$ and the conjecture predicts $2^{-m/2+O(1)}$. Yet $\langle\tau,\tau'\rangle=2^{-1/2}$.

*Prop 3.4 is exactly tight here.* With $Z=A$, $z=m$, $r_Z=0$ and $r^{(1)}_{\min}=r^{(2)}_{\min}=m/2$, it gives $\epsilon^2\le2^{m+0-m/2-m/2}=1$.

**What went wrong.** The conjecture measures the frame difference $\bar Q_1Q_2$ on the overlaps. But a piece can be tame for two frames that differ by *full* rank on its support, because each frame differs from the piece's own phase by half the rank. The right quantity is the **cross-radical**
$$\varsigma_l:=\dim R_{Q_1}(\tau_l)\quad(l\in C_2),\qquad \varsigma_a:=\dim R_{Q_2}(\tau_a)\quad(a\in C_1).$$
In the example $\varsigma=m/2=r$, and nothing can be separated. Lemma 3.5 bounds $\varsigma$ only from **below** ($R_{Q_1}(\tau_l)\supseteq R^{(2)}_l\cap R_Z$), and it is lossy: here it gives $\varsigma\ge m/2+0-m=$ nothing, while the truth is $m/2$. Separation needs an **upper** bound.

**Lemma 1.2 (upper bound on the cross-radical). Proved.** For $l\in C_2$ on the $m_l$-flat $A_l$, with $Q_2$-radical of dimension $r_l$,
$$\varsigma_l\ \le\ \dim R\big(\bar Q_1Q_2\vert_{A_l}\big)+(m_l-r_l).$$
*Proof.*
- On $\vec A_l$, the form of $\bar Q_1\omega_l$ is $(\beta_{\omega_l}+\beta_{Q_2})+(\beta_{Q_2}+\beta_{Q_1})$: the $Q_2$-form of the piece plus the frame difference.
- Rank is subadditive, so $\mathrm{rank}(X+Y)\ge\mathrm{rank}\,Y-\mathrm{rank}\,X$.
- Hence $m_l-\varsigma_l\ge(m_l-\dim R(\bar Q_1Q_2\vert_{A_l}))-(m_l-r_l)$. Rearrange. $\square$

So the local analogue of Prop 3.4's hull excess $z-r_{\min}$ is the piece's own $Q_2$-rank $m_l-r_l$. The conjecture dropped exactly that term.

**Conjecture 1.3 (corrected local cross-frame bound).** Let $C_i$ be $Q_i$-tame with all blocks of dimension $\ge r$. Let $\varsigma$ be the largest cross-radical over $C_1\cup C_2$. Then
$$\epsilon_{12}^2\ \le\ \mathrm{poly}(B_1B_2)\,2^{\varsigma-r}.$$
By Lemma 1.2 this implies the intended reading of 21 Conj 5.3, with $r_{12}$ replaced by $\max_l[\dim R(\bar Q_1Q_2\vert_{A_l})+m_l-r_l]$.

*Evidence.*
- **A singleton on either side (Proved).** If $C_2=\{\tau_l\}$, then 21 Lemma 2.1 in frame $Q_1$ gives $\epsilon^2\le\sum_t2^{\dim(R_t\cap R_{Q_1}(\tau_l))-r_t}\le B_12^{\varsigma-r}$. Symmetrically, $C_1=\{\tau_a\}$ gives $B_22^{\varsigma-r}$.
- **Consistent with Prop 1.1** (there $\varsigma=r$).
- *What a proof needs.* A span of $Q_1$-wild pieces (each $\varsigma_l$ small) must not contain a $Q_1$-tame vector of large norm. Inclusion–exclusion of flats can create smaller flats: for example, $\mathbf 1_{H_1\cap H_2}\in\mathrm{span}(\mathbf 1_A,\mathbf 1_{H_1},\mathbf 1_{H_2},\mathbf 1_{H_3})$ with $H_3$ the third hyperplane through $H_1\cap H_2$. But a flat of codimension $c$ in $A_l$ has cross-radical $\le\varsigma_l+c$, and $c\le\log_2M$ for flats generated this way. That is the $\mathrm{poly}(B)$ allowance.

§3 shows that Conj 1.3, like every separation statement, is **vacuous at segment boundaries of 4.9**. So it is not the tool for 4.9; §4 is.

## 2. An intersection-hull, core-counted cross-frame bound

**Proposition 2.1. Proved.** Let $Q_1,Q_2$ be global stabilizer frames and $C_1,C_2$ families with unions $U_1,U_2$ and $\bar Q_i\,\mathrm{span}(C_i)\subseteq\hat F_{S_i}$. Let $Z$ be **any** flat with $Z\supseteq U_1\cap U_2$, of dimension $z$. Let $\psi=\bar Q_1Q_2\vert_Z$, with radical $R_Z\subseteq\vec Z$, $r_Z=\dim R_Z$ and $\mathrm{rk}_Z=z-r_Z$. For $i=1,2$ let $R^{(i)}$ be a subspace and $s_i$ an integer such that $S_i$ is covered by $s_i$ cosets of $R^{(i)\perp}$. Then
$$\epsilon_{12}^2\ \le\ s_1s_2\,2^{\,z+r_Z-\dim(R^{(1)}+R_Z)-\dim(R^{(2)}+R_Z)}\ =\ s_1s_2\,2^{\,\mathrm{rk}_Z-\kappa_1-\kappa_2},$$
where $\kappa_i=\mathrm{codim}_{R^{(i)}}(R^{(i)}\cap R_Z)$. More generally, $\epsilon_{12}^2\le2^{z+r_Z-2n}N_1N_2$ with $N_2=\max_\xi\lvert S_2\cap(\xi+R_Z^\perp)\rvert$ and $N_1$ symmetric.

*Proof.* Put $g_i=\bar Q_iv_i=\sum_\xi a^{(i)}_\xi\chi_\xi$, supported on $S_i$ in frequency, with $\lVert g_i\rVert^2=2^n\lVert a^{(i)}\rVert^2$.
1. $\bar v_1v_2$ vanishes off $U_1\cap U_2\subseteq Z$. So
$$\langle v_1,v_2\rangle=\sum_{x\in Z}\bar g_1\psi g_2=\sum_{\xi,\zeta}\bar a^{(1)}_\xi a^{(2)}_\zeta K(\xi+\zeta),\qquad K(\eta)=\sum_{x\in Z}\psi(x)\chi_\eta(x).$$
This is the only change from 21 Prop 3.4 / referee 24 (5), which used $Z\supseteq U_2$. The Schur argument uses only the Fourier supports of $g_1,g_2$ (24 (5), third bullet), so any flat carrying $\bar v_1v_2$ will do.
2. $K$ is supported on one coset $\eta_0+R_Z^\perp$ and has modulus $\le2^{(z+r_Z)/2}$ there (21 Lemma 2.1 steps 1–3, re-derived by 24; the $\Z_4$ diagonal is included).
3. *Row sums.* For fixed $\xi$, $\sum_{\zeta\in S_2}\lvert K(\xi+\zeta)\rvert\le2^{(z+r_Z)/2}\lvert S_2\cap(\xi+\eta_0+R_Z^\perp)\rvert\le2^{(z+r_Z)/2}N_2$. Each of the $s_2$ cosets $\xi'+R^{(2)\perp}$ meets a coset of $R_Z^\perp$ in at most $\lvert R^{(2)\perp}\cap R_Z^\perp\rvert=2^{n-\dim(R^{(2)}+R_Z)}$ points, so $N_2\le s_22^{n-\dim(R^{(2)}+R_Z)}$. Columns are symmetric.
4. *Schur test.* $\lvert\langle v_1,v_2\rangle\rvert\le2^{(z+r_Z)/2}\sqrt{N_1N_2}\,\lVert a^{(1)}\rVert\lVert a^{(2)}\rVert=2^{(z+r_Z)/2-n}\sqrt{N_1N_2}\,\lVert g_1\rVert\lVert g_2\rVert$.
5. *The $\kappa$-form.* $\dim(R^{(i)}+R_Z)=\dim R^{(i)}+r_Z-\dim(R^{(i)}\cap R_Z)=r_Z+\kappa_i$, and $z+r_Z-2r_Z=\mathrm{rk}_Z$. $\square$

**Corollary 2.2 (what Prop 2.1 contains). Proved.**
- (a) *21 Prop 3.4.* Take $Z\supseteq U_2$ and bound $N_2\le\sum_t2^{n-\dim(R^{(2)}_t+R_Z)}\le B_22^{n-r^{(2)}_{\min}}$. That is exactly $\alpha_{12}\alpha_{21}$ of 10 Prop 5.2.
- (b) *Cores.* If $C_i$ is **strictly glued** by $Q_i$, i.e. $\bar Q_i\tau=c_\tau\mathbf 1_{A_\tau}$ for every $\tau\in C_i$, then $S_i\subseteq\bigcup_\tau\vec A_\tau^\perp\subseteq\mathrm{core}_i^\perp$, where $\mathrm{core}_i=\bigcap_{\tau\in C_i}\vec A_\tau$. So $s_i=1$ and $R^{(i)}=\mathrm{core}_i$, **with no factor $B_i$**. Here $\mathbf 1_{a+\vec A}$ has Fourier support exactly $\vec A^\perp$.
- (c) *Smallest $Z$.* The best choice is $Z=\mathrm{aff}(U_1\cap U_2)$. For two clusters with hulls $H_i\supseteq U_i$, $Z=H_1\cap H_2$ is admissible.

**Corollary 2.3 (tightness). Proved.**
- *Prop 1.1.* $Z=A$, $R_Z=0$, $R^{(i)}=$ the two radicals of dimension $m/2$, $s_i=1$. The exponent is $m+0-m/2-m/2=0$, and the truth is $\epsilon=1$.
- *24's sliding-cycle test.* Take $C_1=\{\tau_0\}$, $C_2=\{\tau_j\}$ of 21 §4.1, and $Z=V_0\cap V_j$ ($z=m-j$). The pairs of $H_j$ lie in $[j+1,m]$, so $\bar Q_1Q_2=(-1)^{H_j}$ has rank $2j$ on $Z$ and $r_Z=m-3j$. With $R^{(1)}=V_0\supseteq R_Z$, $\dim(V_0+R_Z)=m$; likewise $\dim(V_j+R_Z)=m$. The exponent is $(m-j)+(m-3j)-2m=-4j$, i.e. $\epsilon^2\le4^{-2j}$. This is **exactly** the true $\lvert\langle\tau_0,\tau_j\rangle\rvert^2$. Prop 3.4 gave $4^{-j}$ (the square-root loss 24 noted); the intersection hull removes it.

**Corollary 2.4 (estimate in geometric terms). Proved.** In Prop 2.1 put $U_i=R^{(i)}\cap\vec Z$, and define
- $\delta_i=\dim R^{(i)}-\dim U_i$ (how much of the core leaves $Z$);
- $e_i=z-\dim U_i$ (how much of $Z$ the core misses);
- $\rho_i=\mathrm{rank}(\beta_\psi\vert_{U_i})$ (how much of the frame difference the core sees).

Then
$$\epsilon_{12}^2\ \le\ s_1s_2\,2^{\,(e_1+e_2)-(\delta_1+\delta_2)-(\rho_1+\rho_2)/2}.$$
*Proof.*
- $R^{(i)}\cap R_Z\subseteq U_i\cap R_Z\subseteq\mathrm{rad}(\beta_\psi\vert_{U_i})$, since $R_Z$ kills all of $\vec Z\supseteq U_i$. So $\kappa_i\ge\delta_i+\rho_i$.
- Compressing a symmetric form to a subspace of codimension $e$ lowers its rank by at most $2e$ (delete $e$ rows and $e$ columns; valid with the $\Z_4$ diagonal, 15 (L1)). So $\mathrm{rk}_Z\le\rho_i+2e_i$ for each $i$, hence $\mathrm{rk}_Z\le\tfrac12(\rho_1+\rho_2)+e_1+e_2$.
- Substitute into $\mathrm{rk}_Z-\kappa_1-\kappa_2$. $\square$

*Reading.* This is Cor 3.2's Gauss–Kraft entry $2^{-c-\rho/2}$, lifted from pieces to glued clusters. *Check on two single pieces.* Take $Z=A_1\cap A_2$ and $R^{(i)}=\vec A_i$. Then $e_i=0$, $\delta_i=c_i$ (the codimensions) and $\rho_i=\mathrm{rk}(\psi)$. The corollary gives $\epsilon^2\le2^{-c_1-c_2-\mathrm{rk}}$, which is the exact Gauss value.

## 3. Adjacent segments of family 4.9: separation is impossible, not just unproved

Setting (21 §4.9 with referee 24's corrected numbers):
- a chain of clusters $K_0,K_1,\dots$, cluster $i$ being $2^c$ same-phase near-duplicates of a window $V_i$ of dimension $m$, with consecutive windows at codimension $1$;
- per-step relative rank $\rho$ on the common part;
- segments of $\ell=m/(2\rho)$ consecutive clusters, with frame $Q_a$ extending the phase of the midpoint cluster of segment $a$;
- members have $Q_a$-rank $\le\rho\ell/2=m/4$.

**Proposition 3.1 (boundary lower bound). Proved.** For any two classes $C,C'$, $\epsilon(C,C')\ge\max_{\tau\in C,\tau'\in C'}\lvert\langle\tau,\tau'\rangle\rvert$. At a boundary between segments $a$ and $a+1$, take the last cluster $i$ of $a$ and the first cluster $i+1$ of $a+1$, with two near-duplicates on the same thickening direction. Their overlap has codimension $1$ in each, and the relative phase has rank $\rho$ there. So
$$\epsilon(\text{seg}_a,\text{seg}_{a+1})\ \ge\ 2^{-1-\rho/2},$$
which is $\tfrac14$ at $\rho=2$.
*Proof.* The first claim is the definition of $\epsilon$ tested on $v_i=\tau$, $v_{i'}=\tau'$. For the value, use the Gauss modulus: $\lvert\langle\tau,\tau'\rangle\rvert=2^{w-(m+m)/2-\mathrm{rk}/2}$ with $w=m-1$ (24 (1) step 2). $\square$

**Consequences.**
1. Any bound of the form $\epsilon^2\le\mathrm{poly}(M)2^{-g}$ with $g\to\infty$ is **false** for adjacent segments at bounded $\rho$. This covers 21 Prop 3.4, Conj 5.3, Conj 1.3 and Prop 2.1. The failure 21 observed ("Prop 3.4 gives $2^e$: fails") is not a weakness of the bound; the segments really are at constant angle.
2. Lemma 1.1 with segment classes can then work only through a **conditioning** statement, $\epsilon_{\rm adj}\le\tfrac12-\eta$ for the true cosine of two long segments. At $\rho=2$ the lower bound $\tfrac14$ leaves room, but I see no way to bound the cosine of two long, individually ill-conditioned spans at a common interface. This is a two-frame CCP, and not a smaller one.
3. **(Sketch) The interface pieces are tame for both frames.** Cluster $i$ is at distance $\le\ell/2+1$ from both midpoints, so its $Q_a$- and $Q_{a+1}$-ranks are both $\le m/4+\rho$. Lemma 3.5's "merge" branch applies to the *interface*, but merging whole segments recreates the drift. The frames overlap in a band. The partition into segments cuts through that band, and the cut is where $\epsilon$ is large.

**Diagnosis.** A segment is a union of many phase-coherent clusters. Grouping them was forced by the wish to have few frames: 21's frame-covering picture, with Conj 5.4 and its $p$ frames. But Lemma 1.1 and 24's form of Thm 3.6 allow **any** number of classes, each with its own frame. The cost of a class is $\mathrm{cost}_{Q_i}(C_i)$, which is exponentially small for high-dimensional glued clusters whatever their number. So nothing forces segments. At cluster granularity, adjacent classes differ by the per-step drift, and **the Gauss factor of that drift is exactly what separates them** (§4). The boundary problem of consequence 2 disappears, because it is replaced by a sum over all pairs of clusters that converges geometrically in the spatial codimension.

## 4. Cluster-level Gershgorin

**Setting.** A **glued cluster** is a family $C$ of pieces with a global stabilizer frame $Q_C$ such that $\bar Q_C\tau=c_\tau\mathbf 1_{A_\tau}$ for every $\tau\in C$ (constants may differ). Every stabilizer piece is a glued cluster by itself: extend its own phase. Put
- $H_C=\mathrm{aff}\bigcup_{\tau\in C}A_\tau$ (the hull);
- $\mathrm{core}_C=\bigcap_{\tau\in C}\vec A_\tau$.

For two clusters $C,C'$ with $H_C\cap H_{C'}\ne\emptyset$, let $W=H_C\cap H_{C'}$, let $R$ be the radical of $\bar Q_CQ_{C'}$ on $\vec W$, and put
$$E(C,C')=\dim W+\dim R-\dim(\mathrm{core}_C+R)-\dim(\mathrm{core}_{C'}+R),\qquad b(C,C')=2^{E(C,C')/2}.$$
If the hulls are disjoint, put $b=0$. The quantity $E$ is symmetric in $C,C'$.

**Theorem 4.1 (cluster-level Gershgorin). Proved.** Partition the high pieces into glued clusters $C_1,\dots,C_p$. **No bound on $p$ is assumed, and no relation between the frames.** Let $\theta=\lVert(b(C_i,C_j))_{i\ne j}\rVert$; for example, $\theta\le\max_i\sum_{j\ne i}b(C_i,C_j)$.
- (a) If $\theta<1$, then for every sub-target $u'$,
$$\mathrm{cap}(\mathrm{span};u')\ \le\ \frac1{1-\theta}\sum_i\frac{\Sigma(\mathrm{core}_{C_i})}N\ \le\ \frac1{1-\theta}\sum_iD(\dim\mathrm{core}_{C_i})\,2^{-\dim\mathrm{core}_{C_i}} .$$
- (b) With private pieces $L$ and low pieces $H_{\rm lo}$ (union $U$), 24's displayed form of 21 Thm 3.6 holds with $\lVert B\rVert=\theta$, $\mathrm{cost}_i=\Sigma(\mathrm{core}_{C_i})/N$ and $\theta_i^2=\sum_{A\in\mathcal A_{\rm lo}}2^{-\mathrm{codim}_{\mathrm{core}_i}(\mathrm{core}_i\cap\vec A)}$.

*Proof.*
- (a) By Cor 2.2(b), $\bar Q_{C_i}\mathrm{span}(C_i)\subseteq\hat F_{\mathrm{core}_i^\perp}$, which is a single coset through $0$. So 10 Thm 1.4 with the single block $R=\mathrm{core}_i$ gives $\kappa_i:=\mathrm{cap}(\mathrm{span}\,C_i;u')\le\Sigma(\mathrm{core}_i)/N$. By Prop 2.1 with $Z=W\supseteq U_i\cap U_j$, $R^{(i)}=\mathrm{core}_i$ and $s_i=1$ (Cor 2.2(b),(c)), the cosine between the two spans is $\le b(C_i,C_j)$. Then apply 21 Lemma 1.1 (refereed Correct by 24).
- (b) Same substitution in 24's proof of the Thm 3.6 sentence. Its step 2 applies 10 Lemma 3.2 in frame $Q_{C_i}$ with the single block $\mathrm{core}_i$. $\square$

*Why this sidesteps Conj 5.4.* 21's frame covering asked for **few** frames with small cross terms, which forced segments (§3). Here every glued cluster carries its own frame. The only condition is that the matrix of intersection-hull Gauss entries has norm $<1$. The costs add up to $p\,D(\cdot)2^{-\dim\mathrm{core}}$, which is harmless for $p\le M$ and cores of dimension $\ge k\log_2n+2\log_2M+O(\log\log n)$.

**Lemma 4.2 (thickened coordinate-window clusters: exact entries). Proved.**
- *Setting.* Split $[n]=Y\sqcup T$ with $\lvert T\rvert=t$. A **thickened window cluster** $C=(W,\omega,L)$ has:
  - a window $W\subseteq Y$ of size $m$;
  - a stabilizer phase $\omega$ written as a polynomial in the coordinates $y_W$ (so $Q_C:=\omega$ is a global frame);
  - a set $L\subseteq\F_2^T\setminus0$ of at least two directions.

  Its pieces are $\tau_f=2^{-(m+1)/2}\,\omega(y)\,\mathbf 1[\mathrm{supp}\,y\subseteq W]\,\mathbf 1[z\in\{0,f\}]$ for $f\in L$.
- *Claim.* For two such clusters,
$$E(C,C')=-\big(\lvert W\setminus W'\rvert+\lvert W'\setminus W\rvert\big)-\mathrm{rk}(C,C'),\qquad b(C,C')=2^{-\lvert W\triangle W'\rvert/2-\mathrm{rk}(C,C')/2},$$
where $\mathrm{rk}(C,C')$ is the rank of the relative phase $\bar\omega\omega'$ on the coordinate subspace $V_{W\cap W'}$.

*Proof.*
- **Core and hull.** Put $V_W=\mathrm{span}(e_s:s\in W)$. Then $\mathrm{core}_C=V_W$, since two distinct lines of $\F_2^T$ meet only in $0$, and $H_C=V_W\oplus\mathrm{span}(L)$. So $W_{CC'}=V_{W\cap W'}\oplus T_0$ with $T_0=\mathrm{span}L\cap\mathrm{span}L'$.
- **Radical.** $\bar\omega\omega'$ depends on $y$ only, so its radical on $\vec W_{CC'}$ is $R=R_y\oplus T_0$, where $R_y$ is its radical on $V_{W\cap W'}$. Then $\dim R_y=\lvert W\cap W'\rvert-\mathrm{rk}$.
- **Sums.** $R\subseteq V_W\oplus T_0$, so $\dim(\mathrm{core}_C+R)=m+\dim T_0$; likewise for $C'$.
- **Arithmetic.** $E=(\lvert W\cap W'\rvert+t_0)+(\lvert W\cap W'\rvert-\mathrm{rk}+t_0)-2(m+t_0)=-\lvert W\triangle W'\rvert-\mathrm{rk}$. $\square$

*Remark.* This equals the Gauss value for two single pieces of the two clusters on a common direction $f$, namely $\lvert\langle\tau_f,\tau'_f\rangle\rvert^2=2^{-\lvert W\triangle W'\rvert-\mathrm{rk}}$. So **the thickening costs nothing**, although every piece has Kraft mass $(\lvert L\rvert-1)/2$ inside its cluster and 21 Cor 3.2 fails for any $\lvert L\rvert\ge3$.

**Corollary 4.3 (drifting chains). Proved.** Let a **chain** be the clusters $C_i=(W_i,\omega_i,L_i)$ with $W_i=\pi(\{i+1,\dots,i+m\})$ for an ordering $\pi$ of $Y$. Put $d=\lvert i-j\rvert$ and $\mathrm{rk}_{ij}=\mathrm{rk}(C_i,C_j)$. Then $\lvert W_i\triangle W_j\rvert=2\min(d,m)$, so
$$b(C_i,C_j)=2^{-\min(d,m)-\mathrm{rk}_{ij}/2},$$
and the row sum of cluster $i$ within its chain is at most $\sum_{d\ge1}2\cdot2^{-d-\mathrm{rk}(d)/2}$, where $\mathrm{rk}(d)=\min_{\lvert i-j\rvert=d}\mathrm{rk}_{ij}$. In particular:
- (i) if $\mathrm{rk}(d)\ge3$ for $1\le d\le4$, the row sum is $\le2[2^{-3/2}(\tfrac12+\tfrac14+\tfrac18+\tfrac1{16})+\tfrac1{16}]\le0.79$;
- (ii) if $\mathrm{rk}(d)\ge2d$ for $1\le d\le4$ (drift growing at rate $2$), the row sum is $\le2[\tfrac14+\tfrac1{16}+\tfrac1{64}+\tfrac1{256}+\tfrac1{16}]\le0.79$;
- (iii) if $\mathrm{rk}(d)=2$ for all $d$ (**stalled** rank-2 drift), the bound is exactly $2\sum_d2^{-d-1}=1$, which is not enough;
- (iv) any chain with $\mathrm{rk}(1)\le1$ (a $\Z_4$-diagonal step) and no growth fails the test.

Here $d\ge5$ contributes $\le2\sum_{d\ge5}2^{-d}=\tfrac1{16}$ whatever the ranks. **Only the first four neighbours need any Gauss gain.** The per-step compatibility of 4.9 ($\mathrm{rk}(1)<2\log_2(4M)$) is irrelevant. What matters is that the drift does not stall at rank $\le2$ over distances $\le4$.

**Corollary 4.4 (referee 24's test: $\rho=2$, adjacent segments). Proved.** Take the 4.9 chain with per-step rank exactly $\rho=2$.
- If the drift reaches rank $\ge4$ at distances $2,3,4$, the row sum is $\le2[\tfrac14+\tfrac1{16}+\tfrac1{32}+\tfrac1{64}+\tfrac1{16}]\le0.85$. Thm 4.1 then closes the chain, with any thickening and any number of frames.
- In particular it closes every segmentation of it, adjacent segments included. There is no need to compare segments at all.
- The case left open at $\rho=2$ is the stalled case (iii). There $\mathrm{rk}_{ij}\le2$ for **all** overlapping pairs, i.e. all phases along the chain agree up to rank $2$ on every overlap.

**Remark (stalled drift; Sketch).** In case (iii) the chain is nearly glued: for each $i_0$ the frame $\omega_{i_0}$ makes every cluster $j$ with $\lvert j-i_0\rvert<m/2$ tame of order $\ge m-2-2\lvert j-i_0\rvert$ (rank $2$ on the common part, plus at most $2$ per missing coordinate). So stalled stretches are handled by merging them into one frame class, not by separation. What I cannot control is a **mixture**: long stretches of stalled rank-$\le2$ steps, alternating with occasional growth, so that the merged classes drift. This is the residual of §6.

**Corollary 4.5 ((K$'$) contact with Gauss gain). Proved.** Let $j$ be a single wild piece on $A_j$ (a glued cluster with frame $\omega_j$ and $\mathrm{core}=\vec A_j$). Let $C$ be a glued cluster in near-duplicate contact with it, with $Z=H_C\cap A_j$ of codimension $c$ in $A_j$. By Cor 2.4 with $R^{(1)}=\vec A_j$ (so $e_1=0$, $\delta_1=c$, $\rho_1=\mathrm{rk}_Z$),
$$b(\{j\},C)^2\ \le\ 2^{\,e_C-\delta_C-c-(\mathrm{rk}_Z+\rho_C)/2}\ \le\ 2^{\,2e_C-c-\mathrm{rk}_Z},$$
where the second step uses $\rho_C\ge\mathrm{rk}_Z-2e_C$ (compression) and $\delta_C\ge0$.
- Compare the plain Kraft charge $2^{-c}$ that $j$ pays against $H_{\rm lo}$ in 21 Thm 5.1(b) (24's (K$'$)).
- If the crowded neighbour is kept as a glued cluster class in Thm 4.1(b), instead of being moved into $H_{\rm lo}$, then (K$'$) contact is priced with the Gauss factor $2^{-\mathrm{rk}_Z/2}$, up to the cluster's hull-minus-core excess $e_C$.
- **24's example** (codimension $1$, relative rank $\approx2\log_2(4M)$) costs $b\le2^{e_C}/(4\sqrt2\,M)$, which is summable over $\le M$ neighbours, instead of a plain Kraft $\tfrac12$ each.

So (K$'$) is not an independent obstruction for glued crowded clusters. It survives only for crowded neighbours that are *not* glued clusters: near-duplicates with **nonzero** compatible relative ranks among themselves. For those, Prop 2.1 applies with $s>1$ (shifted cores), losing $\log_2s$.

## 5. Family 4.9 made explicit on $\Lambda_3$, covering the layer

**Construction $\mathcal F(n,\epsilon)$.**
- *Coordinates.* $t=\lceil\epsilon\log_2n\rceil+1$, $T\subseteq[n]$ with $\lvert T\rvert=t$, $Y=[n]\setminus T$, $n'=n-t$.
- *Parameters.* $m=\lceil\sqrt n\rceil$, $L=\F_2^T\setminus0$ (so $\lvert L\rvert=2^t-1\ge n^\epsilon$), and $P=\lceil n'^2/m^2\rceil$ orderings $\pi_1,\dots,\pi_P$ of $Y$ (chosen below).
- *Clusters.* For each ordering $p$ and each $0\le i\le n'-m$, a thickened window cluster $C_{p,i}=(W_{p,i},\omega_{p,i},L)$ with $W_{p,i}=\pi_p(\{i+1,\dots,i+m\})$ and $\omega_{p,i}=(-1)^{\beta_{p,i}+\mu_{p,i}}$.
- *Marker.* With $a=i+\lfloor m/2\rfloor+1$,
$$\mu_{p,i}(y)=y_{\pi(a)}y_{\pi(a+1)}+y_{\pi(a+2)}y_{\pi(a+3)}+y_{\pi(a+4)}y_{\pi(a+5)} .$$
Three disjoint pairs sit at the centre of the window.
- *Base drift.* $\beta_{p,i}$ is any quadratic form in $y_{W_{p,i}}$ such that:
  - **(A1)** for $\lvert i-j\rvert\le5$ in the same ordering, the bilinear form of $\beta_{p,i}+\beta_{p,j}$ vanishes on the central block $K_{ij}=\pi(\{a_{\min(i,j)},\dots,a_{\max(i,j)}+5\})$;
  - **(A2)** consecutive windows have $\mathrm{rank}(\beta_{p,i}+\beta_{p,i+1}$ on $V_{W_{p,i}\cap W_{p,i+1}})\le2$.

  Examples: $\beta$ constant (a fixed global form); or a random walk with steps $\ell\otimes\ell'+\ell'\otimes\ell$ where $\ell$ vanishes on the central band.

So the pieces are $\tau=2^{-(m+1)/2}\omega_{p,i}(y)\mathbf 1[\mathrm{supp}\,y\subseteq W_{p,i}]\mathbf 1[z\in\{0,f\}]$, $f\in L$.

**Proposition 5.1 (it is a 4.9 family, and it covers the layer). Proved.** For $n\ge n_0(\epsilon)$ there are orderings such that:
- (a) $M\le8n^{2+\epsilon}$, and all pieces have dimension $m+1=\sqrt n+O(1)$, far above $n^{1/3}$;
- (b) every piece is **crowded**. It has $\lvert L\rvert-1$ partners at codimension $1$ with relative rank $0$ (its own cluster), so its Gauss row is $\ge(\lvert L\rvert-1)/2>\tfrac14$. This holds in 21 §3.1's sense, and in §5.1's (24's) sense whenever the cluster is $Q$-wild. Consecutive clusters are **compatible**: relative rank $\le6+2=8<2\log_2(4M)$;
- (c) the drift is **nontrivial at every step**: $\mathrm{rk}(C_{p,i},C_{p,j})\ge6,4,8,8,10$ for $\lvert i-j\rvert=1,\dots,5$;
- (d) at least $\tfrac12\binom{n'}3\ge N/3$ points of $\Lambda_3$ lie in the union of the supports;
- (e) windows from different orderings satisfy $\lvert W\cap W'\rvert\le m/4$.

*Proof.*
- **(a)** $M=\lvert L\rvert\cdot P\cdot(n'-m+1)\le4n^\epsilon\cdot2n\cdot n$.
- **(b)** Two pieces of one cluster meet in $V_W\oplus0$, of codimension $1$ in each, with equal phase. Compatibility follows from (A2), the marker ranks in (c), and subadditivity.
- **(c)** Let $j=i+d$ with $1\le d\le5$. Then $K_{ij}\subseteq W_i\cap W_j$, since $a_j+5\le i+m$ for $m\ge24$. Both markers are supported in $K_{ij}$, and by (A1) the base part vanishes on $K_{ij}\times K_{ij}$. So the principal $K_{ij}$-submatrix of the relative bilinear form is the adjacency matrix of $\mu_i+\mu_j$, and rank is at least that of any principal submatrix. Over $\F_2$ the adjacency matrix of a path on $k$ vertices has rank $k$ ($k$ even) or $k-1$ ($k$ odd). With positions relative to $a=a_i$:
  - $d=1$: one path $a..a+6$ on 7 vertices, rank $6$;
  - $d=2$: the pairs $(a+2,a+3)$ and $(a+4,a+5)$ cancel, leaving $(a,a+1)$ and $(a+6,a+7)$, rank $4$;
  - $d=3$: $(a,a+1)$, the path $a+2..a+6$ and $(a+7,a+8)$, rank $2+4+2=8$;
  - $d=4$: $(a+4,a+5)$ cancels, leaving four disjoint pairs, rank $8$;
  - $d=5$: the path $a+4,a+5,a+6$ plus four pairs, rank $2+8=10$.
- **(d), (e)** Choose the $\pi_p$ independently and uniformly.
  - *Coverage.* A Y-triple is covered by $\pi$ iff its positions span $<m$. The number of position triples with span $<m$ is $\ge(n'-m+1)\binom{m-1}2$. So the probability is $\ge1.5(m-1)(m-2)/n'^2\ge m^2/n'^2$ for $7\le m\le n'/2$. The expected uncovered fraction is $\le(1-m^2/n'^2)^P\le e^{-1}$, so by Markov it exceeds $\tfrac12$ with probability $\le2/e<0.74$.
  - *Intersections.* For $p\ne p'$, $W'$ is a uniform $m$-subset independent of $W$. So $\Pr(\lvert W\cap W'\rvert\ge s)\le\binom ms(m/n')^s\le(em^2/(sn'))^s$, which is $\le2^{-m/4}$ at $s=\lceil m/4\rceil$ once $m\le n'/(8e)$. Over $\le(Pn')^2\le4n^4$ pairs the failure probability is $\le4n^42^{-m/4}<0.1$.
  - Both events hold with positive probability.
  - The covered triples $x$ (with $z=0$) lie in $V_W\oplus\{0,f\}$. $\square$

**Theorem 5.2 (the explicit 4.9 family captures exponentially little). Proved.** For every admissible base drift, $\mathcal F(n,\epsilon)$ satisfies
$$\mathrm{cap}(\mathrm{span}\,\mathcal F;\,D^n_3)\ \le\ 10\,n^2\,m^3\,2^{-m}\ =\ 2^{-\sqrt n(1-o(1))}\ \ll\ F(D^n_3)=\Theta(n^{-3}).$$
*Proof.* Apply Thm 4.1(a) with the clusters $C_{p,i}$ (their number is $\le2n^2$). By Lemma 4.2 the entries are:
- same ordering, $\lvert i-j\rvert=d<m$: $b=2^{-d-\mathrm{rk}_{ij}/2}$, with $\mathrm{rk}\ge6,4,8,8,10$ for $d\le5$ by 5.1(c);
- same ordering, $d\ge m$: $b=2^{-m}$;
- different orderings: $b\le2^{-(m-\lvert W\cap W'\rvert)}\le2^{-3m/4}$ by 5.1(e).

The row sum is at most
$$2\Big[2^{-4}+2^{-4}+2^{-7}+2^{-8}+2^{-10}+\sum_{d\ge6}2^{-d}\Big]+n\,2^{-m}+2n^2\,2^{-3m/4}\ \le\ 0.34+0.01<\tfrac12 .$$
Each cost is $\Sigma(V_W)/N\le D(m)2^{-m}$ (10 Lemma 1.3). So $\mathrm{cap}\le2\cdot2n^2\cdot D(m)2^{-m}$, with $D(m)\le m^3$. $\square$

**Remarks.**
1. *What this family is.* It has every feature of 21's model 4.9: crowded Kraft-full same-phase clusters, compatible per-step drift, an arbitrary admissible base drift, pieces of dimension $\sqrt n\gg n^{1/3}$, and it covers a constant fraction of $\Lambda_3$ with $M\le8n^{2+\epsilon}$. It is the calibration requested in 21's Hand-back ("even a non-capturing one"). **It is not a counterexample:** capture is $2^{-\Omega(\sqrt n)}$, far below one fidelity. Coverage is not what kills it (it covers a constant fraction). The Gauss–Kraft decay between clusters does.
2. *Wildness (Sketch).* With constant $\beta$, the frame $(-1)^\beta$ makes every piece tame of order $\ge m-6$, so this instance is also in 10 Cor 3.4. With a random-walk base drift (steps of rank $2$ that vanish on central bands), I expect every global $Q$ to leave $\Omega(1)$ of the windows with $Q$-rank $\ge m-O(\log n)$. The heuristic: a band of width $m$ carries $\approx n'm$ free entries of $Q$, against $\gtrsim n'r_\ast m$ linear constraints for tameness of all windows. I have not proved it. **Theorem 5.2 does not depend on it:** it never uses a frame other than each cluster's own phase.
3. *Where the proof uses the markers.* Only in 5.1(c), to guarantee Gauss rank $\ge3$ at distances $\le4$. Without markers and with base drift alone, Cor 4.3 needs the base drift itself to satisfy (i) or (ii). A base drift that stalls at rank $\le2$ is the §6 residual.

## 6. What remains after this route

**Theorem 6.1 (cluster-closure anatomy). Proved** (by the argument of 24 (6) with Thm 4.1(b)).
- *Setting.* Take $\eta=\tfrac12$, $T,T'$ and $r_\ast$ as in 21 Thm 5.1. Non-heavy pieces ($\pi_j\ge\tfrac12$) form $L$.
- *Nodes.* Fix any assignment of the heavy pieces of dimension $>T'$ into **tame classes**. A class $C_i$ has a global frame $Q_i$ with $\bar Q_i\mathrm{span}(C_i)\subseteq\hat F_{S_i}$ and blocks of dimension $\ge r_\ast+2\log_2M+4$. Any number of classes and frames is allowed, and glued clusters are the main example.
- *Entries.* Let $b_{ii'}$ be Prop 2.1 entries (any admissible $Z$, any $R^{(i)},s_i$).
- *Closure.* Start with $\mathcal H_0$ = {heavy pieces of dimension $\le T'$} $\cup$ {classes with Prop 2.1 row sum $>\tfrac14$} $\cup$ {classes with a block of dimension $<r_\ast+2\log_2M+4$} $\cup\,\mathcal Z$. Repeatedly move into $\mathcal H$ any class whose directional Kraft sum against the current $\mathcal H$ exceeds $1/(8M)$ per block.
- *Conclusion.* If $\mathrm{cap}\ge1-\delta^2$ and $M\le(1-\delta^2)/(CF)$, then the final $\mathcal H\cup\mathcal Z$ covers $\ge(1-\delta^2)N/C$ layer points.

*Proof.* Removing nodes only lowers the other rows, so at the end the rows are $\le\tfrac14$ and $\lVert B\rVert\le\tfrac14$. Also $\sum_i\theta_i^2\le M\cdot\tfrac1{8M}$ (at most $M$ blocks), so 24's $\kappa^2\le\tfrac18/\tfrac34<\tfrac16$. Costs are $\le F/(8M)$ by the block threshold, as in 21 Thm 5.1(c). Then 24's displayed bound gives $\mathrm{cap}<1-\delta^2$ unless $\lvert\Lambda\cap U\rvert\ge(1-\delta^2)N/C$. $\square$

*Comparison with 24's closure.*
- 24's seed is "crowded" $K_Q$ for one global $Q$. Here the seed is "cluster rows $>\tfrac14$" for **any** multi-frame assignment.
- Rank-$0$ near-duplicates (Kraft-full thickening) are absorbed into glued clusters at no cost (Lemma 4.2), so they never seed.
- Distinct-phase neighbours enter with the Gauss factor of Cor 2.4, and (K$'$) contact with Gauss gain (Cor 4.5).
- For the §5 family, the cluster assignment gives an **empty** seed and an empty closure.

**The residual, precisely.** A counterexample must, for **every** assignment into tame classes, have a seed-closure covering $\Omega(N)$. Given §§4–5, a seed row $>\tfrac14$ arises only from:
- **(C1) creeping drift:** many distinct-phase neighbours at small spatial codimension, with relative Gauss rank $\le2$ at short range and slow growth, e.g. stalled rank-2 steps (Cor 4.3(iii)) or rank-1 $\Z_4$ steps growing at rate $1$ ($\sum_d2\cdot2^{-3d/2}=1.09>1$). Merging stalled stretches into one frame class creates classes whose frames drift, and the interface problem of §3 reappears between the merged classes.
- **(C2) distinct-phase hubs:** a piece with $\gtrsim2^{c}$ neighbours at codimension $c$ whose relative Gauss ranks are $<2c$. Rank-$0$ (and character) neighbours do not count, since they are absorbed with a $\log_2s$ shift loss.
- **(W)** blocks below $r_\ast+2\log_2M+4$, i.e. the radical window, unchanged.

**Conjecture 6.2 (creeping drift does not amplify).** Every family whose seed consists of (C1)/(C2) configurations satisfies $\mathrm{cap}\le C_kM\,\mathrm{polylog}(M)\,F$.

*Evidence.*
- Stalled stretches are nearly glued: tame of order $m-O(d)$ in a local frame (Remark after Cor 4.4).
- Growing drift is closed (Cor 4.3).
- For thickened chains with a common direction set $L$ the Gram factorises exactly, $G=G_{\rm chain}\otimes G_L$ with $\lambda_{\min}(G_L)=\tfrac12$. So only the unthickened chain Gram $(\langle\tau_i,\tau_j\rangle)$ matters, with entries of modulus $2^{-d-\mathrm{rk}_{ij}/2}$. For stalled real-phase chains these entries are the KMS-type $2^{-d-1}$ up to sign. KMS with ratio $\tfrac12$ has $\lambda_{\min}=\tfrac13$, but arbitrary signs are not controlled by Gershgorin.
- *The core difficulty.* It is again a *conditioning* question for long chains with non-decaying relative phases. The chain is one-dimensional, so it looks accessible by transfer-matrix methods.

## 7. Assessment of Conj 5.4 (frame covering) and of the window (W)

**Conj 5.4 as stated: not viable in its bookkeeping form (Proved obstruction).** It asks for few frames $Q_0,\dots,Q_p$ with $\lVert B\rVert\le\tfrac12$ where $B$ has Conj 5.3 entries. Two problems:
- Conj 5.3 is false (Prop 1.1).
- More importantly, Prop 3.1 shows that for 4.9 **any** segment-type frame covering has boundary entries $\ge2^{-1-\rho/2}$, which no separation bound can certify small.

So "frame covering + separation" cannot close even the model it was designed for.

**Replacement (Conjecture 7.1, cluster covering).** Every family of $M$ heavy pieces of dimension $\ge T=n^{\Omega(1)}$ has an assignment into tame classes (each with its own frame, glued clusters allowed, $\mathrm{poly}(M)$ shifts) whose seed-closure in Thm 6.1 carries $o(N)$ layer points, up to the window (W).

By Thm 6.1 (contrapositive, with $T$ as in 21 Thm 5.1 so that the low pieces cover $o(N)$), this together with (W) gives $\chi_\delta(D^n_k)\ge c_k(1-\delta^2)/F=\Omega_k(n^k)$ up to polylog losses in the thresholds, hence $\chi(T^m)=\tilde\Omega(m^3)$. Its main content is Conj 6.2.

*Assessment: Plausible.* Every adversary in 21 §4, the 4.9 model and the covering family of §5 have an empty seed under a cluster assignment, except the window families (nested ladders). The known sources of large rows are exactly (C1)/(C2), and I found no construction in which they capture more than $O(F)$ per piece.

**The window (W).** Not addressed by new results here. Two remarks.
- Prop 2.1 measures tameness through **cores** $R^{(i)}$, not through piece dimensions. The window threshold $r_\ast+2\log_2M$ applies to cores. For glued clusters whose pieces are all high but whose core is small (long same-phase drifting webs), the window can therefore be *created* by clustering. The remedy is to use block counts ($s>1$) instead of cores, i.e. Prop 2.1's general $N$-count, which interpolates.
- The genuine window families are complete nested ladders (10 §4 table). They are closed by 04 Cor 5.2 shells in dimension, but not in radical. A radical-shell version of 04 Cor 5.2 remains the natural next step, as 21 said. Nothing here makes it easier or harder.

## Hand-back

**Does it close the problem?** No. There is no bound for all approximants, so nothing transfers to $T$. But the target of route 21's closing conditions changes.

**Main results.**
1. **Refuted: 21 Conj 5.3 as stated (Prop 1.1).** One piece is tame of order $m/2$ for two frames that differ by full rank on its support. Then $r_{12}=0$, but $\epsilon=1$. The non-degenerate variant has two distinct pieces with $\langle\tau,\tau'\rangle=2^{-1/2}$ against a predicted $2^{-m/2}$.
   - The error: frame-difference radicals are used in place of **cross-radicals** $R_{Q_1}(\tau_l)$. Lemma 3.5 only bounds the cross-radicals from below, and it is lossy.
   - **Proved:** $\varsigma_l\le\dim R(\bar Q_1Q_2\vert_{A_l})+(m_l-r_l)$ (Lemma 1.2).
   - **Conjecture 1.3** is the corrected statement, $\epsilon^2\le\mathrm{poly}(B)2^{\varsigma-r}$. It is proved for a singleton on either side.
2. **Proved, Prop 2.1 (intersection-hull, core-counted cross-frame bound).** $\epsilon_{12}^2\le s_1s_2\,2^{\mathrm{rk}_Z-\kappa_1-\kappa_2}$ for any flat $Z\supseteq U_1\cap U_2$ (21 Prop 3.4 needed $Z\supseteq U_2$). The cores $R^{(i)}$ need only have $s_i$ dual cosets covering the Fourier supports; glued clusters have $s=1$ and **no $B$ factor**.
   - It is exact on Prop 1.1 and on 24's sliding-cycle test ($4^{-2j}$, removing the square-root loss 24 found in Prop 3.4).
   - Cor 2.4 is the geometric form $2^{(e_1+e_2)-(\delta_1+\delta_2)-(\rho_1+\rho_2)/2}$: Cor 3.2's Gauss–Kraft entry lifted to clusters.
3. **Proved, Prop 3.1: adjacent segments of 4.9 are at constant angle** ($\ge2^{-1-\rho/2}$, which is $\tfrac14$ at $\rho=2$). So **no** separation bound (Prop 3.4, Conj 5.3, Conj 1.3, Prop 2.1) can handle segment boundaries. The segment is the wrong unit.
4. **Proved, Thm 4.1 (cluster-level Gershgorin), with any number of frames.** Each glued cluster uses its own frame, entries come from Prop 2.1, and costs are $\Sigma(\mathrm{core})/N$. Low and private pieces combine via 24's proof of the Thm 3.6 sentence.
   - **Lemma 4.2:** thickened window clusters have **exact** entries $2^{-\lvert W\triangle W'\rvert/2-\mathrm{rk}/2}$. The Kraft-full thickening costs nothing.
   - **Cor 4.3/4.4:** a drifting chain closes iff the Gauss ranks at distances $\le4$ are $\ge3$, or grow at rate $\ge2$. At $\rho=2$ (24's test) it closes unless the drift **stalls** at rank $2$.
   - **Cor 4.5:** (K$'$) contact with glued crowded clusters gets the Gauss factor $2^{-\mathrm{rk}_Z/2}$. 24's example costs $\le2^{e_C}/(4\sqrt2M)$ instead of $\tfrac12$.
5. **Proved, Prop 5.1 + Thm 5.2: family 4.9 made explicit on $\Lambda_3$.**
   - *Construction:* $P=n^2/m^2$ random orderings; sliding windows of width $m=\sqrt n$; drifting quadratic phases (any admissible base drift, plus central rank-6 markers); thickening by $n^\epsilon$ same-phase near-duplicates.
   - *Properties:* $M\le8n^{2+\epsilon}$, every piece crowded, per-step relative rank $\le8$ (compatible), and it covers $\ge N/3$ layer points.
   - **Capture $\le10n^2m^32^{-m}=2^{-\Omega(\sqrt n)}\ll F$.** This is not a counterexample. It is killed by cluster-level Gauss–Kraft decay, **not** by coverage and not by any global frame. Whether the random-walk drift defeats every global frame is only a Sketch, and the theorem does not need it.
6. **Proved, Thm 6.1 (cluster-closure anatomy).** 24's closure form of Thm 5.1, generalised to arbitrary multi-frame assignments with Prop 2.1 entries. The seed is "cluster rows $>\tfrac14$" rather than "$Q$-crowded", and it is empty for §5 and for all of 21 §4.
7. **Residual (precise).** For every assignment:
   - (C1) creeping drift: Gauss rank $\le2$ at short range with slow growth, for example stalled rank-2 steps or rank-1 $\Z_4$ steps;
   - (C2) distinct-phase hubs: $2^c$ neighbours at codimension $c$ with relative ranks $<2c$;
   - (W) the radical window.

   Conj 6.2: (C1)/(C2) give no amplification.

**Assessments.**
- **Conj 5.4:** not viable as "few frames + separation" (Prop 3.1 obstruction). Replace it by **Conj 7.1 (cluster covering)**, whose content is Conj 6.2. I rate Conj 7.1 **Plausible**.
- **(W):** untouched. One caution: coring a long same-phase web can push it into the window, so use Prop 2.1's block counts there. A radical-shell version of 04 Cor 5.2 is still the missing piece.

**Best exponent.** Unconditionally, nothing new. On the new class, $a=1+o(1)$. The class is: assignments with empty cluster-closure seed covering $o(N)$ (Thm 6.1), which contains explicit covering crowded drifting families at $M=n^{2+\epsilon}$ (Thm 5.2) that are in no earlier proved class unless a global frame happens to exist.

**Next step.**
1. Prove Conj 6.2 for **one-dimensional** creeping chains, i.e. $\lambda_{\min}$ of chain Grams with entries $2^{-d}\cdot$(Gauss phase of a rank-$\le2$ relative form). Use a transfer-matrix or Toeplitz-type argument that uses the phases, not only their moduli. The tensor factorisation (Lemma 4.2) reduces thickened chains to unthickened ones.
2. Distinct-phase hubs (C2): test Prop 2.1 with $s>1$ on Kerdock-like hubs at codimension $c$ and rank $<2c$.
3. Radical-shell (W).

**Needs from other routes.**
- **Referee:** Prop 1.1 (easy), Prop 2.1 (the only change from 24-verified Prop 3.4 is $Z\supseteq U_1\cap U_2$ plus the coset count), Lemma 4.2, Prop 5.1(c)–(e) and Thm 5.2 arithmetic, Thm 6.1.
- **01 / experiment:** $\lambda_{\min}$ of stalled rank-2 and rank-1 $\Z_4$ chain Grams, $(\langle\tau_i,\tau_j\rangle)$ for windows of width $m\le14$ sliding by 1. That is cheap, and it decides whether (C1) is real.
 By contrast, 21 Prop 3.4 applied to the same pair loses $B^2\,2^{2(z-m)}\ge\lvert L\rvert^2$.
 The spatial codimensions $\delta_i$ play the role of $c$, the Gauss ranks $\rho_i$ that of $\rho$, and the only loss is the hull-minus-core excess $e_i$ inside $Z$. When the frame difference is degenerate along the excess directions, the exact $\kappa$-form has no loss at all (Lemma 4.2).


