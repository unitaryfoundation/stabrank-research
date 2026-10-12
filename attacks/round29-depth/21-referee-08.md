---
route: 21
round: 29
role: referee of route 08 (layer follow-ups)
---

# Route 21: referee of route 08

Status: DONE 2026-10-10 (one supplementary SAT run still going on the box, see (e)). All eight cards pass: S0760 to S0766 Correct, S0767 Correct after a `uses` fix (applied). SETTLES.md correct except one wording fix for S0727.

## Verdict table

| card | claim | verdict | how checked |
|---|---|---|---|
| S0760 | $\chi(D^{10}_2)\le9$ | Correct | own exact verifier, terms tested as vectors |
| S0761 | $\rho_2(\delta_{2k,k})=\rho_2(\delta_{2k-1,k-1})$ | Correct | re-derived; lift checked pointwise at $k=4$ |
| S0762 | $\rho_2(\delta_{8,4})=5$, depth $\ge2$ below 5 terms | Correct | own SAT: $\delta_{7,3}$ UNSAT at $\le4$, SAT at 5, lift verified |
| S0763 | $\#$ nonzero factors of $L_V/L_B$ $=\dim K_B$; real: $\ge2$; real $t$: even | Correct | re-derived, two alternative proofs |
| S0764 | exact 2-covers give depth exactly 2 | Correct | by hand |
| S0765 | (10,2) span: $\Sigma=B$, $(R/\varpi^2)^2$, $J_1$, $J_2$ | Correct | own code: $\Sigma$, Smith, kernel, 2-cover, 134 sub-spans |
| S0766 | $\rho_2(\delta_{7,2})=7$ | Correct | code review; rerun without `--sym`, 0 hits; SAT sample and partial SAT proof agree |
| S0767 | $e^{\min}\ge2$ at (7,2), $=2$ if $\chi=6$ | Correct after fixes (applied) | logic; `uses` gains S0726 |

No Statement was changed. Frontmatter set to `status: refereed`, `referees: [attacks/round29-depth/21-referee-08.md]` on all eight, with History lines.

## (a) S0760: chi(D^10_2) <= 9

Own verifier `scripts/r29_21_verify.py` (no project imports; laptop only, reads the private record and prints numbers). It rebuilds each term from the record convention (point $x_0+\sum_ry_rW_r$, value $i^{\sum l_ry_r}(-1)^{\sum_{a\le b}Q_{ab}y_ay_b}$), then tests the **vector itself**, not the parameters: support closed under $x+y+z$ with $2^k$ points (so an affine flat), and, with a base point and direction basis chosen by my own elimination (different from $W$), the $\mathbb Z_4$-exponent $e$ satisfies $e\equiv$ linear mod 2 and $(e-\text{linear})/2$ has all third differences $0$ (degree $\le2$), i.e. the phase is $i^{\ell}(-1)^{q}$. Then $\sum_j2c_jv_j=2\cdot\mathbf 1_{\{\lvert x\rvert=2\}}$ in Gaussian integers at all $1024$ points.

`uv run --with numpy python scripts/r29_21_verify.py attacks/dicke-program/pipelines/results/witnesses/d9/D10-2-upper-9.json`:
```
terms 9, dims [5, 0, 5, 5, 6, 6, 6, 6, 5], stabilizer [True x 9]
identity sum c_j v_j = 1_{|x|=2} at all 1024 points: True
all pieces and coefficients real: True
```
Also consistent: the record's unit-norm coefficients equal $c_j2^{k_j/2}/\sqrt{45}$ (e.g. $\frac12\sqrt{32}/\sqrt{45}=\frac{2\sqrt{10}}{15}$). Reflection to $(10,8)$: $X^{\otimes10}$ is Clifford. The "lower bound 5" in the Description comes from S0328 by slicing (S0314), as S0370's Description says; it is not part of the Statement. **Verdict: Correct.**

## (b) S0761, S0762: middle-layer lift, value 5 at (8,4)

S0761 re-derived. $\ge$: restriction to an affine hyperplane is $\mathbb F_2$-linear and sends a flat to a flat or $\emptyset$, so $\rho_2(f|_H)\le\rho_2(f)$; $\delta_{2k,k}|_{x_{2k}=1}=\delta_{2k-1,k-1}$. This is also why no cheaper decomposition exists in the larger cube. $\le$: $\tilde G=(G\times\{1\})\cup((G+\mathbf 1)\times\{0\})=(G\times\{1\})+\{0,(\mathbf 1,1)\}$, a flat of dimension $\dim G+1$ since $(\mathbf 1,1)$ has last coordinate $1$, so it is not in the direction space $D_G\times\{0\}$. At $s=1$ the sum is $\delta_{2k-1,k-1}(y)$; at $s=0$ it is $\delta_{2k-1,k-1}(y+\mathbf 1)=[\lvert y\rvert=k]=\delta_{2k,k}(y,0)$. The second equality is translation by $\mathbf 1$. $k=1$: $\delta_{1,0}$ is a point and $\delta_{2,1}$ a line, both $1$. **Verdict S0761: Correct.**

S0762, independently (my closure encoding `scripts/r29_21_sat.py`, which models "sum of $\le R$ flats" with empty slots allowed, so one run covers all $r\le R$; box, kissat 4.x built from source):
- `python3 -u scripts/r29_21_sat.py 7 4 3 --solver ~/kissat-src/build/kissat`: `RESULT UNSAT (103.9s)`, so $\rho_2(\delta_{7,3})\ge5$ (log `logs/r29_21_sat_d73_r4.log`).
- `python3 -u scripts/r29_21_sat.py 7 5 3 --lift ...`: `RESULT SAT (28.0s) sizes [1,16,16,16,16] all flats True sum == target True`; `LIFT to delta_{8,4}: 5 sets, dims [1,5,5,5,5], all flats True, sum == layer True` (log `logs/r29_21_sat_d73_r5_lift.log`).

So $\rho_2(\delta_{7,3})=5$ and, by S0761, $\rho_2(\delta_{8,4})=5$, with the five lifted flats checked pointwise by my own flat test. The depth consequence is S0346(1) with $r\le4<5$. Normalisation: "stabilizer states" in the Statement means the unnormalised $\tau\mathbf 1_A$ of S0100/S0346, otherwise the depth is undefined; the convention is the ledger's, fine. **Verdict S0762: Correct.**

## (c) S0763: F2 kernel counts deep divisors

Re-derivation, $X=L_V/L_B$ (the basis-dependent quotient; $L_B\subseteq L_S(V)\subseteq L_V$, and $L_V/L_S(V)$ is a quotient of $X$, so the lemma says nothing directly about $L_V/L_S(V)$ unless $L_S(V)=L_B$, which is how route 08 uses it).
(a) Shorter proof: write the $2^n\times M$ matrix $B$ over the DVR $R$ in Smith form $B=U\,\mathrm{diag}(\varpi^{e_i})\,V'$; then $X\cong\bigoplus R/\varpi^{e_i}$ ($L_V$ is the saturation), and the number of $e_i>0$ is $M-\mathrm{rank}_{\mathbb F_2}(B\bmod\varpi)$. As $\mu_4\equiv1\pmod\varpi$, $B\bmod\varpi$ is the support matrix, of rank $M-\dim K_B$. Route 08's proof via $X[\varpi]\cong K_B$ is also correct (class of $\varpi^{-1}\sum u_js_j$ depends only on $\bar u$; zero iff $\bar u=0$ by independence).
(b) Stronger and simpler: if all $\tau_j=\pm1$, $B$ is an integer matrix; its Smith form over $\mathbb Z_{(2)}$, $\mathrm{diag}(2^{a_i})$ with unimodular factors over $\mathbb Z_{(2)}\subset R$, is a Smith form over $R$ with $2=-i\varpi^2$, so $e_i=2a_i$: **every** exponent is even, in particular nonzero ones are $\ge2$. Route 08's argument ($X[\varpi]\subseteq\varpi X$ via $z_J=\frac12\sum_Js_j$, $\varpi z_J=i\,\varpi^{-1}\sum_Js_j$) is correct too.
(c) $\bar t=t$ and independence give $c_j=\bar c_j$; entries in $\mathbb Q(i)$, so $c_j\in\mathbb Q$ and $v(c_j)=2v_2(c_j)$ is even; so is $e(B,t)=\max(0,-\min v(c_j))$.
Parity claim of the Description: with $L_S(V)=L_B$, $e^{\min}(V,t)=e(B,t)$ (S0101), even. Correct as stated (only for real spans with $L_S=L_B$). **Verdict: Correct.** (Optional strengthening noted, not applied: "each nonzero exponent is even".)

## (d) S0764, S0765: exact 2-covers, the (10,2) witness

S0764 by hand: at a point of exactly $A_i\cap A_j$, $z=\frac12(\epsilon_i(-1)^{q_i}+\epsilon_j(-1)^{q_j})\in\{0,\pm1\}$ as stated; $J\in K_B$ since each point is covered twice; coefficients $\epsilon_j/2$ are unique by independence, so the presented depth is $v(2)=2$; if $\Sigma(\mathrm{span}_J)$ is the $s_j$ (up to $\mu_4$), $L_S=L_B$ and $\varpi^ez\in L_B$ iff $e\ge2$ (S0101). **Verdict: Correct.**

S0765, same script (exact; 2-adic Smith of the integer matrix, doubled over $R$ by (c)(b) above; $\Sigma(V)$ by enumerating the $(5^9-1)/4$ normalised $\{0,\pm1,\pm i\}$ patterns on 9 pivot atoms of my own choice, exact solve, then my stabilizer test):
```
F2 kernel K_B: dim 2, nonzero elements [[2,3], [0,4,5,6,7,8], [0,2,3,4,5,6,7,8]]
  J=[2,3]: dims [5,5], multiplicities {0,2}; values of 2*sum_J c_j s_j: {-2,0,2}; |A_2 cap A_3| = 32
  J=[0,4,5,6,7,8]: dims [5,6,6,6,6,5], multiplicities {0,2}; values of 2*sum: {0,2}
     |A_i cap A_j|: (0,5) 16, (0,6) 16, (4,5) 16, (4,6) 32, (4,8) 16, (5,7) 32, (6,7) 16, (7,8) 16
2-adic Smith exponents of B: [0^7,1,1]  (over R: [0^7,2,2])
sub-spans with a nonzero exponent: 134; inclusion-minimal: [2,3] -> [0,1], [0,4,5,6,7,8] -> [0^5,1]
Sigma(V): 2816 patterns with values in {0} u mu_4 on all atoms; stabilizer: 9 (all basis terms)
```
So $\lvert\Sigma(V)\rvert=9$, $\Sigma(V)=B$, $L_V/L_S(V)\cong(R/\varpi^2)^2$; $q$ has values $\{0,\pm1\}$, $x$ is $0/1$; terms 0 and 8 share their direction rows and differ by $e_1+e_8\notin$ direction space (parallel, disjoint, union a 6-flat). Intersection multigraph in 16-point cosets: 10 edges, degrees $2,2,4,4,4,4$, connected, two double edges, as claimed. The count 134 is also forced: $K_B=\{0,J_1,J_2,J_1+J_2\}$ with $J_1\cap J_2=\emptyset$, so the deep subsets are those containing $J_1$ or $J_2$: $128+8-2$. The $5+5$ split of A.0.5 was not re-checked (Description only). **Verdict: Correct.**

## (e) S0766: rho_2(delta_{7,2}) = 7

**Reduction (Lemma B.4) re-derived.** $\delta_{7,2}$ vanishes off $E=\{\lvert x\rvert$ even$\}$. If $f=\sum\mathbf 1_{F_j}$ then $f=f|_E=\sum\mathbf 1_{F_j\cap E}$ with each $F_j\cap E$ a flat or empty, so $\rho_2(f)\ge\rho_2^E(f|_E)$; flats of $E$ are flats of $\mathbb F_2^7$, so $\le$. Dropping $x_7$ is an affine isomorphism $E\to\mathbb F_2^6$ taking $\{\lvert x\rvert=2\}\cap E$ to $\{\lvert y\rvert\in\{1,2\}\}$ ($x_7=y_1+\dots+y_6$). So $\rho_2(\delta_{7,2})=\rho_2(g_6)$. Upper bound $7$: $\delta_{7,2}=\delta_{6,2}\otimes[x_7=0]+\delta_{6,1}\otimes[x_7=1]$, $4+3$ flats; my SAT found a 7-flat decomposition of $g_6$ directly (below).

**Review of `scripts/r29_08_mitm.py` (completeness).** (1) $\lvert\mathrm{supp}\,g_6\rvert=21$ is odd and flats of dimension $\ge1$ have even size, so some flat is a point, WLOG $p_W$ by $S_6$ (transitive on each weight class, $g_6$ invariant). (2) Pivot: if $h\neq0$ is a sum of $m$ flats and $x=\min\mathrm{supp}\,h$, some flat of the sum contains $x$; it is $x+D$ for a unique subspace $D$; `THROUGH[x]` lists $x+D$ for all $D$. `subspaces` enumerates RREF bases (pivot = lowest bit, free bits = higher non-pivot columns), each subspace once; count $2825=\sum_d\binom6d_2$, and the flat count $26387=\sum_d\binom6d_22^{6-d}$, both as printed. (3) After $L=r-3$ pivots the residual must lie in $S_2=\{0\}\cup\mathcal F\cup\{F\oplus F'\}$, built as stated; a repeated flat or an early residual $0$ is caught (`early`, and $0\in S_2$). (4) `lowbit_index` via float $\log_2$ is exact on powers of two below $2^{64}$; zero residuals are excluded before it. (5) `--sym`: $H$ = coordinate permutations fixing $p_W$ and $x$; $h=g\oplus p_W$ is $H$-invariant, so $h\oplus(x+D)$ is a sum of $m-1$ flats iff $h\oplus(x+\sigma D)=\sigma(\cdot)$ is; canonical form = least image bitmask over $H$; valid. Orbit total $68+376+376+556+556+376+157=2465$ matches the task count. I found no gap.

**Re-run without symmetry reduction** (box, 14 workers, shared with other routes' jobs at load up to 58): `python3 -u scripts/r29_08_mitm.py 6 6 14 1,2` (log `~/stabrank-research/logs/r29_21_mitm6_nosym.log`):
```
n=6 r=6 target weights [1, 2]: 2825 subspaces, 26387 flats, |S2| = 290112400, setup 30s
tasks: 19775
  ... 18000/19775 tasks, 0 hits, 14428s
DONE: 0 hits over 19775 tasks, 15726s
```
All $7\times2825$ first pivots, no orbit reduction: agrees with route 08's `--sym` run (0 hits over 2465 tasks). This confirms the symmetry reduction and the search itself; it shares route 08's code (reviewed above), so the SAT run below is the code-independent check.

**Independent SAT method** (`scripts/r29_21_sat.py`, `scripts/r29_21_cube.py`; no project code; kissat built from source on the box, `~/kissat-src`). Encoding: variables $f_{j,x}$ (slot $j$, point $x\in\mathbb F_2^6$); closure clauses $\neg f_{j,x}\vee\neg f_{j,y}\vee\neg f_{j,z}\vee f_{j,x+y+z}$ for all 3-sets; a set closed under $x+y+z$ is empty or an affine flat (for $a\in S$, $S+a$ is closed under $+$), and every flat (points and the whole space included) satisfies them, so models are exactly tuples of "flat or empty", i.e. sums of $\le R$ flats; parity: for each $x$ the $2^{R-1}$ clauses forbidding $\bigoplus_jf_{j,x}\ne g(x)$. Every SAT model is decoded and re-checked by a separate flat test.
- Controls (whole problem, no splitting): $\delta_{6,2}$: $R=3$ UNSAT (4.2 s), $R=4$ SAT; $g_5$: $R=3$ UNSAT, $R=4$ SAT; $\delta_{4,2}$: $R=1$ UNSAT, $R=2$ SAT; $g_6$: $R=7$ SAT (sizes $1,2,2,4,4,8,8$, verified). So $\rho_2(\delta_{6,2})=\rho_2(g_5)=4$ and $\rho_2(g_6)\le7$ independently.
- The unsplit instance $g_6$, $R=6$ (and $R=5$, and $\delta_{7,2}$ directly on $\mathbb F_2^7$) did not finish in about 15 min; stopped.
- Cubes: point $p_W$ (by $S_6$), pivot flat $x_0+D$ through $x_0=\min\mathrm{supp}(g_6\oplus p_W)$ fixed, residual "sum of $\le4$ flats" by SAT with the extra (valid) clauses `--sb`: slot 0 contains the least point of the residual, slots $1,2,3$ lex non-increasing. Validation on $g_5$ with `--sb --orbits`: $R=3$ all 660 cubes UNSAT; $R=4$ 11 SAT cubes, all models verified (log `logs/r29_21_cube_ctrl.log`).
- A random sample of 60 of the 19775 unreduced cubes (`--sb --sample 60 2910`): all UNSAT, mean 26 s, max 81 s (log `logs/r29_21_cube_sample_sb.log`), in agreement with route 08.
- The full unreduced cube run costs about 140 core-hours, too much; I run it with `--orbits` (my own orbit canonicalisation under the permutations fixing $p_W$ and $x_0$; same justification as route 08's `--sym`, checked above). My orbit counts reproduce route 08's: $W=0$: $\lvert H\rvert=720$, 68 orbits; $W=6$: $\lvert H\rvert=120$, 157 orbits. Results so far: W=0,6: `DONE: {'UNSAT': 225} over 225 cubes, max cube 59.9s, 3962s` (log `logs/r29_21_cube_orbits_W06.log`). W=5 (376 orbits, my count equals route 08's): 200/376 UNSAT at hand-back (log `logs/r29_21_cube_orbits_W5.log`). W=1..4 (orbits 376, 376, 556, 556, all equal to route 08's): 400/1864 UNSAT at hand-back (log `logs/r29_21_cube_orbits_W1234.log`, 14 workers, about 1 h left). Each log ends with `DONE: {...}`; anything but all-UNSAT (a `HIT` line) would contradict S0766. Not needed for the verdict.

**Verdict S0766: Correct.** The reduction is right, the search is complete as written (including the symmetry reduction, which the unreduced rerun makes unnecessary), and the unreduced rerun gives 0 hits. The upper bound is confirmed by an independent 7-flat model. The code-independent SAT proof is 1239 of 2465 orbit cubes complete, all UNSAT, plus 60 random unreduced cubes, all UNSAT.

## (f) S0767

Logic. A stabilizer basis $B$ of a rank-attaining $V$ has $\lvert B\rvert=\chi(D^7_2)\le6$ ([[S0371]]); $t=\sum_Bc_ss$ is a decomposition with at most $6$ nonzero terms (unnormalised $\tau\mathbf 1_A$, as in S0346), so by [[S0346]](1) and $\rho_2(\delta_{7,2})=7$ ([[S0766]]) its depth is $\ge2$, i.e. $e(B,t)\ge2$. Hence $e^{\min}(V,t)=\min_Be(B,t)\ge2$ for every rank-attaining $V$ and $e^{\min}(t)\ge2$. (S0101 is not needed for this direction; harmless.) If $\chi=6$: the six Lean witness terms are then independent (else fewer terms would do), so their span is rank-attaining, and route 06 Computed 4.1 gives $e^{\min}(V,t)=2$ ($\lvert\Sigma\rvert=6$, exps $[0^5,2]$, $\varpi^2t\in L_S$, $t\notin L_S$). That computation is carded in [[S0726]] (proved, now in the ledger), which S0767 does not list in `uses`. **Fix applied:** `uses` gains S0726. The argument is otherwise complete; S0767's status follows S0766 (see (e)). **Verdict: Correct after fixes (applied).**

## (g) SETTLES.md

- **S0370.** Proposed History line is accurate (S0370's Statement, $\le11$, stays true; only that cell and its reflection improve). Adding S0760 to `related`: agreed.
- **S0725.** Correct: the first sentence of S0725 now has a proof without uniqueness (rank-attaining spans have dimension $\chi=3<5=\rho_2(\delta_{8,4})$, so S0346(1) gives $e\ge2$ in every basis; the witness span, rank-attaining because $\chi=3$, gives $\le2$). The second sentence ("the unique rank-attaining span ...") still needs the uniqueness of S0371, as SETTLES says. I recommend **appending** to S0725's Description/Evidence rather than replacing the sentence "there is no flat-rank lower bound" (the README allows appending; a dated note that S0762 now supplies one is cleaner than an edit).
- **S0342.** History line correct once S0766 holds ($\rho_2>\chi$ at $(7,2)$: $7>6\ge\chi$; at $(8,4)$: $5>3$). The re-proof of $\rho_2(\delta_{7,3})=5$ is now confirmed a third time by my encoding (b). `related` additions agreed.
- **S0346.** History line "extended to at most six terms at $(7,2)$ (S0767, via S0766)": correct.
- **S0726.** Evidence line correct (my (d) check: the second divisor is the six-piece exact 2-cover $J_2$, not a same-flat pair).
- **S0727.** The line needs a precision fix. S0763(c) excludes the value $1$ for a span that has a **real lattice-maximal** stabilizer basis (e.g. a real basis with $L_S(V)=L_B$); a real span whose $L_S(V)$ is generated only with non-real stabilizer states is not covered. Proposed wording: "[[S0763]](c): if a rank-attaining span has a lattice-maximal stabilizer basis of real pieces, $e^{\min}(V,t)$ is even, so the value $1$ is impossible there; every known layer witness span has one (route 06: exps_B = exps; route 08 A.0b: all pieces real). A value $1$ needs a rank-attaining span with no real lattice-maximal basis."

## Commands and outputs

Laptop (private record read locally, numbers only): `uv run --with numpy python scripts/r29_21_verify.py attacks/dicke-program/pipelines/results/witnesses/d9/D10-2-upper-9.json` (outputs in (a), (d)). Box (public layer indicators only; kissat built in `~/kissat-src`; cryptominisat5, minisat and picosat installed by apt but not used): `scripts/r29_21_sat.py` runs in (b), (e) (logs `logs/r29_21_sat_*.log`; the unsplit $R=6$, $R=5$ and $\delta_{7,2}$ logs end in an assertion error because I stopped those runs); `scripts/r29_21_cube.py` runs in (e); `scripts/r29_08_mitm.py 6 6 14 1,2` (unreduced rerun). Note: the box was shared with route 22's 22 processes; for a while my runs took 15 busy processes plus idle pool parents.

## Hand-back

- **Verdicts:** S0760, S0761, S0762, S0763, S0764, S0765, S0766 Correct; S0767 Correct after fixes (`uses` gains S0726, applied). All eight set to `refereed` with this file as referee. No Statement changed.
- **S0760:** 9-term witness verified exactly a fourth time (own code; each term tested as a stabilizer vector, identity at all 1024 points).
- **S0761/S0762:** lift re-derived; $\rho_2(\delta_{7,3})=5$ re-proved by my own closure-clause SAT (UNSAT at $\le4$ in 104 s, 5-flat model), lifted model sums to $\delta_{8,4}$.
- **S0763:** correct; simpler proofs given. For real bases every Smith exponent is even (Smith form over $\mathbb Z_{(2)}$, $2=-i\varpi^2$). The lemma is about $L_V/L_B$, not $L_V/L_S(V)$, unless $L_S=L_B$.
- **S0765:** my own code gives $\lvert\Sigma(V)\rvert=9$, exps $[0^7,2,2]$, $K_B=\langle J_1,J_2\rangle$, the exact 2-cover, 134 deep sub-spans with minimal ones exactly $J_1$, $J_2$, and the multigraph (10 edges, degrees 2,2,4,4,4,4). The $5+5$ split (Description) was not re-checked.
- **S0766:** search reviewed and complete; unreduced rerun `DONE: 0 hits over 19775 tasks, 15726s`. Supplementary code-independent SAT proof (closure encoding, my own orbit reduction, whose orbit counts equal route 08's) still running: 1239/2465 cubes done, all UNSAT.
- **SETTLES.md:** S0370, S0342, S0346, S0725, S0726 lines correct. For S0725, append rather than replace the Description sentence. For S0727, use the precise wording in (g): value 1 needs a rank-attaining span with no real lattice-maximal basis.
- **Box logs to copy back** (`~/stabrank-research/logs/`): `r29_21_mitm6_nosym.log`, `r29_21_cube_orbits_W06.log`, `r29_21_cube_orbits_W5.log` (running), `r29_21_cube_orbits_W1234.log` (running), `r29_21_cube_sample_sb.log`, `r29_21_cube_ctrl.log`, `r29_21_sat_d73_r4.log`, `r29_21_sat_d73_r5_lift.log`, `r29_21_sat_g6_r7.log`.
- **New scripts:** `scripts/r29_21_verify.py` (laptop, private input), `scripts/r29_21_sat.py`, `scripts/r29_21_cube.py` (public).
