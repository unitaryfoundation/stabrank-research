# Referee N13, round 36: S2860-S2865

Proof file: `attacks/round31-argon/29-quadric-atom-bent-cover-obstruction.md`.

Judged from the Statement, `uses` and the proof pointer. No referee file and no card History was opened.

## 1. Verdicts

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2860 | Correct | yes | Every clause checked. The step $\tilde r_{12}\ne 2r_{12}$, left to "standard classification", follows because the radical lies in $W_{12}^0$. |
| S2861 | Wrong | no | Clause 3 false: three deep pieces on $\mathbb F_2^4$, all points in $U_{\le T_*}$, give $A_{123}=C^{\mathrm{deep}}$ with $\ell_{12}=x_1$ non-constant. $C^{\mathrm{deep}}$ counts points of $U_{\le T_*}$. |
| S2862 | Wrong | no | The alternatives miss $c=r_{12}$ with $\ell_{12}$ non-constant. A zero-sum family with $c=r_{12}=0$, $\ell_{12}=x_1$, $k=3$, $n=20$ meets every hypothesis and satisfies neither. |
| S2863 | Overclaimed | unknown | Clause 1 holds. Clause 2's $\operatorname{Ov}_4$ mass and 4-tuple apply S2862 to $A_{123}$ without its dimension hypotheses; $U_{\le T_*}$ can absorb the forced quarter. |
| S2864 | Minor | yes | All clauses proved. Slip: at $c_{\mathrm{atom}}=2$, $Q_{12}(\pm i)$ need not be cosets of $F_{12}$; coverage holds for the two cosets inside $H_{12}^{\mathrm{odd}}$. |
| S2865 | Wrong | no | Not exhaustive: all deep pieces at depth 3 with $r_{12}=2>R_0=1$ leaves no $l_3$, so no regime holds. Regime I's partition also fails at $r_{12}=0$, $\beta_{12}=x_1x_2$. |

## 2. Clauses that stand

- **S2861:** clauses 1 and 2 stand as sealed (the case $\delta=2$, $e_3=e_{\mathrm{sh}}+1$ is not even needed as an exclusion, see flag 1). Clause 3 holds once its hypothesis reads $|A_{123}\setminus(C^{\mathrm{deep}}\setminus U_{\le T_*})|<\frac14|A_{123}|$, with the repair in the notes.
- **S2862:** stands: if $c<r_{12}$ then the displayed $\operatorname{Ov}_4$ bound, the refinement at $r_{12}\ge c+2$, and the piece $l_4$ all hold. The corrected dichotomy also holds: alternative 1, or alternative 2 with "$c<r_{12}$" replaced by "$c<r_{12}+\operatorname{codim}_{W_{12}}(W_{12}^0)$".
- **S2863:** stands: all of clause 1; in clause 2, the union bound, and that at least half of $(A_{12}\setminus Q_{12}(-1))\setminus(\Lambda_k\cup U_{\le T_*})$ is covered by $\mathcal I_{12}^{<r_{12}}\cup\operatorname{Ov}_4(H_{\mathrm{deep}})$. Not proved: the mass bound $\frac{1}{16m}2^{d_{12}}$ and the 4-tuple, where $m=|H_{=E-1}|+|H_{=E-2}|$.
- **S2865:** stands: for $r_{12}\le R_0$ the merged-code bound; the partition into $2^{r_{12}}$ flats when $\ell_{12}$ is constant on $A_{12}$ (in general $2^{r'}$ flats, with $2r'\in\{2r_{12},2r_{12}+2\}$ the rank of $B_{\beta_{12}}$ on $W_{12}$); if half is covered by isotropic 3-way flats then $m\ge 2^{r_{12}-3}$, impossible when $R_0\ge\lceil\log_2M\rceil+3$. The disjunction itself does not stand.

## 3. `uses` corrections

Invoked but not listed: none in any of the six, except that S2865's $a_2$ has no source in `uses` (route 03 writes $a_N$, from S0052).

Listed but never invoked in the proof:

| id | listed, never invoked |
|---|---|
| S2860 | S2240, S2341, S2522, S2524 |
| S2861 | S2241, S2340, S2341 |
| S2862 | S0065, S2140 (S2240, S2342, S2400-S2403 reach it only through S2861) |
| S2863 | S2140, S2400, S2401, S2402 |
| S2864 | S2341, S2522 |
| S2865 | S4061 (the route names S2345 in a preamble, not in the proof), S2341 |

## 4. Notes

Common tool for S2862 and S2865. On $x\in\mathbb F_2$ put $\rho(x):=1+i^x+(-1+2i)(-1)^x+(-1-2i)(-i)^x$. Then $\rho(0)=0$ and $\rho(1)=1+i+1-2i+(i-2)=0$. With $\varpi^3=-2+2i$ we get $-1+2i=1+\varpi^3$ and $-1-2i=1+i\varpi^3$, so all four coefficients are $\equiv 1 \pmod{\varpi^3}$. Hence for any stabilizer phase $\psi$, the four pieces $\varpi^{-3}u_j\,\psi\, g_j$ with $g_j\in\{1,i^{x_1},(-1)^{x_1},(-i)^{x_1}\}$ are $\varpi^3$-normalized, of depth exactly 3, and sum to zero. Adding such families to $\mathbf 1_{\Lambda_k}=\sum_{y\in\Lambda_k}\mathbf 1_{\{y\}}$ gives a legal (non-minimal) decomposition with $L$ the point pieces.

**S2860.** Put $S:=\widetilde B_{\tau_{l_1}}-\widetilde B_{\tau_{l_2}}=B_{\beta_{12}}+\ell^{\mathrm{lin}}\otimes\ell^{\mathrm{lin}}$ on $W_{12}$; I recomputed this.
- The hyperplane bound gives $\tilde r_{12}\le 2r_{12}+2$. To exclude $\tilde r_{12}=2r_{12}$ when $\ell^{\mathrm{lin}}\ne0$: $S(w,w)=\ell^{\mathrm{lin}}(w)$ vanishes on $\operatorname{rad}S$, so $\operatorname{rad}S\le W_{12}^0$ and $W_{12}^0/\operatorname{rad}S$ has dimension $\tilde r_{12}-1$, whence $2r_{12}\le\tilde r_{12}-1$.
- Both values occur: $S=(1)$ on $\mathbb F_2$ gives $\tilde r_{12}=1$, and $S=\begin{pmatrix}1&1\\1&0\end{pmatrix}$ gives $\tilde r_{12}=2$, each at $r_{12}=0$.
- The rank drop $\operatorname{rank}(B|_U)\ge 2r-2m$ is right: the map $V\to U^*$ has rank at least $2r-m$. Bias bounds and all constants in clauses 3 and 4 check.

**S2861.** Clauses 1 and 2: rederived the congruence $1+\omega_{12}+\varpi^\delta u_3\omega_{13}\equiv0\pmod{\varpi^3}$ on $C^{\mathrm{deep}}\setminus U_{\le T_*}$. It gives $\omega_{12}=-1$ for $\delta\ge3$, $+1$ for $\delta=2$, $\pm i$ for $\delta=1$, and $\beta_{12}\oplus\ell_{13}$ constant at $\delta=1$. At $\delta=1$, $\lambda_{l_3}$ must be extended from $A_{123}$ to $A_{12}$, which is harmless.
Counterexample to clause 3: $k=3$, $n=4$, $T_*=3$, $e_{\mathrm{sh}}=0$. Take $l_1,l_2,l_3$ on $\mathbb F_2^4$ with coefficient $\varpi^{-3}$ and phases $1$, $i^{x_1}$, $(-1)^{x_2}$. Let $L$ be the 16 point pieces with coefficients $g(x)=\mathbf 1_{\Lambda_3}(x)-\varpi^{-3}(\tau_1+\tau_2+\tau_3)(x)$, nonzero because the phase sum is a unit. So $E=e_3=3$, $\delta=0$, and $e_3\ge e_{\mathrm{sh}}+2$. $H_{\mathrm{deep}}=\{l_1,l_2,l_3\}$ gives $C^{\mathrm{deep}}=A_{123}$, so $|A_{123}\setminus C^{\mathrm{deep}}|=0$ (the route's extra $A_{123}\subseteq C\cup U$ holds too). But $\ell_{12}=x_1$ is non-constant. With $\tau_2=(-1)^{x_1x_2}$ instead, $\operatorname{dir}(A_{123})$ is non-isotropic.
Cause: the forced $\frac14$ lands in $U_{\le T_*}\cup\operatorname{Ov}_4$, and only the $\operatorname{Ov}_4$ part is outside $C^{\mathrm{deep}}$. The proof also jumps to "$\beta_{12}\oplus\ell'_\delta$ constant" after excluding only $c<r_{12}$. Repair: a non-constant quadratic has minority density at least $\frac14$ on any flat.

**S2862.** Counterexample: $k=3$, $n=20$, $T_*=3$, $e_{\mathrm{sh}}=0$, deep pieces the family $\psi=1$. Take $l_1$ with phase $1$, $l_2$ with phase $i^{x_1}$, $l_3$ with phase $(-1)^{x_1}$, all on $\mathbb F_2^{20}$, $E=e_3=3$, $\delta=0$. Then $|L|=\binom{20}{3}=1140$, $\lceil\log_2(16|L|)\rceil=15$, $T_*+15=18\le20$, and $16D_3(20)=21616\le2^{20}$. Here $\omega_{12}=i^{x_1}$, so $\ell_{12}=x_1$, $\beta_{12}=0$, $r_{12}=0$, $c=0$, $\operatorname{codim}_{W_{12}}(W_{12}^0)=1$. Alternative 1 reads $0\ge1$ and alternative 2 reads $0<0$.
With $r_{12}=1$: add phase $\psi=(-1)^{x_2x_3}$, take $\tau_2=\psi\, i^{x_1}$, and put $l_3$ in a family on $\{x_2=0\}$, so $c=r_{12}=1$.
The route's proof sees this case ("or if $c=r_{12}$ ...") but the card's alternative 2 says $c<r_{12}$. Repair at $c=r_{12}$, $\ell_{12}$ non-constant on $A_{12}$: either $\ell_{12}$ is non-constant on $A_{123}$ (forced $\ge\frac12$), or $\operatorname{dir}(A_{123})$ has codimension $r_{12}-1$ in $W_{12}^0$, hence rank at least 2 by S2860(2) (forced $\ge\frac14$).
Inside alternative 2 the arithmetic and the pigeonhole on $l_4$ check.

**S2863.** Clause 1: first sentence holds by the allowed-set argument, for every deep $l_3$ using S2403(1). In the count, $r_{12}\ge2$ gives $|S|\ge\frac14 2^{d_{12}}$ and $2^{r_{12}-3}$; $r_{12}=1$ is rescued by integrality since $2^{-2}<1\le|\mathcal F_{\mathrm{iso}}|$; $\ell_{12}\equiv1$ is easier; non-constant $\ell_{12}$ gives $2^{r_{12}-1}$.
Clause 2: the hypothesis is on $d_{12}$ only, but the proof applies S2862(2) on $A_{123}$ with $|A_{123}|\ge\frac{1}{32m}2^{d_{12}}$, without $d_{123}\ge T_*+\lceil\log_2(16|L|)\rceil$ or $2^{d_{123}}\ge16D_k(d_{123})$. As written it would give only $\frac{1}{256m}2^{d_{12}}$.
Since $|U_{\le T_*}\cap A_{12}|$ may be $\frac1{16}2^{d_{12}}$, for $m\ge4$ the forced part of $A_{123}$ may sit entirely in $U_{\le T_*}$.
With the extra hypothesis $|A_{123}\cap(\Lambda_k\cup U_{\le T_*})|\le\frac18|A_{123}|$ for the chosen $l_3$, the sealed bound and 4-tuple follow: $|S\setminus\bigcup_{\mathcal I^{\ge}}A_{123}|\ge\frac9{32}2^{d_{12}}$, and either $\operatorname{Ov}_4$ has mass $\frac1{32}2^{d_{12}}$ (pigeonhole on pairs) or some $|A_{123}|\ge\frac{1}{4m}2^{d_{12}}$ with $r_{12}\ge c+2$ (at $m=1$ the first branch needs one more line: $|X|<\frac1{16}2^{d_{12}}$ forces $c\le1$). I found no counterexample without it.

**S2864.** Checked the atom structure, the three subcases (exhaustive), the coverage via S2242 and S2403(2) with $\zeta_{12}=-1$, and $\tilde r_{12}\le2$. Slip example: $A_{12}=\mathbb F_2^3$, $\ell_{12}=x_1$, $\beta_{12}=x_2\oplus x_1x_3$, so $r_{12}=0$ and $F_{12}=\{x_1=0,x_2=1\}$ has direction $\langle e_3\rangle$, while $Q_{12}(+i)=\{x_1=1,x_2=x_3\}$ has direction $\langle e_2+e_3\rangle$. Read "$Q_{12}(\pm i)$ cosets" as the cosets of $F_{12}$ inside $Q_{12}(+i)\sqcup Q_{12}(-i)$, as the route does; then the clause holds.

**S2865.** $T_*=a_2-1+\lceil5k/2\rceil$: $a_2$ is undefined in the card; the route glosses $T_*=O(k\log n)$, which is all I use.
Counterexample 1: $k=3$, $n=64$, $e_{\mathrm{sh}}=0$, $R_0=1$, two families $\psi_0=1$, $\psi_1=(-1)^{x_2x_3+x_4x_5}$, $M=\binom{64}{3}+8$. $l_1,l_2$ have phases $\psi_0,\psi_1$, so $\ell_{12}\equiv0$, $r_{12}=2>R_0$. With $a_2\le16$ we get $T_*\le23$, $\lceil\log_2(16M)\rceil=20$, and $47\le64$. All deep pieces have depth 3, so $H_{=2}=H_{=1}=\emptyset$. Regime II needs $0\ge2^{-1}$, Regime III needs an $l_3$ in the empty set.
Counterexample 2, any $R_0\ge1$: $\psi_1=(-1)^{x_1x_2}$, $\tau_2=\psi_1i^{x_1}$, so $\ell_{12}=x_1$, $\beta_{12}=x_1x_2$, $r_{12}=0$. Regimes II and III need $r_{12}>R_0$, and Regime I claims $\beta_{12}$ is affine on the single flat $A_{12}$. It is affine only on fibres of $\ell_{12}$, because S2524(1) uses the rank on $W_{12}$.
Gap in the proof: Regime III is claimed for all $r_{12}>R_0$, but S2863(2) needs $r_{12}\ge\lceil\log_2m\rceil+4$ and inherits the S2863 gap.

## 5. Flags outside the batch

1. S2401(3): the bullet's hypothesis $e_3\ge e_{\mathrm{sh}}+2$ is unnecessary; S2403(1) states $\delta=2$ at $e_3=e_{\mathrm{sh}}+1$, beyond what S2401(3) says. Direct congruence mod $\varpi^3$ confirms S2403(1).
2. S2340(2): the sealed display has middle term $\frac{2^n}{|G_1\cap G_2|}2^{-n}$; it should be $|G_1\cap G_2|/2^n$, as in S2522(2).
3. S2340 Part 2 cites S2240 for phase second differences; S2240 does not contain that, so the `uses` edge is spurious.
4. Route 03 writes $a_N$; route 29 and S2865 write $a_2$. Check any other card with $a_2$.
5. Users of S2861(3), the S2862 dichotomy, the S2863(2) mass bound and the S2865 disjunction need re-pointing to the clauses in section 2.
