# Route 04 (round 26): how large can $a_{\max}$ be? (S0187, S0131, S0106)

**Status (2026-10-05, agent 04): DONE (box searches finishing; table of section 4 final at hand-back time).** S0187 answered (S0421: least $M=4$, $a_{\max}=4$ attained at $M=4$, the $\lfloor\log_2M\rfloor+1$ bound is false); S0135's general bound corrected (S0420); separating-configuration lemma (S0423) and a $2\lceil\log_2M\rceil$ bound for full-image character families, tight for the sieve tower (S0424); S0131 / $A\le2\log_2M$ proved for single-flat spans of dimension $\le4$ and real ones of dimension $5$ (S0425, computer-assisted); thin $M=6$ patterns pass the matrix ceiling but collapse when realised; sharp conjecture $A(M)\le2\log_2M$ carded (S0426). No super-logarithmic example. Cards S0420 to S0426.

Ledger ids: S0420 to S0439. Conventions as in [[S0100]]: $R=\mathbb Z[i]_{(\varpi)}$, $\varpi=1+i$, $v=v_\varpi$ (so $v(2)=2$), stabilizer states unnormalised $s=\tau\mathbf 1_A$ with $\tau$ a $\mu_4$-valued Clifford phase; $L_V=V\cap R^{2^n}$, $L_S(V)$ the $R$-span of $\Sigma(V)$, $a_{\max}(V)$ the exponent of $L_V/L_S(V)$; $A(M)=\sup_{\dim V=M}a_{\max}(V)$ ([[S0106]]). The ring is $\mathbb Z[i]$ (all definitions S0100/S0101/S0103/S0240/S0241 use $\mu_4$ phases and $R=\mathbb Z[i]_{(\varpi)}$; no $\mathbb Z[\omega]$ enters $a_{\max}$).


## 1. S0187: the least $M$ with $a_{\max}\ge3$ is $4$; the bound $\lfloor\log_2M\rfloor+1$ is false

**Theorem 1.1 (answer to S0187). Proved (from refereed/proved cards) and Computed.** The least $M$ such that some stabilizer-spanned $V$ with $\dim V=M$ has $a_{\max}(V)\ge3$ is $M=4$. At $M=4$ the value $a_{\max}=4$ is attained, and for every $m\ge1$ there are rigid $V$ with $\dim V=2^m$ and $a_{\max}(V)=2m$; hence $a_{\max}(V)\le\lfloor\log_2\dim V\rfloor+1$ fails for every $\dim V=2^m$, $m\ge2$ (by $m-1$). The correct small-$M$ table is $A(1)=0$, $A(2)=2$, $A(3)=2$, $A(4)\ge4$.

*Proof.* $M\ge4$: [[S0183]] ($a_{\max}\le2$ for $\dim V\le3$). $M\le4$: the sieve tower square $V_2^{\otimes2}$ of [[S0125]] ($V_2=\mathrm{span}(\mathbf 1_{\mathrm{odd}},(-1)^{e_2}\mathbf 1_{\mathrm{odd}})$ on $n_0\ge4$ qubits) has $\dim=4$ and $a_{\max}=4$ (rigidity is multiplicative [[S0123]], $a_{\max}$ additive on products with a Pauli-pair-free factor [[S0124]]; $a_{\max}(V_2)=2$ by [[S0110]]/[[S0122]]). $A(2)=2$: [[S0122]]/Cor 2.2 of round 25 route 02 ($\le2$ is [[S0183]]). $A(3)=2$: $\le2$ by [[S0183]], $\ge2$ by Lemma 1.1a. The general clause: $V_2^{\otimes m}$, $a_{\max}=2m>m+1$ for $m\ge2$. $\square$

**Lemma 1.1a ($A$ is nondecreasing). Proved.** For $V\subseteq\mathbb Q(i)^{2^n}$ stabilizer-spanned put $V'=(V\otimes\delta_0)\oplus\mathbb Q(i)\,\delta_{0^n}\otimes\delta_1$ on $n+1$ qubits. Then $\dim V'=\dim V+1$ and $L_{V'}/L_S(V')\cong L_V/L_S(V)$; so $A(M+1)\ge A(M)$.
*Proof.* Restricting a stabilizer state $\tau\mathbf 1_F$ to a coordinate hyperplane $\{x_{n+1}=c\}$ gives a stabilizer state or $0$ (a flat meets a hyperplane in a flat). So $u\in\Sigma(V')$ has slices $u|_{x_{n+1}=0}=w\otimes\delta_0$ with $w\in V$ a stabilizer state or $0$, and $u|_{x_{n+1}=1}=c\,\delta_{0^n}\otimes\delta_1$; with unit-entry normalisation $w\in L_S(V)$ and $c\in R$. Hence $L_S(V')=(L_S(V)\otimes\delta_0)\oplus R\,\delta_{0^n}\otimes\delta_1$ (the reverse inclusion is clear), and $L_{V'}=(L_V\otimes\delta_0)\oplus R\,\delta_{0^n}\otimes\delta_1$. $\square$

The ledger already contained all ingredients; route 05 of round 25 posed S0187 in parallel with route 02's sieve tower. The independent exact check below does not use [[S0123]]/[[S0124]] (it enumerates all stabilizer rays of the product span directly).

**Computation 1.2. Computed** (`scripts/r26_04_amax.py` library, driver `scripts/r26_04_s0187.py`; command `python3 scripts/r26_04_s0187.py`, 0.2 s). Method (library docstring): every vector of $V=\mathrm{span}(s_1,\dots,s_M)$ is a function of the signature $x\mapsto(s_1(x),\dots,s_M(x))$; with atoms $=$ distinct signatures and $N$ the $K\times M$ atom-value matrix, a stabilizer ray of $V$ normalised to value $1$ at its first nonzero pivot atom has all values in $\{0\}\cup\mu_4$, so the $(5^M-1)/4$ normalised pivot patterns are enumerated, $g=NN_{\mathrm{piv}}^{-1}g_{\mathrm{piv}}$ is computed exactly (integers after clearing the common denominator), and survivors are tested for flat support and Clifford phase (second-derivative test). This finds $\Sigma(V)$ completely. Then $L_V$ is the saturation of $L_S$ in $R^K$, so the exponents of $L_V/L_S(V)$ are the elementary divisors of the generator matrix of $\Sigma(V)$ over the DVR $R$, computed by exact elimination over $\mathbb Z[i]$ with minimal-valuation pivots. `exps_B` are the exponents of $L_V/L_B$ for the given basis. Self-tests (`python3 scripts/r26_04_amax.py`) reproduce [[S0105]] ($V_1$: 2 rays, exponents $[0,1]$), the sieve pair ([[S0110]]: 2 rays, $[0,2]$), and both cases of [[S0242]] ($n=4$: 13 rays, $[0,0,0,2]$; $n=5$: 12 rays, $[0,0,2,2]$). Output of the driver:
```
V1 (2 qubits)                              M=2 K=4  |Sigma|=2 exps=[0, 1]       a_max=1
V2 = sieve pair, n0=4                      M=2 K=3  |Sigma|=2 exps=[0, 2]       a_max=2
P4 = span(1,(-1)^{x1x2+x3x4}) (4 qubits)   M=2 K=2  |Sigma|=2 exps=[0, 2]       a_max=2
V1 x V1 (4 qubits)                         M=4 K=16 |Sigma|=4 exps=[0, 1, 1, 2] a_max=2
V1 x V2 (6 qubits)                         M=4 K=9  |Sigma|=4 exps=[0, 1, 2, 3] a_max=3
V2 x V2 = sieve tower square (8 qubits)    M=4 K=5  |Sigma|=4 exps=[0, 2, 2, 4] a_max=4
P4 x P4 (8 qubits)                         M=4 K=4  |Sigma|=4 exps=[0, 2, 2, 4] a_max=4
```
So $V_2^{\otimes2}$ is rigid with $L_V/L_S\cong R/\varpi^2\oplus(R/\varpi^2)\oplus R/\varpi^4$, exactly as [[S0124]] predicts, and $a_{\max}=3$ already occurs at $M=4$ on $6$ qubits ($V_1\otimes V_2$).

**Remark 1.3 (S0135 is misstated). Proved.** [[S0135]] (round 25 route 02 Prop 4.6) states $a_{\max}(V)\le M\log_2M-(M-1)$ for single-flat $\mu_4$ families and $\le M\log_2M-2(M-1)$ for real ones. The real form gives $a_{\max}\le8-6=2$ at $M=4$, but $V_2^{\otimes2}$ is a single-flat real family (four phases $(-1)^{\epsilon_1e_2(x)+\epsilon_2e_2(y)}$ on the flat $\mathrm{odd}\times\mathrm{odd}$) with $a_{\max}=4$. The slip: from "$M-1$ elementary divisors are divisible by $\varpi$" one gets $v(d_M)\le v(\det N')-(M-2)$, since $d_M$ is itself one of those $M-1$ divisors. Correct statement (card S0420): with $d_1|\cdots|d_M$ the invariant factors of any nonsingular $M\times M$ row-submatrix $N'$ of $N$,
$$a_{\max}(V)\le v(d_M(N'))\le v(\det N')-(M-2)\quad(\mu_4),\qquad a_{\max}(V)\le v(\det N')-2(M-2)\quad(\text{real}),$$
because $d_1=1$, every $2\times2$ minor of a $\mu_4$ matrix has $v\ge1$ and of a $\pm1$ matrix $v\ge2$; and the exponent of $L_V/L_B=\{c:Nc\in R^{\mathcal A}\}/R^M$ is at most that of $\{c:N'c\in R^M\}/R^M$ (fewer integrality conditions). With Hadamard ($|\det N'|\le M^{M/2}$, $v(z)\le2\log_2|z|$): $\le M\log_2M-(M-2)$, resp. $M\log_2M-2(M-2)$. The $M=3$ values of S0135 ($\le3$, $\le2$) are correct (they were computed directly). At $M=4$ real the corrected bound is $4$ and is attained.


## 2. Single-flat families: separating configurations, a log bound for full-image character families, and $M=4$

Setting ([[S0135]], round 25 route 02 §4.3): $B=\{\tau_l\mathbf 1_A\}_{l\le M}$ independent Clifford phases on one flat $A$, $V=\mathrm{span}B$, $u_l$ the $\mathbb Z_4$-valued exponent of $\tau_l/\tau_1$, atoms $=$ level sets of $p(x)=(u_2(x),\dots,u_M(x))$, realised pattern set $P=p(A)\subseteq\mathbb Z_4^{M-1}$, $N_P$ the $|P|\times M$ matrix with rows $(1,i^{p_2},\dots,i^{p_M})$. Since $L_B\subseteq L_S(V)\subseteq L_V$,
$$a_{\max}(V)\le e_B(V):=\text{exponent of }L_V/L_B=\max\{-\min_lv(c_l):\ N_Pc\in R^{P}\}=:\epsilon(P),\tag{2.0}$$
with equality when $B$ is lattice-rigid. $\epsilon(P)$ is invariant under translating $P$ by a vector of $\mathbb Z_4^{M-1}$ (rescaling the $\tau_l$ by units), decreases when rows are added, and is at most $v(d_M)$ of any nonsingular $M$-row submatrix (S0420).

**Lemma 2.1 (separating configurations). Proved.** Fix $l$. Suppose there are points $x_y\in A$ indexed by $y\in\mathbb F_2^k$ (repetitions allowed), constants $\gamma_{l'}\in\mu_4$ and vectors $\alpha_{l'}\in\mathbb F_2^k$, with $\alpha_{l'}\ne0$ for $l'\ne l$, such that $\tau_{l'}(x_y)/\tau_l(x_y)=\gamma_{l'}(-1)^{\alpha_{l'}\cdot y}$ for all $y$ and all $l'$. Then every integral $t=\sum_{l'}c_{l'}\tau_{l'}\mathbf 1_A\in L_V$ has $v(c_l)\ge-2k$. If such a configuration of dimension $\le k$ exists for every $l$, then $a_{\max}(V)\le e_B(V)\le2k$.
*Proof.* Put $\psi(f)=\sum_y\overline{\tau_l(x_y)}f(x_y)$. Then $\psi(\tau_{l'})=\gamma_{l'}\sum_y(-1)^{\alpha_{l'}\cdot y}=2^k\delta_{ll'}$ and $\psi(t)\in R$ since $t$ is integral and $\tau_l(x_y)\in\mu_4$. So $2^kc_l=\psi(t)\in R$. $\square$

$k=1$ configurations are pairs of points separated exclusively by $\tau_l$ with ratio $-1$: this is route 02's separation lemma Thm 4.1 / Cor 4.2 ([[S0126]], [[S0127]]). Lemma 2.1 is its $k$-dimensional version, and it is a certificate of shallowness of the same kind as the depth certificates of [[S0240]] (a vector $\psi$ supported on $2^k$ points).

**Theorem 2.2 (full-image character families are logarithmically shallow). Proved.** Let $Q_1,\dots,Q_r:A\to\mathbb F_2$ be functions, $\Phi=(Q_1,\dots,Q_r):A\to\mathbb F_2^r$, $\rho$ a Clifford phase on $A$, and $S\subseteq\mathbb F_2^r$ with $|S|=M$ such that every $\tau_\sigma:=\rho\,(-1)^{\sigma\cdot\Phi}$ ($\sigma\in S$) is a Clifford phase (e.g. all $Q_j$ quadratic). If $\Phi(A)=\mathbb F_2^r$ then for $V=\mathrm{span}\{\tau_\sigma\mathbf 1_A:\sigma\in S\}$
$$a_{\max}(V)\le e_B(V)\le2\lceil\log_2M\rceil .$$
More generally it suffices that for every $\sigma_0\in S$ the image $\Phi(A)$ contains an affine subspace $b+W$ with $W^\perp\cap(S+\sigma_0)=\{0\}$; the bound is then $2\max_{\sigma_0}\min\dim W$. The bound is attained by the sieve tower $V_2^{\otimes m}$ ([[S0125]]: $r=m$, $Q_j=e_2(x^{(j)})$ on $\mathrm{odd}^m$, $S=\mathbb F_2^m$, $a_{\max}=2m$).
*Proof.* Fix $\sigma_0$ and $k=\lceil\log_2M\rceil$. A uniformly random linear $L:\mathbb F_2^r\to\mathbb F_2^k$ kills a fixed nonzero vector with probability $2^{-k}$, so the expected number of $\sigma\in S\setminus\{\sigma_0\}$ with $L(\sigma+\sigma_0)=0$ is $(M-1)2^{-k}<1$; fix an $L$ with none. For $y\in\mathbb F_2^k$ pick $x_y\in A$ with $\Phi(x_y)=L^{\mathsf T}y$ (possible since $\Phi$ is onto). Then $\tau_\sigma(x_y)/\tau_{\sigma_0}(x_y)=(-1)^{(\sigma+\sigma_0)\cdot L^{\mathsf T}y}=(-1)^{L(\sigma+\sigma_0)\cdot y}$, a nontrivial character for $\sigma\ne\sigma_0$; apply Lemma 2.1. For the general form take $x_y$ with $\Phi(x_y)=b+w_y$ where $y\mapsto w_y$ is a linear isomorphism $\mathbb F_2^{\dim W}\to W$; the characters $y\mapsto(\sigma+\sigma_0)\cdot w_y$ are nontrivial exactly when $\sigma+\sigma_0\notin W^\perp$. $\square$

*Reading.* Every single-flat real family is a character family (take $Q_j=q_j$, $r=M-1$, $S=\{0,e_1,\dots,e_{M-1}\}$), so Theorem 2.2 and Cor 4.2 of route 02 are the two ends of one statement: depth needs a **thin** realised image, i.e. an image containing no coset that separates some $\sigma_0$ in dimension $<\frac12e$. In the minimal coordinates ($Q_1,\dots,Q_r$ a basis of $\mathrm{span}_{\mathbb F_2}\{q_l\}$ modulo constants) a counterexample to [[S0131]] on one flat must have $\Phi(A)$ far from $\mathbb F_2^r$. This is the precise sense of route 02's "thin realised phase patterns".

**Theorem 2.3 (single flat, $M=4$: $a_{\max}\le4=2\log_2M$). Proved (computer-assisted, exact).** Every stabilizer-spanned $V$ spanned by four Clifford phases on one flat ($\mu_4$ or real, rigid or not) has $a_{\max}(V)\le4$, with equality for the sieve tower square. In particular [[S0131]] holds for all single-flat spans of dimension $\le4$, and also for single-flat **real** spans of dimension $5$ ($a_{\max}\le4<2\log_25$).
*Proof.* By (2.0) it suffices to show $\epsilon(P)\le4$ for every realisable $P$ of rank $4$, or $a_{\max}(V)=0$ directly. (i) Real: $\epsilon(P)\le v(d_4(N'))$ for a nonsingular $4\times4$ row-submatrix; over all nonsingular $\pm1$ matrices of order $4$ the largest exponent is $4$, and of order $5$ it is $4$ (`scripts/r26_04_hmatrix.py`, exhaustive over normalised matrices; Smith forms $(0,2,2,2)$/$(0,2,2,4)$ at order 4, $(0,2,2,2,2)$/$(0,2,2,2,4)$ at order 5). (ii) $\mu_4$: over $\mu_4$-matrices of order $4$ the largest exponent is $5$ (Smith form $(0,1,1,5)$, 864 of the $4^9$ normalised matrices). `scripts/r26_04_mu4_M4.py` enumerates **all** $P\ni0$ with $\epsilon(P)\ge5$ (every such $P$ contains a nonsingular $4$-row subset through the row $0$, itself with $\epsilon\ge5$, and is reached from it by adding rows one at a time, each intermediate keeping $\epsilon\ge5$): 144 four-row sets, 159 sets in all, largest size $5$. Realisability forces $P\bmod2$ to be an affine subspace of $\mathbb F_2^3$ (the reduction of a Clifford exponent $\lambda+2q$ is the affine function $\lambda\bmod2$, and the image of an affine map is affine): 48 sets survive, all of size $4$ with reduction injective on $P$. For those the atoms are the fibres of the affine map $x\mapsto p(x)\bmod2$, hence flats, and $V=\tau_1\cdot\{\text{atom-constant functions}\}$ (dimension $4=|P|$) contains the stabilizer states $\tau_1\mathbf 1_{\text{atom}}$, so $L_S(V)=L_V$ and $a_{\max}(V)=0$. Every other realisable $P$ has $\epsilon(P)\le4$. $\square$

**Computation 2.4. Computed.** `python3 scripts/r26_04_hmatrix.py` (7 s):
```
real M=4 max exponent 4   (0,2,2,2) 168   (0,2,2,4) 6
real M=5 max exponent 4   (0,2,2,2,2) 20160   (0,2,2,2,4) 2400
mu4  M=4 max exponent 5   ... (0,1,3,4) 18   (0,1,1,5) 864
```
`python3 scripts/r26_04_mu4_M4.py` (1 s): `4-row pattern sets (containing 000) with exponent >= 5: 144`; `pattern sets with exponent >= 5 (all sizes): 159 max size 5`; `of which P mod 2 is an affine subspace: 48`; `affine-mod-2 sets with non-injective reduction or more than 4 rows: 0`.


## 3. Thin patterns beyond $M=5$: the matrix ceiling is passed, realisation is the obstruction

**Computation 3.1 (real $M=6$: thin pattern sets with $\epsilon\ge6>2\log_26$ exist). Computed.** `python3 scripts/r26_04_real_M6.py` (11 s) enumerates all $P\subseteq\mathbb F_2^5$ ($0\in P$, rows $(1,(-1)^{p})$) with $\epsilon(P)\ge6$, by the same seed-and-extend argument as Theorem 2.3: 546 six-row sets, 315 seven-row, 60 eight-row, none larger; up to permuting the five non-base columns, 12 six-row and 4 eight-row classes, e.g.
```
['00000','00011','00101','01010','01100','01111','10110','11001']   exponent 6, Smith (0,2,2,2,2,6)
```
(the six-row prototype is $J-2I$: $N^{-1}=\frac18J-\frac12I$). So for $M=6$ the matrix ceiling of (2.0) is above $2\log_2M$, and Theorem 2.3's method cannot extend unchanged.

**Computation 3.2 (the obvious realisation collapses). Computed.** All four 8-row classes have even column weights, so any bijection $\mathbb F_2^3\to P$ realises them by quadratic phases on $A=\mathbb F_2^3$ (a Boolean function on $\mathbb F_2^3$ has degree $\le2$ iff its weight is even), each point its own atom. `python3 scripts/r26_04_real_M6_realise.py` (0.3 s): `|Sigma| = 55, 55, 111, 111`, exponents `[0,0,0,0,0,0]`, so $a_{\max}=0$ although `exps_B = [0,2,2,2,2,6]`. The $6$-dimensional $V$ inside the $8$-dimensional function space on $\mathbb F_2^3$ contains dozens of stabilizer states.

*Reading.* To keep the exponent one must realise a thin $P$ with **non-flat atoms**, as the sieve tower realises the Sylvester pattern $\mathbb F_2^2$ by the quadric cells of $(e_2(x),e_2(y))$. For affine $P$ this is easy (compose an affine map with quadratic coordinates, Theorem 2.2's setting, which is then logarithmic); for non-affine $P$ composition destroys quadraticity ($\psi\circ G$ has degree $4$ when $\psi$ is a non-affine quadratic map and $G$ has non-affine quadratic coordinates). Route 02's degenerate cell patterns (Thm 2.5(2): $q_2q_3\equiv0$ forces affine or product-of-affine factors) are the $M=3$ instance. This suggests:

**Conjecture 3.3 (thin images force flats). Conjecture.** If $\Phi=(q_2,\dots,q_M):A\to\mathbb F_2^{M-1}$ is a quadratic map whose image $P$ is not an affine subspace, then the single-flat span of $\{(-1)^{q_l}\mathbf 1_A\}$ contains stabilizer states supported on unions of atoms that are proper flats, and these lower $a_{\max}$ to at most $2\log_2M$. (Not carded: the first clause alone is not enough, and I have no candidate proof of the second.)

**Computation 3.4 (Conjecture 3.3's first clause at $r=2$, $n=4$). Computed.** `python3 scripts/r26_04_disjoint_quadrics.py 4` (0.5 s) runs over all pairs of quadratic Boolean functions $q_2,q_3$ on $\mathbb F_2^4$ (2048 functions) with $q_2q_3\equiv0$, i.e. realised image inside $\{00,01,10\}$: `complement: 1023` (image $\{01,10\}$, affine), `a support is flat: 14910`, `only the 00-cell is flat: 3360`, `no union of cells is a proper flat: 0`. So there are disjoint **non-flat** quadric supports (two rank-4 supports of size 6), but then the third cell $\{q_2=q_3=0\}$ is a $2$-flat, and $\mathrm{span}(\mathbf 1,(-1)^{q_2},(-1)^{q_3})$ contains its indicator. Consistent with route 02 Thm 2.5(2).

**Remark 2.5 ($\mathbb Z_4$-character families). Proved.** The same argument works over $\mathbb Z_4$: if $\Phi:A\to\mathbb Z_4^r$ is onto, $S\subseteq\mathbb Z_4^r$, $|S|=M$, and $\tau_\sigma=\rho\,i^{\sigma\cdot\Phi}$ are Clifford phases, index configurations by $y\in\mathbb Z_4^k$ with $\Phi(x_y)=L^{\mathsf T}y$; then $\psi(\tau_\sigma)=\sum_yi^{L(\sigma-\sigma_0)\cdot y}=4^k\delta_{\sigma\sigma_0}$ as soon as $L(\sigma-\sigma_0)\ne0$, giving $v(c_{\sigma_0})\ge-4k$. A random $L$ kills a fixed $z\ne0$ with probability $4^{-k}$ if $z$ has a unit coordinate and $2^{-k}$ if $z\in2\mathbb Z_4^r$; so $a_{\max}\le4\lceil\log_2M\rceil$ always, and $a_{\max}\le4\lceil\log_4M\rceil$ when all differences $\sigma-\sigma_0$ have a unit coordinate. Example: the rigid tower $V_1^{\otimes m}$ ([[S0105]], $\Phi=(u_1,\dots,u_m)$, $S=\{0,1\}^m$) gets $\le4\lceil m/2\rceil$, true value $m$.

## 4. Ground truth from randomized exact searches (heuristic search, exact values)

`scripts/r26_04_search.py n M iters seed [singleflat]` hill-climbs over $M$-tuples of random stabilizer states on $n$ qubits (flats of dimension $\ge n-2$, or one common flat), score $(a_{\max},\ell)$, every value computed exactly by `sigma_and_amax`. `scripts/r26_04_thin.py n M iters seed real|mu4 thr` hill-climbs over single-flat families on $\mathbb F_2^n$ with score $(\epsilon(P),-|P|)$ (thin, deep patterns first) and computes the true $a_{\max}$ of every family with $\epsilon\ge$ thr. Runs: first batch locally (before the compute rule; logs `attacks/round26-towers/data/r26_04_local_s_*.log`), second batch on `stabrank-r26` (logs `attacks/round26-towers/data/r26_04_search_*.log`, `r26_04_thin_*.log`). Largest values found:

| $n$ | $M$ | class | best $a_{\max}$ found | $2\log_2M$ |
|---|---|---|---|---|
| 4 | 4 | general | 3 (exponents $[0,1,2,3]$, 4 rays) | 4 |
| 5 | 4 | general | 2 | 4 |
| 6 | 4 | general | 2 | 4 |
| 5 | 5 | general | 3 | 4.64 |
| 5 | 5 | single flat | 4 ($[0,2,2,2,4]$, local run) | 4.64 |
| 6 | 6 | general / single flat | 3 / 3 | 5.17 |
| 7 | 8 | single flat | 2 | 6 |
| 5, 6 | 6 | thin real, max $\epsilon(P)$ | $\epsilon\le4$ found | 5.17 |

**Computed (negative, heuristic coverage only).** No span with $a_{\max}>2\log_2M$ was found, and the thin-pattern searches never realised $\epsilon\ge5$ at $M=6$ (real). Random search is weak at this (the record $a_{\max}=4$ at $M=4$ needs $8$ qubits and a very special structure), so this is evidence about generic spans, not about the extremal ones; it is the reason Conjecture S0426 is stated only as a conjecture.


## 5. Hand-back

**Main results.**
1. **S0187 answered (S0421, Proved + Computed).** Least $M$ with $a_{\max}\ge3$ is $4$; $a_{\max}=4$ at $M=4$ (sieve tower square, 8 qubits, recomputed exactly: 4 rays, $L_V/L_S\cong R/\varpi^2\oplus R/\varpi^2\oplus R/\varpi^4$), $a_{\max}=3$ at $M=4$ already on 6 qubits ($V_1\otimes V_2$) and on 4 qubits (search). $a_{\max}\le\lfloor\log_2\dim V\rfloor+1$ is false (S0421); $A(1..3)=0,2,2$, $A(4)\ge4$; $A$ is nondecreasing (S0422, Proved). S0187 converted by the coordinator to deprecated with `superseded_by: S0421`.
2. **S0135 is misstated (S0420, Proved).** The general single-flat bound must read $v(\det N')-(M-2)$ ($\mu_4$) / $-2(M-2)$ (real); the stated real bound gives $2$ at $M=4$, contradicted by the sieve tower square.
3. **A log bound for a natural class (S0424, Proved), via separating configurations (S0423, Proved).** Single-flat character families $\rho(-1)^{\sigma\cdot\Phi}$ with full image $\Phi(A)=\mathbb F_2^r$ have $a_{\max}\le2\lceil\log_2M\rceil$, attained by the sieve tower; $\mathbb Z_4$ version $\le4\lceil\log_2M\rceil$ (Remark 2.5). Route 02's Cor 4.2 is the $k=1$ end of the same lemma.
4. **S0131 at $M=4$ on one flat (S0425, Proved, computer-assisted).** Every single-flat span of dimension $\le4$ has $a_{\max}\le4$ (rigid or not), and every real single-flat span of dimension $5$ has $a_{\max}\le4$; so S0131 and $A\le2\log_2M$ hold for these.
5. **Where it stops (Computed).** At real $M=6$ thin pattern sets with $\epsilon=6>2\log_26$ exist at the matrix level (12 + 4 classes), but their only obvious realisations (on $\mathbb F_2^3$) have $a_{\max}=0$; thin-pattern searches on 5 and 6 qubits never realised $\epsilon\ge5$. Conjecture 3.3 (thin images force flats, not carded; its first clause verified for $r=2$, $n=4$).
6. **Conjecture S0426** (sharp law $A(M)\le2\log_2M$), equivalent to S0384(i); evidence above.

**What it says about the exchange law.** By S0381/S0382 the universal exchange law is exactly the growth of $A(M)$. Nothing found here is super-logarithmic: every mechanism that is logarithmic-or-better is either a full-image character family (S0424) or small (S0425), and the only route to super-logarithmic depth on one flat is a thin realised image with non-flat atoms, for which no realisation is known. The sharp constant $2$ is attained (sieve tower) and nowhere exceeded.

**Next step.** (a) Extend S0425 to $\mu_4$, $M=5$ by the dual enumeration $z\in(R/\varpi^5)^5$ (deep vectors), $P_z=\{p:(1,i^p)\cdot z\equiv0\bmod\varpi^5\}$, filtered by the mod-2-affine condition and the affine-pullback reduction (if the reduction is injective the family factors through an affine surjection $A\to Y$ and $a_{\max}(V)\le a_{\max}(V_Y)$ with $V_Y$ on $\le4$ qubits). (b) Prove Conjecture 3.3 for $r=2$ in general (disjoint quadric supports force a flat cell) and then for the 8-row $M=6$ classes. (c) Multi-flat $M=4$: is $A(4)=4$? The search maximum on $\le6$ qubits is $3$.

**Needs from other routes.** Route 02 (S0381/S0384): nothing further; the S0135 correction should be checked by the wave-2 referee of round 25 route 02 (ids S0500 to S0519), who may deprecate S0135 with `superseded_by: S0420`.

