# NC4: tiles for the layer constants (redirected from small-$n$ bounds on $\chi(D^n_3)$)

Status: DONE. New record $c^*_2\le\frac{19}{120}$ (was $\frac3{16}$), hence new records $c^*_4,\dots,c^*_{10}$ by products (e.g. $c^*_4\le(\frac{19}{120})^2$, $c^*_5\le\frac{19}{1800}$, $c^*_6\le(\frac{19}{120})^3$). Star tiles classified (19/120 and the hexad 1/15 are optimal in that class). $c^*_3\le\frac1{15}$ not improved; the decay exponent of S0334 not improved. All bounds are upper bounds on layer constants, exact and saved.

Ids: S35120–S35149. Cards: `cards-NC4/`. Scripts `numerics/nc4_*`, records `numerics/nc4_records/`, logs `numerics/logs/nc4_*`.

Redirect (coordinator, from the user): small-$n$ upper bounds on $\chi(D^n_3)$ as a window on $\Delta_5$ were dropped. The task became: finite tiles that pack (S0309) or tensor (S0310) to records for $c^*_k$, verified exactly and saved compactly. Everything below is an UPPER BOUND on a layer constant. Every identity is an explicit decomposition, checked in exact Gaussian-rational arithmetic at every point of its support, by two scripts that share no code (`nc4_tiles.py` builds and checks, `nc4_verify.py` re-checks from the saved record).

## 0 Inputs read

- `00-brief-numerics.md`, `00-brief.md`, `README.md` of round 52; line 69 (`69-subcubic-third-layer.md`, the hexad tile S34761, the 7-block ceiling S34762, the transfer and block-restriction lemmas S34763, the open $\rho^*$ S34764); line 47 sections C1–C5 (S34132, the mod-4 sieve).
- Ledger cards S0309 (packing: $c^*_k=\inf_H\chi(\mathbf 1_H)/|H|$), S0310 (products: $c^*_{k_1+k_2}\le c^*_{k_1}c^*_{k_2}$), S0312 (records $\frac3{16},\frac1{12},\frac9{256},\frac1{64},\frac{27}{4096}$), S0064 ($\frac1{14}$), S0370, S0371, S0760, S0765 (the 9-term $D^{10}_2$ witness, a 5+5 split with a $\delta_{5,2}$ sieve).
- `scripts/run_capped.py`.

## 1 Methods

**Block sieves (PROVED, the case $k=2$ of S34132 / line 47 C1).** For a set $B$ of coordinates and a layer $k$, let $P_B$ be the vectors supported in $B$ with weight $\equiv k\pmod 2$ (an affine space). Then $\mathrm{sv}_B=\frac12\mathbf 1_{P_B}+\frac12 i^{-k}\,i^{|x|}\mathbf 1_{P_B}=\mathbf 1_{\{x\subseteq B:\ |x|\equiv k\ (4)\}}$, two stabilizer states. For $|B|=k+4$ this is $\mathbf 1_{\binom Bk}+|\mathbf 1_B\rangle$ (plus $|0\rangle$ when $k\equiv0$ mod 4; not used here): one *junk point* $j_B=\mathbf 1_B$. For $k=2$ the blocks are 6-sets, for $k=3$ 7-sets.

**Star tiles.** Let $\Gamma$ be a $(k+4)$-regular multigraph on $m$ vertices with edge multiplicities $\le k-1$ (simple for $k=2$). Coordinates are the edges of $\Gamma$, the block $B_v$ is the set of edges at $v$, so $|B_v\cap B_w|=\mathrm{mult}(vw)\le k-1$, the $\binom{B_v}k$ are disjoint, and $H_\Gamma=\bigcup_v\binom{B_v}k$ has $m\binom{k+4}k$ edges. Then
$$\mathbf 1_{H_\Gamma}=\sum_v\mathrm{sv}_{B_v}-\sum_v|j_v\rangle,\qquad \chi(H_\Gamma)\le 2m+c(\Gamma),\quad c(\Gamma)=\chi\Big(\sum_v|j_v\rangle\Big).$$
More generally the same holds for stars of a partial linear space (coordinates = lines, blocks = point stars), e.g. PG(3,2) and its subgeometries.

**Junk rank in reduced coordinates (PROVED).** For a junk set $J$ with linear span $V$, $\chi(\mathbf 1_J)$ computed in $\mathbb F_2^{\text{coords}}$ equals $\chi(\mathbf 1_J)$ computed in $V\cong\mathbb F_2^{\dim V}$: restricting a stabilizer state to the subspace $V$ gives a stabilizer state or 0, and an injective linear map pushes stabilizer states forward to stabilizer states (affine image of a flat, quadratic phase transported). If some functional is 1 on all of $J$ (no odd zero-sum subset), coordinates are chosen so that $J$ is odd, and the search runs in one parity sector. For a star tile of a connected $\Gamma$, $V$ is the cut space $\mathbb F_2^{V(\Gamma)}/\langle\mathbf 1\rangle$ and $J\cong\{e_1,\dots,e_{m-1},\mathbf 1^{m-1}\}\subseteq\mathbb F_2^{m-1}$ (vertex $m$ maps to $\mathbf 1^{m-1}$); so $c(\Gamma)=c_m:=\chi(W_{m-1}+|1^{m-1}\rangle)$ depends on $m$ only.

**Search (floating point, search only).** `nc4_anneal.cpp`: simulated annealing over $r$ stabilizer states kept exactly as $\{0,\pm1,\pm i\}$-vectors, moves $s\mapsto s+i\sigma Ps$ ($P$ a Pauli commuting with the sector parity, $\sigma=\pm1$; the $\pi/4$ Pauli rotations generate the Clifford group), objective the fidelity of the target with the span (Gram matrix, Cholesky), Metropolis with a geometric $\beta$ schedule; on a hit ($1-F<10^{-9}$) the term of smallest coefficient is dropped and the search continues at rank $r-1$. Every hit is then re-solved exactly (`nc4_lib.solve_exact`: independent columns and rows chosen in floats, the square system solved over $\mathbb Q(i)$ with `fractions`, the identity checked at every point) and lifted to the tile (`nc4_tiles.py lift`).

## 2 Results

### 2.1 Two $k=2$ tiles: $c^*_2\le\frac16$ and $c^*_2\le\frac{19}{120}$ (PROVED, exact records; S35120)

- **Two disjoint $K_6$** (12 coordinates, 30 edges): $\mathbf 1_H=\mathrm{sv}_{B_1}+\mathrm{sv}_{B_2}-(|\mathbf 1_{B_1}\rangle+|\mathbf 1_{B_2}\rangle)$, the last two points one stabilizer state (a 1-flat). 5 terms, ratio $\frac16<\frac3{16}$. This is the $k=2$ analogue of the round-23 tile $\frac1{14}$ (S0064).
- **Stars of $K_8$ minus a perfect matching** (24 coordinates = edges of $\Gamma=K_8-M$, blocks = the 8 vertex stars, 6-sets meeting in $\le1$, $|H|=120$). The junk $j_1,\dots,j_8$ sums to 0 (every edge lies in two stars) and is cleaned by a chain of three planes
$$\{j_1,j_2,j_3,\ell_1\},\ \{j_4,j_5,\ell_1,\ell_2\},\ \{j_6,j_7,j_8,\ell_2\},\qquad \ell_1=j_1+j_2+j_3,\ \ell_2=\ell_1+j_4+j_5=j_6+j_7+j_8,$$
with values $(-1,-1,-1,+1)$, $(-1,-1,-1,+1)$, $(-1,-1,-1,-1)$; every $\pm1$ function on a 2-flat is a stabilizer state, the links cancel, and the four points of each plane are distinct because $\sum_{v\in S}j_v=\delta(S)\neq0$ for $\emptyset\ne S\ne V$. So $\chi(H)\le16+3=19$ and **$c^*_2\le\frac{19}{120}=0.15833$** (S0309), improving $\frac3{16}=0.1875$ (S0312).
- Records `nc4_records/k2_two_K6.json`, `nc4_records/k2_K8minusM_chain.json` (and `k3_hexad_S34761.json`, the hexad tile re-verified: 14 terms, 210 triples). Built and checked by `nc4_tiles.py build`, re-checked by `nc4_verify.py`.

### 2.2 Star tiles are classified: $\frac{19}{120}$ is optimal for $k=2$, the hexad for $k=3$ (PROVED; S35122)

For the star tile of a connected $\Gamma$ on $m$ vertices the junk rank is $c_m=\chi(W_{m-1}+|1^{m-1}\rangle)$ (Section 1). Then
$$\Big\lceil\frac{m-2}2\Big\rceil\ \le\ c_m,\qquad c_m\le\frac{m-2}2\ \ (m\text{ even}).$$
Lower bound: restrict to $x_1=0$ (a stabilizer-preserving projection); what is left is $W_{m-2}$, of rank $\lceil\frac{m-2}2\rceil$ (S0030). Upper bound: a chain of $\frac{m-2}2$ planes along the zero-sum $m$-set, as above. So $c_m=\frac{m-2}2$ for even $m$, and $c_m\ge\frac{m-1}2$ for odd $m$ (search finds $\frac{m+1}2$ at $m=7,9,11$; exact values for odd $m$ not needed). The ratio of a $k=2$ star tile is $\frac{2m+c_m}{15m}$, at least $\frac{5m-2}{30m}$ for even and $\frac{5m-1}{30m}$ for odd $m$; a 6-regular simple graph needs $m\ge7$, so the minimum is at $m=8$: $\frac{38}{240}=\frac{19}{120}$. For $k=3$ ($7$-regular multigraphs with multiplicity $\le2$, $m$ even, $m\ge6$) the ratio is $\frac{5m-2}{70m}$, minimal at $m=6$: $\frac1{15}$, the hexad tile, consistent with S34762. Search confirmations (exact, lifted to the tiles): $c_8=3$, $c_{10}=4$, $c_{12}=5$, e.g. `nc4_records/c12_k2_c5.json` (180 edges, 29 terms).

### 2.3 Junk with many relations: PG(3,2) stars do not help (PROVED lower bound, search upper bound; S35123)

Stars of a partial linear space put each coordinate (line) in several blocks, which creates many zero-sum subsets of the junk. Three cases, each with 15 or 14 blocks: $k=3$, stars of the 15 points of PG(3,2) (35 coordinates, 7-sets meeting in 1, $|H|=525$); $k=2$, PG(3,2) minus a point (28 lines, 14 blocks, $|H|=210$) and PG(3,2) minus a Desarguesian spread (30 lines, 15 blocks, $|H|=225$). For PG(3,2) and PG(3,2) minus a spread the relations among the junk are exactly the 15 hyperplane complements (the simplex code), so in reduced coordinates $J=\{e_1,\dots,e_{11},a_1,\dots,a_4\}\subseteq\mathbb F_2^{11}$: the columns of a generator matrix $[I_{11}\,|\,A]$ of the $[15,11]$ Hamming code.
- PROVED $\chi(\mathbf 1_J)\ge5$: restrict to $x_t=0$ for the row $t$ of $A$ equal to $1111$; this kills $e_t$ and all four $a_j$ and leaves $W_{10}$.
- So PG(3,2) can at best tie the hexad for $k=3$ ($30+5$ terms for 525 triples is exactly $\frac1{15}$), and PG(3,2) minus a spread would beat $\frac{19}{120}$ for $k=2$ only if $\chi(\mathbf 1_J)=5$.
- Search: an annealer hit at rank 8 whose exact solve has one zero coefficient, so $5\le\chi(\mathbf 1_J)\le7$ (record `nc4_records/pg32_c8.json`, despite its name 37 terms for 525 triples, ratio $0.0705$); no hit at rank 6 in 2 minutes on 16 cores, and none at rank 7 in the few minutes the second run had before I stopped it. The 14-point junk of PG(3,2) minus a point gave no hit at rank 6 in 2 minutes. These families are worse than the chain. Richer relations did not lower the cleaning cost.

### 2.4 Linked 3-flat cleaners (line 69, Section 1.5 item 4): searched, not found (OPEN)

A design would reach the S34762 ceiling $\frac{140}9$, i.e. $c^*_3\le\frac9{140}=0.0643$, and its $k=2$ analogue (6-sets meeting in $\le1$) would give $c^*_2\le\frac3{20}=0.15$. Formulation used (`nc4_design.py`): $\Gamma$ 4-regular; a coordinate is an edge subset $F$; it lies in block $(t,e)$ iff $\deg_F(t)-[e\in F]$ is odd; find a multiset of $F$'s with all $4|V|$ blocks of size $k+4$ and all pairwise intersections $\le k-1$; the tile is then $9|V|$ terms (sieve pairs plus one stabilizer state per vertex on the 3-flat $\{\lambda_e,\mathbf 1_{B_{t,e}}\}$, link signs from an Euler orientation), checked exactly by `nc4_design.py verify`. Two necessary facts (PROVED): at every vertex the coordinates of $F$-degree 2 or 3 number at least $16$ (from the size and same-vertex pair conditions summed over the four blocks and six pairs, $k=3$); and for every edge $ts$ the six blocks at $t$ and $s$ other than $(t,ts),(s,ts)$ sum to zero, i.e. form a zero-sum hexad (both expressions $\lambda_{ts}=\sum_{e\ni t,e\ne ts}\mathbf 1_{B_{t,e}}=\sum_{e\ni s,e\ne ts}\mathbf 1_{B_{s,e}}$). **For $k=2$ the design is therefore impossible (PROVED):** six 6-sets meeting pairwise in $\le1$ point never sum to zero, since every coordinate would lie in an even number $r_c\ge2$ of them, $\sum r_c=36$, and $\sum\binom{r_c}2\ge18>15\ge\sum_{a<b}|B_a\cap B_b|$. The same count kills any $k=2$ scheme in which a link is a sum of three junk points in each of two cleaners. Search: penalty annealing over coordinate multisets on $K_5$, $K_{2,2,2}$, $C_7(1,2)$, $C_8(1,2)$, $C_8(1,3)=K_{4,4}$, with and without rotation symmetry, $k=3$ (and $k=2$ before the impossibility proof), two passes on 16 cores (10 and 15 minutes; second pass with all coordinate types on $K_5$ and types of up to 12–14 block memberships elsewhere): no design. On $K_5$, $k=3$, all six unsymmetrised runs (three seeds per pass) bottom out at penalty exactly 20, which suggests an obstruction on $K_5$; larger graphs bottom out at 56–87. The $k=3$ design question stays OPEN (logs `logs/nc4_dcfg1.log`, `logs/nc4_dcfg2.log`).

## 3 Asymptotic consequences

By S0309, $\chi(D^n_k)\le(c^*_k+o(1))\binom nk$ with $c^*_k$ at most the tile ratio; by S0310 ratios multiply under the join of tiles. `nc4_consequences.py` computes $\mathrm{best}(k)=\min\big(\mathrm{atom}(k),\min_{a+b=k}\mathrm{best}(a)\mathrm{best}(b)\big)$ with $\mathrm{atom}(k)=\min_s4\cdot3^{(s-3)/4}/\binom sk$ (S0334), from three sets of base values (PROVED, arithmetic):

| $k$ | S0312 + S0334 | with $c^*_3\le\frac1{15}$ (S34761) | with $c^*_2\le\frac{19}{120}$ (NC4) | from |
|---|---|---|---|---|
| 2 | $0.1875$ | $0.1875$ | $\mathbf{0.15833}$ | tile S35120 |
| 3 | $0.08333$ | $0.06667$ | $0.06667$ | hexad |
| 4 | $0.03516$ | $0.03333$ | $\mathbf{0.02507}$ | $2+2$ |
| 5 | $0.01563$ | $0.01250$ | $\mathbf{0.01056}$ | $2+3$ |
| 6 | $0.006592$ | $0.004444$ | $\mathbf{0.003969}$ | $2+2+2$ |
| 7 | $0.002930$ | $0.002222$ | $\mathbf{0.001671}$ | $2+2+3$ |
| 8 | $0.001091$ (atom) | $0.0008333$ | $\mathbf{0.0006285}$ | $2^4$ |
| 9 | $0.0003654$ (atom) | $0.0002963$ | $\mathbf{0.0002646}$ | $2^3+3$ |
| 10 | $0.0001216$ (atom) | $0.0001216$ | $\mathbf{0.0000995}$ | $2^5$ |
| $\ge11$ | atom | atom | atom | S0334 |

So the new tile improves the layer-constant records at $k=2$ and $4\le k\le10$; the hexad tile alone (line 69) already gave $c^*_4\le\frac1{30}$ and $c^*_5\le\frac1{80}$ by products, which line 69 did not state. The decay exponent is not improved: products of the $k=2$ tile decay at rate $\frac12\log_2\frac{120}{19}=1.3295$ per layer, below S0334's $1.6617$; a tile beating 1.6617 at layer $k$ needs ratio $<2^{-1.6617k}$, e.g. $c^*_2<0.100$ or $c^*_3<0.0316$. None of this bears on lower bounds: these are upper bounds on the constants, i.e. constructions against S0351.

## 4 Exact verification

- Terms are stored in Dehaene–De Moor form $(a_0,\text{gens},L,Q)$: the vector $\sum_y i^{h(y)}|a_0+\sum y_ig_i\rangle$, $h(y)=\sum L_iy_i+2\sum_{(i,j)\in Q}y_iy_j$ mod 4, a stabilizer state whenever the generators are independent (checked). Coefficients are Gaussian rationals.
- `nc4_tiles.py` builds each tile from its combinatorial description (sieve pairs via `stab_form`, which accepts a vector only if its support is an affine flat of size $2^d$ and its phase has the above form, checked at every point), sums all terms in `fractions` arithmetic over the union of supports and compares with $\mathbf 1_H$ for the $H$ it computed. Annealer hits enter only after `solve_exact` (exact square solve over $\mathbb Q(i)$ on a row subset chosen in floats, zero coefficients dropped, identity checked at every point).
- `nc4_verify.py` (no shared code) re-reads the saved record, rebuilds every term, sums exactly and checks that the result is the 0/1 indicator of a $k$-uniform hypergraph; it prints $r/|H|$. Output on the box for all records: `k2_two_K6` VALID $\frac16$; `k2_K8minusM_chain` VALID $\frac{19}{120}$; `k3_hexad_S34761` VALID $\frac1{15}$; `c12_k2_c5` VALID $\frac{29}{180}$; `pg32_c8` VALID $\frac{37}{525}$.
- Records are compact JSON (largest 7 KB), in `numerics/nc4_records/`.

## 5 Run times

- Hand tiles, build and exact check: under 1 s each (laptop). Verifier on all five records: under 2 s (box).
- Junk-rank annealing (box, 16 threads, `nc4_cfg1`, `nc4_cfg2`): $c_m$ runs 20–90 s each; PG runs 2 min (rank 6, none), about 6 min (from rank 8; hit at 8, stopped while at 7). Laptop runs were limited by the free-memory floor (two kills at 9.9 GiB free, child RSS under 0.02 GiB).
- Design search (`nc4_design.py pool`, 16 processes): 10 minutes (`nc4_dcfg1`), 15 minutes (`nc4_dcfg2`).
- Not run: the dense $D^{11}_2$, $D^{12}_2$ runs of `nc4_cfg2` (stopped to free the cores for the design search); part (2) of the redirect (middle layers, cat states) was not attempted.

## Hand-back

NC4, redirected to tiles for the layer constants (small-$n$ $\chi(D^n_3)$ table dropped). Upper bounds only, every one an exact saved decomposition (two independent exact checkers). Ids S35120–S35124 used (S35125–S35149 free); cards in `cards-NC4/`.
- PROVED, exact (S35120) **$c^*_2\le\frac{19}{120}=0.1583$**, was $\frac3{16}$ (S0312): coordinates = 24 edges of $K_8-M$, blocks = 8 vertex stars (6-sets, pairwise $\le1$), $H$ = line graph (120 edges); 8 sieve pairs + a chain of 3 planes on the zero-sum junk = 19 terms. Also $c^*_2\le\frac16$ from $2K_6$ (5 terms, 30 edges).
- PROVED (S35121) products (S0310): $c^*_4\le(\frac{19}{120})^2=0.02507$ (was $\frac9{256}$), $c^*_5\le\frac{19}{1800}=0.01056$ (was $\frac1{64}$), $c^*_6\le(\frac{19}{120})^3=0.003969$ (was $\frac{27}{4096}$); new records for every $k\le10$ except $k=3$; atoms (S0334) win from $k=11$; decay exponent 1.6617 unchanged (product rate 1.3295). Noted: the hexad alone already gives $c^*_4\le\frac1{30}$, $c^*_5\le\frac1{80}$.
- PROVED (S35122) star tiles classified: junk rank $c_m=\chi(W_{m-1}+|1^{m-1}\rangle)=\frac{m-2}2$ ($m$ even), $\ge\frac{m-1}2$ ($m$ odd); best star ratios are exactly $\frac{19}{120}$ ($k=2$) and $\frac1{15}$ ($k=3$, the hexad).
- PROVED + search (S35123) PG(3,2) stars: junk rank in $[5,7]$, tile $\frac{37}{525}$; cannot beat $\frac1{15}$. Many junk relations did not help.
- PROVED (S35124) linked 3-flat cleaners (the $\frac{140}9$ route of line 69) force a zero-sum hexad of blocks at every link, hence are impossible for $k=2$; for $k=3$ annealing on five 4-regular graphs found no design (OPEN).
- $c^*_3\le\frac1{15}$ not improved. Part (2) of the redirect (middle layers, cat states) not attempted.
