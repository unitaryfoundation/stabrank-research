# NV: exact verification of the round-52 constructions

Status: DONE. All eleven constructions VERIFIED exactly; no identity fails. Extras: L5 (S34160) verified by exhaustive search; $\chi_{\rm sub}((|0\rangle+2|1\rangle)\otimes\mathbb C^2)=4$ and $\chi_{\rm sub}((|0\rangle+2|1\rangle)\otimes\mathbb C^4)=7$ verified by exhaustive search. One Description imprecision in S34734 (off by one, Section 2). Proposed cards S35000–S35002 in `cards-NV/`; S35003–S35029 unused.

Task NV of `00-brief-numerics.md`. Ids S35000–S35029 (cards, if any, in `cards-NV/`). No edits to `ledger/`.

## 0 Method

All checks are exact. Library `numerics/nv_lib.py`:
- Numbers: Gaussian rationals $\mathbb Q(i)$ as pairs of Python `Fraction`s (class `G`); for the larger rank computations, Gaussian integers as pairs of Python ints with fraction-free elimination (`zi_rank`). No floating point enters any verdict. (The one numpy use is a dense integer cross-check of the hexad tile.)
- Vectors: sparse dicts $x\mapsto$ value on $\mathbb F_2^n$ (bit $k-1$ = coordinate $k$). An identity is checked by comparing the two sparse vectors at the union of their supports; every point outside is $0$ on both sides, so this is an entrywise check at all $2^n$ points.
- Stabilizer test `stab_info(v)` (exact, basis independent): the support is an affine flat $a_0+\mathrm{span}(b_1,\dots,b_k)$ with exactly $2^k$ points, and $v(a_0+\sum t_jb_j)/v(a_0)=i^{F(t)}$ with $F(t)\equiv\sum_jc_jt_j+2\sum_{j<l}d_{jl}t_jt_l\pmod 4$ for **all** $t\in\mathbb F_2^k$ (Dehaene–De Moor form). Returns the dimension and a basis of the direction space (used for the direction-weight conditions).
- Linear algebra: exact Gauss–Jordan over $\mathbb Q(i)$ (`rank`, `solve`; `solve` returns explicit coefficients, printed in the logs).
- Self-test `nv_selftest.py` (log `logs/nv_selftest.log`): among all $\{0,\pm1,\pm i\}$-vectors on $1,2,3$ qubits the test accepts exactly $4\cdot6$, $4\cdot60$, $4\cdot1080$ vectors (the stabilizer counts $6,60,1080$); it rejects $W_3$, $|0\rangle+2|1\rangle$, $|0\rangle+\frac{1+i}2|1\rangle$, $CCZ|{+}{+}{+}\rangle$. PASS 11/11.

Runs: laptop only (Python 3.13.5), through `scripts/run_capped.py --gib 2 --floor 10`, one job at a time; peak RSS below 0.1 GiB, so the box `stabrank-r52` was not used. Each log ends with a `SUMMARY passes=.. fails=..` line and the run time:

| script (args) | passes / fails | time |
|---|---|---|
| `nv_selftest.py` | 11 / 0 | 1.8 s |
| `nv_hexad.py 3000 52` | 19 / 0 | 7.2 s |
| `nv_wgadget.py 4` | 27 / 0 | 0.2 s |
| `nv_small.py` | 32 / 0 | 0.02 s |
| `nv_rho.py` | 9 / 0 | 0.01 s |
| `nv_clifford.py 1` (log `nv_clifford_exh.log`; `nv_clifford.py 0` gives `nv_clifford.log`, 26 / 0) | 33 / 0 | 18.7 s |
| `nv_star.py 14` | 56 / 0 | 1.1 s |
| `nv_l5.py` | 4 / 0 | 38.5 s |

Reproduce: `uv run --with numpy python -u scripts/run_capped.py --gib 2 --floor 10 attacks/round52-first-rungs/numerics/<script> ARGS` from the repository root.

## 1 Results

| card | object | verdict | script | log |
|---|---|---|---|---|
| S34761 | hexad tile, $\mathbf 1_{H_6}$ = 14 stabilizer states on 21 qubits | VERIFIED | `nv_hexad.py` | `logs/nv_hexad.log` |
| S34760 | hexad lemma, two cleaners | VERIFIED (exhaustive $n=4$, 3000 random $n\le60$) | `nv_hexad.py` | `logs/nv_hexad.log` |
| S33000 | 5-gadget, $W_6$ formula, $W_{5^H}$, $W_{5^H+1}$ for $H\le4$ | VERIFIED | `nv_wgadget.py` | `logs/nv_wgadget.log` |
| S34340 | $\delta_{6,2}$ = 5 hulls $-5|1^6\rangle$, all 6 one-factorisations, 32 CZ variants | VERIFIED | `nv_small.py` | `logs/nv_small.log` |
| S34463 | robust families of $W_6$ (5) and $W_7$ (6), every deletion | VERIFIED | `nv_small.py` | `logs/nv_small.log` |
| S34161, S34280 | product decompositions $W_4\otimes W_b$: 6, 6, 8, 8 terms at $b=5..8$ | VERIFIED | `nv_small.py` | `logs/nv_small.log` |
| S34160 (extra) | L5 by exhaustive search (464289 subspaces through $W_4$) | VERIFIED | `nv_l5.py` | `logs/nv_l5.log` |
| S33252 | $W_3\otimes W_3$ = 4 Schmidt-rank-4 permutation terms; tilings $b=6,9$ | VERIFIED | `nv_small.py` | `logs/nv_small.log` |
| S34583 | cleaning families $\mu=3..9$: sizes $1,2,4,6,8,10,13$; merges | VERIFIED | `nv_rho.py` | `logs/nv_rho.log` |
| S34640 | seven-family for $(|0\rangle+2|1\rangle)\otimes\mathbb C^4$; exhaustive $\chi_{\rm sub}=4$ and $\ge7$ | VERIFIED | `nv_clifford.py 1` | `logs/nv_clifford_exh.log` |
| S34610 | six-Clifford relation, all four $y$; common stabilizer $X_2\otimes X_2$ | VERIFIED | `nv_clifford.py` | `logs/nv_clifford_exh.log` |
| S34734 | star decomposition $n=7..14$, and the sieved decomposition of $D^n_3$ | VERIFIED (one Description imprecision, Section 2) | `nv_star.py 14` | `logs/nv_star.log` |

### 1.1 S34761 hexad tile and S34760 hexad lemma

Built (route 69, Section 1.2): coordinates = the 21 edges of $K_6\cup C_6$; $B_a$ the 7 edges at vertex $a$; $H_6=\bigcup_a\binom{B_a}3$; sieve pairs $\frac12\mathbf 1_{O_{B_a}}$ and $\frac i2S^{\otimes21}\mathbf 1_{O_{B_a}}$ (value $\frac i2i^{|x|}$); cleaners $s_1=-\mathbf 1_{\{j_1,j_2,j_3,\ell\}}$, $s_2=-|j_4\rangle-|j_5\rangle-|j_6\rangle+|\ell\rangle$.

Checked, all PASS (19/19, 7.2 s):
- $|B_a|=7$, $|B_a\cap B_b|\in\{1,2\}$, $|H_6|=210$ with the six triple sets disjoint.
- Each sieve pair equals $\mathbf 1_{\binom{B_a}3}+|j_a\rangle$ exactly.
- $j_a$ distinct, $\sum_aj_a=0$; $\ell=j_4+j_5+j_6$, $|\ell|=11$ (edges $14,15,16,16',24,25,26,34,34',35,36$), $\ell$ not a triple and in no $B_a$.
- All 14 terms are stabilizer states (12 of support dimension 6, two of dimension 2).
- $\mathbf 1_{H_6}=\sum$ of the 14 terms: sparse exact comparison, and again as dense Gaussian-integer arrays (twice both sides) at all $2^{21}$ points: 0 differing entries, 210 nonzero entries.

Hexad lemma: the two-cleaner construction (with $\lambda=\pm1$) was checked for every zero-sum 6-set of distinct points of $\mathbb F_2^4$, every sign vector and both $\lambda$ (57344 instances), and for 3000 random instances with $n\in[5,60]$ (seed 52, random order of the points): $\ell\notin J$, both cleaners stabilizer states of dimension 2, sum equal to the signed target. Also: $\mathbb F_2^3$ has no zero-sum 6-set of distinct points (so $n\ge4$ is the first case).

**S34761: VERIFIED. S34760: VERIFIED** (exhaustive at $n=4$, random beyond).

### 1.2 S33000 five-gadget and the W_{5^H} decompositions

Built: the gadget terms $\frac12\mathbf 1_{O_5}$, $\frac12(-1)^{e_2}\mathbf 1_{O_5}$ ($e_2(y)=\binom{|y|}2$ mod 2), and Theorem B of route 09 literally: at each level the Clifford $U_\Gamma=M\circ\Delta$ of (F1) applied to the gadget for every group of five current points, exported point $\sum_kq_k$ with weight $-\prod_k\omega_k$; at the end one weighted point (for $m=5^H$) or that point plus $\delta_{e_m}$ (for $m=5^H+1$).

Checked, all PASS (27/27, 0.2 s):
- (G5) $\frac12\mathbf 1_{O_5}(1+(-1)^{e_2})=\mathbf 1_{E_5}+\delta_{11111}$; both terms stabilizer of dimension 4.
- The card's explicit $W_6=\frac12\mathbf 1_{O_5\times0}+\frac12(-1)^{e_2}\mathbf 1_{O_5\times0}+(\delta_{000001}-\delta_{111110})$, last term of dimension 1.
- For $H=1,2,3,4$ ($m=5,25,125,625$ and $m=6,26,126,626$): the terms sum exactly to $\mathbf 1_{E_m}$; all are stabilizer states; their number is $\lceil m/2\rceil=\frac{5^H+1}2$; exactly $\frac{5^H-1}2$ have support dimension 4 and the last has dimension 0 ($m=5^H$) or 1 ($m=5^H+1$).
- The two top-level terms are nonconstant in all $5^H$ gadget coordinates (25, 125, 625), as the Description says.

**S33000: VERIFIED** for $H\le4$ (the optimality $\lceil m/2\rceil=\chi(W_m)$ is [[S0030]], not re-proved).

### 1.3 S34340 h_2(6) decomposition

Checked (log `nv_small.log`): $K_6$ has 15 perfect matchings and 6 one-factorisations. For **each** of the 6, the hull states $t_j=|p_{j1}\rangle+|p_{j2}\rangle+|p_{j3}\rangle+|1^6\rangle$ are stabilizer states on 2-flats whose three nonzero directions all have weight 4, and $\delta_{6,2}=\sum_jt_j-5|1^6\rangle$ exactly. Route 55 Remark (ii): for all 32 sign choices $t_j^\epsilon$ (last value $\epsilon_j$), $\delta_{6,2}=\sum_jt^\epsilon_j-(\sum_j\epsilon_j)|1^6\rangle$, with $\sum_j\epsilon_j$ odd. The lower bound $h_2(6)\ge6$ is [[S34190]] and was not computed.

**S34340 (upper-bound decomposition): VERIFIED.**

### 1.4 S34463 robust families for W_6 and W_7

Built: $u_g=\mathbf 1_{E^{(g)}}+\delta_{p_g}$, $w_g=\mathbf 1_{E^{(g)}}-\delta_{p_g}$ on the triples $\{1,2,3\},\{4,5,6\}$; families $\{u_1,w_1,u_2,w_2,\delta_{p_1}+\delta_{p_2}\}$ ($W_6$) and $\{u_1,w_1,u_2,w_2,\delta_{e_7}+\delta_{p_1},\delta_{e_7}+\delta_{p_2}\}$ ($W_7$).

Checked (all PASS): members are stabilizer states (dimensions $2,2,2,2,1$ and $2,2,2,2,1,1$), pairwise non-proportional; $\mathbf 1_{E_m}$ lies in the span of the family minus any one member, by exact solving. Explicit coefficients found (order of the remaining members as listed):
- $W_6$: without $u_1$: $(w_1,u_2,w_2,d)=(1,0,1,1)$; without $w_1$: $(1,1,0,-1)$; without $u_2$: $(0,1,1,1)$; without $w_2$: $(1,0,1,-1)$; without $d$: $(\frac12,\frac12,\frac12,\frac12)$.
- $W_7$ ($a_g=\delta_{e_7}+\delta_{p_g}$): without $u_1$: $w_1+\frac12u_2+\frac12w_2+a_1$; without $w_1$: $u_1-\frac12u_2+\frac32w_2-a_1+2a_2$ (the card's formula, also checked literally); without $u_2$: $\frac12u_1+\frac12w_1+w_2+a_2$; without $w_2$: $-\frac12u_1+\frac32w_1+u_2+2a_1-a_2$; without $a_1$: $\frac12u_1+\frac12w_1+w_2+a_2$; without $a_2$: $w_1+\frac12u_2+\frac12w_2+a_1$.

So both families are 2-admissible. The lower bounds $\chi^{(2)}(W_6)\ge5$, $\chi^{(2)}(W_7)\ge6$ ([[S34462]]) were not computed.

**S34463 (upper bounds, families): VERIFIED.**

### 1.5 S34161 / S34280 product decompositions of W_4 x W_b

Upper bounds. With $\pi_{12}=|1000\rangle+|0100\rangle$, $\pi_{34}$ likewise, $W_4=\pi_{12}+\pi_{34}$, and $W_b$ written as $\lceil b/2\rceil$ pairings or singletons, $W_4\otimes W_b$ is exactly the sum of $2\lceil b/2\rceil$ products of stabilizer states: 6, 6, 8, 8 products at $b=5,6,7,8$ (all factors and all products pass the stabilizer test). The route of [[S33866]](c) at $b=5$ ($W_5=W_3\otimes|00\rangle+|000\rangle\otimes W_2$, $W_3=\frac12(u+w)$) also gives exactly 6 products. PASS.

Extra, the lower-bound input. L5 ([[S34160]]) is a finite statement, so I checked it exhaustively (`nv_l5.py`, 38 s). Identify $O_4$ with $\mathbb F_2^3$ by $y=(x_1,x_2,x_3)$; the stabilizer states supported in $O_4$ are then the 1080 three-qubit stabilizer rays, and $W_4$ becomes $g=\delta_{000}+\delta_{100}+\delta_{010}+\delta_{001}$. With $\pi(v)=v-v(000)g$ (kernel $\mathbb Cg$), a 3-space $V\ni g$ is $\pi^{-1}$ of a plane, and five states of $V$ any three independent have $\pi$-images spanning that plane. So it suffices to scan every plane spanned by two of the 1065 distinct $\pi$-lines: 464289 subspaces $V$ through $W_4$ spanned by stabilizer states. Distribution of the number of stabilizer states in $V$: $\{2:412398,\ 3:47880,\ 4:2352,\ 5:336,\ 6:1197,\ 7:42,\ 8:84\}$. In every $V$ with at least 5 states, every 5-subset has a dependent triple (exact Gaussian-integer ranks); the largest set in general position in any $V$ has 4 states. **L5 holds**, so with [[S33866]](a),(b) (hand arguments, not recomputed) $P_0(4,5)=P_0(4,6)=6$ and $P_0(4,b)\ge\lceil b/2\rceil+3$.

**S34161, S34280 (constructions): VERIFIED; L5 (S34160): VERIFIED by exhaustive search.**

### 1.6 S33252 pure decomposition of psi_{3,3}

Built: $L=\{1,2,3\}$, $R=\{4,5,6\}$, $P=\{e_1,e_2,e_3,111\}$, $t_\varpi=\sum_{x\in P}|x\rangle|\varpi(x)\rangle$ for $\varpi_{\rm id},\varpi_\sigma,\varpi_{\sigma^2}$ ($\sigma=(123)$, $\varpi(111)=f_B$), and $t^-=\sum_k|e_kf_k\rangle-|111\rangle|f_B\rangle$. Checked (PASS): $W_3\otimes W_3=-\frac12t_{\varpi_{\rm id}}+t_{\varpi_\sigma}+t_{\varpi_{\sigma^2}}+\frac32t^-$ exactly; each term is a stabilizer state (support dimension 2), $L$-odd and $R$-odd (in $\mathcal D(3,3)$), of Schmidt rank 4 across $L|R$ (exact rank of the $8\times8$ coefficient matrix); the four terms are independent. Tilings: $\psi_{3,6}$ and $\psi_{3,9}$ are exact sums of $8$ and $12$ such terms ($\frac43b$), each block term tensored with $|000\rangle$ on the other blocks. The minimality "no such decomposition has fewer terms" ([[S0321]]) and the remainder blocks via [[S33250]] were not computed.

**S33252 (identity and tiling): VERIFIED.**

### 1.7 S34583 cleaning families rho(mu), mu = 3..9

Built: the base families $\rho(3)\le1$ ($\{111\}$), $\rho(4)\le2$, $\rho(5)\le4$ (the four flats of [[S34343]](c)); the doubling construction of [[S34343]](d), $J_{\nu_1+\nu_2}=[O_L\times(E_R\setminus0)]\sqcup[J_L\times0]\sqcup[(E_L\setminus0)\times O_R]\sqcup[0\times J_R]$ with Jamison chains $\{x\in E_k:x_1=\dots=x_{j-1}=0,\ x_j=1\}$, $j<k$, for $6=3+3$, $7=3+4$, $8=4+4$, $9=4+5$; and the merge step [[S34582]](b) for $4\to5$ ($a=1$) and $5\to6$ ($a=5$).

Checked (9/9 PASS): every member is a cleaner (indicator of an affine flat inside $O_\mu$, no unit vector in the support, no weight-1 direction), and the members sum exactly to $\mathbf 1_{J_\mu}$, i.e. they partition $J_\mu$. Sizes: $1,2,4,6,8,10,13$ cleaners for $\mu=3,\dots,9$; the merges give $4$ at $\mu=5$ and $6$ at $\mu=6$. So $\rho(\mu)\le1,2,4,6,8,10,13$ (phase-free by [[S34580]]). The lower bounds ($\rho(5)\ge4$, $\rho(6)\ge5$) are not computed here (task NC1).

**S34583 (upper bounds): VERIFIED.**

### 1.7 S34583 cleaning families rho(mu), mu = 3..9

### 1.8 S34640 seven-family for (|0> + 2|1>) x C^4

Built: qubit 1 carries $\phi=|0\rangle+2|1\rangle$; $z_0=|00\rangle$, $z_1=|01\rangle-|10\rangle$, $z_2=|01\rangle-|11\rangle$ on qubits 2, 3; the six states $|i\rangle\otimes z_k$ and $s_\star=|000\rangle+|011\rangle+|101\rangle+|110\rangle$.

Checked (PASS): all seven are stabilizer states, linearly independent (rank 7), all in the hyperplane $\{S:(2,-1)Sh=0\}$ ($S$ the $2\times4$ matrix, $h=|01\rangle+|10\rangle+|11\rangle$), and $\phi\otimes|ab\rangle$ is in their span for all four $ab$. So $\chi_{\rm sub}(\phi\otimes\mathbb C^4)\le7$.

Extra, exhaustive lower bounds for this $\phi$ (`nv_clifford.py 1`, 19 s). Let $\pi(S)=2S_0-S_1$ (row $S_i$ = slice $q_1=i$); its kernel is exactly $U=\phi\otimes\mathbb C^{2^{n-1}}$, so a family $F$ spans a space containing $U$ iff $\dim\mathrm{span}F-\dim\mathrm{span}\,\pi(F)=\dim U$.
- $n=2$: all $\binom{60}3=34220$ triples of two-qubit stabilizer states fail to span $\phi\otimes\mathbb C^2$: $\chi_{\rm sub}(\phi\otimes\mathbb C^2)=4$.
- $n=3$: no stabilizer state lies in $U$; a family of $\le6$ states containing $U$ in its span needs $\dim\pi(\mathrm{span})\le2$. Over the 780 distinct $\pi$-lines the states span at most 2 dimensions (5 needed); over the 225830 planes spanned by two $\pi$-lines (22790 of them carrying $\ge6$ states) the states span at most 4 dimensions (6 needed). Hence $\chi_{\rm sub}(\phi\otimes\mathbb C^4)\ge7$, and with the family, $=7$.

This confirms the hand proof of S34640 for $\phi=|0\rangle+2|1\rangle$ independently. The clause $\chi_{\rm sub}(W_3\otimes\mathbb C^4)\ge7$ and the general-$\phi$ clauses were not computed.

**S34640: VERIFIED** (family, and both values for $\phi=|0\rangle+2|1\rangle$ by exhaustive exact search).

### 1.9 S34610 six-term Clifford relation

Conventions: index $x=2x_1+x_2$ (qubit 1 the high bit), $H\otimes H$ with entries $\pm\frac12$ (rational, exact), $\mathrm{CNOT}_{1\to2}|x_1x_2\rangle=|x_1,x_1\oplus x_2\rangle$, $\mathrm{CNOT}_{2\to1}|x_1x_2\rangle=|x_1\oplus x_2,x_2\rangle$, $D=\mathrm{diag}(-1,1,1,1)$, $T_2=(H\otimes H)\mathrm{CNOT}_{1\to2}$, $T_3=D(H\otimes H)D\,\mathrm{CNOT}_{2\to1}$, $h=(0,1,1,1)$; the state of a matrix $M$ is $\sum_{x,y'}M(x,y')|x\rangle_{L'}|y'\rangle_{P'}$.

Checked, all PASS (exact $4\times4$ matrices over $\mathbb Q(i)$):
- $\mathbb 1+T_2+T_3=2|00\rangle\langle00|$ and $(H\otimes H)T_2=\mathrm{CNOT}_{1\to2}$.
- For each $y\in\{00,01,10,11\}$: $h\delta_y^T=(H\otimes H)X^y+\mathrm{CNOT}_{1\to2}X^y+(H\otimes H)T_3X^y-\frac12(X^y+T_2X^y+T_3X^y)$.
- The six matrices are unitary and Clifford (each conjugates $X_1,Z_1,X_2,Z_2$ to signed Paulis), pairwise non-proportional; the six states are stabilizer states (support dimensions $4,2,4,2,4,4$).
- $X_2\otimes X_2$ fixes the states of $X^y$ and $\mathrm{CNOT}_{1\to2}X^y$ (and, in this list, only those two).

**S34610: VERIFIED.** (The lift to $L\cup P$ through the reduction of [[S34071]] was not recomputed.)

### 1.10 S34734 star decomposition

Built for $n=7,\dots,14$: $C_P$ for all $P\subseteq[n-3]$, $|P|=4$; $M_n$, $E_n$, Odd. Checked (56/56 PASS, 1.1 s):
- $\binom{n-3}4$ cells, each an affine flat (stabilizer test on $\mathbf 1_{C_P}$) with no point of weight $\le3$.
- The sets $C_P\cap M_n$ partition $E_n$ ($|E_n|=1,8,36,120,331,804,1794,3796$).
- $\mathbf 1_{\rm Odd}-\sum_P\mathbf 1_{C_P}=\delta_{n,3}$ on $M_n$.
- Every point of $E_n$ lies in exactly two supports, $B=2|E_n|$; every $C_P$ meets $E_n$, so $\Gamma$ is a star centred at $\mathbf 1_{\rm Odd}$, connected.
- Dimensions: $\dim C_P=n-p_4-1\in[2,n-5]$, $\dim\mathbf 1_{\rm Odd}=n-1$; for $2\le D_1\le n-1$, exactly $\binom{n-1-D_1}4$ cells and $\binom{n-1-D_1}4+1$ terms have dimension $\ge D_1$ (see Section 2).
- After the sieve ([[S34554]]): $D^n_3=\sum_{\pm}\big(\frac12\mathbf 1_S+\frac i2S^{\otimes n}\mathbf 1_S\big)$ over $S\in\{\mathrm{Odd}\}\cup\{C_P\}$ (sign $+$ for Odd, $-$ for cells) holds exactly at all $2^n$ points, with $2\binom{n-3}4+2$ stabilizer states ($4,12,32,72,142,254,422,662$).

**S34734: VERIFIED** for $7\le n\le14$ (the asymptotic lower bound $P(n)\ge n-6$ is a proof, not computed).

## 2 Discrepancies

No construction failed. One imprecision, in a Description (not a Statement):
- **S34734, Description**, "its one component has $\binom{n-1-D_1}4$ terms of dimension $\ge D_1$". Exact count: $\binom{n-1-D_1}4$ is the number of **cells** $C_P$ of dimension $\ge D_1$, valid for $2\le D_1\le n-1$; the component also contains $\mathbf 1_{\rm Odd}$ (dimension $n-1$), so it has $\binom{n-1-D_1}4+1$ terms of dimension $\ge D_1$. For $D_1\le1$ the formula overcounts (every cell has dimension $\ge2$; e.g. at $n=7$, $D_1=0$: 2 terms, formula 15). The first failing run (`nv_star.py 12`, before the check was restricted to $D_1\ge2$) printed FAIL for this reason only; the log in the repository is the corrected run. Suggested Description fix: "$\binom{n-1-D_1}4+1$ terms of dimension $\ge D_1$ (for $2\le D_1\le n-1$)". Harmless for the argument (unboundedly many large terms).

Notes on scope (not discrepancies): the lower-bound halves of S34340, S34463, S34583, S33252 and the hand parts (a), (b) of S33866 were not recomputed; L5 and the S34640 lower bounds (for $\phi=|0\rangle+2|1\rangle$) were, as extras.

## Hand-back

NV is done. All checks use exact arithmetic over $\mathbb Q(i)$, entrywise at every point. The stabilizer test was validated against the counts 6, 60 and 1080. Everything ran on the laptop in under 40 s per job, so the box was not used.
- **VERIFIED** S34761: the 14 terms sum to $\mathbf 1_{H_6}$, checked sparse and also dense at all $2^{21}$ points; $|H_6|=210$ and $|\ell|=11$.
- **VERIFIED** S34760: exhaustive at $n=4$ (57344 instances) and on 3000 random instances with $n\le60$.
- **VERIFIED** S33000: the gadget, the $W_6$ formula, and $W_{5^H}$, $W_{5^H+1}$ for $H\le4$ (up to 626 qubits). Each has $\lceil m/2\rceil$ terms: $\frac{5^H-1}2$ of dimension 4 and one of dimension 0 or 1.
- **VERIFIED** S34340: holds for all 6 one-factorisations of $K_6$ and all 32 CZ variants.
- **VERIFIED** S34463: the $W_6$ and $W_7$ families stay spanning after deleting any one member; the coefficients are in the log.
- **VERIFIED** S34161/S34280: $W_4\otimes W_b$ needs only 6, 6, 8, 8 products at $b=5..8$. Extra: L5 (S34160) holds by exhaustive search over 464289 subspaces; at most 4 states in general position.
- **VERIFIED** S33252: the four-term identity, all Schmidt rank 4 in $\mathcal D(3,3)$; tilings at $b=6,9$.
- **VERIFIED** S34583: partitions into $1,2,4,6,8,10,13$ cleaners for $\mu=3..9$, plus both merge steps.
- **VERIFIED** S34640: the seven-family. Extra: exhaustive search gives $\chi_{\rm sub}(\phi\otimes\mathbb C^2)=4$ and $\chi_{\rm sub}(\phi\otimes\mathbb C^4)=7$ for $\phi=|0\rangle+2|1\rangle$.
- **VERIFIED** S34610: all four $y$; the six are Clifford and pairwise non-proportional, and $X_2\otimes X_2$ fixes the two states.
- **VERIFIED** S34734 for $n=7..14$, including the sieved $D^n_3$ with $2\binom{n-3}4+2$ terms. One Description imprecision: the cells of dimension $\ge D_1$ number $\binom{n-1-D_1}4$, but the component has $\binom{n-1-D_1}4+1$ such terms (counting $\mathbf 1_{\rm Odd}$), valid for $D_1\ge2$.
- Not computed: the hand lower bounds (S34190, S34462, S0321, the rest of S34583, S33866(a),(b)).
- Proposed cards (`cards-NV/`): S35000 (all verifications), S35001 (L5 exhaustive), S35002 ($\chi_{\rm sub}$ values 4 and 7). S35003–S35029 are unused.
