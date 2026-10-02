# 01: capture experiment on $\Lambda_3$, $\Lambda_5$

**Status:** DONE 2026-09-27. Measured $a=1.00$ at $k=3$ ($n\le28$); no coherent capture on the layer ($R_M\le32/30$, mod-4 pair). The power test confirms the search finds $M^2$ where it exists. Side results: rigid triple §3 ($\beta_\mu=0.468$); $V_4$ not rigid, but a rigid 4-set with $\beta_\mu=0.5365$ (§3b). See Hand-back.

All numbers here are **heuristic lower bounds** on $\mathrm{cap}_M$ (a search finds good sets, it does not prove optimality). Evidence for amplification is therefore one-sided: a large found capture is a certificate (sets are saved and can be re-verified), a small one is only suggestive.

## 1. Code: `capsa.cpp`
- States $s=2^{-d/2}i^{l(x)}(-1)^{q(x)}\mathbf 1_A$, $A=x_0+\mathrm{span}(G)$, phases stored at the $x$-level: $l(x)=\lvert x\wedge L_0\rvert+2\lvert x\wedge L_1\rvert$, $q(x)=\sum_{j<l}Q_{jl}x_jx_l$. Every stabilizer state has this form (any quadratic form on $A$ extends to $\F_2^n$, and $i^{(f\cdot x \bmod 2)}=i^{\lvert f\wedge x\rvert}(-1)^{e_2(f\wedge x)}$).
- Fresh candidates: products of 1-3 parity blocks (parity subcube = one block), with random restrictions to subflats; flats through layer points; random flats. Phases: zero, symmetric Clifford ($i^{c\lvert x\rvert}(-1)^{b\,e_2(x)}$ on the active coordinates), or random sparse.
- Mutations: flip $Q_{jl}$, change $l_j$, restrict to a hyperplane-coset of $A$, extend by $e_j$ or $e_i+e_j$, shift $x_0$, tweak a generator, toggle a symmetric phase.
- Objective $\lVert P_S\psi\rVert^2$ by Gram–Schmidt (dense, dimension $2^n$). Exchange step: for fixed others with orthonormal basis $B$ and residual $r$, a candidate $c$ gains $\lvert\langle c,r\rangle\rvert^2/(1-\sum_b\lvert\langle b,c\rangle\rvert^2)$, evaluated sparsely on $\mathrm{supp}\,c$.
- Per $M$: all threads run iterated local search (exchange descent over a pool of 1500 refreshed candidates plus 150 mutation chains of the current member, then 1-3-term perturbations), seeded from the best $(M-1)$-set plus a greedy addition (one third of threads from scratch).
- Phase-only mode (`fixm = n`): every state has the same support $A=\{\lvert x\rvert\equiv k \bmod 2\}$ and only phases vary. This is the single-support (Kerdock-type) cluster test.

## 2. Validation (local, seconds)
- $D^6_3$: $\mathrm{cap}_1=0.625=F$ (parity subcube, $\rho=12.5$), $\mathrm{cap}_2=1$. Matches $\chi(D^6_3)=2$.
- $D^7_3$: $\mathrm{cap}_1=0.546875=F$, $\mathrm{cap}_2=0.97222$, $\mathrm{cap}_3=1$. Matches $\chi(D^7_3)=3$.
- The $M=2$ optimum at $n=7$ is the parity subcube with phases $1$ and $(-1)^{e_2(x)}$ (Gram overlap $1/8$): the "mod-4 pair", whose span contains $\mathbf 1_{\lvert x\rvert\equiv k \bmod 4}$.
- Route 02 sanity check (on the box, batch 1): at $n=10$, $k=3$ the search returns $\mathrm{cap}_1=0.234375$, i.e. $\rho(\Lambda_3)=28.125$ at $n=10$ (no flat beats the 10-set parity subcube in the search), and $\mathrm{cap}_2=0.5=60/\binom{10}3$, so $\mathrm{cap}_2/F=32/15$. Both agree with 02.

## 3. Request from route 05: the rigid 3-dimensional subspace and $\lambda_{\min}(M_V)$
Code `rigid3.cpp`, log `rigid3.log` (run on the box). All 1080 three-qubit stabilizer states; all triples whose three overlaps have modulus $2^{-3/2}$ and whose Gram matrix has $\lambda_{\min}(G)=(3-\sqrt3)/4=0.3169873$. The Gram matrix is Clifford-invariant, so every presentation of the paper's rigid $V$ in the 3-qubit dictionary is among them.
- There are 5,160,960 such (unordered) triples, and **every one spans a rigid subspace** (exactly 3 stabilizer rays in the span, checked against all 1080).
- $M_S=D^{-1}GD^{-1}$, $D=\mathrm{diag}(2^{-d_l/2})$, as in 05 §3.2. The value of $\lambda_{\min}(M_S)$ depends only on the dimension pattern:

| dims $(d_1,d_2,d_3)$ | triples | $\lambda_{\min}(M)$ |
|---|---|---|
| (0,3,3) | 114688 | 0.598107 |
| (1,2,2) | 344064 | 0.913870 |
| (1,2,3) | 917504 | 1.000000 |
| (1,3,3) | 344064 | 1.101021 |
| (2,2,2) | 229376 | 1.267949 $=4\cdot0.31699$ |
| (2,2,3) | 1376256 | 1.487024 |
| (2,3,3) | 1376256 | 1.827740 |
| (3,3,3) | 458752 | 2.535898 $=8\cdot0.31699$ |

- **Answer to 05:** the same $V$ has presentations with a common dimension $d\ge2$, namely (2,2,2) and (3,3,3), where $\lambda_{\min}(M)>1$. But $\mu^+$ is a max over bases of the *given* span, and the span is rigid, so the adversary picks the presentation (a Clifford image of $V$). The worst presentation is (0,3,3): $s_1=\delta_{001}$, and $s_2,s_3$ full-support with phases $i^{(0,1,0,1,0,1,0,1)}$ and $i^{(0,3,1,0,0,1,1,2)}$ on $x=0,\dots,7$. There $\lambda_{\min}(M_V)=0.598107$, so this $V$ gives the tower exponent $\beta_\mu=\log_3(1/0.598107)=0.4679$.
- **Consequence (Proved, given the enumeration):** the rigid 3-dimensional tower no longer excludes the $\mu$ route at $k=3$ ($0.468<1/2$) or at $k=4$ ($<1$). The binding known obstruction for $\mu$ is then the larger of $0.2177$ ($V_\ast$) and $0.4679$; the minimum over presentations on more than 3 qubits was not searched. Pairwise overlap $2^{-3/2}$ forces $d_i+d_j\ge3$ for every pair, so (0,3,3) and (1,2,2) are the only minimal patterns, and larger dimensions only up-weight $M$. So I expect 0.598 to be the minimum over all presentations (**Conjecture**).
### 3b. Request from route 18: $V_4$ and rigid 4-dimensional subspaces (`rigid4.cpp`, `rigid4.log`)
$V_4=\mathrm{span}(\delta_0,\mathbf 1,i^{\lvert x\rvert},i^{\varphi})$ with $\varphi=2x_1+2x_2+x_3+2x_1x_2+2x_1x_3$, on 3 qubits ($x_1,x_2,x_3$ = bits 0,1,2 of $x$).
- **(a) $V_4$ is NOT rigid (Refuted: Conj 3.10').** It has dimension 4 and contains **5** stabilizer rays: the four given ones plus a fifth full-support state, with phases $i^{(0,1,1,0,2,3,1,0)}$ on $x=0,\dots,7$.
- **(b)** All 5 four-element subsets are bases. Each has $\lambda_{\min}(G)=0.174660$, which equals the annealed $\Lambda^+(4)$ upper value of round 7. Their $\lambda_{\min}(M)$ values:
  - the given basis, dims (0,3,3,3): $0.380301$ (consistent with 18's "$\le0.3845$");
  - the other bases containing $\delta_0$: $0.380301$, $0.460330$, $0.460330$;
  - the basis without $\delta_0$, dims (3,3,3,3): $\lambda_{\min}(M)=1.397280$.

  So $\max_S\lambda_{\min}(M_S)=1.397>1$ and $V_4$ gives no obstruction to the $\mu$ route: straightening to the all-cube basis removes it.
- **(c)** Exhaustive over all rigid $V=\mathrm{span}(\delta_0,s,t,u)$ on 3 qubits (all triples of the other 1079 states, rigidity checked against all 1080):
  - $\min\lambda_{\min}(M_V)=0.475311$, attained with dims (0,3,3,3): $\delta_0$, $\mathbf 1$, $i^{(0,0,0,2,0,2,2,2)}$, $i^{(0,2,2,0,1,3,3,1)}$;
  - tower exponent $\beta_\mu\ge\log_4(1/0.475311)=0.5365$.
  - **This is $>1/2$.** If Prop 3.4 of 05 (tower of a rigid $V$) applies as stated, this rigid 4-dimensional subspace excludes the universal $\mu$ route at $k=3$ (needs $\beta_\mu<1/2$) by a margin of 7%. $k=5$ needs $<3/2$ and is unaffected.
  - Not searched: rigid 4-sets without a point mass, dimensions 5-6, and more than 3 qubits. So $0.5365$ is a lower bound on the obstruction exponent from this family.
- $k=5$ capture-optimal families: at $n\le14$ every term has affine dimension $\le13$, so none exceeds 18, trivially. See §5 for the dimensions actually used.

## 4. Dense search, small $n$ (batch 1; `log_sets_*.txt`, `sets_*.txt`, analysis `ana.py` -> `ana_sets_*.txt`)
$R_M:=\mathrm{cap}_M/(MF)$, with $F=\mathrm{cap}_1$ found by the search (always equal to the parity-subcube value, so $\rho$ is confirmed at every $n$ run).

**$k=3$, finished runs** ($\chi$ upper bounds are exact decompositions found by the search):

| $n$ | $F$ | $1/F$ | $R_2$ | $R_3$ | $R_4$ | $R_5$ | $R_6$ | $\mathrm{cap}=1$ at $M=$ |
|---|---|---|---|---|---|---|---|---|
| 6 | 0.625 | 1.6 | 0.80 (cap 1) | | | | | 2 ($=\chi$) |
| 7 | 0.547 | 1.8 | 0.889 | 0.61 (cap 1) | | | | 3 ($=\chi$) |
| 8 | 0.4375 | 2.3 | 1.000 | 0.691 | 0.538 | 0.446 | 0.381 (cap 1) | 6 |
| 9 | 0.328 | 3.0 | 1.067 | 0.771 | 0.627 | 0.535 | 0.467 | not by 8 (0.956) |
| 10 | 0.234 | 4.3 | 1.067 | 0.856 | 0.751 | 0.665 | 0.615 | 10 |

- In every run $R_M\le32/30=1.0667$, attained exactly by the mod-4 sieve pair ($R_2=2\cdot2^{m-2}/\lvert\{x\in\F_2^m:\lvert x\rvert\equiv k \bmod 4\}\rvert$ at the optimal $m$), and $R_M$ decreases from $M=2$ on.
- Structure at $n=8,9,10$: one overlap component, all terms inside the odd-weight cube ($\text{hull dim}=n-1$), no private points. The first two terms are the mod-4 pair on the full cube. The rest are further phases on the full cube plus low-dimensional "junk cleaners" (e.g. at $n=10$, $M=10$: four $d=9$ phases, two $d=7$ subflats, four $d=3$ flats meeting the layer in 1-3 points), which kill the weight-7 and weight-9 junk. So at these $n$ the whole game is sieve + junk cleaning inside one flat. There is no room for asymptotics here: $1/F\le4.3$.

**Phase-only single-support clusters** (support fixed to the odd cube of $[n]$, $k=3$, $n=10$): $\mathrm{cap}_M/(M F_{\text{cube}})$ also never exceeds $32/30$, and reaches $\mathrm{cap}=1$ at $M=12$ (vs 10 unrestricted).

**$k=3$, $n=11..14$ (dense):** $R_2=32/30$ at every $n$, then $R_M$ decreases monotonically: at $n=14$, $R_M=1.07,1.00,1.01,0.97,0.96,0.89,0.84,0.79,0.77$ for $M=2..10$ ($1/F=12.9$). $\mathrm{cap}=1$ reached at $M=13$ ($n=11$) and $M=18$ ($n=12$), giving $\chi(D^{11}_3)\le13$ and $\chi(D^{12}_3)\le18$ (exact decompositions, saved).

**$k=5$, $n=10,11$:** $R_2=0.941$, $0.970$ (mod-4 pair, $\lvert x\rvert\in\{5,9\}$ resp. $\{1,5,9\}$), then $R_M$ collapses (0.63, 0.49, 0.40, ...). $\mathrm{cap}$ reaches 0.988 at $M=6$ ($n=10$) and 0.941 at $M=8$ ($n=11$), with one component, $\lambda_{\min}(G)\approx0.75$. $1/F\le2.2$ here, so $k=5$ at $n\le14$ says almost nothing about asymptotics.

**$k=5$, $n=12,13,14$ (dense):** $R_2=1.000$, $1.016$, $1.016$ (mod-4 pair on the full cube; $F=0.387,0.314,0.244$), then $R_M$ drops at once: $R_3\approx0.68$-$0.75$, and $\mathrm{cap}_M$ grows by only $\approx0.02$-$0.05$ per extra term (junk cleaning). The phase-only runs are almost identical to the free runs. Best: $\mathrm{cap}_{10}=0.906$ ($n=12$), $\mathrm{cap}_{12}=0.921$ ($n=13$), $\mathrm{cap}_{15}=0.939$ ($n=14$). Every term has $d\le13$.

## 5. Sparse search at large $n$: the regime $M\ll1/F$ (`capsp.cpp`)
The dense runs cannot see asymptotics: at $n\le14$, $1/F\le13$. `capsp` never stores a $2^n$ vector. The target is evaluated by weight, the current states live on the union of their supports (hash-indexed), and everything goes through the Gram matrix: $\mathrm{cap}=b^\ast G^{-1}b$. The exchange gain is $\lvert\langle c,\psi\rangle-\sum_j\overline{g_j}w_j\rvert^2/(1-\lVert L^{-1}g\rVert^2)$, with $g_j=\langle s_j,c\rangle$, $G_O=LL^\ast$, $w=G_O^{-1}b_O$. Terms have $d\le11$ (the optimal single term at $k=3$ has $d=9$). Cross-checked against the dense code at $n=10$ (identical $\mathrm{cap}_1..\mathrm{cap}_4$).

$k=3$, $R_M=\mathrm{cap}_M/(MF)$, 90 s per $M$ on 12-16 threads:

| $M$ | $n=16$ ($1/F=19.9$) | $n=20$ (40.5) | $n=24$ (72.0) | $n=28$ (116.5) |
|---|---|---|---|---|
| 2 | 1.067 | 1.067 | 1.067 | 1.067 |
| 4 | 1.050 | 1.067 | 1.067 | 1.067 |
| 6 | 1.000 | 1.049 | 1.067 | 1.067 |
| 8 | 0.950 | 1.041 | 1.058 | 1.067 |
| 10 | 0.894 | 1.006 | 1.053 | 1.063 |
| 12 | 0.828 | 0.983 | 1.030 | 1.058 |
| 16 | 0.732 | 0.925 | 1.011 | 1.042 |
| 20 | 0.653 | 0.872 | 0.986 | 1.025 |

- **No superlinear capture.** $R_M\le32/30$ in every run, at every $n$ and $M$. At $n=28$, $\mathrm{cap}_{20}=0.176$ is far from saturation and $R_{20}=1.025$. The deviation from $R\equiv32/30$ is the cost of packing: only two disjoint 10-sets fit in $[28]$.
- The local slope $\log(\mathrm{cap}_M/F)/\log M$ is $1.00$-$1.05$ for all $M\le20$ at $n=24,28$. Saturation bends it below 1 once $\mathrm{cap}_M\gtrsim0.3$.
- Continued to $M=40$: at $n=28$, $R_{30}=0.984$ and $R_{40}=0.946$ ($\mathrm{cap}_{40}=0.325$); at $n=24$, $R_{40}=0.837$; at $n=20$, $R_{40}=0.663$ ($\mathrm{cap}_{40}=0.654$). The slow decay of $R$ is packing loss plus saturation.
- **Structure of the best sets** (`ana_sp.py` -> `ana_sp_k3_n*.txt`). They are packings of mod-4 pairs: $M/2$ pairs of phases ($1$ and $i^{\lvert x\rvert}$ or $(-1)^{e_2}$ type) on parity subcubes of 9-sets ($d=8$, $a_l=84$) or 10-sets ($d=9$, $a_l=120$), with one lone subcube when $M$ is odd.
  - At $n=28$, $M=40$: 20 distinct supports on overlapping 9/10-sets covering all 28 coordinates, $\max d=9$. There is one overlap component (the supports share coordinates), but it is nearly orthogonal, with $\lambda_{\min}(G)=0.88$.
  - $\mathrm{cap}\approx1.07\sum_l\lvert\langle s_l,\psi\rangle\rvert^2$ at small $M$, and $\mathrm{cap}<\sum_l$ fid once $M\gtrsim25$.
  - Private fractions: 0 for paired terms (the pair shares a support) and $\approx1/M$ on average. No hull drifting: every component is a union of subcubes of coordinate sets.
  - Route 02's "drifting covers" were not produced by the search.
- **Robustness to high-dimensional terms** (`run4.sh`, $d\le15$, pool 600): $n=24$, $R_{14}=1.023$ (vs $1.019$ with $d\le11$); $n=20$, $R_{14}=0.956$ (same as $d\le11$). Allowing terms up to $d=15$ changes nothing.

### 5b. Exponent estimate from $M_{1/2}(n)=\min\{M:\mathrm{cap}_M\ge1/2\}$, $k=3$
| $n$ | 10 | 11 | 12 | 13 | 14 | 16 | 20 |
|---|---|---|---|---|---|---|---|
| $1/F$ | 4.27 | 5.87 | 7.82 | 10.17 | 12.94 | 19.9 | 40.5 |
| $M_{1/2}$ | 2 | 4 | 5 | 6 | 8 | 13 | 26 |

- Log-log slope of $M_{1/2}$ against $1/F$, from $n=12$ to $n=20$: $\ln(26/5)/\ln(40.5/7.82)=1.00$.
- So $M_{1/2}\approx0.65/F$, i.e. $a=1.00$ (with $M_{1/2}\propto F^{-1/a}$). Equivalently $\chi_{1/\sqrt2}(D^n_3)\gtrsim0.65\binom n3/28.1$ in the searched class, the $n^3$ of Conjecture H.
- Fitting $\mathrm{cap}_M\approx CM^aF$ over the unsaturated window ($\mathrm{cap}\le0.3$, $n=24,28$, $M\le40$) gives $a=0.98$-$1.03$.
- $k=5$: no asymptotic window at all ($1/F\le4.1$ at $n\le14$). The only $k=5$ data point with content is that $R_M\le1.016$ everywhere, again attained by the mod-4 pair.

## 6. Power test: the search does find quadratic amplification when it exists
Is $R\le32/30$ a real phenomenon, or a search that cannot find coherent clusters? To check, I ran the same dense code on a target where Kerdock clusters are known to amplify quadratically: $\psi=\delta_{x}$ with $x=e_1$, and every state restricted to have support equal to the odd-weight cube (phase-only mode, $d=n-1$), where the single fidelity is $2^{-(n-1)}$ (`run3.sh`, `log_pt_n*.txt`).
- $n=9$ ($d=8$): $\mathrm{cap}_M/F=1,4,7,16,19.2,28,37.2,64$ for $M=1..8$. That is exactly $M^2$ at $M=2,4,8$ (Kerdock/Fourier clusters), with local slope $\approx1.9$-$2.0$ throughout.
- $n=7$ ($d=6$): $\mathrm{cap}_M/F=1,4,7,16,19.2,29.9$, and $\mathrm{cap}_7=1$ (exact capture by 7 phases, one fewer than the $2^{d/2}=8$ of the Kerdock identity).
- So the heuristic finds $M^2$ amplification within minutes when it exists. On $\Lambda_3$, with the same code, move set and budgets, it finds none. This is evidence, not proof.
- At $n=9$ it reached $\mathrm{cap}_{16}=1$ exactly: the Kerdock count $2^{d/2}=16$.

## Files
- Code: `capsa.cpp` (dense, $n\le14$), `capsp.cpp` (sparse, $n\le31$), `ana.py`, `ana_sp.py`, `rigid3.cpp`, `rigid4.cpp`, `run1..4.sh`.
- All logs, best sets and analyses: `results01.tgz` (snapshot 13:04). Also `rigid3.log`, `rigid4.log`.

## Hand-back
**Measured exponent** (all heuristic lower bounds on $\mathrm{cap}_M$):
- **$k=3$: $a=1.00$.**
  - $R_M=\mathrm{cap}_M/(MF)\le32/30$ in every run, for $n=6..14$ (dense) and $n=16,20,24,28$ (sparse, $M\le40$, terms $d\le11$, spot-checked with $d\le15$).
  - The unsaturated window at $n=24,28$ gives local slopes $0.98$-$1.03$.
  - $M_{1/2}\propto(1/F)^{1.00}$ over $n=12..20$, with $M_{1/2}\approx0.65/F$.
- **$k=5$ ($n=10..14$): only a first answer.** $R_M\le1.016$ (mod-4 pair), then immediate saturation. $1/F\le4.1$, so there is no asymptotic window. Every term has $d\le13<18$.

**Coherent capture on the layer: not observed.**
- The only super-orthonormal effect is the mod-4 sieve pair: two phases on one parity subcube, span $\ni\mathbf 1_{\lvert x\rvert\equiv k \bmod 4}$, $R=2^{m-1}/\lvert\{\lvert x\rvert\equiv k \bmod 4\}\rvert\le32/30$ at $k=3$.
- Best sets at large $n$ are packings of such pairs on 9/10-subsets. They form one overlap component but are nearly orthogonal ($\lambda_{\min}(G)\approx0.88$-$0.93$), live on coordinate subcubes (no drifting hulls), and $\mathrm{cap}\approx1.07\sum_l$fid.
- At small $n$ ($\le12$) the capture-optimal sets are single-flat clusters: phases on the whole odd cube plus low-dimensional junk cleaners, no private points.
- Phase-only single-support clusters give $R\le1$ at $n=14$.

**Validation.**
- $\chi(D^6_3)=2$ and $\chi(D^7_3)=3$ reproduced; $\mathrm{cap}_1=F$ with $\rho=28.125$ at $n=10..28$, $k=3$.
- 02's check passes: $\mathrm{cap}_2/F=32/15$ at $n=10$.
- Power test: the search finds exact $M^2$ Kerdock amplification for a point target, and $\mathrm{cap}_{16}=1$ at $d=8$.
- New upper bounds from exact decompositions found: $\chi(D^8_3)\le6$, $\chi(D^{10}_3)\le10$, $\chi(D^{11}_3)\le13$, $\chi(D^{12}_3)\le18$.

**Side computations.**
- (05) The rigid triple with $\lambda_{\min}(G)=0.31699$: every presentation is rigid, and $\lambda_{\min}(M_V)$ ranges over $0.598$-$2.536$ by dimension pattern. The worst, (0,3,3), gives $\beta_\mu=0.468$.
- (18) **$V_4$ is not rigid** (5 stabilizer rays). Its best basis (3,3,3,3) has $\lambda_{\min}(M)=1.397$, so it is no obstruction.
- But the exhaustive search over rigid $\mathrm{span}(\delta_0,s,t,u)$ on 3 qubits finds $\min\lambda_{\min}(M_V)=0.4753$, giving $\beta_\mu\ge0.5365>1/2$. **If 05's Prop 3.4 is right, this rigid 4-dimensional $V$ kills the universal $\mu$ route at $k=3$.** $k=5$ is unaffected.

**Recommendations.**
- **03 (cluster bounds):** the target inequality is $\mathrm{cap}_M\le(32/30+o(1))MF$ at $k=3$; the data never exceed it. The extremal local object is the mod-4 pair. So a bound of the form "one flat captures at most $2\times$ its best single term per 2 phases" plus near-orthogonality across distinct coordinate sets is what the data suggest. Single-flat clusters are the hardest case at small $n$.
- **04 (Fourier):** consistent with Thm 4.2 (polylog at most on one flat). Multi-flat coherence did not appear in any search. Cor 2.2 ($\sum_la_l/\binom nk$) is far from tight: it is $\approx4.5\times$ cap at $n=10$.
- **02 (zoo):** "drifting covers" remain the only unexplored configuration; the search never produced them. If you can write down an explicit instance at $n\le28$, send it and I (or the coordinator) can evaluate its capture exactly with `capsp` machinery (Gram-based, no $2^n$ storage).
- **05 (k=5):** the experiment cannot reach the $k=5$ asymptotic regime (optimal single term $d=16$, $n\ge17$ needed). Nothing contradicts $a=1$ there, but there is no evidence either. On the $\mu$ route, check the $0.5365$ rigid 4-set (states listed in §3b) against Prop 3.4, and extend (c) to rigid sets without a point mass and to 4 qubits.

**Box.** `cap-sa` is still RUNNING, with jobs finishing: dense $n=13,14$ ($k=3,5$) and the $d\le15$ sparse runs. They are not needed for the conclusions. I did not delete it; the coordinator should.

