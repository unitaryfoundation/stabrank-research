# Round 24, agent 01: k=5 re-audit ("harvest") of round 23

**Status:** DONE (2026-09-29). Audit table (§1), computations (§3), ranked targets (§4) and Hand-back complete.

Conventions: $N=\binom n5\approx n^5/120$, $F=\rho_5/N$, $D(d)=\binom d{\le5}$, "superquadratic" means $M\ge n^{2+\epsilon}$. The master conversions (round 23 README, 55 §2/§4) at general $k$ and at $k=5$:
- $\mathrm{cap}_M\le CM^aF$ polylog gives $M\ge n^{k/a}$: need $a<k/2=5/2$.
- $h_Q(k)\le c^{\alpha}$ polylog (Target 4.2 form) gives $M\ge n^{k/\alpha}$: need $\alpha<5/2$.
- $h_Q(k)\le c\,2^{\gamma' L}$ polylog (55 §2 form) in the relevant tiling regime gives $M\gtrsim n^{k(1-2\gamma')/(1-\gamma')}$: need $\gamma'<3/8$ (vs $1/4$ at $k=3$). If the pocket is layer-sized ($\lvert P\rvert\le N^{1+o(1)}$), $M\gtrsim N/\lvert P\rvert^{\gamma'}=n^{5(1-\gamma')-o(1)}$: need $\gamma'<3/5$ (vs $1/3$ at $k=3$).
- straightening / $\mu$ / spectral dichotomy with exponent $\beta$ gives $n^{k/(1+\beta)}$: need $\beta<3/2$ (vs $1/2$).

Task: for every round-23 result parametrised by $k$, capped at an exponent, or conditional on a conjecture, determine what it gives at $k=5$ (needed: capture exponent $a<5/2$, i.e. $M\ge n^{2+\epsilon}$).

## 0. Summary of the audit (read this first)
1. **Every known amplification mechanism is subcritical at $k=5$, even under worst-case transfer to the layer.** Kerdock duals have $a=2$; the $E(6)\le7$ tensor gadget has point-capture exponent $6/\log_27\approx2.137$. Both are $<5/2$. So no member of the round-23 zoo could refute a capture bound at $k=5$, even if its flat behaviour transplanted to $\Lambda_5$ at full strength (§3.1). At $k=3$ both were supercritical.
2. **Two k=3 barriers disappear at $k=5$ (Proved here):**
   - 57 Cor 2.2 (the flag recursion is capped at $\alpha\ge2$) is no longer fatal, since $2<5/2$ (§3.3). But the recursion itself only gives $\alpha_5\le1+\alpha_4$, which needs the $k=4$ Target with exponent $<3/2$ (harder than the $k=3$ Target).
   - 43 Thm 4.1 (two relabelled inversive planes refute the $K=2$ dense-part budget) **cannot exist at $k=5$ for $M\le n^{5/2-\epsilon}$**: by 41 Lemma 4.1, dense pair cells hold $\le M^2D(T_2)<N$ layer points (§3.4). Likewise 41 Prop 2.1 at $k=5$ needs $M=\tilde\Theta(n^{5/2+5\epsilon})$ (§3.5).
3. **Barriers that persist at $k=5$ (Proved here or k-independent):** the padding barrier (43, any $k$, $M=n$); the Delsarte cap (57 Prop 3.2 gives $\gamma'=4/5$, while $\gamma'<3/8$, or $<3/5$ for layer-sized pockets, is needed); local richness (57 Prop 3.1: random rich sets have $\alpha=5$); and **the near-full / single-flat track is completely $k$-blind** (47 Thm 5.2(1), Prop 5.3). Hyperplane families need $47.1(\epsilon<1/2)$ at every $k$, and rank certificates stop exactly there (§3.6). So $k=5$ gives no relief for near-full pieces.
4. **Best unconditional $k=5$ class results** are the round-23 class theorems re-parametrised. Superquadratic holds for:
   - all terms of dimension $\le n^{3/5-\epsilon}$ (04/05);
   - pairwise support intersections of dimension $\le n^{3/5-\epsilon}$ (03 Thm 3.1);
   - PCC-type conditioning as bad as $2^{-n^{3/5-\epsilon}}$ (30 Cor 2.2);
   - $\le\eta n$ high terms plus any low terms (08 Thm 4.3);
   - multiplicity $\le2$ with all dimensions $>C\log n$ (46.2);
   - new here (§3.7): spans with *some* stabilizer basis of conditioning $\ge M^{-\beta}$, $\beta<3/2$. This class contains the straightening towers, which at $k=3$ it does not.

   There is no new unconditional class that contains genuinely high-dimensional, crowded, exponentially ill-conditioned pieces.
5. **Ranked targets (§4):**
   - (1) tiling / divisible codes in the layer-sized regime: $h_Q(5)\le c\,2^{(3/5-\eta)L}$, against Delsarte's $4/5$; a class theorem and a necessary condition;
   - (2) weak anchored carving (Conj 4.7$_5$, exponent $5/4$ on the global carving count), giving a $K=2$ class;
   - (3) the layer-weighted $\mu^+\ge r^{-\beta}$, $\beta<3/2$ (full bound);
   - (4) PCC at polynomial threshold $T=n^{3/5-\epsilon}$ (full bound; implies 47.1($\approx0.3$));
   - (5) near-full families: 47.1($\epsilon<1/2$), or a layer-sensitive $\kappa$ bound. This is the $k$-blind core.

## 1. The audit table

Labels in the last column refer to the $k=5$ statement in the third column. "Proved" means proved here (arithmetic in §3) or immediate from the cited refereed statement. "(a)" marks items that become unconditional superquadratic on a class, "(b)" conditional items whose input weakens, "(c)" barriers.

### 1.1 Unconditional class theorems (type (a))
| item | round-23 statement | at $k=5$ | label |
|---|---|---|---|
| 04 Cor 2.2 / 05 Cor 1.3 (coverage) | all terms of dim $\le n^{1-2/k-\epsilon}$ give $\Omega(n^{2+k\epsilon})$ | dim $\le n^{3/5-\epsilon}$ gives $\Omega(n^{2+5\epsilon})$ at constant $\delta$. Threshold $n^{3/5}$ vs $n^{1/3}$ at $k=3$ | Proved (refereed) |
| 03 Thm 3.1 (bounded pairwise intersections) | pairwise support intersections of dim $\le t$ give $\Omega_k(n^k/(t+\log n)^k)$, pieces of any dimension, any phases | superquadratic for $t\le n^{3/5-\epsilon}$: $M=\Omega(n^{2+5\epsilon})$ | Proved (refereed 09) |
| 08 Thm 4.3 (mixed class) | $\le\eta n/(k+1)$ terms of dim $\ge D$ plus any low terms give $M\ge cN/\binom D{\le k}$ | $D=n^{3/5-\epsilon}$, up to $\eta n/6$ high terms of **any** dimension: $\Omega(n^{2+5\epsilon})$ | Proved (refereed 16) |
| 30 Cor 2.2 (window-free hybrid) | $\lambda_0,\lambda^\perp\ge2^{-X}$ with $2X\lesssim T$ gives $\Omega_k(n^k/T^k)$ | superquadratic for $T=n^{3/5-\epsilon}$: tolerates presented conditioning $2^{-n^{3/5-\epsilon}/2}$ of the bad part modulo tame | Proved (refereed 35) |
| 46 Cor 46.2 (multiplicity 2) | every point in $\le2$ supports, all dims $>C_k\log n$: $\tilde\Omega(n^k)$ | $\tilde\Omega(n^5)$; no change | Proved (refereed) |
| 10 Cor 1.5 (glued webs) | phase-consistent webs of dim $\ge k\log_2n+\log_2M+O(\log\log n)$: no amplification | same, threshold $5\log_2n+\log_2M$; $a=1$ | Proved (refereed 15) |
| 21 Cor 3.3', 25 Thm 5.2, 28 Cor 3.3, 29 Thm 5.4, 33 Cor 4.3, 39 Cor 2.4, 41 Cor 3.4/Thm 4.5 | $a=1+o(1)$ classes | give $\tilde\Omega(n^5)$ on the same classes; the classes are defined geometrically and do not change with $k$ except through $D(T)$ | Proved (as refereed) |
| 17 Thms 3.2/3.3, Prop 4.1 | hybrids at constant $\delta$ give $n^{2+k\epsilon}$; a counterexample has $\ge cN/D(d_w)$ wild pieces; the linear kill budget suffices iff $d_w\gtrsim n^{1-1/k}$ | wild band is $[n^{3/5-\epsilon},n^{4/5}]$ (was $[n^{1/3-\epsilon},n^{2/3}]$) | Plausible (unrefereed), arithmetic Proved |
| 03 Thm 6.1 (anatomy) | a counterexample has pieces of dim $\ge c_knM^{-1/k}$ | at $M=n^{2+\epsilon}$: dim $\ge c\,n^{3/5-\epsilon/5}$ | Proved (refereed 09) |

*Reading.* The polynomial threshold $n^{1-2/k}$ is the only place where $k=5$ helps the unconditional class theorems: $n^{3/5}$ instead of $n^{1/3}$. Every class result whose hypothesis is "logarithmic dimension, bounded multiplicity, or $a=1$ on a geometric class" is unchanged.

### 1.2 Conditional results (type (b))
| item | round-23 statement | at $k=5$: the weakened input | label |
|---|---|---|---|
| 41 Cor 4.8 / 46 Conj 4.7' | under $\sum_{\rm Anc}\lvert P_j\cap\Lambda\rvert\le\mathrm{polylog}(M+\sum\deg)$: $K=2$ families need $\tilde\Omega(n^{k/2})$ | $n^{5/2}$. Superquadratic already from the **weak form** $\sum_{\rm Anc}\lvert P_j\cap\Lambda_5\rvert\le(M+\sum_j\deg j)^{5/4-\epsilon}\mathrm{polylog}$, or just "$\le(1-\delta^2)N/5$ whenever $M\le n^{2+\epsilon}$" (§3.4) | Proved (implication) |
| 55 §4 / 57 Target 4.2 | $h_Q(k)\le c^\alpha$ polylog gives $M\ge n^{k/\alpha}$; need $\alpha<k/2$ | need $\alpha<5/2$. In the **layer-sized pocket** regime ($2^L\approx\lvert P\rvert=\Theta(N)$, $c\le n^{2+\epsilon}$, i.e. $\gamma=\log_2c/L\le2/5+\epsilon$) it is enough to have $h_Q(5)\le c\,2^{(3/5-\epsilon)L}$ (§3.2) | Proved (bookkeeping) |
| 55 §2 ($\gamma'$ form) | $h\le c2^{\gamma'L}$: need $\gamma'<1/4$ ($k=3$) in the regime $\lvert P\rvert\lesssim N^2/M$ | $\gamma'<3/8$ in that regime; $\gamma'<3/5$ for layer-sized pockets. Cor 2.2 has $\gamma'=4/5$ | Proved (bookkeeping) |
| 57 Prop 5.1 | $\alpha(\gamma)=\min\{3,1+2/(3\gamma)\}$; in the tiling regime $\alpha\ge2$ | $\alpha(\gamma)=\min\{5,1+4/(5\gamma)\}$, which is $<5/2$ iff $\gamma>8/15$. The tiling regime is $\gamma\in[\approx1/5,\approx2/5]$, where $\alpha(\gamma)\in[3,5]$: still linear $M$ | Proved |
| 57 Lemma 1.2 | a $k=3$ counterexample needs $\gamma\le4/3$, $\delta\ge c^{1/2}$, $\lvert Q\rvert\le\mathrm{poly}(\delta)$ | a $k=5$ counterexample ($h_Q(5)\ge c^{5/2}$) needs $\gamma\le8/15$, $\delta\ge c^{1/2}$, $\lvert Q\rvert\le\delta^{2(1+\gamma)/\gamma}$ | Proved (§3.2) |
| 57 Question 4.2 | cone template needs $N\lesssim2^{3j}s^6$, $K\gtrsim N^{1/3}$, cubically generic | needs $N\lesssim2^{5j/3}s^{10/3}$, $K\gtrsim N^{1/5}$, quintically generic: a much narrower window ($N\ge2^j$ always) | Sketch (same heuristic count) |
| 47 Thm 5.2 | (1) hyperplane families need $n^{1/\epsilon}$ under 47.1($\epsilon$); (2) dim $\le n^{1-2/k-\eta}$ or codim $\le C\log n$: superquadratic iff $\epsilon<1/(2+C)$ | (1) **unchanged, $k$-independent**. (2) low threshold becomes $n^{3/5-\eta}$, but the near-full condition $\epsilon<1/(2+C)$ is unchanged | Proved (conditional) |
| 42/45 squaring (Cor 2.4) | $\beta_D/2\le\beta_{\rm pb}\le\beta_D$ | phase-blind methods are safe at $k=5$ **if** $\beta_D(5)>4$ robustly (capture form $a<5/4$). Unconditionally Q 6.2 is open at $k=5$ | Proved (conditional) |
| 37 Conj 6.1 | $\kappa_U\le CM$ polylog gives $\tilde\Omega(m^3)$ | $\kappa_U\le CM^{5/2-\epsilon}$ polylog suffices (valid only for $M\le n^{2+\epsilon'}$, where it says $\kappa_U=o(N)$) | Proved (bookkeeping) |
| 30 Conj 5.1 (PCC) | at $T=n^{1-2/k-\epsilon}$, superquadratic | only needed at $T=n^{3/5-\epsilon}$, conditioning $2^{-cT}$ with $T$ polynomial | Proved (bookkeeping) |
| 23 Conj 2.3 | $\mathrm{cap}(V^S_{<r^{-\beta}})\le(1-\delta^2)/2$ gives $n^{k/(1+\beta)}$ | need $\beta<3/2$ (vs $1/2$). But 26 proved it is equivalent to the lower bound on approximant spans, so it is not a reduction | Proved (bookkeeping) |
| 18/05/23 layer-weighted $\mu$ | $\mathrm{cap}\le M_+/(N\mu)$, so $a=1+\beta$ | need $\beta<3/2$. Known tower obstructions: $0.2177$ ($V_\ast$), $0.468$, $0.5365$ (route 01 exhaustive rigid 3-qubit spans). All $<3/2$, so there is no obstruction. If a $0.54$ tower were the truth: $n^{3.25}$ | Proved (bookkeeping), towers as reported |
| paper straightening $\Lambda^+$ | $\beta^\ast\ge1.0458$ caps $k\le4$ | not capped at $k=5$ ($n^{2.444}$ at best). **But** a universal $\Lambda^+(r)\ge r^{-\beta}$ with any finite $\beta$ gives $\chi(T^{\otimes m})\ge2^{\Omega(m)}$ via $\Xi(r)\le r/\Lambda^+(r)$ (05 Prop 3.2 argument). So it is Bravyi–Gosset-hard; only target-relative forms ($\mu$) are realistic | Proved (§3.7) |
| 05 Cor 2.4 (angle-priced) | stated at $k=5$: $T=n^s$, $1-\cos\theta\ge n^{5s-3+2\epsilon}$ and small $\mathrm{cap}(V_H)$ give $n^{2+2\epsilon}$ | unchanged (arithmetic re-checked: $M\ge c\,n^{5-5s}(1-\cos\theta)$) | Proved (refereed 07) |
| 04 Thm 4.2 / 06 Props 6.1–6.2 | single-flat clusters: polylog amplification; threshold $d\ge k\log_2n+a\log_2M+O(1)$, $a\ge2$ | $a\ge\sigma\ge2.137$ now; threshold $d\ge5\log_2n+\sigma\log_2M+O(1)\approx9.3\log_2n$ at $M=n^{2+\epsilon}$. Still $O(\log n)$, polylog amplification, as long as $\sigma<\infty$ | Proved (arithmetic) |
| 39 Conj 2.5, 47.1($\epsilon$), 48b, 52 $E(h)$ | single-flat point capture | **$k$-independent**; no change | — |
| 43 Conj 6.5 (tiling) | $\lvert P\cap\Lambda\rvert\le M\,D(\log_2\lvert P\rvert+C)$ polylog | at $k=5$ the class theorem needs only $\lvert P\cap\Lambda_5\rvert\le M^{5/2-\epsilon}$ polylog (one pocket) | Proved (bookkeeping) |
| 49b Cor 4.2.3 (weight bound) | low-weight tilings obey Conj 6.5 | a $k=5$ tiling with $M\le n^{2+\epsilon}$ and $\lvert P\cap\Lambda_5\rvert\ge N/2$ needs $\mathbb E_{y\in Q}\binom{\lvert y\rvert}5\ge N/(64c)\gtrsim n^{3-\epsilon}$, so some junk or small-tile point has weight $\gtrsim n^{3/5-\epsilon/5}$ (any pocket size) | Proved (§3.2) |

### 1.3 Barriers (type (c))
| barrier | at $k=3$ | at $k=5$ | label |
|---|---|---|---|
| Kerdock-dual clusters, $a=2$ on flats (round 21) | fatal for any argument that cannot see the layer ($2>3/2$) | **subcritical**: even full transfer to $\Lambda_5$ would give $n^{5/2}$ | Proved (§3.1) |
| $E(6)\le7$ tensor gadget, $\sigma\ge2.137$ (53) | fatal ($>3/2$) | **subcritical** ($2.137<5/2$): full transfer would still give $n^{2.34}$. Caveat: only a *lower* bound on $\sigma$ is known; $\sigma<5/2$ would need $E(h)\ge2^{0.4h}$-type growth, far beyond the proven $E(h)\ge h/2+1$ | Proved (§3.1) |
| 06: PCCP$_a$ needs $a\ge2$ | kills PCCP at $a<3/2$ | now $a\ge\sigma\ge2.137$; PCCP$_a$ with $a\in[2.137,5/2)$ is **not excluded** | Proved |
| 57 Cor 2.2 flag cap $\alpha\ge2$ | fatal | **not fatal** ($2<5/2$). But the flag recursion gives only $\alpha_5\le1+\alpha_4$, so it needs the $k=4$ Target with exponent $<3/2$ | Proved (§3.3) |
| 57 Prop 3.2 Delsarte cap $\gamma'\ge1-1/k$ | $2/3$ vs needed $1/4$ | $4/5$ vs needed $3/8$ (or $3/5$ for layer-sized pockets): **fatal**. Distinct-weight counting is dead at $k=5$ too | Proved (§3.2) |
| 57 Prop 3.1 local richness | random $L$-rich sets have $\alpha=3$ | random $L$-rich sets have $h_Q(5)=D_5(\delta)$, i.e. $\alpha=5$: **persists** | Proved (§3.2) |
| 57 Prop 2.1 cone | obeys the Target by its cover | $h_Q(5)\le(c+1)D_5(L)$: obeys | Proved |
| 43 padding (Prop 3.2) | cell arguments die at $M+n$ | **$k$-independent, persists**: $n$ hyperplanes make every cell a singleton for every $1\le k<n$ | Proved (refereed 46) |
| 43 Thm 4.1 (double inversive plane, $M\approx4n^{1.5}$) refutes the $K=2$ dense-part budget | fatal for $K=2$ cell budgets | **cannot exist** for $M\le n^{5/2-\epsilon}$: dense pair cells hold $\le M^2D(T_2)=o(N)$ layer points | Proved (§3.4) |
| 41 Prop 2.1 (random doubled subcubes) | dense cells with $M=\tilde O(n^{3/2+3\epsilon})$ | the same construction needs $M=\tilde\Theta(n^{5/2+5\epsilon})$ at $k=5$, so it is **not** a threat below $n^{5/2}$. Unbounded multiplicity kills density budgets anyway: padding ($M=n$), or $O(\log n)$ doubled random half-cubes (§3.5) | Proved (§3.5) |
| 47 Prop 5.3 rank-certificate wall at $\epsilon=1/2$ | quadratic wall for hyperplane families | **$k$-independent, persists**. Hyperplane families need 47.1($\epsilon<1/2$) at every $k$ | Proved (refereed 50) |
| 37 Q 6.2 (phase-blind barrier) | open, not decided by squaring | open. Excluded under robust $\beta_D(5)>4$ (squaring). A barrier needs a phased 5-layer with $\chi\le n^2$, which forces $\chi_{\delta'}(D^n_5)\le n^4$ | Proved (conditional) |
| paper towers $\beta^\ast\ge1.0458$ for $\Lambda^+$ | fatal for $k\le4$ | not fatal; Bravyi–Gosset hardness of universal $\Lambda^+$ persists | Proved |
| $\mu$ towers $\le0.5365$ | $0.5365>1/2$ kills universal $\mu$ at $k=3$ | not fatal | as reported (route 01) |
| 26: Conj 2.3 is equivalent to the goal | non-reduction | persists ($k$-free argument) | Proved (26) |
| 36/40 Cor 2.2$^\ast$, 41 Cor 3.4 anatomy | necessary, not sufficient | unchanged | Proved |

### 1.4 One class that becomes unconditional only at $k=5$ (added here)
| item | statement | at $k=5$ | label |
|---|---|---|---|
| straightening in class form (05 Prop 2.5(ii), paper `thm:straighten`) — see §3.7 | $\mathrm{cap}(V)\le MF/\lambda_{\min}(G_B)$ for **any** stabilizer basis $B$ of $V$ | if the span of the approximant has *some* stabilizer basis with $\lambda_{\min}\ge M^{-\beta}$, $\beta<3/2$, then $M\ge n^{5/(1+\beta)-o(1)}>n^2$. This covers tensor towers ($\beta^\ast\approx1.05$), prefix ladders ($\lambda\asymp n^{-2}$ inside any family of $M\ge n^{4/3+}$ states) and every polynomially ill-conditioned family with exponent $<3/2$. At $k=3$ only $\beta<1/2$ | Proved (§3.7) |

## 3. Computations behind the table

### 3.1 Subcriticality of the known amplifiers (Proved, arithmetic; the "no other mechanism" part is a Remark)
Say a family of mechanisms has **exponent $a_0$** if it achieves $\mathrm{cap}_M\ge cM^{a_0}\times$(single-term fidelity) on its own target. Such a mechanism refutes a capture bound $\mathrm{cap}_M\le CM^aF$ only when $a<a_0$.
- **Kerdock duals** (round 21 routes 40/42/67): on a $d$-flat, $N'$ pieces capture $\approx N'^22^{-d}$, while one piece captures $2^{-d}$. So $a_0=2$.
- **$E(6)\le7$ gadget** (53): $p=7^t$ phases on $\F_2^{6t}$ capture $\delta_0$ exactly, while one phase captures $2^{-6t}$. So $a_0=6t/\log_2(7^t)=6/\log_27=2.1372$. By Fekete (48b Prop 1.5), $\sigma\ge2.137$ is the best known lower bound; the other violations (A(8)=65.5, A(16)=262) have exponents $\approx2.01$.
- **Worst case at $k=5$.** Suppose a layer analogue existed with the same exponent, i.e. $\mathrm{cap}_M(D^n_5)\approx M^{a_0}F$. Then $\chi_\delta\ge(N/(C\rho_5))^{1/a_0}$:
  - Kerdock: $n^{5/2}$;
  - gadget: $n^{5/2.137}=n^{2.34}$.

  Both are superquadratic. At $k=3$ the same transfers would give $n^{1.5}$ and $n^{1.40}$, both below the record.
- **Remark.** On the layer these mechanisms actually have $a=1$. Layer sparsity gives single-flat clusters polylog amplification (04 Thm 4.2, 39 Cor 2.4, 06). The point is that **at $k=5$ they would be harmless even without layer sparsity.** A $k=5$ counterexample needs a *new* mechanism with $a_0\ge5/2$.
- For point capture on a single flat, $\sigma\ge5/2$ is not excluded: only $\sigma\in[2.137,\infty]$ is known. Since $\sigma\ge h/\log_2E(h)$ for every $h$, proving $\sigma<5/2$ would require $E(h)\ge2^{0.4h}$ for all $h$. Only $E(h)\ge h/2+1$ is known (52). The data $E(1..6)\le2,2,4,4,7,7$ are consistent with $E(h)\ge2^{0.4h}$.

### 3.2 Target 4.2 and tiling bookkeeping at $k=5$ (Proved)
Throughout: $Q$ is $2^L$-divisible, $\lvert Q\rvert=c2^L$, $c=2^{\gamma L}$, $\delta=\dim\mathrm{aff}\,Q$.

**(i) Unconditional exponent (57 Prop 5.1 at $k=5$).**
- 55 Prop 4.1 gives $h_Q(5)\le D_5(\delta)\le(2c)^5D_5(L)(1+o(1))$, i.e. $\alpha=5$.
- 55 Cor 2.2 with $k=5$ gives $h_Q(5)\le2c\,2^{L-\lceil L/5\rceil}(\lceil L/5\rceil+0.443)=c\,2^{4L/5}O(L)=c^{1+4/(5\gamma)}O(L)$.
- Hence $\alpha(\gamma)=\min\{5,1+\tfrac4{5\gamma}\}$, which is $<5/2$ iff $\gamma>8/15$.

**(ii) Which $\gamma$ occur.** Take the one-pocket tiling class (43 Prop 6.2): $\F_2^n=P\sqcup B_1\sqcup\dots\sqcup B_M$, $\mathbf 1_P\in\mathrm{span}\{\mathbf 1,\mathbf 1_{B_i}\}$. The span captures $\ge\lvert P\cap\Lambda\rvert^2/(\lvert P\rvert N)$.
- For constant capture $\eta_0$, one needs $\lvert P\cap\Lambda_5\rvert\ge\eta_0N$ and $\lvert P\rvert\le N/\eta_0$ (**layer-sized pocket**). So $2^L\in[\lvert P\rvert,4\lvert P\rvert]=\Theta(N)$, i.e. $L=5\log_2n+O(1)$.
- $c\le1+s\le M+1$ (49b §1). Also $h_Q(5)\ge\lvert P\cap\Lambda_5\rvert\ge\eta_0N$ together with $h_Q(5)\le D_5(2c(L+1))$ forces $c\ge n^{1-o(1)}$.
- So $\gamma\in[1/5-o(1),\,2/5+\epsilon/5]$ when $M\le n^{2+\epsilon}$, and there $\alpha(\gamma)\in[3,5]$: Cor 2.2 gives only $M\ge n^{1-o(1)}$. Directly: $\eta_0N\lesssim M\,(4N/\eta_0)^{4/5}L$ gives $M\gtrsim N^{1/5}/L$.
- **Needed.** A bound $h_Q(5)\le c\,2^{\gamma'L}$ polylog gives $M\gtrsim N/\lvert P\rvert^{\gamma'}=N^{1-\gamma'-o(1)}$. So $\gamma'<3/5$ suffices, against Cor 2.2's $4/5$. (At $k=3$: need $\gamma'<1/3$ against $2/3$.)
- In $\alpha$-form this is exactly $\alpha<5/2$ on the range $\gamma\le2/5$, since $c^{5/2}=c\,2^{(3/2)\gamma L}\le c\,2^{(3/5)L}$.
- In the 49b/55 regime used for refuting Conj 4.7 ($\lvert P\rvert\lesssim N^2/M$): $M^{1-\gamma'}\gtrsim N^{1-2\gamma'}$ gives $M\gtrsim n^{5(1-2\gamma')/(1-\gamma')}$. This is $>n^2$ iff $5-10\gamma'>2-2\gamma'$, i.e. $\gamma'<3/8$.

**(iii) Shape of a $k=5$ counterexample (57 Lemma 1.2 redone).** Suppose $h_Q(5)\ge c^{5/2}$ (beyond polylog). Then:
- Cor 2.2 gives $c^{3/2}\lesssim2^{4L/5}$, i.e. $\gamma\le8/15$;
- $h\le D_5(\delta)\le\delta^5$ gives $\delta\ge c^{1/2}$;
- hence $\lvert Q\rvert=c^{(1+\gamma)/\gamma}\le\delta^{2(1+\gamma)/\gamma}$, with exponent $\ge5.75$.

Algebraic sets (polylog affine dimension) are useless, as at $k=3$.

**(iv) Delsarte cap (57 Prop 3.2 at $k=5$).**
- $E_5(Q)$ is $2^e$-divisible with $e=\lceil L/5\rceil-1$ (55 Lemma 2.1), and has minimum distance $\ge2^{L-5}$ (57 Prop 3.2 proof, any $k$).
- Competitor: concatenate a GV outer code over $\F_{2^{e+1}}$ (length $\ell/2^{e+1}$, relative distance $2^{-6}$, rate $\ge1/2$ for $e$ large) with $\mathrm{RM}(1,e+1)$. It is $2^e$-divisible, with minimum distance $\ge\ell2^{-7}\ge2^{L-5}$ for $c\ge4$, and dimension $\Theta(c\,2^{4L/5}L)$.
- So any argument that uses only (length, divisibility of $E_5$, minimum distance) is stuck at $\gamma'=4/5$, while $\gamma'<3/5$ is needed. **Fatal, as at $k=3$.**

**(v) Local richness (57 Prop 3.1 at $k=5$).** Keep the random construction: $\delta=\lfloor c/(4L)\rfloor$ and $Q$ a uniform $c2^L$-subset of $\F_2^\delta$.
- The richness half does not involve $k$.
- Quintic rank: a nonzero quintic has $\ge2^{\delta-5}$ ones, so it vanishes on $Q$ with probability $\le(31/32)^{c2^L}$. The union bound over $2^{D_5(\delta)}$ quintics succeeds when $c2^L\log_2(32/31)>D_5(\delta)\approx(c/4L)^5/120$, i.e. for $c\lesssim2^{L/4}$.
- So for $4L(L+\log_2c+2)\le c\lesssim2^{L/4}$ there are $L$-rich sets with $h_Q(5)=D_5(\delta)\ge(c/4L)^5/200$, i.e. $\alpha=5$. **Persists.**
- This range ($\gamma\le1/4$) overlaps the tiling range $[1/5,2/5]$ of (ii).

**(vi) Weight bound (49b Cor 4.2.2 at $k=5$).** $\lvert Q\cap\Lambda_5\rvert\le2^{5-L}\sum_{y\in Q}\binom{\lvert y\rvert}5$. With $\lvert Q\cap\Lambda_5\rvert\ge N/2$ this gives $\mathbb E_{y\in Q}\binom{\lvert y\rvert}5\ge N/(64c)\ge n^{3-\epsilon}/7680$ for $c\le n^{2+\epsilon}$. So some point of the pocket or of a small tile has weight $\ge c'n^{(3-\epsilon)/5}$. The junk must reach weight $n^{3/5}$ (at $k=3$: $n^{1/3}$).

**(vii) The $k=5$ and $k=3$ Targets are incomparable.** $h(3)\le h(5)$, so the $k=5$ Target does not imply the $k=3$ one. In the other direction, the Schur product inequalities give only $h(5)\le h(2)h(3)\le(2cL)^2h(3)$, i.e. $\alpha_5\le\alpha_3+2$ (or $\alpha_3+1$ given Conj 5.5 at $k=2$), which is useless. So the $k=5$ Target is a genuinely different statement, not a corollary.

### 3.3 The flag recursion at $k=5$ (Proved)
- **Cap.** 57 Cor 2.2 holds for every $k$. On $\mathrm{Cone}_{q/2}(q)$ the flag bound is $\ge\delta\cdot\frac c2D_{k-1}(L-1)\approx c^2L^k/(4(k-1)!)$, i.e. the exponent is $2+o(1)$. At $k=5$ this is below $5/2$, so **the cone does not obstruct a flag proof of the $k=5$ Target.**
- **What the recursion gives.** By 55 Lemma 4.3, $h_Q(5)\le h_Q(4)+\sum_{i\le\delta}h_{Q_i}(4)$. Here $\delta\le2c(L+0.443)$ (55 Thm 1.2), and each $Q_i$ is $2^{L-1}$-divisible with mass $\lvert Q_i\rvert/2^{L-1}\le2c$.
- So any valid bound $h(4)\le B_4(c)=c^{\alpha_4}$ polylog gives $h_Q(5)\le(1+2c(L+1))B_4(2c)=c^{1+\alpha_4}$ polylog, i.e. $\alpha_5\le1+\alpha_4$.
- The $k=5$ Target then needs $\alpha_4<3/2$. That is stronger than the $k=3$ Target (as $h(4)\ge h(3)$), and stronger than what $k=4$ itself needs ($\alpha_4<2$).
- **Reading.** The flag route is open at $k=5$ only if it uses the true sizes of the $\delta$ sections, not a uniform bound. It has to exploit that $\sum_ih_{Q_i}(4)$ is much smaller than $\delta\max_ih_{Q_i}(4)$. On the cone this holds because every section is covered by $\le c+1$ flats.
- So the natural $k=5$ flag statement is an *averaged* one: $\sum_{i\le\delta}h_{Q_i}(4)\le c^{5/2-\epsilon}$ polylog for a suitable basis. That is a covering statement in disguise (57 §2 moral).

### 3.4 $K=2$ at $k=5$: the pair-cell count and the weakened Conj 4.7 (Proved)
Setting of 41 §4: $T=C_k\log^2n$, $U\supseteq$ low supports, at most two high supports through each point of $U^c$, $S=n^{O(1)}$, $T_2=\max(T+\log_2M,\log_2S)+5=O(\log^2n)$.

**Lemma 3.4.1 (pair cells carry $o(N)$ at $k=5$). Proved.** In a $K=2$ family with $M\le n^{5/2-\epsilon}$, the layer points lying in small pair cells number at most $\binom M2D(T_2)=O(n^{5-2\epsilon}\mathrm{polylog})=o(N)$.

*Proof.* 41 Lemma 4.1 (refereed Correct by 46): a level of $\psi_{jl}$ with fewer than $S$ points off $U$ lies in a trace $W_{jl}$ of dimension $\le T_2$. That trace holds $\le D(T_2)$ layer points (04 Lemma 2.1). There are $\le\binom M2$ traces. $\square$

**Consequences.**
- **43 Thm 4.1 has no $k=5$ analogue below $n^{5/2}$.** That construction puts *all* layer points into pair cells of dimension $O(\log n/\log\log n)$ with $M\approx4n^{1.5}$. At $k=5$ this would need $M^2\,\mathrm{polylog}\ge N$, i.e. $M\ge n^{5/2}/\mathrm{polylog}$. (An explicit analogue would also need Steiner 5-designs with block size $\approx n^{3/5}$, which are not known.) So the "exact limit of cell arguments is $K=1$" verdict of 43 is a **$k=3$ phenomenon**. At $k=5$ and $M\le n^{5/2-\epsilon}$, the $K=2$ dense-part budget of 36 Prop 2.4 reduces to its private-cell part.
- **Thm 4.5 at $k=5$.** It reads $\lvert\Lambda\cap U\rvert+\sum_{j\in\rm Anc}\lvert P_j\cap\Lambda\rvert\ge\tfrac14(1-\delta^2)N-2MD(T)-M^2D(T_2)$. Also $\lvert\Lambda\cap U\rvert\le MD(T)=o(N)$ when $U$ is the union of the low supports and $M\le n^{2+\epsilon}$.

**Weak Conjecture 4.7$_5$ (Conjecture).** In every $K=2$ family (as above) with $M\le n^{2+\epsilon}$,
$$\sum_{j\in\mathrm{Anc}}\lvert P_j\cap\Lambda_5\rvert\ \le\ \tfrac15(1-\delta^2)\tbinom n5 .$$
*Exponent form:* $\sum_{j\in\rm Anc}\lvert P_j\cap\Lambda_5\rvert\le(M+\sum_j\deg j)^{5/4-\eta}$ polylog. Since $\sum\deg\le M^2$, this is $\le M^{5/2-2\eta}$ polylog.

**Corollary 3.4.2. Proved from Weak Conj 4.7$_5$.** Every $K=2$ $\delta$-approximant of $D^n_5$ has $M\ge n^{2+\epsilon}$ (first form), resp. $M\ge n^{5/(5/2-2\eta)-o(1)}$ (exponent form). *Proof:* Thm 4.5 plus Lemma 3.4.1. $\square$

**Per-pocket forms do not suffice.** Suppose each pocket obeyed only $\lvert P_j\cap\Lambda\rvert\le m_j^{\alpha}$, where $m_j\le M$ is the number of flats carving it. Then $\sum_j m_j^\alpha$ can reach $M^{1+\alpha}$, which needs $\alpha<3/2$ at $k=5$: harder than the one-pocket tiling Target ($\alpha<5/2$). So Conj 4.7$_5$ must be stated **globally**, charging each carving flat once across all pockets. That is how 46's Conj 4.7' is phrased.

### 3.5 41 Prop 2.1 redone at $k=5$, and density budgets at unbounded multiplicity (Proved)
**(a) The construction at $k=5$.** Take random $m$-subsets $S_i$, pieces $g_i,g_i'=(-1)^{x_{a_i}}g_i$ on $Q_i=\F_2^{S_i}$.
- **Cover.** A 5-set $t$ lies in $S_i$ with probability $p_5\approx(m/n)^5$. Covering every $t$ about $C\log n$ times needs $M_0\approx Cn^5\log n/m^5$.
- **Good $t$.** Two covering cubes must meet exactly in $t$. Given $t$, the probability that $S_i\setminus t$ and $S_{i'}\setminus t$ meet is $\le(m-5)^2/(n-m)$, so one needs $m\le n^{1/2-\epsilon}$.
- **Size.** Hence $M=2M_0=\tilde\Theta(n^{5/2+5\epsilon})$.
- **Harmless.** Private fraction $\ge1/2$ holds w.h.p. with $r_0=\lceil3/\epsilon\rceil$ (pairs: $M_0^2(m^2/n)^{r_0}\to0$). The private-mass lemma gives capture $\le4M_0D(m)^22^{-m}/N=2^{-\Omega(n^{1/2-\epsilon})}$.
- **Conclusion.** The construction exists at $k=5$, but only **above** $n^{5/2}$. The pair mechanism in general needs $\binom M2\gtrsim$ (number of dense layer points), which is $n^{5/2}$ at $k=5$ (41 Remark after Prop 2.1). So it says nothing about $M\le n^{2+\epsilon}$.

**(b) Without bounded multiplicity, density budgets are dead at every $k$ with $M=O(\log n)$.** This is Proved, and it strengthens 43 Prop 2.2 ($M=n$) by using heavy pieces with no hyperplanes. Let $S_1,\dots,S_{M_0}$ be independent uniform $\lfloor n/2\rfloor$-subsets, $M_0=C\log n$, and $a_i\in S_i$. Use the doubled pieces $g_i,g_i'$ as in (a).
- *Heavy.* $g_i,g_i'$ share their support, so the private fraction is $0$. Every piece has dimension $\approx n/2>T$.
- *Cells.* Fix $x\in\Lambda_k$ with support $t$, and let $I_t=\{i:t\subseteq S_i\}$. A point $y$ in the cell of $x$ has the same cover set, so $\mathrm{supp}\,y\subseteq\bigcap_{i\in I_t}S_i$.
  - Each $\lvert I_t\rvert$ is $\mathrm{Bin}(M_0,\approx2^{-k})$. By Chernoff and a union bound over $\binom nk$ sets, $\lvert I_t\rvert\ge M_02^{-k-1}$ for all $t$ w.h.p. (for $C\ge C_k$).
  - A coordinate $l\notin t$ lies in all $S_i$, $i\in I_t$, with probability $\approx2^{-\lvert I_t\rvert}$. A union bound over $n\binom nk$ pairs $(l,t)$ gives $\bigcap_{I_t}S_i=t$ for all $t$ once $C2^{-k-1}\log_2n>(k+2)\log_2n$.
  - Then every cell has $\le2^k$ points and layer density $\ge2^{-k}$, for every $U$. So all of $\Lambda_k$ lies in dense cells.
- *Capture.* The span equals $\mathrm{span}\{h_i^b\}$, with $h_i^b$ uniform on $Q_i\cap\{x_{a_i}=b\}$.
  - For $y$ uniform in $Q_i$: $\Pr[y\in Q_j]=2^{-\lvert S_i\setminus S_j\rvert}=2^{-n/4+o(n)}$ w.h.p. So each $h_i^b$ has private fraction $\ge1-4M_02^{-n/4+o(n)}\ge1/2$.
  - The private-mass lemma gives $\mathrm{cap}\le4M_0\binom{n/2}k^22^{-n/2+1}/N=2^{-\Omega(n)}$.

*Reading.* Cell/density budgets carry no information without a multiplicity bound, at any $k$. With multiplicity $\le K$, a density construction needs roughly $M^K\gtrsim N$ (isolation by $K$-wise intersections, 41 Remark). At $k=5$ this is a real constraint only for $K=2$ ($M\gtrsim n^{5/2}$). For $K\ge3$, $M^3\ge N$ already at $M=n^{5/3}$, so bounded multiplicity $\ge3$ gets no counting relief at $k=5$.

### 3.6 The near-full / single-flat track is $k$-blind (Proved); PCC at $k=5$ still needs single-flat input (Sketch)
**(a) Near-full families.** 47 Thm 4.2 gives, for $M$ pieces of codimension $\le c$ and any $k$, $\max_\sigma\mathrm{cap}\le\Gamma_{M2^c}(n-\lceil2\log_2N\rceil-1)$. At $k=5$ the flat dimension is $n-10\log_2n-O(1)$, at $k=3$ it is $n-6\log_2n-O(1)$.
- For $M\le n^{2+\epsilon}$ and $c\le C\log_2n$, "not an approximant" follows iff $\Gamma_p(h)<1-\delta^2$ with $p\le n^{2+\epsilon+C}$, $h=n-O(\log n)$. That is 47.1($\epsilon'$) for $\epsilon'<1/(2+C+\epsilon)$, **at every $k$**.
- 47 Prop 5.3: coset rank-ball certificates cannot prove 47.1($\epsilon'$) for $\epsilon'<1/2$. That is exactly the hyperplane case at $M\approx n^2$, again independent of $k$.
- **Moral.** The slack $5/2$ versus $3/2$ is invisible to the coset lemma, because it bounds capture by a constant ($\Gamma<1-\delta^2$), not by a multiple of $F$. To exploit $k=5$ against near-full pieces one needs a **layer-sensitive** argument, e.g. a bound on $\kappa_U$ that uses $F$ and not just point capture. None exists.
- This is not a barrier to the theorem: the coset lemma is only sufficient, and there is no converse (a point-capturing family must be translated $N$ times to capture the layer). It is a barrier to the **round-23 method** for near-full pieces.

**(b) PCC at $T=n^{3/5-\epsilon}$ implies a single-flat bound (Sketch).** Suppose the conclusion of 30 Conj 5.1 held for *all* families of $\le M$ stabilizer states at threshold $T$ with $\lambda_0,\lambda^\perp\ge2^{-cT}$, $c<1/2$. Let $p\le M$ Clifford phases on a $(T+1)$-flat $A$ span $f$ with $\lvert f(x)\rvert^2\ge\Gamma\lVert f\rVert^2$.
- Any re-basing by stabilizer states of dimension $>T$ inside $\mathrm{span}\subseteq L^2(A)$ uses full-support states on $A$, of modulus $2^{-(T+1)/2}$.
- With overall conditioning $\gtrsim\lambda_0\lambda^\perp\ge2^{-2cT}$ (Sketch: tame part plus the bad part modulo tame), Cauchy–Schwarz gives $\Gamma\le p\,2^{-(T+1)}2^{2cT}$.
- Hence $\Gamma_p(T+1)<1/8$ for $p<2^{(1-2c)T}/4$.
- With $p=n^{2+\epsilon}$ and $T=n^{3/5-\epsilon}$ this is 47.1($\epsilon'$) with $\epsilon'\approx(3/5)/(2+\epsilon)\approx0.3$.

So **PCC at $k=5$ is at least as hard as 47.1($0.3$)**, beyond the rank-certificate wall ($1/2$). At $k=3$ ($T=n^{1/3}$) it would be 47.1($\approx1/6$). The $E(6)$ gadget ($p=7^t$, $h=6t$, $\Gamma=1$) forces $c\ge(1-\log_27/6)/2\approx0.27$ in PCC, which is compatible with $c<1/2$. So the relaxation from $k=3$ to $k=5$ does move the needed single-flat input, from $\epsilon'\approx1/6$ to $\approx0.3$, but not past $1/2$.

### 3.7 Straightening at $k=5$: a class theorem, and the Bravyi–Gosset wall (Proved)
**(a) Class theorem.** Let $V$ be the span of an approximant's $M$ states, and $B$ *any* stabilizer basis of $V$ with Gram $G_B$ (re-basing allowed).
- For unit $f=\sum_bc_bb\in V$: $\lvert\langle f,D\rangle\rvert\le\lVert c\rVert(\sum_b\lvert\langle b,D\rangle\rvert^2)^{1/2}\le\sqrt{MF/\lambda_{\min}(G_B)}$.
- So $\mathrm{cap}(V)\le MF/\lambda_{\min}(G_B)$ (= 05 Prop 2.5(ii) with all dimensions allowed).
- If $\lambda_{\min}(G_B)\ge M^{-\beta}$ then $M^{1+\beta}\ge(1-\delta^2)N/\rho_5$, i.e. $M\ge n^{5/(1+\beta)-o(1)}$. This is superquadratic iff $\beta<3/2$ (at $k=3$: $\beta<1/2$).
- Tensor towers ($\beta^\ast\approx1.0458$) are therefore excluded at $k=5$ even by this crude class, not just by coverage.

**(b) Universal form is Bravyi–Gosset-hard.** Let $\Xi(r)$ be the largest stabilizer extent of a unit vector in an $r$-dimensional stabilizer span. The paper's `rem:xiroute` bound $\Xi(r)\le r/\Lambda^+(r)$ is used in 05 Prop 3.2 (refereed 07 Correct).
- Suppose $\Lambda^+(r)\ge r^{-\beta}$ for all $r$, with any finite $\beta$. Then $2^{0.2285m}=\xi(T^{\otimes m})\le\Xi(\chi)\le\chi^{1+\beta}$.
- So $\chi(T^{\otimes m})\ge2^{0.2285m/(1+\beta)}$: an **exponential** stabilizer-rank lower bound.
- The $k=5$ opening of the $\Lambda^+$ route (towers stop at $1.0458<3/2$) is therefore illusory for the universal form. Only target-relative versions ($\mu^+$, 18/23; not BG-hard by 05 Prop 3.1 / 18) or class versions such as (a) are meaningful.

## 4. Ranked $k=5$ targets
The ranking weighs the $k=5$ gain against known barriers. None of the five is close. Targets 1 and 2 give class theorems; 3 and 4 would give the full bound (all approximants, hence transfer to $T$); 5 is the $k$-blind obstacle that any method based on the coset lemma must pass.

### Target 1 (tiling / divisible codes, layer-sized regime) — class theorem, necessary for the programme
**Til$_5(\eta)$.** For every partition $\F_2^n=P\sqcup B_1\sqcup\dots\sqcup B_M$ into a set $P$ with $\lvert P\rvert\le C\binom n5$ and affine flats $B_i$:
$$\lvert P\cap\Lambda_5\rvert\ \le\ M^{5/2-\eta}\,\mathrm{polylog}(n).$$
- **Sufficient coding form DC$_5(\eta)$.** Every $2^L$-divisible $Q\subseteq\F_2^n$ with $\lvert Q\rvert=c2^L$ and $c\le2^{(2/5+\eta)L}$ has $h_Q(5)=\dim E_5(Q)\le c\,2^{(3/5-\eta)L}$ polylog. By 49b Thm 5.4 with $L=\lceil\log_2\lvert P\rvert\rceil+1$ (§3.2(ii)), DC$_5(\eta)$ implies Til$_5(\eta')$.
- **Consequence.** The cube-carving class (uniform state plus tiles; 43 Prop 6.2) needs $M\ge n^{2+\Omega(\eta)}$ at constant $\delta$. Conversely, a violation with $\lvert P\cap\Lambda_5\rvert\ge\eta_0N$ and $M\le n^{2+\epsilon}$ gives $M+1$ stabilizer states capturing $\ge\eta_0^2/C$ of $D^n_5$. That refutes every capture-form bound with $a<5/(2+\epsilon)$. So Til$_5$ is a **necessary condition** of the whole capture programme at $k=5$.
- **The exact special case** $P=\Lambda_5$ reads: $\F_2^n\setminus\Lambda_5$ cannot be partitioned into $n^{2+\epsilon}$ flats. It is implied by Conj H, and is a natural first test.
- **Barriers.**
  - Delsarte / distinct weights are capped at $\gamma'=4/5$ (§3.2(iv)).
  - Local richness is insufficient (§3.2(v)).
  - The flag cap is gone (§3.3), but a flag proof must use *averaged* section sizes.
  - A counterexample needs junk of weight $\gtrsim n^{3/5}$ (§3.2(vi)), affine dimension $\ge c^{1/2}$, and a non-hierarchical partition (49b Prop 3.2).
- **Difficulty:** hard, but it is the cleanest statement. The exponent gap to close is $4/5\to3/5$, against $2/3\to1/3$ at $k=3$.

### Target 2 (weak anchored carving) — class theorem for $K=2$ families
**Weak Conj 4.7$_5$ (exponent form).** In every family with $T=C\log^2n$, $U\supseteq$ low supports and at most two high supports through each point of $U^c$:
$$\sum_{j\in\mathrm{Anc}}\lvert P_j\cap\Lambda_5\rvert\le\Big(M+\sum_j\deg j\Big)^{5/4-\eta}\mathrm{polylog}(n).$$
(Or the first form of §3.4: $\le\frac15(1-\delta^2)N$ whenever $M\le n^{2+\epsilon}$.)
- **Consequence (Cor 3.4.2):** every $K=2$ approximant of $D^n_5$ has $M\ge n^{2+\Omega(\eta)}$. The class allows arbitrary low pieces with arbitrary overlaps inside $U$, so it strictly extends 46.2.
- **Why $k=5$ helps.** Pair traces are free (Lemma 3.4.1), and 43's inversive-plane refutation cannot exist below $n^{5/2}$. The anchored pockets must be charged **globally**: per-pocket bounds need $\alpha<3/2$ (§3.4).
- **Difficulty:** hard. 43 §6 reduces it to multi-pocket cube carving, i.e. Target 1 with many pockets sharing carving flats. The strict gluing (trivial holonomy, kernel web anchored in $U$, 41 Lemma 4.3) is extra structure not yet used; Lemma 4.4 divisibility is the natural tool.

### Target 3 (layer-weighted straightening) — full bound
**$\mu_5(\beta)$.** For every subspace $V$ spanned by $r\le n^{5}$ stabilizer states, $\mu^+_{\Lambda_5}(V)\ge r^{-\beta}$ for some fixed $\beta<3/2$ (layer-weighted, target-relative $\mu^+$ of 05 §3 / 18). By 07's corrected form $\chi_\delta\ge((1-\delta)/(1+\delta))^2N\inf_{\dim V=\chi_\delta}\mu^+(V)$, this gives $\chi_\delta(D^n_5)\ge n^{5/(1+\beta)-o(1)}$ for **all** approximants.
- **Why $k=5$ helps.** Every known tower is far below $3/2$: $0.2177$, $0.468$, $0.5365$ (route 01; that data is for $k=3$ weights), and 23 Prop 4.1 finds no rigid $V_0$ with $\Lambda^+\le v^{-3/2}$. Fattening does not transfer Bravyi–Gosset hardness to $\mu$ (05 Prop 3.1, 18). The universal $\Lambda^+$ version *is* BG-hard (§3.7(b)).
- **Difficulty:** very hard. 23 Thms 3.1–3.2 show every $\mu$ argument needs a polynomial low/high angle bound, i.e. route 05's band (Cor 2.4: $1-\cos\theta\ge n^{5s-3+2\epsilon}$ at $T=n^s$). It also contains the near-full case (Target 5) implicitly.

### Target 4 (PCC at polynomial threshold) — full bound
**PCC$'_5$.** For every family of $M\le n^{2+\epsilon}$ stabilizer states and $T=n^{3/5-\epsilon}$, there is $U\supseteq$ low supports with $\lvert\Lambda_5\cap U\rvert\le CMD(T+\log_2M)$, plus tame classes and a re-basing of the rest by stabilizer states of dimension $>T$, with $\lambda_0,\lambda^\perp\ge2^{-cT}$ for some fixed $c<1/2$.
- By 30 Cor 2.2 (refereed 35, with 35's $U$-superset fix) this gives $\chi_\delta(D^n_5)\ge n^{2+\Omega(\epsilon)}$ for all approximants.
- **Why $k=5$ helps.** The tolerance is $2^{-n^{3/5}}$ instead of $2^{-n^{1/3}}$ ($k=3$) or $2^{-\mathrm{polylog}}$ (original PCC).
- **Cost.** It implies 47.1($\approx0.3$) (§3.6(b), Sketch), beyond the rank-certificate wall. The $E(6)$ gadget forces $c\ge0.27$.
- **Difficulty:** very hard; it contains single-flat point capture at polynomial scale.

### Target 5 (near-full families; the $k$-blind core)
**47.1($\epsilon$) for some $\epsilon<1/2$:** $\Gamma_p(\lceil p^\epsilon\rceil)\le1/8$ for $p\ge p_0$. By 47 Thm 5.2(1), hyperplane-only (codimension $\le C$) families then need $M\ge n^{1/\epsilon-C-o(1)}$ at every $k$.
- Or, **layer-sensitively and specific to $k=5$:** every family of $M\le n^{2+\epsilon}$ stabilizer states of codimension $\le C\log n$ has $\kappa_\emptyset(\mathrm{span})\le M^{5/2-\eta}$ polylog.
- **Why listed.** Every route to the full bound must handle near-full pieces. The round-23 reduction (coset lemma) makes this $k$-independent, so $k=5$ gives no relief unless a layer-sensitive argument is found (§3.6(a)).
- **Difficulty:** very hard. Rank certificates stop at $\epsilon=1/2$ (47 Prop 5.3), and a mixed Gershgorin/rank-ball certificate (47 §6 test 1) is the only suggested line.

## Hand-back

**Main results (labels).**
1. **Proved (arithmetic): the known amplifiers are subcritical at $k=5$** (§3.1). Kerdock duals have $a=2$, the $E(6)$ gadget $\sigma\ge2.137$, both $<5/2$. Even a full transplant to $\Lambda_5$ would leave $n^{2.5}$, resp. $n^{2.34}$. A $k=5$ counterexample needs a mechanism with exponent $\ge5/2$. None is known; for point capture, $\sigma<5/2$ would need $E(h)\ge2^{0.4h}$ (only $E(h)\ge h/2+1$ is known).
2. **Proved: Lemma 3.4.1.** In $K=2$ families with $M\le n^{5/2-\epsilon}$, pair cells carry $o(N)$ layer points. So 43's inversive-plane refutation (and 36 Prop 2.4's failure at $K=2$) is a $k=3$ phenomenon. Under the **weak Conj 4.7$_5$** (global carving exponent $5/4$, or just "anchored pockets carry $<N/5$"), $K=2$ families need $n^{2+\epsilon}$ (Cor 3.4.2). Per-pocket forms would need $\alpha<3/2$ and are the wrong formulation.
3. **Proved: 41 Prop 2.1 at $k=5$ needs $M=\tilde\Theta(n^{5/2+5\epsilon})$.** Separately, **$O(\log n)$ doubled random half-cubes** put all of $\Lambda_k$ in dense cells at capture $2^{-\Omega(n)}$, for every $k$ (§3.5). Density budgets are dead without a multiplicity bound; with multiplicity $K\ge3$ there is no counting relief at $k=5$ ($M^3\ge N$ at $M=n^{5/3}$).
4. **Proved: Target 4.2 / tiling bookkeeping at $k=5$** (§3.2):
   - $\alpha(\gamma)=\min\{5,1+4/(5\gamma)\}$, below $5/2$ iff $\gamma>8/15$;
   - the layer-sized tiling regime is $\gamma\in[1/5,2/5]$;
   - needed: $h_Q(5)\le c\,2^{(3/5-\eta)L}$, against Cor 2.2's $4/5$ (or $\gamma'<3/8$ in 55's Conj-4.7 regime);
   - counterexample shape: $\gamma\le8/15$, $\delta\ge c^{1/2}$;
   - Question 4.2's window shrinks to $N\lesssim2^{5j/3}$;
   - junk weight $\gtrsim n^{3/5}$;
   - the $k=5$ and $k=3$ Targets are incomparable.
5. **Proved: barriers.**
   - The Delsarte cap ($4/5$) and local richness ($\alpha=5$) persist.
   - The flag cap ($\alpha\ge2$) is no longer fatal, but the flag recursion gives only $\alpha_5\le1+\alpha_4$ (§3.3).
   - Padding and the rank-certificate wall are $k$-independent and persist.
6. **Proved: the near-full track is $k$-blind** (§3.6(a)). 47 Thm 5.2(1) and Prop 5.3 do not depend on $k$: hyperplane families need 47.1($\epsilon<1/2$) at $k=5$ exactly as at $k=3$. **Sketch:** PCC at $T=n^{3/5-\epsilon}$ implies 47.1($\approx0.3$) (§3.6(b)).
7. **Proved: straightening at $k=5$** (§3.7).
   - *Class theorem:* if the span has any stabilizer basis with $\lambda_{\min}\ge M^{-\beta}$, $\beta<3/2$, then $M\ge n^{5/(1+\beta)}$. This covers towers and polynomially ill-conditioned families.
   - *But* a universal $\Lambda^+(r)\ge r^{-\beta}$ for any finite $\beta$ implies $\chi(T^{\otimes m})\ge2^{\Omega(m)}$, so the "$k=5$ opening" of the $\Lambda^+$ route is Bravyi–Gosset-hard. Only $\mu$ (target-relative) is realistic.
8. **Squaring** (42/45): phase-blind methods are safe at $k=5$ only under robust $\beta_D(5)>4$. Q 6.2 is open at $k=5$.

**Best exponent at $k=5$.** Unconditionally, superquadratic holds only on classes:
- dimension $\le n^{3/5-\epsilon}$, or pairwise intersections $\le n^{3/5-\epsilon}$: $n^{2+5\epsilon}$;
- PCC-type conditioning $\ge2^{-n^{3/5-\epsilon}/2}$ presented (30 Cor 2.2);
- $\le\eta n$ high terms (08);
- multiplicity $\le2$ with dimension $>C\log n$: $\tilde\Omega(n^5)$;
- span conditioning $\ge M^{-3/2+\epsilon}$: $n^{2+\Omega(\epsilon)}$ (new, trivial).

Conditionally: $n^{2.5}$ for $K=2$ (Conj 4.7'), and $n^{2+}$ under the weak Conj 4.7$_5$. Nothing for all approximants.

**Next step.** Target 1 (tiling/divisible codes, layer-sized regime, $\gamma'$ from $4/5$ to $3/5$), with the exact case $P=\Lambda_5$ as the first test. Then Target 2, reusing whatever structure theorem Target 1 produces, charged globally.

**Flags for the parallel agents.**
- **02 (Schur/tiling):**
  - Your regime is $2^L=\Theta(N)$, $c\in[n,n^{2+\epsilon}]$, $\gamma\in[1/5,2/5]$; the target is $\gamma'<3/5$.
  - Delsarte and minimum-distance arguments are provably stuck at $4/5$. Random rich sets have $\alpha=5$ for $\gamma\le1/4$.
  - The cone no longer blocks flag arguments, but a flag proof needs averaged section bounds ($\alpha_5\le1+\alpha_4$ otherwise).
  - The $k=5$ Target does not follow from the $k=3$ one, nor conversely (§3.2(vii)).
  - The exact case $P=\Lambda_5$ is a good first test.
- **03 (bounded multiplicity):**
  - $K=2$ pair traces are free below $n^{5/2}$ (Lemma 3.4.1). Charge anchored pockets globally (exponent $5/4$ on $M+\sum\deg$); per-pocket bounds need $\alpha<3/2$.
  - For $K\ge3$ counting gives nothing at $k=5$ ($M^3\ge N$).
  - Unbounded multiplicity: $O(\log n)$ half-cubes kill density budgets (§3.5(b)).
- **04 (global $a<5/2$):**
  - Every known mechanism is subcritical, so a global statement is not refuted by the zoo.
  - But near-full families are $k$-blind under the coset lemma. A global proof must contain either 47.1($\epsilon<1/2$) (beyond rank certificates) or a new **layer-sensitive** bound for near-full pieces.
  - $\kappa_U\le M^{5/2-\epsilon}$ is informative only as "$\kappa_U=o(N)$ at $M=n^{2+\epsilon}$".
  - Phase-blindness is safe only under robust $\beta_D(5)>4$.
- **05 (straightening):**
  - Universal $\Lambda^+$ with any polynomial rate is BG-hard (§3.7(b)); work with $\mu^+$ (target-relative) or with class forms.
  - Known $\mu$/tower exponents ($\le0.54$) are far below $3/2$.
  - 23 Thms 3.1–3.2 say you will need the low/high angle (band) bound of 05 Cor 2.4.
  - PCC-type conditioning statements at $T=n^{3/5}$ inherit single-flat hardness (47.1($\approx0.3$)).

**What I need from other routes.**
- A referee check of §3.5(b) (the half-cube family: Chernoff constants, and the private fraction under the conditioning $y_{a_i}=b$) and of §3.6(b), the Sketch "PCC implies 47.1" (whether tame classes can absorb single-flat point-capturing clusters without conditioning).
- Numerics, if a box is available: the exact partition number of $\F_2^n\setminus\Lambda_5$ for small $n$, and $E(7)$ (the $\sigma<5/2$ question needs $E(h)\ge2^{0.4h}$, i.e. $E(7)\ge7$).

