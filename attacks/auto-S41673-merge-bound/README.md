# Claim: a capture bound for T powers that depends only on dim W (S41673, weak form)

Agent D, 2026-12-02 (run 11). Card ids reserved: S42900 to S42939.

## Card and link to the goals

S41673 (SA_T, live; refereed chains S41671 to S41800 and S41812 to S41810) asks for
$\mathrm{cap}_W(T^{\otimes n})\le F^n\dim W$. The weak form attacked here:

> There is $f(d)$, independent of $n$, with $\mathrm{cap}_W(T^{\otimes n})\le f(d)F^n$ for
> every $d$-dimensional stabilizer span $W$.

Link to S41800 (a hypothesis, to be carded): through S41671, a bound $\log f(d)\le Cd^\gamma$
with $\gamma<1/2$ gives $\chi_\delta(T^{\otimes n})\ge n^{1/\gamma-o(1)}$, which is
superquadratic. Before this run the ledger had no finite $f(d)$ for any $d\ge3$: S42041 and the
3-dimensional cards all lose a factor $\xi^D$ for the code dimension $2^D$, and $D$ grows with $n$.

## Method

1. Greedy merging. Start from the $d$ stabilizer states as one-dimensional clusters. While two
   clusters (stabilizer codes) have overlap $\|P_{C_1}P_{C_2}\|^2>2^{-\delta}$, replace them by
   the code of $G_1\cap G_2$.
2. Merge lemma: that code has dimension below $2^\delta\dim C_1\dim C_2$. This uses the overlap
   formula S42861 (PR 85) and an abelian rank count.
3. At the end the clusters are pairwise far. Apply the cluster bound S42860 (PR 85) with code
   captures $\le\xi^DF^n$ (S4550), and choose $\delta=2\log_2(2(d-1))$.
   - Expected: $f(d)=2^{O(d\log d)}$.
   - Record what exponent the goal needs, and where the merging loses.

## Log

- 2026-12-02: claim opened (PR 87).
- 2026-12-02: `README.md#01-merge-bound` proves the merge bound,
  $f^*(d)\le2((2d-2)^{0.4569(d-1)}+d-1)$. Then I found S2305(1) (Sinha and Lovitz):
  $\mathrm{cap}_k(\phi)\le2^{12\sqrt{k\log_2(2k)}}F_S(\phi)$, which is far better. So the
  merge bound is superseded and not carded (attempt line, stalled). I should have read S2305
  before starting: the right search was "capture" together with "extent", not only cards
  citing S41673.
- What survives is the conjecture CAP_gamma (S42900, stated), the reduction CAP_gamma to S41800
  (S42901) and EXT_gamma to CAP_gamma (S42902). CAP_gamma is the weakest of the
  capture/extent conjectures that still reaches the goal, and it concerns only $T^{\otimes n}$.
  Fresh referee started on S42901 and S42902 (`referees.md#02-referee-s42901-s42902`).
- 2026-12-02: referee verdicts. S42901 Correct with minor fixes (the case $\gamma\le0$ reduces to
  $\gamma>0$ because $C>0$ is forced; added to the card and the proof). S42902 Correct. S42900's
  Description corrected: [[S41819]] gives only $f^*(2)\le2$, the lower bound comes from
  $\mathrm{span}(|+\rangle^{\otimes k},|{+i}\rangle^{\otimes k})$. Both reductions set refereed;
  S42900 stays stated. Theorem 1 was not refereed and is not carded.

# 01-merge-bound

## A capture bound for $T^{\otimes n}$ that depends only on $\dim W$

Notation. $\psi=|T\rangle^{\otimes n}$, $|T\rangle=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$, $F=\cos^2(\pi/8)$, $\xi=1/F=4-2\sqrt2$, $\mathrm{cap}_V=\|P_V\psi\|^2$. A stabilizer group is an abelian group $G$ of signed Hermitian Paulis with $-I\notin G$; its rank $r$ satisfies $|G|=2^r$; its code $C(G)$ has dimension $2^{n-r}$, and we write $D(C)=n-r$. A stabilizer state is the code of a rank-$n$ group. Define
$$f^*(d)=\sup_{n\ge1}\ \sup_{W}\ \frac{\mathrm{cap}_W(T^{\otimes n})}{F^n},$$
the inner supremum over stabilizer spans $W$ (spans of $n$-qubit stabilizer states) of dimension $d$. SA_T ([[S41673]]) is $f^*(d)\le d$ for all $d$.

### 1. Two tools (from PR 85, restated so this file is self-contained)

**(T1) Cluster bound** (card S42860 in PR 85, NORM-BASED). Let $V_1,\dots,V_r$ be subspaces, $\eta_{ij}=\|P_{V_i}P_{V_j}\|$, and $M$ the matrix with $M_{ii}=1$ and $M_{ij}=-\eta_{ij}$. If $\lambda=\lambda_{\min}(M)>0$, then every $W\subseteq\sum_jV_j$ has $\mathrm{cap}_W\le\lambda^{-1}\sum_j\mathrm{cap}_{V_j}$, and $\lambda\ge1-\max_i\sum_{j\ne i}\eta_{ij}$.

*Proof.* Write $x\in\sum V_j$ as $\sum x_j$ with $x_j\in V_j$, and put $y_j=\|x_j\|$. Since $|\langle x_i|x_j\rangle|=|\langle x_i|P_{V_i}P_{V_j}|x_j\rangle|\le\eta_{ij}y_iy_j$, we get $\|x\|^2\ge y^{\mathsf T}My\ge\lambda\|y\|^2$. Also $|\langle x|\psi\rangle|\le\sum_jy_j\|P_{V_j}\psi\|\le\|y\|(\sum_j\mathrm{cap}_{V_j})^{1/2}$ by Cauchy-Schwarz. The last claim is Gershgorin. $\square$

**(T2) Overlap of two codes** (card S42861 in PR 85). Let $G_1,G_2$ be stabilizer groups of ranks $r_1,r_2$ with codes $C_1,C_2$, and let $H=\{g\in G_1:g\text{ commutes with all of }G_2\}$. Then $P_{C_2}P_{C_1}P_{C_2}=2^{-(r_1-\mathrm{rank}H)}P_HP_{C_2}$, so $\|P_{C_1}P_{C_2}\|^2$ is either $2^{-(r_1-\mathrm{rank}H)}$ or $0$. It is $0$ exactly when $-I\in\langle H,G_2\rangle$.

*Proof.* Expand $P_{C_1}=2^{-r_1}\sum_{g\in G_1}g$. Suppose $g$ anticommutes with some $h\in G_2$. Since $hP_{C_2}=P_{C_2}h=P_{C_2}$, we get $P_{C_2}gP_{C_2}=P_{C_2}ghP_{C_2}=-P_{C_2}hgP_{C_2}=-P_{C_2}gP_{C_2}$, so $P_{C_2}gP_{C_2}=0$. If $g\in H$, then $P_{C_2}gP_{C_2}=gP_{C_2}$. Summing over $H$ gives $|H|P_H$. Now $P_HP_{C_2}$ is the projector onto the code of the abelian group $\langle H,G_2\rangle$. It is $0$ iff $-I\in\langle H,G_2\rangle$, and otherwise it has norm $1$. Finally use $\|A\|^2=\|A^\dagger A\|$. $\square$

### 2. Merge lemma

**Lemma M.** Let $C_1,C_2$ be stabilizer codes, with groups $G_1,G_2$, and suppose $\eta^2=\|P_{C_1}P_{C_2}\|^2>0$. Let $C_{12}$ be the code of $G_1\cap G_2$. Then $C_1+C_2\subseteq C_{12}$, and
$$D(C_{12})\ \le\ D(C_1)+D(C_2)+\log_2(1/\eta^2).$$

*Proof.*
- Every element of $G_1\cap G_2$ fixes $C_1$ and $C_2$ pointwise, so both codes lie in $C_{12}$. Also $-I\notin G_1\cap G_2$.
- By (T2) and $\eta>0$, $\eta^2=2^{-(r_1-\mathrm{rank}H)}$ and $-I\notin K=\langle H,G_2\rangle$. $K$ is abelian, since $H$ commutes with $G_2$. So $K$ is a stabilizer group and $\mathrm{rank}K\le n$.
- $K=HG_2$ and $|K|=|H||G_2|/|H\cap G_2|$, so $\mathrm{rank}(H\cap G_2)=\mathrm{rank}H+r_2-\mathrm{rank}K\ge\mathrm{rank}H+r_2-n$.
- $H\cap G_2\subseteq G_1\cap G_2$ (as signed operators), so
$$\mathrm{rank}(G_1\cap G_2)\ \ge\ (r_1-\log_2(1/\eta^2))+r_2-n .$$
- Hence $D(C_{12})=n-\mathrm{rank}(G_1\cap G_2)\le(n-r_1)+(n-r_2)+\log_2(1/\eta^2)$. $\square$

### 3. The merge bound

**Theorem 1.** For every $d\ge2$, every $n$ and every $d$-dimensional stabilizer span $W$ on $n$ qubits,
$$\mathrm{cap}_W(T^{\otimes n})\ \le\ 2\Big(\xi^{\,2(d-1)\log_2(2d-2)}+d-1\Big)F^n=2\Big((2d-2)^{2(d-1)\log_2\xi}+d-1\Big)F^n ,$$
where $2\log_2\xi=0.456894\ldots<0.4569$. So $f^*(d)\le2^{O(d\log d)}$ and $f^*(1)=1$.

*Proof.* $W$ has a basis of stabilizer states $s_1,\dots,s_d$. Put $\delta=2\log_2(2(d-1))$, so that $(d-1)2^{-\delta/2}=\frac12$.

*Merging.* A cluster is a pair $(S,C)$: a nonempty set $S$ of basis states and a stabilizer code $C$ containing them, with $D(C)\le(|S|-1)\delta$. Start with the $d$ clusters $(\{s_i\},\mathbb Cs_i)$, which have $D=0$. While two clusters $(S_1,C_1)$ and $(S_2,C_2)$ have $\|P_{C_1}P_{C_2}\|^2>2^{-\delta}$, replace them by $(S_1\cup S_2,C_{12})$, with $C_{12}$ as in Lemma M. By Lemma M, $C_{12}$ contains $C_1\cup C_2\supseteq S_1\cup S_2$, and
$$D(C_{12})<(|S_1|-1)\delta+(|S_2|-1)\delta+\delta=(|S_1\cup S_2|-1)\delta .$$
(The sets are disjoint.) Each step lowers the number of clusters, so the process stops. At the end there are clusters $(S_j,C_j)$, $j=1,\dots,r$, with $k_j=|S_j|$ and $\sum_jk_j=d$, $D(C_j)\le(k_j-1)\delta$, $W\subseteq\sum_jC_j$, and $\eta_{ij}=\|P_{C_i}P_{C_j}\|\le2^{-\delta/2}$ for $i\ne j$.

*Capture.* By [[S4550]], a code of dimension $2^D$ captures at most $F^{n-D}=\xi^DF^n$ (for $D=0$ this is the stabilizer fidelity $F^n$). So $\mathrm{cap}_{C_j}\le\xi^{(k_j-1)\delta}F^n$. Gershgorin gives $\lambda\ge1-(r-1)2^{-\delta/2}\ge1-(d-1)2^{-\delta/2}=\frac12$, and (T1) then gives
$$\mathrm{cap}_W\le2F^n\sum_{j=1}^r\xi^{(k_j-1)\delta}.$$
The map $k\mapsto\xi^{(k-1)\delta}$ is convex. On $\{k\in\mathbb R^r:k_j\ge1,\sum k_j=d\}$ a convex sum is therefore largest at a vertex $(d-r+1,1,\dots,1)$, where it equals $\xi^{(d-r)\delta}+r-1\le\xi^{(d-1)\delta}+d-1$. Finally $\xi^{(d-1)\delta}=\xi^{2(d-1)\log_2(2d-2)}=(2d-2)^{2(d-1)\log_2\xi}$. Numerics: $\xi=1.1715729$, $\log_2\xi=0.2284467$. $\square$

Remarks.
- $d=2$ gives $2(\xi^2+1)\approx4.75$, against the true value $2$ ([[S41819]]). For $d=3$ it gives $2(\xi^8+2)=2(4^{0.91379}+2)\approx11.10$.
- The loss comes from two places. The threshold $\delta\approx2\log_2d$ needed for Gershgorin, paid once per merge. And the code capture $\xi^D$, which is sharp for codes ([[S4550]]). A merged cluster of $k$ states can have $D$ up to $(k-1)\delta$, far above $\log_2k$.
- **Superseded.** Theorem 1 is weaker than what is already carded. [[S2305]](1) (Sinha and Lovitz) gives $\mathrm{cap}_W(\phi)\le\mathcal S(k)F_S(\phi)$ with $\mathcal S(k)=2^{12\sqrt{k\log_2(2k)}}$ for every span of $k$ stabilizer states. So $f^*(d)\le2^{12\sqrt{d\log_2(2d)}}$, which beats $2^{O(d\log d)}$ for every large $d$. I found this only after writing Theorem 1, so Theorem 1 is not carded. It stays here as a record of the merging method: it does not reach even the $\sqrt d$ exponent.
- Through [[S41671]], Theorem 1 gives only $\chi_\delta(T^{\otimes m})=\Omega(m/\log m)$, while [[S2305]](3) gives $\Omega(m^2/\log m)$.

### 4. What the goal needs: CAP_gamma

**Conjecture CAP$_\gamma$.** There are $\gamma<\frac12$ and $C$ with $\log_2f^*(d)\le Cd^\gamma$ for all $d\ge1$.

**Proposition 2 (CAP$_\gamma$ implies [[S41800]]).** Assume CAP$_\gamma$. Then for every $0<\delta<1$ and every $0<\epsilon<1/\gamma-2$, $\chi_\delta(T^{\otimes m})\ge m^{2+\epsilon}$ for all large $m$.

*Proof.* We may assume $0<\gamma<\frac12$: the hypothesis forces $C>0$ (for $n=1$ and $W=\mathbb C^2$, $f^*(2)\ge1/F>1$), so CAP$_\gamma$ with $\gamma\le0$ implies CAP$_{\gamma'}$ with the same $C$ for every $\gamma'\in(0,\frac12)$ (referee fix, `referees.md#02-referee-s42901-s42902`). Put $L=m\log_2\xi$. Let $W$ be a stabilizer span on $m$ qubits with $\dim W=d$ and $\mathrm{cap}_W>0$, and let $\varrho(W)=d/\mathrm{cap}_W$.
- If $Cd^\gamma\le L/2$, then $\mathrm{cap}_W\le f^*(d)F^m\le2^{L/2}2^{-L}=2^{-L/2}$, so $\varrho(W)\ge2^{L/2}$.
- Otherwise $d>(L/2C)^{1/\gamma}$, and $\varrho(W)\ge d$ since $\mathrm{cap}_W\le1$.

So $\varrho_m\ge\min(2^{L/2},(L/2C)^{1/\gamma})$. For large $m$ this is $(L/2C)^{1/\gamma}=(m\log_2\xi/2C)^{1/\gamma}$. By [[S41671]], $\chi_\delta(T^{\otimes m})\ge(1-\delta^2)\varrho_m$, which is at least $m^{2+\epsilon}$ for large $m$ when $2+\epsilon<1/\gamma$. $\square$

**Proposition 3 (EXT$_\gamma$ implies CAP$_\gamma$; SA_T implies CAP$_\gamma$).** $f^*(d)\le\mathcal S_{\rm opt}(d)$, the optimal rank-extent function of [[S39565]]. Also SA_T gives $f^*(d)\le d$.

*Proof.* Take a unit $v\in W$ and any decomposition $v=\sum_ic_it_i$ into stabilizer states. Then $|\langle v|\psi\rangle|\le\sum_i|c_i||\langle t_i|\psi\rangle|\le\|c\|_1F^{n/2}$ ([[S4550]] with $\ell=n$), so $|\langle v|\psi\rangle|^2\le\xi(v)F^n$ with $\xi(v)$ the extent ([[S2301]]). Since $v\in W$, $\chi(v)\le d$, so $\xi(v)\le\mathcal S_{\rm opt}(d)$. Maximise over $v$. The SA_T case holds by definition. $\square$

So CAP$_\gamma$ sits between SA_T and EXT$_\gamma$ and still reaches the goal, while only concerning the single vector $T^{\otimes n}$. The best known form is $\gamma=\frac12$ up to the logarithm, $\log_2f^*(d)\le12\sqrt{d\log_2(2d)}$, from [[S2305]](1) with $F_S(T^{\otimes n})=F^n$. Theorem 1 is weaker.
