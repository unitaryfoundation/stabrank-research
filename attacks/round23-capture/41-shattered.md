# Route 41: shattering (hybrid theorem, density lemma, $K=2$ budget)

**Status (2026-09-27): DONE; see Hand-back.** No general proof of the dichotomy; dense-cell budget Refuted (Prop 2.1); amplitude hybrid (Thm 3.3) and $K=2$ reduction to anchored components (Thm 4.5) Proved. Builds on referee 40 (Lemma 3.1 Warning density, Cor 2.2$^\ast$ density anatomy) and route 37 (Thm 1.3 frame-free bound, Thm 5.2 spatial hybrid). The dichotomy is NOT proved in general; see §0.

Labels: **Proved** (full proof here, or a one-line reduction to a refereed / coordinator-verified lemma or a classical theorem), **Sketch**, **Conjecture**, **Refuted**, **Remark**. Notation as in `36-pcc.md`: $N=\binom nk$, $\Lambda=\Lambda_k$, $D(d)=\binom d{\le k}$, $F=\rho_k/N$, pieces $\tau_j=2^{-m_j/2}\omega_j\mathbf 1_{A_j}$ with $\omega_j=i^{\ell_j}(-1)^{q_j}$ ($\mu_4$-valued, as in the brief), $U\supseteq$ all low supports any set, cells (= 36's proportionality parts, but computed with all high pieces, see below) $\alpha$ with cover set $J_\alpha$ and ratios $r^\alpha_j\in\mu_4$. For $x\in U^c$ covered by high pieces: $J(x)$, $K(x)=\lvert J(x)\rvert$, $E(x)=\bigcap_{j\in J(x)}A_j$, $w(x)=\dim E(x)$.

**Amplitudes.** For $v=\sum_jc_j\tau_j$ put $a_j=c_j2^{-m_j/2}$, so that $v(x)=\sum_{j:x\in A_j}a_j\omega_j(x)$.

**Frame used throughout (route 37, Thm 1.3, re-derived in one line).** Call a piece *high* if $m_j>T$ (no private class $L$; 37 Remark 1.5), let $U$ contain all low supports, $V_{\rm hi}$ the span of the high pieces and $W=\mathbf 1_{U^c}V_{\rm hi}$. For $v=v_{\rm lo}+v_{\rm hi}$: $\langle v,u\rangle=\langle\mathbf 1_Uv,u\rangle+\langle\mathbf 1_{U^c}v_{\rm hi},u\rangle$, and $\lVert\mathbf 1_{U^c}v_{\rm hi}\rVert=\lVert\mathbf 1_{U^c}v\rVert\le\lVert v\rVert$. Hence
$$\sqrt{N\,\mathrm{cap}}\ \le\ \sqrt{\lvert\Lambda\cap U\rvert}+\sqrt{\kappa},\qquad \kappa:=\sup_{0\ne f\in W}\frac{\lVert f\rVert^2_{1,\Lambda\setminus U}}{\lVert f\rVert^2}. \tag{0.1}$$
The goal $\mathrm{cap}\le CM\,\mathrm{polylog}\,F$ is equivalent (up to constants) to $\lvert\Lambda\cap U\rvert+\kappa\le CM\,\mathrm{polylog}$ for a suitable $U$. **Cells** are 36's parts, computed with *all* high pieces: $x\in U^c$ has cover set $J(x)$ and ratio vector; a cell $\alpha$ carries $W$ one-dimensionally: $\mathbf 1_\alpha f=\beta_\alpha(f)\,\omega_{j_0}\mathbf 1_\alpha$ for every $f\in W$.

## 0. Verdict

1. **The dichotomy of the task (item 2) is settled in the form "phases never shatter", and it does not close the problem.** Referee 40 (Lemma 3.1, via Warning's second theorem) proved what item 2 asks for: joint level sets of $K-1$ relative phases on the intersection flat have $\ge2^{w-3(K-1)}$ points, with **no rank condition at all**. So the rank branch of the hoped-for dichotomy never occurs. A cell is small only because of **geometry**: a thin intersection flat relative to the multiplicity, or exclusions (§1, Cor 1.1).
2. **The pure carving/density budget is FALSE (Refuted, Prop 2.1, Proved counterexample).** There are families of $M=O(n^{3/2+\epsilon})$ high pieces (random coordinate $m$-cubes, $m=n^{1/2-\epsilon}$, each doubled by a $\pm1$ linear twist so that every piece is heavy) in which a $(1-o(1))$ fraction of $\Lambda_3$ lies in cells of size $\le8$, i.e. in dense cells, while the capture is $2^{-\Omega(n^{1/2-\epsilon})}$. This is the first **proved complementarity example** (referee 40's request: dense cells, small capture; it is closed by tame classes, by re-based private mass and by §3's rooting, but by no cell argument): Cor 2.2$^\ast$'s anatomy is satisfied by a harmless family, so "bound the layer mass of dense cells by $CM\,\mathrm{polylog}$" (the phase-free residual as currently phrased) cannot be proved. Some information beyond the cell geometry must enter.
3. **What can enter instead, locally and frame-free: amplitudes (Proved, Thm 3.1).** A dense layer point is harmless when every high piece covering it has its amplitude $a_j$ controlled by the mass of $f$ on **large** cells (size $\ge S=n^{O(k)}$), with a polynomial constant. Such pieces are **rooted**: a large private cell, a trace with two large ratio levels, propagation through large cells, or a nontrivial holonomy cycle (Lemma 3.2). Combined with (0.1) and the cell charge of sparse cells, this gives a three-term certificate for $\kappa$ with no conditioning numbers and no tame classes (Thm 3.3). Prop 2.1's family, route 25's family, Kerdock clusters, ladders and 16/15-type clusters are all closed by it or by the cell charge (§5).
4. **Sharpened anatomy (Proved, Cor 3.4).** A $\delta$-approximant must place $\Omega(N)$ layer points in $U$ or in dense cells covered by at least one **unrooted** high piece. "Shattered" is replaced by "shattered and unrooted".
5. **$K=2$ (task item 3) (Proved reduction, Thm 4.4).** For families with at most two high supports through each point of $U^c$: rooting propagates **additively** along agreeing traces (ratios are units of $\Z[i]$), so every component with one root is rooted with constant $\le M+5$. An unrooted component has a one-dimensional **kernel web** $h_{\mathcal K}=\sum g_j\omega_j\mathbf 1_{A_j}$, $g_j\in\mu_4$, vanishing on every large cell. **Divisibility Lemma 4.3 (Proved):** Gauss sums of stabilizer phases on $m$-flats lie in $(1+i)^m\Z[i]$, so a kernel web with small support off $U$ is zero unless it is nonzero on $U$. Hence the $K=2$ residual is the **$U$-anchored unrooted components** (the gadget family of referee 35, generalised); their pair cells carry $\le D(T+\log_2M+4)$ layer points per trace, and only their private cells are unbounded (Conj 4.5, carving for anchored private cells).
6. **Best exponent: unchanged unconditionally.** New proved classes with $a=1+o(1)$: every family whose dense layer points are covered only by rooted pieces (Cor 3.4); every $K=2$ family without $U$-anchored components carrying dense private cells (Thm 4.4).

## 1. What makes a cell small (quantitative anatomy)

Input (referee 40, Lemma 3.1, Proved there via Warning's second theorem): a nonempty joint level set of $r$ Clifford phases on a $w$-flat has $\ge2^{w-3r}$ points ($\ge2^{w-2r}$ for $\pm1$ phases). I add only the bookkeeping that locates small cells.

For $x\in U^c$ covered by high pieces let $\Lambda(x)\subseteq E(x)$ be the joint level set through $x$ of the $K(x)-1$ ratios $\omega_j/\omega_{j_0}$ on $E(x)$. Then the cell of $x$ is
$$\alpha(x)=\Lambda(x)\setminus\Big(U\cup\bigcup_{l\notin J(x)}A_l\Big),$$
because $y\in\Lambda(x)$ has $J(y)\supseteq J(x)$ with the same ratios, and $J(y)=J(x)$ iff $y$ avoids the other supports.

**Corollary 1.1 (deep / near-low / carved). Proved.** Fix $s\ge1$. If $\lvert\alpha(x)\rvert<s$, then at least one of:
- **(D) deep:** $w(x)<\log_2(2s)+3(K(x)-1)$;
- **(N) near-low:** $\lvert\Lambda(x)\cap U\rvert\ge\tfrac14\lvert\Lambda(x)\rvert$, and then $w(x)\le T+\log_2M+3K(x)-1$;
- **(C) carved:** $\lvert\Lambda(x)\cap\bigcup_{l\notin J(x)}A_l\rvert\ge\tfrac14\lvert\Lambda(x)\rvert$; the carved points have multiplicity $\ge K(x)+1$.

*Proof.* If (D) fails, $\lvert\Lambda(x)\rvert\ge2^{w-3(K-1)}\ge2s>2\lvert\alpha(x)\rvert$, so more than half of $\Lambda(x)$ lies in $U$ or in other supports; one of the two takes a quarter. In case (N), $\lvert U\rvert\le M2^T$ (at most $M$ low flats) gives $2^{w-3(K-1)-2}\le M2^T$. $\square$

*Reading.*
- At bounded multiplicity, phases shatter by at most $8^{K-1}$. The only phase-driven small cells are (D) with $K\gtrsim(w-\log_2s)/3$: many high pieces through one common flat. Kerdock clusters and nested ladders with changing phases are of this type, and referee 40 closes both (Thm 2.1 when $\mu-1\le(d-\log_2s_0)/3$, Gershgorin otherwise; ladders by Lemma 3.1).
- For $K$-locally finite families, a point of maximal multiplicity $K$ is never carved, so its small cell sits in a lattice flat of dimension $<\max(\log_2(2s),\,T+\log_2M+2)+3K$: a **thin lattice flat**, holding $\le D(\cdot)=\mathrm{polylog}$ layer points. Carving happens one level down, by the thin or thick traces of the level above.

## 2. The dense-cell budget is false: a proved complementarity example

Referee 40 asked for a family that (i) puts $\Omega(N)$ layer points in dense cells and (ii) has small capture, and suggested (next step 1) bounding the layer mass of dense cells by $CM\,\mathrm{polylog}$. Here is (i)+(ii), which refutes that budget.

**Proposition 2.1 (random doubled subcubes). Proved.** Let $k=3$, $0<\epsilon<\tfrac16$, $m=\lfloor n^{1/2-\epsilon}\rfloor$, $M_0=\lceil Cn^3\log n/m^3\rceil=\tilde O(n^{3/2+3\epsilon})$, and $T<m$ (e.g. $T=\log^3n$). For $n$ large there are $m$-sets $S_1,\dots,S_{M_0}\subseteq[n]$ and $a_i\in S_i$ such that the family of $M=2M_0$ pieces
$$g_i=2^{-m/2}\mathbf 1_{Q_i},\qquad g_i'=2^{-m/2}(-1)^{x_{a_i}}\mathbf 1_{Q_i},\qquad Q_i=\{x:\mathrm{supp}\,x\subseteq S_i\},$$
has:
1. every piece high and heavy (private fraction $0$), $U=\emptyset$ admissible (no low pieces);
2. $(1-o(1))N$ layer points $x$ whose cell has $\le8$ points and layer density $\ge\tfrac18$; this stays true for every $U$ (so $\lvert\Lambda\cap(U\cup Y_{\rm dens}(U))\rvert\ge(1-o(1))N$ for every admissible $U$);
3. $\mathrm{cap}_{\rm span}(D^n_3)\le4M_0m^62^{-m}/N=2^{-\Omega(n^{1/2-\epsilon})}$.

*Proof.* Choose the $S_i$ independently and uniformly among $m$-subsets, and $a_i\in S_i$ arbitrarily.

*Item 1.* $g_i,g'_i$ have the same support, so neither has private points. $m>T$.

*Item 2, cells.* Let $x\in\Lambda$ have support $t$, and $\mathcal S_t=\{i:S_i\supseteq t\}$. Call $t$ **good** if some $i\ne i'$ in $\mathcal S_t$ have $S_i\cap S_{i'}=t$. The cover set of $x$ is $\{g_i,g'_i:i\in\mathcal S_t\}$. A point $y$ in the cell of $x$ has the same cover set, so $y\in Q_i\cap Q_{i'}$, i.e. $\mathrm{supp}\,y\subseteq t$: the cell has $\le2^3$ points, and $x$ is its only weight-3 point. Enlarging $U$ only shrinks cells. So the claim holds for every good $t$.

*Item 2, most triples are good.* For fixed $t$, $\lvert\mathcal S_t\rvert\sim\mathrm{Bin}(M_0,p)$ with $p=\frac{m(m-1)(m-2)}{n(n-1)(n-2)}$, mean $\ge\tfrac C2\log n$; so $\Pr[\lvert\mathcal S_t\rvert<2]\le n^{-2}$ for $C$ large. Given two indices in $\mathcal S_t$, the sets $S_i\setminus t$, $S_{i'}\setminus t$ are independent uniform $(m-3)$-subsets of $[n]\setminus t$, and they meet with probability $\le(m-3)^2/(n-m)\le2n^{-2\epsilon}$. So $\mathbb E\,\#\{\text{bad }t\}\le(n^{-2}+2n^{-2\epsilon})N$.

*Item 3.* Put $h_i^b=2^{-(m-1)/2}\mathbf 1_{Q_i\cap\{x_{a_i}=b\}}$. Then $\mathrm{span}\{g_i,g_i'\}=\mathrm{span}\{h_i^0,h_i^1\}$, so the family's span is spanned by the $2M_0$ stabilizer states $h_i^b$. For $r_0=\lceil2/\epsilon\rceil$: $\Pr[\lvert S_i\cap S_{i'}\rvert\ge r_0]\le\binom m{r_0}(m/n)^{r_0}\le(m^2/n)^{r_0}\le n^{-4}$, and there are $\le M_0^2=n^{3+6\epsilon+o(1)}$ pairs; so w.h.p. all pairwise intersections have $<r_0$ elements. Then $h_i^b$ has private fraction (against all other $h$'s; $h^0_i,h^1_i$ are disjoint)
$$\pi\ \ge\ 1-\sum_{i'\ne i}\frac{2^{\lvert S_i\cap S_{i'}\rvert}}{2^{m-1}}\ \ge\ 1-M_02^{r_0+1-m}\ \ge\ \tfrac12 .$$
By the private-mass lemma (28 Lemma 2.1 with singletons, refereed Correct by 32; = 03 Lemma 2.1), $\mathrm{cap}\le\sum_{i,b}\lvert\langle h_i^b,u\rangle\rvert^2/\pi\le2\cdot2M_0\binom m3^22^{-(m-1)}/N$.

Finally, fix a realisation where the pairwise-intersection event holds and the number of bad triples is at most twice its expectation (both have probability $\ge\tfrac12$ for large $n$ by Markov and the union bound). $\square$

**Consequences.**
- **Refuted:** "for $M\le n^{2+\epsilon}$, some admissible $U$ has $\lvert\Lambda\cap(U\cup Y_{\rm dens})\rvert\le CM\,\mathrm{polylog}$". Prop 2.1 violates it at $M=\tilde O(n^{3/2+3\epsilon})$ with $\lvert\Lambda\cap Y_{\rm dens}\rvert=(1-o(1))N$. So the phase-free residual "bound the layer mass in dense cells carved by $\le M$ transverse flats plus $U$" is **not provable as stated**: dense cells can cover the layer at essentially no capture. Cor 2.2$^\ast$ is a correct necessary condition, but the gap between it and capture is real.
- **This is the complementarity example** of 36 §2.2 / 40 §6.3, now proved: shattering on $\Lambda$ (cells of size $\le8$) with capture $2^{-\Omega(\sqrt n)}$.
- **What kills it is not the cell geometry.** It is closed by (i) private mass after re-basing (the proof), (ii) tame classes: all pieces are $\pm1$-linear, so 10 Thm 1.4 in the frame $Q=1$ gives $\mathrm{cap}\le2M_0D(m)2^{-m}$ outright, and (iii) amplitudes: off the other cubes, $Q_i$ is covered by $\{g_i,g_i'\}$ with ratio $(-1)^{x_{a_i}}$, two cells of size $\approx2^{m-1}$ each, which determine $a_i\pm a_i'$, hence both amplitudes, from $\lVert f\rVert$ alone (§3). Giving each pair its own random full-rank quadratic phase $(-1)^{q_i}$ (on both $g_i$ and $g_i'$) kills (ii) in any single frame (the overlaps are cubes of dimension $<r_0=O(1)$, each costing $\Theta(1)$ in 10 Thm 2.4), keeps (i) and (iii), and keeps the cells (Sketch for the frame claim). Multi-frame tame classes (one class per pair, Gershgorin across pairs) still close it. So Prop 2.1 is a complementarity example for **cells versus everything else**, not for tame versus rooted.
- *Phase-free variant (Sketch).* Replace $g'_i$ by the uniform state on $Q_{S_i\cup\{b_i\}}$ with a random coordinate $b_i\notin S_i$. Then $g_i$ is heavy, every cover set of a good $x$ still contains two pieces with supports $Q_i,Q_{i'}$, so its cell is still inside the cube on $t$; and $Q_{S_i\cup\{b_i\}}\setminus Q_i$ is a large private cell that roots $g'_i$, then $g_i$ through the large cell $Q_i\setminus\bigcup_{i'\ne i}Q_{i'}$ (§3). So the refutation does not rely on phases.
- *How cheap can dense cells be? (Remark.)* In Prop 2.1 each dense cell is cut out by a pair of members meeting exactly in $t$, and distinct triples need distinct pairs, so this mechanism needs $\binom M2\ge\#$(dense layer points), i.e. $M\gtrsim\sqrt N=n^{3/2}$. Isolation by $K$-fold intersections could need only $M^K\gtrsim N$. Either way, dense layer mass up to $M^2$ is free of capture, so a density budget could at best give $M\ge n^{k/2}$ (superquadratic only for $k\ge5$).

## 3. Amplitudes: the hybrid certificate

Fix $U$. Every $f\in W=\mathbf 1_{U^c}V_{\rm hi}$ has at least one **representation** $f=\sum_ja_j\omega_j\mathbf 1_{A_j\setminus U}$ (sum over high pieces; not unique if the restricted pieces are dependent). On a cell $\alpha$, $f=\beta_\alpha(f)\,\omega_{j_0(\alpha)}\mathbf 1_\alpha$ with
$$\beta_\alpha(f)=\sum_{j\in J_\alpha}r^\alpha_ja_j\quad(r^\alpha_j\in\mu_4),\qquad \sum_\alpha\lvert\alpha\rvert\,\lvert\beta_\alpha(f)\rvert^2\le\lVert f\rVert^2 .$$
The numbers $\beta_\alpha(f)$ depend only on $f$. (The ratios lie in $\mu_4$ because the $\omega_j$ are $\mu_4$-valued.)

**Definition 3.0 (rooted pieces).** Let $S\ge1$. A set $R$ of high pieces is **$(S,\kappa)$-rooted**, $\kappa=(\kappa_j)_{j\in R}$, if every $f\in W$ has a representation with $\lvert a_j\rvert\le\kappa_j\lVert f\rVert/\sqrt S$ for all $j\in R$. It is **strongly** rooted if this holds for every representation. A union of strongly rooted sets is strongly rooted.

**Theorem 3.1 (amplitude certificate). Proved.** Let $R$ be $(S,\kappa)$-rooted, and let $\Lambda_R$ be a set of points of $\Lambda\setminus U$ all of whose covering high pieces lie in $R$. With $n_j=\lvert A_j\cap\Lambda_R\rvert$, for every $f\in W$
$$\lVert\mathbf 1_{\Lambda_R}f\rVert_1\ \le\ \frac{\lVert f\rVert}{\sqrt S}\sum_{j\in R}\kappa_jn_j .$$
*Proof.* Take the representation of Definition 3.0. For $x\in\Lambda_R$, $f(x)=\sum_{j\in J(x)}a_j\omega_j(x)$ with $J(x)\subseteq R$, so $\lvert f(x)\rvert\le\sum_{j\in J(x)}\lvert a_j\rvert$. Sum over $x$ and exchange sums. $\square$

Since $n_j\le D(m_j)\le D(n)$ and $\lvert R\rvert\le M$, polynomial $\kappa_j$ and a polynomial $S$ make the right side $\le\sqrt{MD(T)}\,\lVert f\rVert$. The point: **$S$ is only polynomial**, while the pieces have dimension $>T\gg\log n$. Amplitude control at scale $1/\sqrt S$ is an exponentially weak conditioning requirement ($\lvert c_j\rvert\le\kappa_j2^{m_j/2}\lVert f\rVert/\sqrt S$), but it is certified locally, by cells.

**Lemma 3.2 (roots and propagation; strong form). Proved.** Let $\mathcal C_S$ be the cells of size $\ge S$, and $B(f)=(\sum_{\alpha\in\mathcal C_S}\lvert\alpha\rvert\lvert\beta_\alpha(f)\rvert^2)^{1/2}\le\lVert f\rVert$. For every representation of every $f$:
- (a) **private root.** If $\alpha\in\mathcal C_S$ has $J_\alpha=\{j\}$, then $\lvert a_j\rvert\le B(f)/\sqrt S$.
- (b) **rigid root.** If $\alpha_1,\alpha_2\in\mathcal C_S$ have $J_{\alpha_1}=J_{\alpha_2}=\{j,l\}$ and different ratios $r_1\ne r_2$ of $\omega_l/\omega_j$, then $\lvert a_l\rvert\le B(f)/\sqrt S$ and $\lvert a_j\rvert\le2B(f)/\sqrt S$.
- (c) **propagation.** If $\alpha\in\mathcal C_S$ has $J_\alpha=\{j\}\cup J'$ and $\lvert a_i\rvert\le\kappa_iB(f)/\sqrt S$ for $i\in J'$, then $\lvert a_j\rvert\le(1+\sum_{i\in J'}\kappa_i)B(f)/\sqrt S$.
- (d) **holonomy root.** Let $j_0,j_1,\dots,j_t=j_0$ be a cycle of distinct pieces and $\alpha_s\in\mathcal C_S$ with $J_{\alpha_s}=\{j_{s-1},j_s\}$. Writing $\beta_{\alpha_s}=\rho_sa_{j_{s-1}}+\rho'_sa_{j_s}$ ($\rho_s,\rho'_s\in\mu_4$), let $h=\prod_s(-\rho_s/\rho'_s)\in\mu_4$. If $h\ne1$, then $\lvert a_{j_0}\rvert\le\sqrt{t/2}\,B(f)/\sqrt S$.
- (e) **presented conditioning.** If the restricted pieces $\mathbf 1_{U^c}\tau_j$ (all high $j$) have Gram matrix with $\lambda_{\min}\ge\lambda>0$, then all high pieces are strongly rooted with $\kappa_j=\sqrt{S2^{-m_j}/\lambda}$.

*Proof.* Every $\alpha\in\mathcal C_S$ has $\lvert\beta_\alpha\rvert\le B(f)/\sqrt{\lvert\alpha\rvert}\le B(f)/\sqrt S$, and for distinct cells $\lvert\beta_{\alpha_1}\rvert^2+\lvert\beta_{\alpha_2}\rvert^2\le B(f)^2/S$.
- (a) $\beta_\alpha=r^\alpha_ja_j$ with $\lvert r\rvert=1$.
- (b) Normalise by $\omega_j$: $\beta_{\alpha_s}=a_j+r_sa_l$ (up to a common unit). Distinct elements of $\mu_4$ differ by $\ge\sqrt2$, so $\lvert a_l\rvert=\lvert\beta_{\alpha_1}-\beta_{\alpha_2}\rvert/\lvert r_1-r_2\rvert\le(\lvert\beta_{\alpha_1}\rvert+\lvert\beta_{\alpha_2}\rvert)/\sqrt2\le B/\sqrt S$, and $\lvert a_j\rvert\le\lvert\beta_{\alpha_1}\rvert+\lvert a_l\rvert\le2B/\sqrt S$.
- (c) $r^\alpha_ja_j=\beta_\alpha-\sum_{J'}r^\alpha_ia_i$.
- (d) $a_{j_s}=\epsilon_sa_{j_{s-1}}+\beta_{\alpha_s}/\rho'_s$ with $\epsilon_s=-\rho_s/\rho'_s\in\mu_4$. Going round, $a_{j_0}=ha_{j_0}+\sum_s(\text{unit})\beta_{\alpha_s}$. Since $h\in\mu_4\setminus\{1\}$, $\lvert1-h\rvert\ge\sqrt2$, and $\sum_s\lvert\beta_{\alpha_s}\rvert\le\sqrt t\,B/\sqrt S$ (distinct cells).
- (e) The representation is unique and $\sum_j\lvert c_j\rvert^2\le\lVert f\rVert^2/\lambda$; $a_j=c_j2^{-m_j/2}$. $\square$

(a)–(d) use only the cells; (e) is the conditioning route at exponential tolerance ($\lambda\ge S\,2^{-T}\mathrm{poly}$ suffices), which is referee 35's $2^{-T}$ tolerance restricted to the pieces that matter.

**Theorem 3.3 (three-term hybrid). Proved.** Fix $U$, a density threshold $\theta>0$, $S\ge1$ and an $(S,\kappa)$-rooted set $R$. Split $\Lambda\setminus U$ into
- $\Lambda_{\rm sp}$: layer points in cells of layer density $\lvert\alpha\cap\Lambda\rvert/\lvert\alpha\rvert\le\theta$, or covered by no high piece;
- $\Lambda_R$: the other layer points all of whose covering high pieces lie in $R$;
- $\Lambda_{\rm un}$: the rest (dense cells touching an unrooted piece).

Then
$$\sqrt{N\,\mathrm{cap}}\ \le\ \sqrt{\lvert\Lambda\cap U\rvert}+\sqrt{\theta N}+\frac1{\sqrt S}\sum_{j\in R}\kappa_j\,\lvert A_j\cap\Lambda_R\rvert+\sqrt{\lvert\Lambda_{\rm un}\rvert}.$$
*Proof.* By (0.1) it suffices to bound $\lVert f\rVert_{1,\Lambda\setminus U}$ for $f\in W$ by the last three terms times $\lVert f\rVert$. Split the $\ell^1$ norm over the three sets (37's spatial split; no orthogonality needed).
- $\Lambda_{\rm sp}$: $f=0$ at uncovered points. On a sparse cell, $\lVert\mathbf 1_{\alpha\cap\Lambda}f\rVert_1=\lvert\beta_\alpha\rvert\lvert\alpha\cap\Lambda\rvert$. By Cauchy–Schwarz, $\sum_\alpha\lvert\beta_\alpha\rvert\lvert\alpha\cap\Lambda\rvert\le(\sum_\alpha\lvert\alpha\rvert\lvert\beta_\alpha\rvert^2)^{1/2}(\sum_\alpha\lvert\alpha\cap\Lambda\rvert^2/\lvert\alpha\rvert)^{1/2}\le\lVert f\rVert\sqrt{\theta N}$, since $\lvert\alpha\cap\Lambda\rvert^2/\lvert\alpha\rvert\le\theta\lvert\alpha\cap\Lambda\rvert$ and cells are disjoint.
- $\Lambda_R$: Theorem 3.1.
- $\Lambda_{\rm un}$: $\lVert\mathbf 1_{\Lambda_{\rm un}}f\rVert_1\le\sqrt{\lvert\Lambda_{\rm un}\rvert}\,\lVert f\rVert$. $\square$

The last term may be replaced by any $\kappa$-certificate for $\mathbf 1_{\Lambda_{\rm un}}W$ (37 Thm 5.2 / Remark 1.4: tame classes, conditioning). Cell charges on $\Lambda_{\rm sp}$ are 36's Thm 2.1 in $\ell^1$ form (and 40's Cor 2.2$^\ast$ without the private factor $6M$, thanks to 37 Remark 1.5).

**Corollary 3.4 (anatomy: shattered AND unrooted). Proved.** Take $\theta=MD(T)/N$, and let $R$ be $(S,\kappa)$-rooted with $\kappa_j\le\kappa_\ast$ and $S\ge\kappa_\ast^2MD(n)^2/D(T)$ (polynomial if $\kappa_\ast$ is). If an $M$-term family has $\mathrm{cap}\ge1-\delta^2$, then
$$\lvert\Lambda\cap U\rvert+\lvert\Lambda_{\rm un}\rvert\ \ge\ \tfrac14(1-\delta^2)N-2MD(T).$$
*Proof.* $\sum_{j\in R}\kappa_j\lvert A_j\cap\Lambda_R\rvert\le M\kappa_\ast D(n)\le\sqrt{SMD(T)}$. So the middle terms of Theorem 3.3 are each $\le\sqrt{MD(T)}$; square with $(a+b+c+d)^2\le4(a^2+b^2+c^2+d^2)$. $\square$

*Reading.* Compared with Cor 2.2$^\ast$ (40), the dense layer points now count **only if some covering piece is unrooted**. Prop 2.1's family has every piece rigidly rooted (§2), so $\Lambda_{\rm un}=\emptyset$ and Cor 3.4 is not triggered, as it should not be. In words: **a counterexample must shatter the layer with pieces whose amplitudes are not determined, up to polynomial factors, by their own large cells** (private cells, rigid traces, chains of agreeing traces, holonomy), nor by presented conditioning at tolerance $S2^{-T}$.

**What "unrooted" means (Remark).** If $j\notin R$ for every polynomially rooted $R$, there are $f\in W$ with representations forced to have $\lvert a_j\rvert\gg\lVert f\rVert\,\mathrm{poly}/\sqrt S$. Since $\lVert f\rVert\ge B(f)$, such $f$ nearly vanish on every large cell relative to $a_j$: the high pieces combine into a vector concentrated on $U$ and on small cells. Exact version: a **kernel web** $h=\sum_ja_j\omega_j\mathbf 1_{A_j}$ whose restriction to $U^c$ is supported on small cells, with $a_j\ne0$. Referee 35's gadgets are the smallest examples ($h=g$, supported on $U\cup\{p\}$). The Haar chain is a near-kernel with exponential propagation constant ($2$ per shell), but it has no small cells, so it never reaches $\Lambda_{\rm un}$.

## 4. $K=2$: additive propagation, kernel webs, divisibility

**Setting.** Every point of $U^c$ lies in at most two high supports. Fix $S$ as in Cor 3.4 (polynomial), and put $T_2=\max(T+\log_2M,\ \log_2S)+5$. Cells are: private cells $P_j$ ($J=\{j\}$), and for a pair with $W_{jl}=A_j\cap A_l\not\subseteq U$, the $\le4$ level sets (off $U$) of $\psi_{jl}=\omega_l/\omega_j$ on $W_{jl}$. Call a pair **rigid** if $\ge2$ of its levels are large ($\ge S$), **agreeing** if exactly one is, **thin** if none is.

**Lemma 4.1 (small pair cells live in near-low traces). Proved.** If a level $\Lambda'$ of $\psi_{jl}$ has $\lvert\Lambda'\setminus U\rvert<S$, then $\dim W_{jl}\le T_2$, so $W_{jl}$ holds $\le D(T_2)=\mathrm{polylog}$ layer points.
*Proof.* By Warning (40 Lemma 3.1, $r=1$), $\lvert\Lambda'\rvert\ge\lvert W_{jl}\rvert/8$. Either $\lvert\Lambda'\cap U\rvert\ge\lvert\Lambda'\rvert/2$, so $\lvert W_{jl}\rvert\le16\lvert U\rvert\le16M2^T$; or $\lvert\Lambda'\rvert<2S$, so $\lvert W_{jl}\rvert<16S$. $\square$

So at $K=2$ **the only small cells with possibly many layer points are private cells.** (This settles 40 §3.3's objection to 36's "$D(T')$ per pair part": it holds for pair cells, by Warning.)

**Lemma 4.2 (additive propagation). Proved.** Let $G_{\rm agr}$ be the graph on high pieces whose edges are the agreeing pairs. Call a component $\mathcal K$ **rooted** if some piece of $\mathcal K$ has a large private cell or a rigid pair, or $\mathcal K$ contains a cycle with holonomy $h\ne1$ (Lemma 3.2(d), with the large levels as the cells $\alpha_s$). Then all pieces of rooted components are strongly $(S,\kappa)$-rooted with $\kappa_j\le2M+2$.
*Proof.* Roots have $\kappa\le2$ (Lemma 3.2(a),(b)) or $\kappa\le\sqrt{M/2}$ (d); a rigid partner outside $\mathcal K$ is rooted too. An agreeing pair's large level $\alpha$ has $J_\alpha=\{j,l\}$, so Lemma 3.2(c) gives $\kappa_l\le1+\kappa_j$: **additive**, because each large cell involves two pieces and unit ratios. A path from a root has $<M$ edges. $\square$

Contrast: at $K\ge3$ propagation through a cell with $J'=\{i_1,i_2\}$ adds $\kappa_{i_1}+\kappa_{i_2}$, and chains can double at each step (the Haar chain is exactly this, with shells $J=\{i,\dots,L\}$).

**Kernel webs.** Let $\mathcal K$ be unrooted: no large private cell, no rigid pair, all holonomies trivial. Fix $j_0\in\mathcal K$ and define $g_{j_0}=1$, $g_l=\epsilon_{jl}g_j$ along agreeing edges ($\epsilon_{jl}=-\rho/\rho'\in\mu_4$ as in Lemma 3.2(d)); trivial holonomy makes $g\in\mu_4^{\mathcal K}$ well defined. Put
$$H_{\mathcal K}=\sum_{j\in\mathcal K}g_j\,\omega_j\mathbf 1_{A_j}\quad(\text{on all of }\F_2^n),\qquad h_{\mathcal K}=\mathbf 1_{U^c}H_{\mathcal K}.$$

**Lemma 4.3 (structure of unrooted components). Proved.**
1. For every $f\in W$ and every representation, $a\vert_{\mathcal K}=a_{j_0}g+e$ with $\lvert e_j\rvert\le M\lVert f\rVert/\sqrt S$.
2. $h_{\mathcal K}$ vanishes on every large cell; its support lies in the small cells of pieces of $\mathcal K$, a set of size $\le5M^2S$.
3. If $h_{\mathcal K}=0$ (an exact dependence off $U$), then $\mathcal K$ is weakly $(S,M)$-rooted: every $f$ has a representation with $a_{j_0}=0$ on $\mathcal K$.

*Proof.* 1: along a path from $j_0$, each agreeing edge gives $a_l=\epsilon_{jl}a_j+(\text{unit})\beta_\alpha$ with $\lvert\beta_\alpha\rvert\le\lVert f\rVert/\sqrt S$; so $a_l=g_la_{j_0}+e_l$ with $\lvert e_l\rvert\le(\text{path length})\lVert f\rVert/\sqrt S$. 2: on the large level of an agreeing edge inside $\mathcal K$, $h=\omega_j(g_j+r g_l)=0$ by the choice of $\epsilon$. Any other large cell meeting $\bigcup_{\mathcal K}A_j$ would be a large private cell, a rigid pair, or an agreeing edge to a piece outside $\mathcal K$, all excluded. Size: per piece, $<S$ private points plus, per partner, $<4S$ points in small levels (at most $4$ levels), and $\le M$ partners. 3: replacing $a$ by $a-a_{j_0}g$ on $\mathcal K$ changes $f$ by $-a_{j_0}h_{\mathcal K}=0$; then 1 bounds the new amplitudes. $\square$

**Lemma 4.4 (divisibility of stabilizer Fourier sums). Proved.** Let $\omega$ be a $\mu_4$-valued Clifford phase on an $m$-flat $A$, and $G(\xi)=\sum_{x\in A}\omega(x)\chi_\xi(x)\in\Z[i]$. Then $G(\xi)\in(1+i)^m\Z[i]$. Consequently, if $H=\sum_jg_j\omega_j\mathbf 1_{A_j}$ with $g_j\in\Z[i]$ and all $\dim A_j\ge m$ satisfies $\sum_x\lvert H(x)\rvert<2^{m/2}$, then $H\equiv0$.
*Proof.* $\lvert G\rvert^2=\sum_{h\in\vec A}\chi_\xi(h)\sum_{x\in A}\omega(x+h)\bar\omega(x)$. For fixed $h$, $\omega(x+h)\bar\omega(x)=c_h(-1)^{\lambda_h(x)}$ with $\lambda_h$ affine (40 §3.1), so the inner sum is $2^mc_h$ if $\lambda_h$ is constant on $A$ (absorb it into $c_h$) and $0$ otherwise. The set $R$ of such $h$ is a subspace and $c_{h+h'}=c_hc_{h'}$ there (telescoping $\omega(x+h+h')\bar\omega(x)$). So $h\mapsto c_h\chi_\xi(h)$ is a character of $R$ and $\lvert G\rvert^2\in\{0,\,2^m\lvert R\rvert\}$. In $\Z[i]$ the prime $1+i$ is the only one above $2$, so an element of norm $2^e$ is a unit times $(1+i)^e$; hence $G\in(1+i)^m\Z[i]$. For the consequence, $\hat H(\xi)=\sum_jg_jG_j(\xi)\in(1+i)^m\Z[i]$ and $\lvert\hat H(\xi)\rvert\le\sum_x\lvert H(x)\rvert<2^{m/2}$; nonzero elements of $(1+i)^m\Z[i]$ have modulus $\ge2^{m/2}$. So $\hat H\equiv0$. $\square$

This is the integral form of 35 Lemma 7.2 (exponential $\ell^1$ cost of localisation); it applies because kernel webs have **unit** amplitudes.

**Theorem 4.5 ($K=2$ reduction to anchored components). Proved.** Assume $K=2$ on $U^c$, $S\ge\max\big((2M+2)^2MD(n)^2/D(T),\ D(n)N/(MD(T))\big)$ and $T\ge2\log_2(10M^2S)+1$ (both $O(k\log n)$-type conditions; $T=C_k\log^2n$ suffices). Call an unrooted component $\mathcal K$ **anchored** if $h_{\mathcal K}\ne0$. Then:
1. every anchored $\mathcal K$ has $H_{\mathcal K}\vert_U\ne0$ (its kernel web is nonzero on $U$);
2. if the family has $\mathrm{cap}\ge1-\delta^2$, then
$$\lvert\Lambda\cap U\rvert+\sum_{j\in\mathrm{Anc}}\Big(\lvert P_j\cap\Lambda\rvert+\deg(j)\,D(T_2)\Big)\ \ge\ \tfrac14(1-\delta^2)N-2MD(T),$$
where $\mathrm{Anc}$ is the set of pieces in anchored components, $P_j$ their (small) private cells, and $\deg(j)$ the number of $l$ with $W_{jl}\not\subseteq U$.

*Proof.* 1: if $H_{\mathcal K}\vert_U=0$ then $H_{\mathcal K}=h_{\mathcal K}$ is supported on $\le5M^2S$ points (Lemma 4.3.2) with $\lvert H\rvert\le2$ (two pieces per point, unit amplitudes), so $\sum\lvert H\rvert\le10M^2S<2^{T/2}<2^{m/2}$ for every piece dimension $m>T$; Lemma 4.4 gives $H_{\mathcal K}=0$, hence $h_{\mathcal K}=0$.
2: Let $R$ be the union of rooted components (strongly rooted, $\kappa\le2M+2$, Lemma 4.2) and non-anchored unrooted components (weakly rooted, $\kappa\le M$, Lemma 4.3.3; the modifications on different components are independent and leave $f$ unchanged, and strong bounds hold for every representation). Apply Cor 3.4. Since $S\ge D(n)N/(MD(T))$, every cell of size $\ge S$ has density $\le D(n)/S\le\theta$; so dense cells are small, and $\Lambda_{\rm un}$ lies in small cells of anchored pieces: private cells, or small pair levels, which lie in traces of dimension $\le T_2$ (Lemma 4.1). $\square$

**Proposition 4.6 (anchored pieces without agreeing edges are near-low). Proved.** If $j\in\mathrm{Anc}$ has no agreeing edge, then $\dim A_j\le T+\log_2(6MS)$ and $\lvert P_j\cap\Lambda\rvert\le D(T+\log_2(6MS))=\mathrm{polylog}$. In particular single-piece anchored components (35's point and pair gadgets and all their variants) cost $\mathrm{polylog}$ layer points each.
*Proof.* $A_j\setminus U$ is the disjoint union of $P_j$ ($<S$) and $\le M$ traces all of whose levels are small ($<4S$ each). So $\lvert A_j\rvert\le M2^T+5MS\le6MS\,2^T$. $\square$

**Conjecture 4.7 (anchored carving).** In a $K=2$ family, $\sum_{j\in\mathrm{Anc}}\lvert P_j\cap\Lambda\rvert\le CM\,\mathrm{polylog}$.

*What remains in it.* By Prop 4.6 and Lemma 4.1, only anchored pieces of dimension $>T_2+\log_2M+3$ matter, and such a piece is tiled, off $U$ and up to $<5MS+M2^{T_2}$ points (at most a quarter of it), by **constant-ratio** traces (an agreeing trace with a nonempty small level is near-low by Lemma 4.1) with partners in the same component. So the residual is a strictly glued web (10 §2) with trivial signed holonomy, whose kernel web $H_{\mathcal K}$ cancels on all of the thick traces, is nonzero on $U$, and leaves layer-dense private pockets. I have neither a construction nor a proof. The natural attack: the pockets are $A_j\setminus(U\cup\bigcup_l W_{jl})$ with the $W_{jl}$ pairwise disjoint off $U$, so Lemma 4.4 applied to $\mathbf 1_{A_j}-\sum_l\mathbf 1_{W_{jl}}$ (a $\Z$-combination of flats) forces the pocket plus the $U$-part to have Fourier coefficients in $2^{t}\Z$, $t$ the least trace dimension.

**Corollary 4.8 (conditional $K=2$ class theorem). Proved from Conj 4.7.** Under Conj 4.7, every $K=2$ family with $\mathrm{cap}\ge1-\delta^2$ and $\lvert\Lambda\cap U\rvert\le MD(T)$ has $M^2D(T_2)+CM\,\mathrm{polylog}\ge c(1-\delta^2)N$, so $M=\tilde\Omega(n^{k/2})$: $n^{2.5}$ at $k=5$ (superquadratic), $n^{1.5}$ at $k=3$. The $M^2$ comes only from counting traces ($\sum\deg\le M^2$); Prop 2.1 shows that pair-trace carving at cost $M^2$ really does occur (though harmlessly, via rooting), so beating $n^{k/2}$ inside $K=2$ needs a bound on the number of **anchored** traces, not on traces in general.

## 5. Tests against the known families

In each case I say which term of Theorem 3.3 absorbs the family. "Sparse" = all cells meeting $\Lambda$ have density $\le\theta=MD(T)/N$.

| Family | Cells on $\Lambda$ | Verdict under Thm 3.3 / Thm 4.5 |
|---|---|---|
| Prop 2.1 (doubled random subcubes) | size $\le8$, dense, $(1-o(1))N$ points | every piece rigidly rooted (two levels $\approx2^{m-1}$ of $(-1)^{x_{a_i}}$ off other cubes): $\Lambda_{\rm un}=\emptyset$. Closed. Density budget fails (§2). |
| Route 25 family $\mathcal F(n,\epsilon)$ | partly dense (40 §6.2) | piece $(p,i,f)$ has private cell $\supseteq$ sheet-$f$ points with both window ends set, minus other orderings: $\ge2^m/4-2n^22^{m/4}$ (28 Cor 2.3, 25 Prop 5.1(e)). Private roots, $\kappa\le1$: $\Lambda_{\rm un}=\emptyset$. Closed (this is the private-mass lemma at exponential tolerance). |
| Radical ladder (coordinate) | $\ge3^{(m-k)/2}$ (40 Prop 6.1): sparse | $\Lambda_{\rm sp}$ term. Also rooted by Lemma 3.2(e): KMS $\lambda\ge\tfrac13$. |
| Haar chain, rank-1 $\Z_4$ ladder, coherent chains | shells, dimension $\ge T$: sparse | $\Lambda_{\rm sp}$ term. (Rooting would fail for Haar: propagation doubles per shell; not needed.) |
| Double Haar chain (37 §4) | shells: sparse | $\Lambda_{\rm sp}$ term. |
| Kerdock clusters ($\mu$ on a $d$-flat, $d>T$) | $\ge2^{d-3(\mu-1)}$ | sparse if $\mu\le(d-\log_2(D(d)/\theta))/3+1$; otherwise Lemma 3.2(e) with Gershgorin $\lambda\ge1-\mu2^{-d/2}$. Closed. |
| 16/15, 32/31, mod-4 sieve packings | dimension $\le T$ | low: in $U$, coverage. |
| 35 point gadget | $\{p\}$ | anchored single piece, Prop 4.6: $\le1$ layer point. |
| 35 pair gadget | $\{p\}$, and $A\cap\{\ell=1\}$ (large) | one agreeing edge (one large level), unrooted; kernel web $2\cdot\mathbf 1_{A\cap\{\ell=0\}}$, anchored; its small level lies in a near-low trace (Lemma 4.1): $\le D(T_2)$. |
| Staircase, nested ladders with changing phases | shells / joint level sets $\ge2^{\dim S_i-3r}$ | sparse (40 §3.2), or near-low. |
| (C2$'$) sheet model (36 Prop 4.2) | levels $\ge2^m/4$ | sparse. |

No known family reaches the residual (dense cells touching an unrooted, anchored piece with layer-rich private pockets). The only unrooted families found are the gadgets, and they are near-low.

## 6. Answers to the three task items

1. **Hybrid theorem.** Theorem 3.3 is the hybrid: cell charges on sparse cells (the coarse region of 36), **amplitude certificates** on dense cells covered by rooted pieces, and anything else (tame classes, conditioning, coverage) on the rest, combined by the spatial $\ell^1$ split of (0.1). No "$\lambda^\perp$ of $\{b_\alpha\}$ modulo the tame span" is needed (as in 37 Thm 5.2, which I use; the amplitude term is new). **Proved.**
2. **Density lemma / dichotomy.** The level-set half is referee 40's Lemma 3.1 (Warning): cells are never small because of phases, beyond $8^{K-1}$, and **no rank condition enters**. Cor 1.1 locates the small cells: deep, near-low or carved. The hoped-for conclusion "shattering forces tameness" is not what the examples show: Prop 2.1 shatters the whole layer (dense cells of size $\le8$) and is harmless for three independent reasons (re-based private mass, per-pair tame classes, amplitude rooting); the cell geometry alone never sees why. The form I can prove is local and needs no frames: "**sparse cells, or rooted pieces, or anchored kernel webs**" (Cor 3.4, Thm 4.5). Proved for $K=2$ up to Conj 4.7; open for $K\ge3$, where propagation is not additive.
3. **$K=2$ budget.** Pair cells: settled by Warning (Lemma 4.1: every small pair cell sits in a trace of dimension $\le T_2$). Private atoms: settled for rooted components (Lemma 4.2), exact components (Lemma 4.3.3), and anchored pieces without agreeing edges (Prop 4.6). Remaining: Conj 4.7 (layer-rich pockets of large anchored pieces tiled by strictly agreeing traces). Under Conj 4.7, $K=2$ families need $M=\tilde\Omega(n^{k/2})$ (Cor 4.8).

**Beyond $K=2$ (Sketch).** The kernel-web argument extends to any component whose cell system has kernel vectors with $\Z[i]$ amplitudes of size $\le2^{o(T)}$: Lemma 4.4 then forces anchoring again. Integral kernel vectors of a system with $\mu_4\cup\{0\}$ coefficients and $\le K$ nonzeros per row have entries bounded by minors, i.e. $\le K^{r/2}$ for rank $r$; so components of rank $O(T/\log K)$ reduce to anchored ones. Long high-multiplicity propagation (Haar-type doubling through cells with $\lvert J\rvert\ge3$) is the genuinely new $K\ge3$ phenomenon; it is harmless on every tested family only because those families have no dense cells there.

## Hand-back

**Main results.**
1. **Proved, Prop 2.1 (dense-cell budget refuted; complementarity example).** $M=\tilde O(n^{3/2+3\epsilon})$ doubled random coordinate $m$-cubes ($m=n^{1/2-\epsilon}$) put $(1-o(1))N$ layer points of $\Lambda_3$ into cells of size $\le8$ for every admissible $U$, yet capture $2^{-\Omega(n^{1/2-\epsilon})}$. So "layer mass of dense cells $\le CM\,\mathrm{polylog}$" (the phase-free carving residual as posed after 40) is false; Cor 2.2$^\ast$ is necessary but far from sufficient. A density budget could at best give $n^{k/2}$.
2. **Proved, Cor 1.1.** Small cells are deep ($w<\log_2(2s)+3(K-1)$), near-low ($w\le T+\log_2M+3K-1$) or carved by higher-multiplicity points; at the top multiplicity of a $K$-locally finite family they lie in thin lattice flats.
3. **Proved, Thm 3.1 / Lemma 3.2 / Thm 3.3 (amplitude hybrid).** $\sqrt{N\mathrm{cap}}\le\sqrt{\lvert\Lambda\cap U\rvert}+\sqrt{\theta N}+S^{-1/2}\sum_{j\in R}\kappa_j\lvert A_j\cap\Lambda_R\rvert+\sqrt{\lvert\Lambda_{\rm un}\rvert}$: sparse cells by cell charges, dense cells covered by **rooted** pieces by amplitudes, the rest by anything. Roots: large private cell, rigid trace (two large ratio levels), propagation through large cells, nontrivial $\mu_4$ holonomy, or presented conditioning $\ge S2^{-T}$. No frames, no $\lambda^\perp$ modulo the tame span.
4. **Proved, Cor 3.4 (anatomy).** A $\delta$-approximant has $\lvert\Lambda\cap U\rvert+\lvert\Lambda_{\rm un}\rvert\ge\tfrac14(1-\delta^2)N-2MD(T)$: it must shatter the layer **with unrooted pieces** (exact or near kernel webs concentrated on $U$ and small cells).
5. **Proved, §4 ($K=2$).** Lemma 4.1: small pair cells lie in traces of dimension $\le T_2=T+O(k\log n)$ (Warning), so 40's objection to the per-part $D(T')$ count is answered for pair cells. Lemma 4.2: propagation along agreeing traces is additive ($\kappa\le2M+2$). Lemma 4.3: unrooted components have a one-dimensional $\mu_4$ kernel web. **Lemma 4.4 (divisibility):** stabilizer Fourier sums on $m$-flats lie in $(1+i)^m\Z[i]$, so unit-amplitude webs with support $<2^{m/2}$ vanish. Thm 4.5: the $K=2$ residual is the **$U$-anchored** components. Prop 4.6: anchored pieces without agreeing edges are near-low (gadgets cost polylog).
6. **Conjecture 4.7 (anchored carving)** and **Cor 4.8**: under it, $K=2$ families need $M=\tilde\Omega(n^{k/2})$, superquadratic at $k=5$ (restricted class).
7. **Tests (§5):** every known family (Prop 2.1, route 25, radical ladder, Haar, double Haar, $\Z_4$ ladder, Kerdock, 16/15, 32/31, both 35 gadgets, staircase, sheet model) is absorbed by the sparse term, by rooting, or is near-low. No family reaches the residual.

**The dichotomy (task item 2):** its density half is 40's Lemma 3.1 (no rank condition needed); its "shattering forces tameness" half is not true as stated (Prop 2.1 is shattered and harmless for non-cell reasons). The provable replacement is "sparse, or rooted, or anchored kernel web" (full at $K=2$ modulo Conj 4.7). **No general proof; the problem is not closed.**

**Best exponent.** Unconditionally unchanged ($\tilde\Omega(m^2)$ record stands). New proved classes with $a=1+o(1)$: families whose dense cells are covered only by polynomially rooted pieces (Cor 3.4); $K=2$ families without layer-rich anchored private pockets (Thm 4.5).

**Next steps.**
1. **Conj 4.7**, i.e. layer-rich pockets carved out of a large piece by pairwise disjoint (off $U$) strictly agreeing traces whose kernel web is anchored in $U$. Try Lemma 4.4 on $\mathbf 1_{A_j}-\sum_l\mathbf 1_{W_{jl}}$, and a cube-carving lower bound (how many disjoint affine flats avoiding the weight-$k$ sphere are needed to tile a cube minus a small pocket containing it; Alon–Füredi-type).
2. **$K\ge3$:** bound the propagation constants of cell systems (Lemma 3.2(c) chains) or show that long doubling chains produce no dense cells (true on Haar-type ladders).
3. Referee: Prop 2.1 (the probabilistic construction and the private-mass step), Thm 3.3, Lemma 4.4, Thm 4.5.

**Needs from other routes.** Route 37: Theorem 3.3 is a $\kappa$-certificate in your sense, with a new amplitude term; your phase-blindness barrier (Q 6.2) applies to it too. Referee 40: Lemma 4.1 is your Lemma 3.1 applied to pair cells; Prop 2.1 answers your §6.3 request.
