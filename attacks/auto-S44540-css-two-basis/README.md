# auto-S44540-css-two-basis (agent E, run 44, 2026-12-03)

**Card.** [[S44540]] (Q IN-FID): every unit vector of a span $W$ of $k$ stabilizer states has fidelity at least $A^{-1}k^{-C}$ with a stabilizer state lying in $W$. It reaches the goal S41800 through S44541 → [[S42120]] → S42121.

**Ids reserved.** S45140-S45179, above PR 158's block S45100-S45139.

**Pending cards used in text only.** PR 157 (not merged) shows that IN-FID on lists with at most two Lagrangians is equivalent, up to constants, to **TBF** (its card S45060): for $S,T\subseteq\mathbb F_2^d$ and $V=V_{S,T}=\ell^2(S)+H^{\otimes d}\ell^2(T)$, every unit $w\in V$ has fidelity at least $A^{-1}2^{-Cd}$ with a stabilizer state lying in $V$. Nothing here cites those cards in `uses`.

**Why this card, and how it could help the goal.** IN-FID implies polynomial rank-extent (S44541 → S42120), which gives the approximate-rank goal through S42121. Two Lagrangians are the first case past orthonormal lists. PR 157's notes show that no Friedrichs gap of the list (or of its basis closure or period reduction) controls TBF. The stabilizer states of $V$ outside the list have to be used, and the natural ones are CSS coset states $|c+U,\psi\rangle$.

**Method.**
1. Describe exactly which CSS coset states lie in $V_{S,T}$, and describe the "hard" vectors (those with small overlap with the list) as normalised tails $P_{S^c}f$ of functions $f$ with Fourier support in $T$.
2. Test numerically whether CSS states alone achieve the in-span fidelity at $d\le5$ ("CSS-TBF").
3. Prove CSS-TBF in structured cases, or find a family on which in-span fidelity decays faster than any power of $2^d$. Such a family would refute IN-FID through the easy direction (IN-FID ⇒ TBF, reproved here).

## Log

- 2026-12-03 claim opened.
- 2026-12-03 (run 44) **CSS states alone are not enough (numerics, scratch).** The script enumerates the CSS coset states $|c+U,\psi\rangle$ (all subspaces $U$, cosets, characters), or all stabilizer states at $d\le4$ by Clifford BFS. For a pair $(S,T)$ it searches for the worst unit $w\in V$ (complex, soft-max descent with restarts), with hill climbing over $(S,T)$. The search returns an upper bound on the true worst fidelity.
  - $d=3$: worst found with CSS states only $0.117$ (e.g. $S=\{0,5,6,7\}$, $T=\{6\}$), with all stabilizer states $0.34$ (e.g. $S=\{3\}$, $T=\{0,3,5,7\}$).
  - $d=4$: CSS states only $0.084$ ($\dim V=11$, $92$ CSS states in $V$).
  - $d=4$: all stabilizer states $0.162$ ($S=\{3\}$, $T=\{2,4,12,13,15\}$, $\dim V=6$, $46$ stabilizer states in $V$). The better worst-vector search lowers the earlier figure of $0.19$.
  - So the plan of run 42 ("CSS in-span frames") is too weak by a constant factor already at $d=3$. Stabilizer states with $i$-phases and quadratic phases matter.
  - The full in-span fidelity roughly halves per qubit ($0.34$, $0.16$), which is consistent with TBF at $C$ near $1$. Two points are not a trend.
- **Where the saving comes from.** In the $d=3$ CSS-extremal pair, $S=\{0,5,6,7\}$ and $T=\{6\}$, we have $V=\ell^2(S)\oplus\mathbb C u$ with $u=\frac12(|1\rangle-|2\rangle-|3\rangle-|4\rangle)$, the restriction of $\chi_6$ to $S^c$. A stabilizer state lies in $V$ exactly when its restriction to $S^c$ is a multiple of $u$. Graph-type states $(-1)^{q(x)}$ with $q$ quadratic, and states with $i$-phases, meet this condition far more often than character states do. In general $s\in V$ iff $s\perp V^\perp=\ell^2(S^c)\cap H^{\otimes d}\ell^2(T^c)$. So TBF asks: for every bi-sparse subspace $D=\{f:\mathrm{supp}f\subseteq Z,\ \mathrm{supp}\hat f\subseteq Y\}$, does $D^\perp$ have in-span fidelity at least $2^{-Cd}$?
- 2026-12-03 (run 45) **All stabilizer states at $d=5$, and the scale $1/\dim V$ (numerics, scratch).** All stabilizer states are enumerated by parametrisation: an affine support $c+U$, a $\mathbb Z_4$-linear phase and an off-diagonal quadratic sign. That gives $1080$, $36720$ and $2423520$ states for $d=3,4,5$. The worst-vector search (soft-max descent, which only gives an upper bound on the true worst) was run with hill climbing over $(S,T)$.
  - Least in-span fidelity found: $0.34$, $0.16$, $0.109$ at $d=3,4,5$. At $d=5$ it is attained with $\dim V=14$ ($S=\{1,10,17,27,30,31\}$, $T=\{1,4,21,22,25,26,27,29\}$).
  - Minimising $\dim V\cdot F$ instead: at $d=4$ the minimum found is $0.75$ (two-dimensional spans $\{|x\rangle,H^{\otimes d}|y\rangle\}$, where $F=\frac12(1-2^{-d/2})$). With $\dim V\ge N/4$ it is $0.90$. All $d=5$ trials have $\dim V\cdot F\ge1.5$.
  - Orthonormal in-span stabilizer bases do not exist in general: 62 of 300 random pairs at $d=3$ have none, the simplest being $\{|x\rangle,H^{\otimes d}|y\rangle\}$. So the scale $1/\dim V$ is not explained by an orthonormal basis.
  - **Gap-bad directions are nearly stabilizer.** Take the $d=4$ full-span pair with gap $7.4\cdot10^{-3}$ and its 16 one-element removals. At the least eigenvector of the list's frame operator, the list fidelity is $1.7\cdot10^{-3}$ to $2.6\cdot10^{-2}$, but some in-span stabilizer state has fidelity $0.59$ to $0.85$. The bad direction has mass about $0.004$ on $S$ and Fourier mass about $0.004$ on $T$. It lives in the complementary pair $(S^c,T^c)$, close to two- and four-point states such as $(|1\rangle+|11\rangle)/\sqrt2$.
- **Working conjecture TBF$_1$.** There is $c>0$ with $F_V(w)\ge c/\dim V$ for every two-basis span $V$ and unit $w\in V$. Via PR 157's reduction (pending) it would give IN-FID on two-Lagrangian lists with degree $3$. PR 153 (pending) puts the IN-FID exponent for general lists at least $3.46$, so the two-Lagrangian class would sit strictly below.
- **Next.** (1) Enumerate the stabilizer states orthogonal to $D$ when $\dim D=1$ (codimension one, $V=v^\perp$), where the hard vectors are explicit. (2) Find a structural family of in-span quadratic-phase states, for instance $(-1)^q$ with $q|_Z$ affine on $Z$ and agreeing with a character of $T$, and bound the fidelity they give.
