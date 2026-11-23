# NC4 referee report

Referee of NC4 (`NC4-third-layer-upper.md`, records `nc4_records/`, scripts `nc4_*`, cards `cards-NC4/` S35120–S35124). I did not write any of it. My own checker is `numerics/nc4r_check.py` (shares no code with `nc4_*`); fix cards, if any, in `cards-NC4R/` (ids S35180–S35209).

Status: DONE. Verdicts at the end; Hand-back last.

## 1 S35120: $c^*_2\le\frac{19}{120}$

**Own verifier.** `numerics/nc4r_core.py` (exact Gaussian rationals; a stabilizer test written from the Dehaene–De Moor normal form: support an affine flat of size $2^d$, values $f(a_0)\,i^{h(y)}$ with $h=L\cdot y+2q(y)$, $q$ quadratic, checked at every $y$) and `numerics/nc4r_check.py`. Imports nothing from `nc4_*`. Runs (laptop, through `run_capped.py`):

- `nc4r_check.py tile`: rebuilds the tile from the card's description alone ($\Gamma=K_8-\{01,23,45,67\}$, stars, sieve pairs $\frac12\mathbf 1_P-\frac12 i^{|x|}\mathbf 1_P$, the three planes with the stated values). Output: 24 coordinates, stars of size 6, pairwise intersections in $\{0,1\}$, $|H|=120$; all 19 terms pass the stabilizer test (sixteen 5-flats, three 2-flats; each plane has 4 distinct points); the exact sum equals $\mathbf 1_H$ on the union of supports (251 points). Completeness of this sparse check: every term vanishes off its own support and $H$ lies in that union, so both sides vanish elsewhere. Second, independent of the sparse dictionary, the identity evaluated pointwise at **all $2^{24}$ points** in integer arithmetic ($2\times$ both sides, sieve terms from the formula $[x\subseteq B_v,\,|x|\text{ even}](1-\mathrm{Re}\,i^{|x|})$): 0 mismatches, 120 points of $H$. Time 0.6 s.
- `nc4r_check.py records`: my own expansion of the record `k2_K8minusM_chain.json` (19 terms) passes the stabilizer test term by term and sums to the 0/1 indicator of a 120-edge graph. Structure, recovered from the support alone: exactly eight 6-sets all of whose pairs are in $H$, edge-disjoint, covering $H$; every coordinate in two of them; root graph simple, 6-regular on 8 vertices, non-adjacent pairs a perfect matching. So the record's $H$ is $L(K_8-M)$, as stated. The other records also pass: `k2_two_K6` ($\frac16$, 30 edges, two disjoint $K_6$), `k3_hexad_S34761` ($\frac1{15}$), `c12_k2_c5` ($\frac{29}{180}$), `pg32_c8` ($\frac{37}{525}$; 15 blocks of size 7 meeting pairwise in one coordinate, every coordinate in 3 blocks, junk of $\mathbb F_2$-rank 11).
- `nc4r_check.py neg` (negative controls): a cubic phase, a 3-point support, a non-flat 4-set, unequal moduli and $i^{y_1y_2}$ are rejected by the stabilizer test; flipping one plane value or dropping a plane makes both the sparse and the full-cube check fail.

**$|H|$ and S0309.** $|H|=\sum_v\binom62=120$ and the $\binom{B_v}2$ are disjoint, since two distinct edges of a simple graph share at most one endpoint. S0309 gives $c^*_2=\inf_H\chi(\mathbf 1_H)/|E(H)|$ over all finite 2-uniform $H$ with no further condition, so the 120-edge graph with $\chi\le19$ gives $c^*_2\le\frac{19}{120}$. Normalisation: $c^*_2$ is per $\binom n2$, i.e. $\frac{19}{240}$ per $n^2$, as in S0312's "$\frac3{16}$, equivalently $c^*\le\frac3{32}$". The Statement's side claim $\frac16$ from $2K_6$ is also verified.

**Novelty.** The tile is new to the ledger: no card contains $\frac{19}{120}$, $\frac{19}{240}$ or $K_{2,2,2,2}$ (search of `ledger/` with `nc4r_find.py`). It is not new to the project. Round 21 (September 2026, files outside this repository) recorded exactly this tile, $L(K_{2,2,2,2})$ with 120 edges and 19 terms (8 $K_6$ sieve pairs plus a rank-3 junk cleaner), stated as $c^*\le\frac{19}{240}$ per $n^2$. Note that $K_{2,2,2,2}=K_8-M$. Round 21 also had two $K_6$ sieves, $\frac1{12}$ per $n^2$, which is the $\frac16$ here. The round-21 value is also quoted inside this repository, though never as a ledger card: `attacks/round48-ideas/18-fidelity-rank.md` line 103, `attacks/round51-restriction/02-layer2-test.md` lines 15 and 18, `05-symmetric-class.md` line 145, `596-ratio.md` line 57, `cards-95/S10792.md`. The card's "improving $\frac3{16}$" is right only as a statement about ledger records. Text fixes applied to S35120 (Description, History; Statement untouched), see Section 5.

**Verdict on S35120: Correct with fixes** (novelty text only; the mathematics and the record check out).

## 2 S35121: products

**Direction and normalisation.** S0309: $c^*_k=\inf_H\chi(\mathbf 1_H)/|E(H)|$, normalised by $\binom nk$. For the join $H_1*H_2$ on disjoint vertex sets $|E|=|E_1||E_2|$ and $\chi\le\chi_1\chi_2$, so tile ratios multiply and $c^*_{k_1+k_2}\le c^*_{k_1}c^*_{k_2}$ (S0310), in the same normalisation. The inequality is used in the right direction.

**Numbers.** `numerics/nc4r_products.py` (exact `Fraction`s, own code) runs $\mathrm{best}(k)=\min(\text{tile},\text{atom},\min_{a+b=k}\mathrm{best}(a)\mathrm{best}(b))$. With $c^*_1=\frac12$, $c^*_2\le\frac{19}{120}$, $c^*_3\le\frac1{15}$ it returns exactly the Statement's values: $\frac{361}{14400}$, $\frac{19}{1800}$, $\frac{6859}{1728000}$, $\frac{361}{216000}$, $\frac{130321}{207360000}=(\frac{19}{120})^4$, $\frac{6859}{25920000}=(\frac{19}{120})^3\frac1{15}$, $\frac{2476099}{24883200000}=(\frac{19}{120})^5$ for $k=4,\dots,10$. No other split does better. The side remarks $c^*_4\le\frac1{30}$ and $c^*_5\le\frac1{80}$ from the hexad are right. So is the threshold arithmetic: $2^{-2\vartheta}=0.0999$, $2^{-3\vartheta}=0.0316$, product rate $\frac12\log_2\frac{120}{19}=1.32948$.

**Comparison with S0334: a fix.** NC4 (`nc4_consequences.py`, Section 3 table, S35121 Description) uses the real formula $4\cdot3^{(s-3)/4}$ of S0334's statement as the atom. The integer spanning bounds behind it are smaller off $s\equiv3$ (4). These are $S(1..6)=2,3,4,5,6,8$ (S0333), $S(7..14)\le12,15,18,24,36,45,54,81$ (S0332) and $S(n+4)\le3S(n)$, as tabulated in S0362. They give $S(4a+1)\le2\cdot3^a$, $S(4a+2)\le8\cdot3^{a-1}$ and $S(4a)\le5\cdot3^{a-1}$. S0312's Description (Note 6g) already uses the $s\equiv1$ (4) atoms. The corrected pre-NC4 values (S0312 tiles with integer atoms, then with the hexad added):

| $k$ | S0312 + real atom (NC4 col. 1) | S0312 + integer atom | + hexad S34761 | NC4 |
|---|---|---|---|---|
| 7 | $\frac3{1024}=0.0029297$ (product) | $0.0028024$ (atom $s=29$) | $\frac1{450}=0.0022222$ | $0.0016713$ |
| 8 | $0.0010913$ (atom) | $0.00094511$ (atom $s=33$) | $\frac1{1200}=0.00083333$ | $0.00062848$ |
| 9 | $0.00036539$ | $0.00031644$ (atom $s=37$) | $\frac1{3375}=0.00029630$ | $0.00026462$ |
| 10 | $0.00012164$ | $0.00010534$ (atom $s=41$) | $0.00010534$ | $0.000099509$ |
| 11 | $4.0303\cdot10^{-5}$ | $3.4904\cdot10^{-5}$ (atom $s=45$) | same | same (atom) |

No conclusion changes. The NC4 products beat every earlier bound exactly at $k\in\{2,4,5,\dots,10\}$. From $k=11$ to $24$ (the range computed) the best bound does not use $\frac{19}{120}$. The best known decay floor stays $\vartheta=1.66166\ldots$: every new bound has rate $\le1.3295$ at its own $k$, and the rate is a supremum over $k$ (S0313). Fixes, text only: in NC4 Section 3 and the S35121 Description, take the atom from the integer bounds and replace the first two columns at $k\ge7$ as above. Also say that the previous record at $k=4,\dots,9$ was a product with the hexad ($\frac1{30},\frac1{80},\frac1{225},\frac1{450},\frac1{1200},\frac1{3375}$), not S0312 or an atom. The claim "beats the S0334 bound for $7\le k\le10$" is true for both atom forms.

**Verdict on S35121: Correct with fixes** (Statement verified exactly; comparison text as above).

## 3 S35122: star tiles

**Reduction to $c_m$: Correct.** Let $\Gamma$ be connected, with $\iota:\mathbb F_2^{V}\to\mathbb F_2^{E}$, $e_v\mapsto j_v$ (the coboundary). Then $\sum_{v\in S}j_v=\mathbf 1_{\delta(S)}$, so $\ker\iota=\{0,\mathbf 1\}$ and the image is the cut space, of dimension $m-1$. In the basis $j_1,\dots,j_{m-1}$ the junk is $\{e_1,\dots,e_{m-1},\mathbf 1^{m-1}\}$. The rank inside the span equals the ambient rank: restricting to a linear subspace keeps a stabilizer state a stabilizer state (or 0), and an injective linear map pushes stabilizer states forward. Mod 4, $a\oplus b=a+b-2ab$, so the $\mathbb Z_4$-linear-plus-twice-quadratic phase form is stable under $\mathbb F_2$-affine reparametrisation. The card should say "loopless" (implicit in "edges" and "two stars per edge").

**Even $m$: Correct.** Restricting to $x_1=0$ leaves $W_{m-2}$, so $c_m\ge\frac{m-2}2$. The chain uses $3+2(p-2)+3=m$ points with $p=\frac{m-2}2$ planes. Every point set in a plane differs by a cut $\delta(S)$ with $\emptyset\ne S\ne V$, so the four points are distinct; the values are $\pm1$ and the links cancel. Checked for $m=8$ by my own exact verifier (Section 1). For $m=12$ the record `c12_k2_c5` uses 5 planes, as predicted.

**Odd $m$: true but not sharp. Exactly $c_m=\frac{m+1}2$.** For odd $m$ the only linear relation $\sum_vj_v=0$ has odd size, so $J$ is *affinely* independent. Lemma (fix card **S35180**): $N$ affinely independent points with unit coefficients have rank exactly $\lceil N/2\rceil$. Proof: the points $(p,1)\in\mathbb F_2^{n+1}$ are linearly independent. Tensoring with $|1\rangle$ and restricting to $x_{n+1}=1$ preserve rank. An invertible linear map, a CNOT circuit, sends them to $e_1,\dots,e_N$. So the rank is $\chi(W_N)=\lceil N/2\rceil$ (S0030), and pairing gives the upper bound. Hence $c_m=\lceil m/2\rceil=\frac{m+1}2$ for odd $m$, which matches the search ($c_7\le4$, $c_9\le5$, $c_{11}\le6$, logs `nc4_cfg1.log`: best 4, 5, 6). The general bound behind it: $\chi(\mathbf 1_J)\ge\lceil|R|/2\rceil$ whenever $R=J\cap\{\varphi=\beta\}$ is affinely independent. `numerics/nc4r_pg.py` runs this over all $(\varphi,\beta)$ and finds 4 ($K_7$), 3 ($K_8-M$), 5 ($K_9-C_9$), 6 ($2K_7$).

**Ratios: Correct for connected $\Gamma$.** $k=2$: $|H_\Gamma|=15m$ and $\frac{2m+c_m}{15m}=\frac16-\frac1{15m}$ for even $m$, increasing in $m$. At $m=8$ it is $\frac{19}{120}$, and $K_8-M$ is the only 6-regular simple graph on 8 vertices. Odd $m\ge7$ gives at least $\frac{5m+1}{30m}\ge\frac6{35}$ with the exact $c_m$. $k=3$: $7m$ even and multiplicity $\le2$ force even $m\ge6$, and the ratio is $\frac1{14}-\frac1{35m}$, least at $m=6$, which is $\frac1{15}$.

**Disconnected $\Gamma$: a gap in the Description, not in the Statement.** The Statement assumes connected $\Gamma$. The Description ("within star tiles neither record can be improved") and NC4 Section 2.2 ("star tiles are classified") drop the word. A disconnected $\Gamma$ is still a star tile, and its junk can be cleaned jointly across components. Its rank is not the sum of the $c_{m_i}$: a chain on two odd components gives $c(2K_7)=6<c_7+c_7=8$. Let $\Gamma$ have $e$ even and $o$ odd components and $M$ vertices. Restrict to a hyperplane that removes two junk points from each even component and from all but one odd component. The rest is affinely independent, so by S35180 $c(\Gamma)\ge\lceil\frac{M-2b}2\rceil$ with $b=e+\max(o-1,0)$. Then the ratio is $\ge\frac16-\frac b{15M}\ge\frac{19}{120}$ as soon as $b\le M/8$. That holds if $o\le8$, since $M\ge8e+7o$. For $k=3$ every component has even order, so the class is fully settled. For $k=2$ with $o\ge9$ odd components, e.g. $10K_7$ (lower bound 26, pair chains give 30; it beats $\frac{19}{120}$ iff the junk rank is $\le26$, i.e. equals the lower bound, giving $\frac{166}{1050}$), the bound allows ratios down to $\frac{11}{70}$ as $o\to\infty$, so beating $\frac{19}{120}$ is not excluded. OPEN, recorded in fix card **S35181**. No construction below 3 junk terms per $K_7$ is known.

**Verdict on S35122: Correct with fixes.** The Statement is true as written. Fixes: (a) "loopless"; (b) the odd-$m$ bound is not sharp, the exact value is $\frac{m+1}2$ (S35181); (c) in the Description, "connected star tiles", with the disconnected case as in S35181.

## 4 S35123, S35124

### S35123 (PG(3,2) stars)

Recomputed from scratch by `numerics/nc4r_pg.py`. PG(3,2) is built as $\mathbb F_2^4\setminus0$ with lines $\{a,b,a+b\}$.
- The 35 lines and 15 stars check out: stars are 7-sets meeting pairwise in exactly 1, and $|H|=15\binom73=525$. The junk span has dimension 11. The nonzero relations are exactly 15, all of weight 8, and equal the 15 hyperplane complements (simplex code). The Hamming-code description is right: the rows of $A$ are the 11 vectors of weight $\ge2$ in $\mathbb F_2^4$, one of them $1111$.
- Lower bound 5: restricting to $x_t=0$ kills $e_t,a_1,\dots,a_4$ and leaves $W_{10}$. Correct. The exhaustive affine version over all $(\varphi,\beta)$ (S35180) also gives exactly 5, so this route has no slack left.
- Upper bound 7: in the record `pg32_c8.json` the last 7 terms (all planes) sum exactly to $-\mathbf 1_J$ (15 points of weight 7, value $-1$), and the whole record sums to $\mathbf 1_H$ with $|H|=525$ (Section 1). So $5\le\chi(\mathbf 1_J)\le7$ and 37 terms. Correct.
- PG(3,2) minus a Desarguesian spread: the spread (via $\mathrm{GF}(16)$, $\omega=\alpha^5$) gives 5 lines partitioning the points. The 30 remaining lines give 15 blocks of size 6 meeting in $\le1$, $|H|=225$, and the same 15 relations. Rank 5 would give $\frac7{45}$, as stated. Correct.
- PG(3,2) minus a point (not in the Statement): 14 blocks of size 6, $|H|=210$, junk span 10, 15 relations of weights 7 and 8, restriction lower bound 5. This family would beat $\frac{19}{120}$ only at junk rank exactly 5 ($\frac{33}{210}=\frac{11}{70}$). NC4 searched rank 6 for 2 minutes; it is OPEN, not excluded. Worth a line in the Description.
- Search claims (no rank-6 hit in 120 s, rank-8 hit, stopped during rank 7) match `logs/nc4_cfg1.log` and `nc4_cfg2.log`. They are evidence only, and labelled as such.

**Verdict on S35123: Correct** (optional Description line on the minus-a-point family).

### S35124 (linked 3-flat cleaners)

- Identity. At $t$ with edges $e_1,\dots,e_4$, $\mathbf 1_{B_{t,e}}=\Sigma_t+\lambda_e$. So $\sum_{e\ni t,e\ne ts}\mathbf 1_{B_{t,e}}=3\Sigma_t+(\Sigma_t+\lambda_{ts})=\lambda_{ts}$, and the same holds at $s$. The six vectors sum to 0. Correct, and the formalisation matches line 69 Section 1.5 item 4 and its referee (`73-referee-69.md` item 4).
- $k=2$ count. The scheme requires all blocks to be 6-sets meeting pairwise in $\le1$, so the six blocks are distinct. A zero sum makes every $r_c$ even, so $\binom{r_c}2\ge r_c/2$ on the support: $\sum\binom{r_c}2\ge18>15\ge\sum_{a<b}|B_a\cap B_b|$. Correct. The NC4 add-on "the same count kills any $k=2$ scheme with a link that is a 3-sum in two cleaners" is also right: a coincidence among the six reduces it to a zero 4-sum, where $12>6$ by the same count.
- The NC4 necessary fact "$\ge16$ coordinates of $F$-degree 2 or 3 per vertex" ($k=3$) re-derived. With $n_d$ the count of $F$-degree $d$: $3n_1+2n_2+n_3+4n_4=28$ and $3n_1+n_2+6n_4\le12$ give $n_2+n_3\ge16+2n_4$. Correct.
- The $k=3$ design search is non-exhaustive and claims nothing (OPEN). Unchecked, as it asserts no result.

**Verdict on S35124: Correct.**

## 5 Edits made, files written

- Card text (Description and History only; no Statement touched): S35120 (novelty: round 21 had the tile), S35121 (previous records, integer atoms), S35122 ("connected", "loopless", pointers to S35180/S35181), S35123 (one line on PG(3,2) minus a point), S35124 (History only). The `referees:` fields are left for the coordinator.
- Fix cards in `cards-NC4R/`: **S35180** (lemma: $N$ affinely independent points have rank $\lceil N/2\rceil$; restriction bound), **S35181** (star-tile junk: exact $\frac{m+1}2$ for odd connected $m$; disconnected bound; open case $o\ge9$). Neither supersedes anything: S35122's Statement is true. Ids S35182–S35209 unused.
- Not edited (prover's file), fixes listed for the coordinator: `NC4-third-layer-upper.md` Status line and Section 2.1 (novelty as in S35120); Section 2.2 heading "classified" → "connected star tiles classified", odd $m$ exact; Section 3 table, first two columns at $k\ge7$ (integer atoms, Section 2 above); `nc4_consequences.py` uses the real atom formula.
- Scripts (mine, none shares code with `nc4_*`): `numerics/nc4r_core.py`, `nc4r_check.py` (`tile`, `records`, `neg`), `nc4r_products.py`, `nc4r_pg.py`; helpers `nc4r_ls.py`, `nc4r_find.py` (read-only listing and search). All runs on the laptop through `scripts/run_capped.py --gib 2 --floor 10`, each under 2 s of compute except the full-cube check (0.6 s); peak RSS 0.14 GiB.

## Verdicts

| item | verdict |
|---|---|
| S35120 $c^*_2\le\frac{19}{120}$ (and $\frac16$) | **Correct with fixes** (novelty text; identity verified independently, sparse and on all $2^{24}$ points; $|H|=120$; S0309 applies) |
| S35121 products | **Correct with fixes** (all values exact and right; comparison column and previous-record text) |
| S35122 star tiles | **Correct with fixes** (Statement true; odd $m$ exactly $\frac{m+1}2$; "connected"; disconnected case S35181, open for $\ge9$ odd components) |
| S35123 PG(3,2) | **Correct** |
| S35124 linked cleaners | **Correct** (the $k=3$ search: Unchecked, claims nothing) |

Status: DONE.

## Hand-back

NC4 referee (`numerics/NC4-referee.md`). Own exact checker shares no code with `nc4_*` (`nc4r_core.py`, `nc4r_check.py`, `nc4r_products.py`, `nc4r_pg.py`; negative controls pass).
- S35120 **Correct with fixes.** Rebuilt from the description. All 19 terms pass a Dehaene–De Moor stabilizer test, and the identity is exact on the union of supports (complete) and pointwise on all $2^{24}$ points. $|H|=120$; the record's $H$ is recovered as $L(K_8-M)$; S0309 applies directly. Novelty fixed in the Description and History: new to the ledger, not to the project. Round 21 had $L(K_{2,2,2,2})$, 19 terms, $\frac{19}{240}$ per $n^2$, and it is quoted uncarded in rounds 48 and 51.
- S35121 **Correct with fixes.** S0310's direction and normalisation are right; all seven values are exact. The comparison used the real atom $4\cdot3^{(s-3)/4}$; the integer spanning bounds (S0362) are smaller (e.g. $k=7$: $0.0028024$; $k=10$: $1.0534\cdot10^{-4}$). The previous records at $k=4..9$ were hexad products. Conclusions unchanged: records exactly at $k\in\{2,4..10\}$, atoms from 11, decay floor $\vartheta$ unchanged.
- S35122 **Correct with fixes.** True as stated. Odd $m$: the junk is affinely independent, so $c_m=\frac{m+1}2$ exactly (new lemma S35180). The Description now says "connected star tiles" (and "loopless"). For disconnected $\Gamma$ junk is cleaned jointly ($c(2K_7)=6$). S35181 settles $k=3$ and $k=2$ with $\le8$ odd components. OPEN for $\ge9$ odd components: $10K_7$ beats $\frac{19}{120}$ iff its junk rank is 26.
- S35123 **Correct.** Simplex-code relations, spread, lower bound 5 and the record's 7 cleaners all recomputed. PG(3,2) minus a point also has lower bound 5; rank 5 would give $\frac{11}{70}$, and only rank 6 was searched (OPEN).
- S35124 **Correct.** The hexad identity and the $k=2$ count ($18>15$) are right. The $k=3$ search is unchecked and claims nothing.
- Edits: Descriptions and History of S35120–S35124 (no Statement touched). Fix cards `cards-NC4R/` S35180, S35181 (S35182–S35209 free). The NC4 main file is not edited; its fixes are listed in Section 5.
