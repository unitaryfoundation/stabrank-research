# Route 28: creeping drift (C1): chain Grams with phases, and a phase-free closure

**Status (2026-09-27): DONE; see Hand-back.** (C1) as posed in route 25 (coordinate-window chains, thickened or not, stalled rank-2 or rank-1 $\Z_4$ drift) is **closed, and phases are not needed**: every piece of a monotone interval chain has private fraction $\ge\tfrac14$ (Thm 2.2), so $\lambda_{\min}\ge\tfrac14$ for any phases. Exact phase-including Grams in §1 calibrate route 27: the predicted limits are $2/3$, $0.4748$, $1/3$ (stalled rank 2) and $0.4776$ ($\Z_4$). What is left is non-interval ("looped") and zigzag–mixed geometry (§4).

Labels: **Proved**, **Sketch**, **Conjecture**, **Refuted**. Notation as in `25-crossframe.md` and `21-wild-charge.md`: $N=\binom nk$, $D(d)=\binom d{\le k}$, $F=\rho_k/N$, pieces $\tau=2^{-m/2}\omega\mathbf 1_A$. For a coordinate set $W$, $V_W=\mathrm{span}(e_s:s\in W)$.

## 0. Verdict

1. **Exact chain Grams, phases included (§1, Proved).**
   - For coordinate windows, $\langle\tau_i,\tau_j\rangle=2^{-\lvert W_i\triangle W_j\rvert/2}\gamma_{ij}$, where $\gamma_{ij}$ is the normalised Gauss sum of the relative phase on $V_{W_i\cap W_j}$.
   - Worked out: the stalled rank-2 drift (three sign classes; limiting $\lambda_{\min}=2/3$, $0.4748$, $1/3$) and the rank-1 $\Z_4$ drift of rate 1. The latter is exactly Markov (KMS with complex ratio $(1+i)/4$), with $\lambda_{\min}\to(1-2^{-3/2})/(1+2^{-3/2})=0.4776$, although its Gershgorin row sum is $1.09$.
   - Markov lemma: any Gram of product form $G_{ij}=\prod_{t=i}^{j-1}g_t$ with $\lvert g_t\rvert\le r$ has $\lambda_{\min}\ge(1-r)/(1+r)$.
2. **Phase-free closure of (C1) (§2, Proved).** Route 25's cluster Gershgorin (Lemma 1.1 with cosine bounds) cannot see *supports*. Private mass can.
   - Thm 2.2: in any interval chain of flats (any dimensions, any phases, not necessarily coordinate), a piece whose two neighbour traces are not complementary hyperplanes has private fraction $\ge\tfrac14$.
   - Cor 2.3: every monotone coordinate-window chain (variable widths, offsets allowed) has **no** such exception, so $\lambda_{\min}(G_{\rm chain})\ge\tfrac14$ uniformly in length, width and phases.
   - Cor 2.4 (clusters): thickened glued clusters with **arbitrary, cluster-dependent** direction sets $L_C$ keep the private fraction $\tfrac14$.
   - Thm 2.5 (Harris–Kraft): in coordinate geometry with several orderings, the private fraction is at least a **product** $\prod(1-2^{-\lvert D\rvert})$ over minimal blockers, not $1-\sum$. So Kraft sums up to $\Theta(m)$ still cost only $2^{-o(m)}$.
3. **Capture (§3, Proved).**
   - Thm 3.1 is a super-class form of Lemma 1.1: a coordinate block enters with cost $\sum_C\kappa_C/\pi_C$ and $\ell^2$-aggregated cross cosines.
   - Cor 3.3: **route 25's explicit family works with no markers and no hypothesis on the drift.** With any stabilizer phases per cluster, including stalled rank-2, rank-1 $\Z_4$ and incompatible ones, and any thickening sets, capture is $\le10n^2m^32^{-m}$.
   - (C1) in coordinate or interval geometry therefore never seeds Thm 6.1.
4. **Where exponential ill-conditioning could still live (§4).**
   - Prop 4.1: for pieces of dimension $\ge m$, only $\lambda_{\min}\le D(m)^22^{-m}/\rho_k$ matters, so polynomial ill-conditioning is harmless.
   - Prop 4.2: stationary chains have Toeplitz Grams with analytic symbols, so their finite sections degrade at most polynomially (Proved with a symbol-dependent constant; uniform version Sketch).
   - Prop 4.3: pure zigzag chains, the only interval-chain obstruction to private mass, are the path basis. They are closed by cell refinement, $\mathrm{cap}\le7\sum_KF_K$.
   - Residual (C1$^\ast$): mixed zigzag stretches, and non-interval ("looped") creeping. Conj 4.4.

## 1. Exact chain Grams with phases

**Setting.** Coordinates $y\in\F_2^Y$ on a line, windows $W_i=[i+1,i+m]$, $i=0,\dots,L-1$. Pieces $\tau_i=2^{-m/2}\omega_i\mathbf 1_{V_{W_i}}$ with $\omega_i$ a stabilizer phase in $y_{W_i}$.

**Lemma 1.1 (entries). Proved.** For $i<j$, $d=j-i$, put $O=W_i\cap W_j$ ($\lvert O\rvert=\max(m-d,0)$) and $\psi_{ij}=\bar\omega_i\omega_j\vert_{V_O}$. Then
$$\langle\tau_i,\tau_j\rangle=2^{-d}\,\gamma_{ij},\qquad \gamma_{ij}=2^{-\lvert O\rvert}\sum_{y\in V_O}\psi_{ij}(y),$$
and $\gamma_{ij}$ is $0$ or $2^{-\mathrm{rk}(\psi_{ij})/2}$ times an eighth root of unity. For $d\ge m$, $O=\emptyset$ and the entry is $2^{-m}\bar\omega_i(0)\omega_j(0)$.
*Proof.* The supports meet in $V_O$, and $2^{-m}\cdot2^{\lvert O\rvert}=2^{-d}$ for $d<m$. The Gauss-sum modulus is 15 §(5) / 24 (radical lemma), $\Z_4$ diagonal included. $\square$

So the moduli are exactly route 25's $b=2^{-d-\mathrm{rk}/2}$ (Cor 4.3). Only the phases of the $\gamma_{ij}$ carry new information.

**Example 1.2 (stalled rank-2 drift, all sign classes). Proved.** Take $\omega_i=(-1)^{y_{i+1}y_{i+2}+\sigma y_{i+1}+\mu y_{i+2}}$ with constants $\sigma,\mu\in\F_2$.
- *Entries.* Let $1\le d\le m-2$. On $O=[j+1,i+m]$, $\omega_i$ restricts to $(-1)^{\mu y_{j+1}}$ if $d=1$ and to $1$ if $d\ge2$. Also $\omega_j\vert_O=(-1)^{ab+\sigma a+\mu b}$ with $a=y_{j+1}$, $b=y_{j+2}$. Since $\sum_{a,b}(-1)^{ab+\lambda a+\mu b}=2(-1)^{\lambda\mu}$,
$$G_{i,i+d}=\epsilon_d\,2^{-d-1},\qquad \epsilon_1=(-1)^{\mu(\sigma+\mu)},\quad \epsilon_{d\ge2}=(-1)^{\mu\sigma}.$$
  The relative rank is exactly $2$ at every distance $\le m-2$: stalled drift, Cor 4.3(iii) of route 25, with Gershgorin row sum $\to1$.
- *Symbols.* Up to $O(L2^{-m})$ from $d\ge m-1$, $G$ is Toeplitz with symbol $f(\theta)=1+\sum_{d\ge1}\epsilon_d2^{-d}\cos d\theta$. Put $c=\cos\theta$ and $P=\sum_{d\ge1}2^{-d}\cos d\theta=(2c-1)/(5-4c)$.
  - $(\sigma,\mu)\in\{(0,0),(1,0)\}$: all signs $+$. $f=1+P$, minimum at $c=-1$: $\min f=2/3$.
  - $(\sigma,\mu)=(0,1)$: $\epsilon_1=-1$, the rest $+$. $f=1-c+P$, and $f'(c)=0$ at $(5-4c)^2=6$, $c=0.6376$: $\min f=0.4748$.
  - $(\sigma,\mu)=(1,1)$: $\epsilon_1=+1$, the rest $-$. $f=1+c-P$, minimum at $c=-1$: $\min f=1/3$.
- The finite sections have $\lambda_{\min}\in[\min f,\max f]$ (Toeplitz forms), so $\lambda_{\min}\ge1/3-O(L2^{-m})$.

*The pattern "all signs negative", which would give $f(0)=0$, is not realisable in this family: $\epsilon_1$ and $\epsilon_{\ge2}$ cannot both be $-1$.* Thm 2.2 shows this is no accident. No choice of phases on this geometry can push $\lambda_{\min}$ below $\tfrac14$.

**Example 1.3 (rank-1 $\Z_4$ drift growing at rate 1). Proved.** Take $h=\lfloor m/2\rfloor$ and $\omega_i=i^{\,y_{i+1}+\dots+y_{i+h}}$, a stabilizer phase ($\Z_4$-linear).
- For $1\le d\le h'=\min(h,m-h)$: $\bar\omega_i\omega_j\vert_O=i^{\,y_{i+h+1}+\dots+y_{i+h+d}}$, which has rank $d$, so the ranks grow at rate $1$.
- Each factor sums to $1+i$, so
$$G_{i,i+d}=2^{-m}\,2^{m-2d}(1+i)^d=z^d,\qquad z=\tfrac{1+i}4,\ \lvert z\rvert=2^{-3/2}.$$
- Gershgorin row sum: $2\sum_d2^{-3d/2}=1.094>1$, the case route 25 could not close.
- The truth: on $\lvert d\rvert\le h'$ this is KMS with complex ratio. Its symbol is $f(\theta)=\mathrm{Re}\frac{1+ze^{i\theta}}{1-ze^{i\theta}}=\frac{1-\lvert z\rvert^2}{\lvert1-ze^{i\theta}\rvert^2}\ge\frac{1-\lvert z\rvert}{1+\lvert z\rvert}$.
- The remainder, $\lvert d\rvert>h'$, has entries $\le2\cdot2^{-\lvert d\rvert}$ and norm $\le4\cdot2^{-h'}$. So
$$\lambda_{\min}\ \ge\ \frac{1-2^{-3/2}}{1+2^{-3/2}}-2^{\,3-\lfloor m/2\rfloor}\ =\ 0.4776-o(1).$$

**Lemma 1.4 (Markov Grams). Proved.** Let $G$ be Hermitian with unit diagonal and $G_{ij}=\prod_{t=i}^{j-1}g_t$ for $i<j$, with $\lvert g_t\rvert\le r<1$. Then $\lambda_{\min}(G)\ge(1-r)/(1+r)$, uniformly in the length.
*Proof.*
- $G$ is the Gram of $v_1=u_1$, $v_{t+1}=g_tv_t+s_tu_{t+1}$ with $s_t=\sqrt{1-\lvert g_t\rvert^2}$ and $(u_t)$ orthonormal. Induction: $u_{t+1}\perp v_1,\dots,v_t$.
- So $v=Bu$, and $B^{-1}$ is lower bidiagonal with diagonal $1/s_t$ (first entry $1$) and subdiagonal $-g_t/s_t$.
- Hence $\lVert B^{-1}\rVert\le\max_t1/s_t+\max_t\lvert g_t\rvert/s_t\le(1+r)/\sqrt{1-r^2}$.
- Then $\lambda_{\min}=\sigma_{\min}(B)^2\ge(1-r)/(1+r)$. $\square$

*Use.* Whenever the phases make the chain Gram multiplicative, as in Ex 1.3, conditioning is controlled by the **largest single-step cosine**, not by the row sum. The spatial factor $2^{-d}$ is always multiplicative. Ex 1.2 is not multiplicative: its phase factor $\tfrac12$ does not compound with $d$. That is why §2 uses supports instead.

**Calibration for route 27.** For unthickened sliding windows of width $m$, sliding by $1$, with any phases, the prediction is $\lambda_{\min}\ge\tfrac14$ (Cor 2.3). With a common thickening set $L$ it is $\ge\tfrac18$ (by the tensor factorisation, $\lambda_{\min}(G_L)=\tfrac12$). The stationary examples above tend to $2/3$, $0.4748$, $1/3$ and $0.4776$ as $L,m\to\infty$. A numerical value below $\tfrac14$ would refute Thm 2.2.

## 2. Private mass closes creeping chains; phases are not needed

**Lemma 2.1 (block private mass). Proved.** Let $V=\sum_CV_C$ be a sum of subspaces, and let $P_C$ be pairwise disjoint sets such that every $x\in V_{C'}$ vanishes on $P_C$ for $C'\ne C$. Suppose $\lVert\mathbf 1_{P_C}x\rVert^2\ge\pi_C\lVert x\rVert^2$ for all $x\in V_C$. Then:
- $\lVert\sum_Cx_C\rVert^2\ge\sum_C\pi_C\lVert x_C\rVert^2$;
- $\mathrm{cap}(V;u')\le\sum_C\kappa_C/\pi_C$, where $\kappa_C=\mathrm{cap}(V_C;u')$.

*Proof.* The first bound is $\lVert x\rVert^2\ge\sum_C\lVert\mathbf 1_{P_C}x\rVert^2=\sum_C\lVert\mathbf 1_{P_C}x_C\rVert^2$. For the second: $\lvert\langle x,u'\rangle\rvert\le\sum_C\lVert x_C\rVert\sqrt{\kappa_C}\le(\sum\pi_C\lVert x_C\rVert^2)^{1/2}(\sum\kappa_C/\pi_C)^{1/2}$. $\square$

For singletons this is route 02's private-mass lemma. The content is in computing $\pi_C$, and route 02/03 only used the union bound $\pi\ge1-\sum_{C'}2^{-c}$, which is $0$ for any chain.

**Definition.** An **interval chain** is a sequence of flats $A_1,\dots,A_L$ (any dimensions, any positions) with
$$A_i\cap A_k\ \subseteq\ A_j\qquad(i<j<k).$$
Put $H_i^-=A_i\cap A_{i-1}$ and $H_i^+=A_i\cap A_{i+1}$ (empty at the ends). Piece $i$ is a **zigzag** if $H_i^-$ and $H_i^+$ are disjoint hyperplanes of $A_i$, i.e. complementary cosets of one hyperplane.

**Theorem 2.2 (interval chains). Proved.** In an interval chain, let $i$ be a non-zigzag piece with $A_i\not\subseteq A_{i\pm1}$. Then
$$\pi_i:=\frac{\lvert A_i\setminus\bigcup_{j\ne i}A_j\rvert}{\lvert A_i\rvert}\ \ge\ \frac14 .$$
Hence, if no piece is a zigzag, $\lambda_{\min}(G)\ge\tfrac14$ for **every** choice of phases (stabilizer or not: only $\lvert\tau_i\rvert=\lvert A_i\rvert^{-1/2}\mathbf 1_{A_i}$ is used), and $\mathrm{cap}\le4\sum_iF_i$.
*Proof.*
- For $j<i$, the interval property with $j<i-1<i$ gives $A_j\cap A_i\subseteq A_{i-1}$, so $A_j\cap A_i\subseteq H_i^-$. Likewise $A_j\cap A_i\subseteq H_i^+$ for $j>i$.
- So $A_i\setminus\bigcup_{j\ne i}A_j=A_i\setminus(H_i^-\cup H_i^+)$. Both are proper subflats (or empty), each of fraction $\le\tfrac12$.
- If one has fraction $\le\tfrac14$, then $\pi_i\ge1-\tfrac12-\tfrac14$.
- Otherwise both are hyperplanes. If they are equal, $\pi_i=\tfrac12$. If they are distinct and meet, they meet in a codimension-2 flat, and $\pi_i=1-\tfrac12-\tfrac12+\tfrac14$. The remaining case, disjoint, is a zigzag.
- The Gram statement is Lemma 2.1 with singletons and $P_i=A_i\setminus\bigcup_{j\ne i}A_j$ (where $\lvert\tau_i\rvert$ is constant), which gives $\lambda_{\min}\ge\min\pi_i$. The capture bound follows with $\kappa_i=F_i$. $\square$

**Corollary 2.3 (monotone coordinate-window chains). Proved.** In some affine coordinate system of $\F_2^n$, let $A_i=p_i+V_{W_i}$ with $W_i=[l_i,r_i]$ intervals of a fixed ordering, $l_i$ and $r_i$ strictly increasing, $r_i>l_i$, and consecutive pieces intersecting. Widths and steps are arbitrary, and offsets $p_i$ are allowed. Then every piece has $\pi_i=\tfrac14$ exactly, so $\lambda_{\min}\ge\tfrac14$ for all phases, all lengths and all widths.
*Proof.*
- *Consistency.* If $A_j\cap A_{j+1}\ne\emptyset$, then $p_j(s)=p_{j+1}(s)$ for $s\notin W_j\cup W_{j+1}$. Chaining along consecutive pairs gives values $a_s$, $b_s$ with $p_j(s)=a_s$ whenever $s>r_j$, and $p_j(s)=b_s$ whenever $s<l_j$.
- *Interval property.* Let $x\in A_i\cap A_k$ with $i<j<k$, and $s\notin W_j$. If $s<l_j$, then $s<l_k$, so $x_s=p_k(s)=b_s=p_j(s)$. If $s>r_j$, then $s>r_i$, so $x_s=a_s=p_j(s)$.
- *Traces.* $H_i^-=\{x\in A_i:x_s=a_s,\ r_{i-1}<s\le r_i\}$ and $H_i^+=\{x_s=b_s,\ l_i\le s<l_{i+1}\}$. They constrain the disjoint coordinate sets near $r_i$ and near $l_i$ (disjoint when both are hyperplanes, since $r_i>l_i$), so the piece is never a zigzag. Theorem 2.2 applies.
- In fact $A_i\setminus(H^-_i\cup H^+_i)\supseteq\{x_{r_i}\ne a_{r_i},\ x_{l_i}\ne b_{l_i}\}$, which is exactly $\tfrac14$ when both traces are hyperplanes. $\square$

**Answer to the coordinator's reduction (31's form).** Referee 31 reduces (C1) to: which Gauss-phase patterns are realisable, and can any approach the obstruction $\epsilon_{ij}\approx-\bar u_iu_j$ (all entries anti-aligned with a unit vector $u$), which is the only way to drive $\lambda_{\min}$ to $0$ against moduli $2^{-d-1}$?
- **Answer (Proved, Cor 2.3): no realisable pattern on a monotone chain comes within $\tfrac14$ of it.** The obstruction would need $f(\theta_0)=0$ for some Bloch frequency. But $\lVert\sum_tc_t\tau_t\rVert^2\ge\tfrac14\sum\lvert c_t\rvert^2$ holds for all phases, because each $\tau_t$ carries $\tfrac14$ of its mass on points (both window ends set) that **no other piece touches**. The phase sum at such points has one term and cannot cancel.
- *Bloch-wave identity (Proved, same computation).* For stationary unit-step chains,
$$f(\theta)=\sum_{u\ge1}2^{-u-1}\,\mathbb E_{y:\ \lvert T(y)\rvert=u}\Big\lvert\sum_{t\in T(y)}e^{it\theta}\omega_t(y)\Big\rvert^2+O(2^{-m}),$$
  where $T(y)$ is the set of windows containing $y$. The $u=1$ term is identically $\tfrac14$, and Gauss phases act only on $u\ge2$. So 31's obstruction is unreachable by $\tfrac14$. In Ex 1.2, the phases take the $u\ge2$ part down to $\tfrac1{12}$ at best (total $\tfrac13$).
- **The realisability question is therefore moot for monotone chains.** It becomes meaningful only where private mass vanishes (§4).

**Corollary 2.4 (arbitrary thickening). Proved.** Write $\F_2^n=\F_2^Y\times\F_2^T$. Call a class $C$ **$y$-uniform** on the $y$-flat $A_C$ if every $x\in\mathrm{span}\,C$ vanishes off $A_C\times\F_2^T$ and $y\mapsto\sum_z\lvert x(y,z)\rvert^2$ is constant on $A_C$. Examples:
- a glued thickened window cluster, $x=Q_C\cdot\mathbf 1_{A_C}(y)g(z)$, for **any** direction set $L_C$ and any frame $Q_C(y,z)$;
- a single piece on any flat whose fibres over its $y$-projection are translates of one subspace.

If the $y$-flats $A_C$ form an interval chain without zigzags (e.g. Cor 2.3), then $P_C=(A_C\setminus\bigcup_{C'\ne C}A_{C'})\times\F_2^T$ satisfies Lemma 2.1 with $\pi_C\ge\tfrac14$. So $\lVert\sum x_C\rVert^2\ge\tfrac14\sum\lVert x_C\rVert^2$, and $\mathrm{cap}\le4\sum_C\kappa_C$.
*Proof.* Other classes vanish on $P_C$ because their $y$-support misses it. $y$-uniformity gives $\lVert\mathbf 1_{P_C}x\rVert^2=\pi_C\lVert x\rVert^2$. $\square$

*Contrast with route 25.* Lemma 4.2's tensor factorisation needs a **common** $L$. Cor 2.4 does not: clusters with different thickening sets, or different frames depending on $z$, are covered.

**Theorem 2.5 (Harris–Kraft private mass in coordinate geometry). Proved.**
- *Setting.* Classes $C$ are $y$-uniform (Cor 2.4) on $y$-flats $A_C=p_C+V_{W_C}$, coordinate in one common affine basis of $\F_2^Y$, with no containment $A_C\subseteq A_{C'}$. Suppose that for each $C$ there is a point $a^C\in A_C$ such that every $A_{C'}$ meeting $A_C$ passes through $a^C$ on the coordinates it constrains: $p_{C'}(s)=a^C_s$ for $s\in D_{C'}:=W_C\setminus W_{C'}$. This holds, for example, when all $A_C$ are linear, with $a=0$.
- *Blockers.* Let $\mathcal D_C$ be any family of nonempty subsets of $W_C$ such that each $D_{C'}$ (over $C'$ with $A_{C'}\cap A_C\ne\emptyset$) contains a member of $\mathcal D_C$.
- *Claim.*
$$\pi_C\ \ge\ \prod_{D\in\mathcal D_C}\big(1-2^{-\lvert D\rvert}\big)\ \ge\ \exp\Big(-2\sum_{D\in\mathcal D_C}2^{-\lvert D\rvert}\Big).$$

*Proof.*
- In the coordinates $w=y+a^C$ on $A_C$ ($w$ uniform on $\{0,1\}^{W_C}$), $A_C\cap A_{C'}=\{w_s=0\ \forall s\in D_{C'}\}$.
- So the private event is $\bigcap_{C'}\{w\cap D_{C'}\ne\emptyset\}\supseteq\bigcap_{D\in\mathcal D_C}\{w\cap D\ne\emptyset\}$. These are increasing events.
- Harris' inequality (FKG for product measures) gives $\Pr[\bigcap]\ge\prod\Pr=\prod(1-2^{-\lvert D\rvert})$.
- Use $-\ln(1-x)\le2x$ for $x\le\tfrac12$. $\square$

*Reading.* The union bound $1-\sum_{C'}2^{-c_{CC'}}$ (Kraft, 03 Cor 6.2) is replaced by a **product over distinct minimal blockers**. Two consequences:
- **Many neighbours sharing a blocker cost once.** In a 1-D chain every left neighbour is blocked by the singleton $\{r_C\}$, which gives $\prod=\tfrac14$ with $\mathcal D=\{\{l_C\},\{r_C\}\}$ (Cor 2.3 again).
- **Kraft sums of order $m$ are affordable.** $\pi_C\ge e^{-2K_C}$ with $K_C=\sum_{\mathcal D_C}2^{-\lvert D\rvert}$. Against costs $\kappa_C\lesssim2^{-m}\mathrm{poly}(m)$, any $K_C\le(1-\epsilon)\tfrac{\ln2}2m$ still gives negligible capture.

*Where Harris fails.*
- Conflicting offsets: two neighbours constraining the same coordinate to different values. They are then disjoint from each other, and the traces can be complementary (the zigzag of §4).
- Non-coordinate trace arrangements: three hyperplanes $\{\ell_1=0\},\{\ell_2=0\},\{\ell_1+\ell_2=0\}$ of $A_C$ cover it with Kraft sum $\tfrac32$.
- The Johnson ball, windows $U\setminus\{s\}$ for $s\in U$: $\mathcal D_C$ is all singletons and $\pi_C=2^{-m}$, although $\lambda_{\min}=\tfrac12$ for equal phases. That is a single-hull cluster (hull $V_U$ of dimension $m+1$), already closed by 04 Thm 4.2 / 06. It is (C2)-like, not creeping.

## 3. Capture bounds for (C1) families

**Theorem 3.1 (coordinate super-classes in Lemma 1.1). Proved.** Let the high pieces be partitioned into
- **blocks** $\mathcal W_1,\dots,\mathcal W_q$, each a family of classes satisfying Lemma 2.1 *internally* (private sets computed against the members of the same block only), with fractions $\pi_C$ and costs $\kappa_C$;
- other classes $X_1,\dots,X_r$ (glued clusters, singletons) with costs $\kappa_X$.

Let $\epsilon(\cdot,\cdot)$ denote sup-cosines between class spans (e.g. route 25's $b$ from Prop 2.1). Define
- $\kappa(\mathcal W)=\sum_{C\in\mathcal W}\kappa_C/\pi_C$;
- $\beta(\mathcal W,X)=\big(\sum_{C\in\mathcal W}\epsilon(C,X)^2/\pi_C\big)^{1/2}$;
- $\beta(\mathcal W,\mathcal W')=\big(\sum_{C\in\mathcal W,C'\in\mathcal W'}\epsilon(C,C')^2/(\pi_C\pi_{C'})\big)^{1/2}$;
- $\beta(X,X')=\epsilon(X,X')$.

If the symmetric matrix $\mathcal B$ of these entries has $\lVert\mathcal B\rVert<1$, then
$$\mathrm{cap}(\text{high part};u')\ \le\ \frac{\sum_a\kappa(\mathcal W_a)+\sum_b\kappa_{X_b}}{1-\lVert\mathcal B\rVert}.$$
*Proof.*
- By Lemma 2.1, $\mathrm{cap}(\mathrm{span}\,\mathcal W;u')\le\kappa(\mathcal W)$.
- For a unit $x=\sum_{C\in\mathcal W}x_C$ we have $\sum\pi_C\lVert x_C\rVert^2\le1$. So for unit $y\in X$, $\lvert\langle x,y\rangle\rvert\le\sum_C\epsilon(C,X)\lVert x_C\rVert\le\beta(\mathcal W,X)$ by Cauchy–Schwarz. The block–block entry follows in the same way.
- Apply 21 Lemma 1.1 (refereed Correct) to the nodes $\{\mathcal W_a\}\cup\{X_b\}$. $\square$

*What changes.* A block's cross terms aggregate in $\ell^2$ with weight $1/\pi$, not in $\ell^1$. Inside a block there is **no Gershgorin condition at all**: stalled, $\Z_4$-creeping, incompatible and even rank-0 steps are all absorbed.

**Corollary 3.2 (route 25 Thm 6.1 with blocks). Proved for the high part; the combination with low/private pieces is a Sketch.**
- In Thm 6.1, allow blocks as nodes, with the seed threshold on rows of $\mathcal B$. Per referee 31 the threshold should be $\tfrac12$; the argument is unchanged.
- The high-part estimate is Thm 3.1.
- The low/private combination needs 24's Thm 3.6 sentence per member class $C$, with the directional Kraft sums $\theta_C^2$ aggregated as $\sum_C\theta_C^2/\pi_C$. I have not written that out, so it is a Sketch.
- *Consequence:* a creeping chain in interval or Harris geometry (Thm 2.2, Thm 2.5) never seeds, whatever its Gauss ranks.

**Corollary 3.3 (route 25's explicit family with arbitrary drift). Proved.**
- *The family.* Route 25's $\mathcal F(n,\epsilon)$: $P=\lceil n'^2/m^2\rceil$ orderings satisfying Prop 5.1(d),(e); windows of width $m=\lceil\sqrt n\rceil$; clusters $C_{p,i}$ thickened by **any** nonempty direction sets $L_{p,i}$ and glued by **any** frames $\omega_{p,i}$ (stabilizer phases in $(y,z)$). No markers, and no condition (A1)/(A2) on the drift. Stalled rank-2, rank-1 $\Z_4$, and incompatible steps are all allowed.
- *Claim.* It still has $M\le8n^{2+\epsilon}$, covers $\ge N/3$ layer points (Prop 5.1(a),(d) do not involve phases), and
$$\mathrm{cap}(\mathrm{span}\,\mathcal F;D^n_3)\ \le\ 10\,n^2m^3\,2^{-m}=2^{-\sqrt n(1-o(1))}.$$

*Proof.*
- All $y$-flats $V_{W_{p,i}}$ are linear coordinate flats in one basis, and each cluster is $y$-uniform (Cor 2.4). There is no containment: same-ordering windows differ, and cross-ordering windows meet in $\le m/4$ coordinates.
- Apply Thm 2.5 to one block containing all clusters, with $a=0$. The blockers of $C_{p,i}$ are:
  - the singletons $\{\pi_p(i+1)\}$ and $\{\pi_p(i+m)\}$, covering all same-ordering neighbours (as in Cor 2.3);
  - the sets $W\setminus W'$, of size $\ge3m/4$, for the $\le2n^2$ clusters of other orderings.
- Hence $\pi\ge\tfrac14(1-2^{-3m/4})^{2n^2}\ge\tfrac15$ for $n\ge n_0$.
- Costs are $\kappa_C\le\Sigma(V_W)/N\le D(m)2^{-m}$ (route 25 Thm 5.2, via 10 Lemma 1.3), and there are $\le2n^2$ clusters.
- Lemma 2.1 gives $\mathrm{cap}\le5\cdot2n^2\cdot m^32^{-m}$. $\square$

This settles route 25 §5 Remark 3 ("without markers, a base drift that stalls at rank $\le2$ is the §6 residual"): the residual is empty for this family.

## 4. What remains, and where exponential ill-conditioning could live

**Proposition 4.1 (only exponential ill-conditioning matters). Proved.** Let $\mathcal H$ be $M_H$ pieces of dimension $\ge m\ge m_0(k)$. Then
$$\mathrm{cap}(\mathrm{span}\,\mathcal H)\ \le\ \frac{M_H\,D(m)^2\,2^{-m}}{N\,\lambda_{\min}(G_{\mathcal H})}.$$
So $\mathcal H$ captures $\le M_HF$ unless $\lambda_{\min}(G_{\mathcal H})<D(m)^22^{-m}/\rho_k$.
*Proof.* $\lVert\sum c_j\tau_j\rVert^2\ge\lambda_{\min}\sum\lvert c_j\rvert^2$, and $\lvert\langle\sum c_j\tau_j,u\rangle\rvert^2\le\sum\lvert c_j\rvert^2\sum F_j$. Then $F_j\le D(m_j)^22^{-m_j}/N$ (21 Lemma 1.2), which is decreasing in $m_j$ for $m_j\ge m_0(k)$. $\square$

This is the quantitative form of route 26's remark that high pieces capture only through ill-conditioned directions. For (C1) it means that **a creeping chain matters only if its Gram is ill-conditioned exponentially in the piece dimension.** Polynomial degeneration in the chain length $L\le M$ is harmless once $m\ge C\log_2M$.

**Proposition 4.2 (stationary chains degrade at most polynomially).**
- *Setting.* $\tau_{t+1}=U\tau_t$ for a fixed unitary $U$ permuting stabilizer states (an affine map composed with a Clifford phase), so that $G_{ij}=g(j-i)$.
- *Hypothesis.* $\lvert g(d)\rvert\le C\varrho^{-\lvert d\rvert}$ for some $\varrho>1$, apart from a PSD rank-one tail. (For linear coordinate chains the $d\ge m$ entries are $2^{-m}\bar u_iu_j$ with $u_i=\omega_i(0)$; that is $2^{-m}uu^\ast$ minus a band of norm $\le2m2^{-m}$.)
- *Claim.* The symbol $f$ is real-analytic, $f\ge0$ and $\int f=2\pi$. If its zeros on the circle have orders $2k_1,\dots,2k_q$ and $K=\sum k_j$, then
$$\lambda_{\min}(G_L)\ \ge\ c_f\,(L+K)^{-2K}.$$

*Proof (Proved, with a symbol-dependent $c_f$).*
- Let $p(z)=\prod_j(z-e^{i\theta_j})^{k_j}$. Then $f/\lvert p\rvert^2$ is continuous and positive on the circle, so $f\ge c_f\lvert p\rvert^2$.
- Hence $\langle c,T_L(f)c\rangle\ge c_f\lVert p\ast c\rVert^2$.
- For one factor, $e=(z-\zeta)c$ with $\lvert\zeta\rvert=1$ gives $\lvert c_t\rvert\le\sum_{s\le t}\lvert e_s\rvert$. So $\lVert c\rVert\le\sqrt{L}\lVert e\rVert_1\le\sqrt{L(L+1)}\lVert e\rVert$. Iterate over the $K$ factors, with lengths growing by one each time.

*Sketch (uniformity).* The number of zeros counted with multiplicity is $O(\log(C/(\varrho-1)))$ by Jensen on the annulus. A Harnack–Cartan bound should make $c_f\ge\exp(-O_{C,\varrho}(1))$. I have not checked the constants.

*Consequence.* A stationary creeping chain can reach Prop 4.1's threshold only if $L\ge2^{m/(2K)}$, far beyond $L\le n$ for $m\ge T=n^{\Omega(1)}$. **Exponential ill-conditioning needs non-stationarity** (boundary or telescoping effects), as in the bidiagonal example $v_i=u_i-2u_{i-1}$. Stabilizer moduli forbid that example at unit step, since its adjacent cosine is $2/\sqrt5>\tfrac12$.

**Proposition 4.3 (zigzag chains are the path basis; closed by refinement). Proved.**
- *Setting.* In an interval chain, let every piece except the two ends be a zigzag. Then $A_i=K_i\sqcup K_{i+1}$ with pairwise disjoint cells $K_i$ that are parallel cosets of one subspace. (Disjointness: for $j>i$, $K_i\cap K_j\subseteq A_{i-1}\cap A_j\subseteq A_{i+1}$, so $K_i\cap K_j\subseteq K_i\cap H_i^+=\emptyset$.)
- *Claim.* $\mathrm{span}\{\tau_i\}\subseteq\bigoplus_K\mathrm{span}\{\mathbf 1_K\tau_j:K\subseteq A_j\}$, an orthogonal sum of at most 2-dimensional pieces. Each summand is spanned by two stabilizer states on $K$ with cosine $0$, $1$ or $\le2^{-1/2}$. Hence
$$\mathrm{cap}\ \le\ \frac2{1-2^{-1/2}}\sum_KF_K\ \le\ 7\sum_KF_K .$$
- *Proof.* Cell supports are disjoint, so captures add. On a cell apply Gershgorin, or note that the summand is 1-dimensional when the cosine is $1$. $\square$
- *Remark.* The chain Gram itself is tridiagonal with off-diagonal entries $\gamma_i/2$. With rank-0 steps, $\lambda_{\min}=1-\cos(\pi/(L+1))\approx\pi^2/(2L^2)$: polynomial ill-conditioning, removed by re-basing to cells. This is route 26's difference chain, and it answers task item (3): the ill-conditioned direction captures only what the cells capture.

**Mixed chains (Sketch).** Let zigzag stretches alternate with non-zigzag pieces.
- Refine each stretch into its cells. Interior cells are private to the stretch and contribute as in Prop 4.3.
- The two end cells $K$ of a stretch lie inside a trace $H^\pm$ of the adjacent non-zigzag piece. Since that is the *trace*, not the private region, the non-zigzag piece keeps its $\pi\ge\tfrac14$.
- But the end-cell states have no private region. They must be bounded by Gauss cosines against the non-zigzag neighbour and its left traces, all nested inside $K$. This is a nested chain on one cell, which is closed by 20 Lemma 5.0 / 22 Prop R.1 when phases agree or pairwise disagree.
- I expect $\mathrm{cap}\le C\sum F$ here, but I have not written the nested-chain step with mixed phases.

**The residual (C1$^\ast$), precisely.** After Thm 2.2, Thm 2.5, Cor 3.3 and Prop 4.3, a creeping configuration seeds Thm 6.1 only if some piece $A$ has, among its near-duplicate neighbours, a **non-interval, non-Harris trace arrangement** not captured by a single-hull cluster. One of the following must hold:
- (a) *Loops:* $A_i\cap A_k\not\subseteq A_j$ for some $i<j<k$ along every ordering of the chain. The chain returns: directions are linearly dependent along it, as in the Fibonacci plane chain or windows of a sequence $v_s$ with $v_{s+m}\in\mathrm{span}(v_s,\dots,v_{s+m-1})$.
- (b) *Dependent traces:* three traces $\{\ell_1=\alpha\},\{\ell_2=\beta\},\{\ell_1+\ell_2=\gamma\}$ in $A$ coming from pieces whose hulls are not one $(m+1)$-flat.
- (c) *Conflicting offsets* that are not pure zigzags, i.e. mixed chains.

In all three, phases genuinely enter, because private mass can vanish. This is where referee 31's realisability question ("can chain Gauss sums approach $\epsilon_{ij}=-\bar u_iu_j$?") has content.

- *Test on the simplest (b) instance (Proved).* Take $A$ and three neighbours $A_1,A_2,A_3$ that are hyperplanes of one $(m+1)$-flat $B\supseteq A$ through a common codimension-2 flat $K\subseteq A$. With equal phases the Gram is $\tfrac12(I+J)$, so $\lambda_{\min}=\tfrac12$: the Fano incidence matrix is nonsingular. It is harmless, and it is in fact a single-hull cluster.
- *Test on (a).* The windows of a periodic sequence $v_{s+p}=v_s$ with $p>m$ are coordinate within any $p$ consecutive steps. Private mass then survives with $\pi\ge\tfrac14-\sum_{\text{wrap}}2^{-c}$, and wrap-around pairs have codimension $\ge p-m$. So loops matter only when the return period is $\le m+O(1)$, i.e. when the chain stays inside a hull of dimension $m+O(1)$: again a single-hull cluster (04 Thm 4.2).

**Conjecture 4.4 (C1 is empty modulo single-hull clusters and nested chains).** Every creeping configuration is, after refining zigzag stretches into cells, a union of:
- interval or Harris blocks (Thm 2.2, 2.5);
- single-hull clusters of hull excess $O(\log M)$ (04 Thm 4.2, polylog);
- nested chains on single cells (20 Lemma 5.0, 22 Prop R.1).

In particular Conj 6.2 of route 25 holds for (C1) with $\mathrm{cap}\le C_kM\,\mathrm{polylog}(M)F$. *Evidence:* §2–§4, and every loop or dependent-trace test above lands in a single hull. *Status:* Conjecture; the missing piece is a structure lemma saying that "non-interval within codimension $O(\log M)$" forces a common hull of excess $O(\log M)$.

## Hand-back

**Main results.**
1. **Proved: exact chain Grams with Gauss phases (§1).**
   - Stalled rank-2 drift falls into three sign classes, with limiting $\lambda_{\min}$ equal to $2/3$, $0.4748$, $1/3$.
   - Rank-1 $\Z_4$ drift of rate 1 is exactly KMS with complex ratio $(1+i)/4$, so $\lambda_{\min}\to0.4776$ although its row sum is $1.09$.
   - Markov lemma: a product-form Gram has $\lambda_{\min}\ge(1-r)/(1+r)$.
2. **Proved: phase-free closure of creeping chains (§2).**
   - Thm 2.2: in any interval chain of flats, a non-zigzag piece has private fraction $\ge\tfrac14$. So $\lambda_{\min}\ge\tfrac14$ for **all phases**, and $\mathrm{cap}\le4\sum F$.
   - Cor 2.3: monotone coordinate-window chains have no zigzags (variable widths and steps, offsets allowed).
   - Cor 2.4: the same holds at cluster level with arbitrary per-cluster thickening sets and frames.
   - Thm 2.5 (Harris–Kraft): in coordinate geometry, private fraction $\ge\prod_{\text{blockers}}(1-2^{-\lvert D\rvert})\ge e^{-2K}$.
   - **Answer to referee 31's reduction:** on monotone chains no realisable phase pattern comes within $\tfrac14$ of the obstruction $\epsilon_{ij}=-\bar u_iu_j$, because the $u=1$ Bloch term is identically $\tfrac14$.
3. **Proved: capture (§3).**
   - Thm 3.1: coordinate super-classes inside 21 Lemma 1.1, with $\ell^2$-aggregated cross terms and no internal Gershgorin condition.
   - Cor 3.3: route 25's covering family with **arbitrary drift, no markers and arbitrary thickening** captures $\le10n^2m^32^{-m}$.
   - Cor 3.2 (the Thm 6.1 seed with blocks, threshold $\tfrac12$ per 31) is Proved for the high part; the low/private combination is a Sketch.
4. **Proved:**
   - Prop 4.1: only $\lambda_{\min}<D(m)^22^{-m}/\rho_k$ matters.
   - Prop 4.2: stationary chains degrade at most polynomially (constant symbol-dependent; uniformity is a Sketch).
   - Prop 4.3: pure zigzag chains (the path basis) are closed by cell refinement, $\mathrm{cap}\le7\sum_KF_K$. Their polynomial ill-conditioning is removed by re-basing, consistent with route 26.
5. **Refuted:** the premise that stalled rank-2 or rank-1 $\Z_4$ creeping chains need Gauss-phase input, or could have $\lambda_{\min}\to0$. On monotone (interval) geometry, $\lambda_{\min}\ge\tfrac14$ for every phase pattern.

**Best exponent.** Nothing unconditional. The class with $a=1+o(1)$ (indeed negligible capture) grows: any high family whose crowded part consists of interval chains, Harris-coordinate blocks with Kraft sums $\le(1-\epsilon)\tfrac{\ln2}2m$, and zigzag stretches, combined with route 25's glued clusters through Thm 3.1.

**Residual.** (C1$^\ast$) is non-interval ("looped") or dependent-trace creeping, and mixed zigzag chains (Sketch). Conj 4.4 says it reduces to single-hull clusters and nested chains. (C2) and (W) are untouched.

**Next steps.**
1. The structure lemma for Conj 4.4: a near-duplicate neighbourhood (codimension $\le O(\log M)$) that is non-interval and non-Harris forces a common hull of excess $O(\log M)$.
2. Write out the mixed-zigzag end-cell step with 22 Prop R.1.
3. The low/private combination in Cor 3.2.

**Needs from other routes.**
- **Route 27 (numerics):** check $\lambda_{\min}\ge\tfrac14$ on unthickened unit-step windows for random and adversarial phases (a violation refutes Thm 2.2). Report the infimum found; I conjecture it lies in $[\tfrac14,\tfrac13]$. Check the limits $2/3$, $0.4748$, $1/3$, $0.4776$.
- **Referee:** Thm 2.2 (short), Cor 2.3 (the consistency step), Thm 2.5 (Harris), Thm 3.1, Cor 3.3.
