# Round 19: pure math, settle round 18's leads + new ideas (coordinator log)

Started 2026-09-19. The user's rule is unchanged: no computing; "try to prove the questions using math only. you can also try new stuff." There are 15 agents. The shared brief is `00-brief.md`.

| # | file | route |
|---|---|---|
| 01 | `01-parity-bump.md` | re-verify the parity bump; decide $\nu_8(T^{\otimes6})\le5$ (0.387) by proof |
| 02 | `02-n7-A1.md` | $n=7$ survivors A1 $\{4,6,6,6\}$, A2 $\{4,5,6,6\}$: rigidity via repeated descent |
| 03 | `03-t7-lower.md` | $\chi(T^{\otimes7})\ge8$ via (C7) or the pencil; $\ge9$ kills B1–B7 |
| 04 | `04-pencil.md` | Conjecture 3.2 $R^*_n=c_{n+1}$; $\chi(T^{\otimes6})=6$ by hand; $\chi(T^{\otimes8})\ge9$ |
| 05 | `05-overlapping-blocks.md` | decide the overlapping-symmetric-block model (apolarity / designs) |
| 06 | `06-catalysis.md` | catalysed recursions: amortise away, or find a catalyst |
| 07 | `07-cat9-ansatz.md` | the $\mathrm{glue}(a_j,\mathrm{cat}_4)$ ansatz for an 8-term $\mathrm{cat}_9$; 7-term $\mathrm{cat}_9$ |
| 08 | `08-qutrit.md` | qutrit: rank-6 $\Phi_4$ with a hyperplane pair; $T_3^{\otimes3}$ triple targets |
| 09 | `09-descent-cap.md` | potential-function caps for heterogeneous identities via iterated descent |
| 10 | `10-Dj-conjecture.md` | $D_j=2j$ (at least $D_2\le4$); images of $T^{\otimes w}$ |
| 11 | `11-lower-growth.md` | lower bounds: boost $\chi(n)\ge\chi(n-2)+1$ (multi-kill, lifting) |
| 12 | `12-clifford-symmetry.md` | non-Pauli Clifford symmetry ($K$, $J$): symmetry descent, twisted-equivariant constructions |
| 13 | `13-two-adic.md` | 2-adic graded ranks; Hensel-style lifting of cheap reductions |
| 14 | `14-new-resources.md` | $F$-state cats, Dicke/W transfers, weight-periodic twists |
| 15 | `15-referee.md` | referee of round-18 agent claims |

## Log

- 2026-09-19: brief written, 15 agents launched.
- 2026-09-19 **Referee (15) done** (`15-referee.md`). None of the round-18 agent claims is WRONG.
  - CORRECT (90–97%):
    - route 05: singlet gadget, descent criterion, $\nu(T^{\otimes n})\ge\lfloor n/2\rfloor+1$;
    - route 03: Lemma D, Thm 1;
    - route 08: parity bump incl. $\alpha\le\log_25/6$ and $\chi(T^{\otimes8})\le10$;
    - route 11: Thm 1.1 (complex-linear maps only) and Thm 3.4;
    - route 12: pencil theorem and the $\chi(T^{\otimes4})=4$ hand proof;
    - route 02: Lemma 1.1 and the aligned-group lemma;
    - route 07: Thm S and B3.
  - Gaps filled:
    - Route 08: the report did not show $F_j\otimes I$ keeps $\mu_8$ phases; filled by a Gauss-sum argument. The bump applies only from size $t-1\ge n$.
    - Route 05: $\nu(T^{\otimes4})\le3$ needs $\nu(T^{\otimes n})\le\chi(T^{\otimes(n-1)})$.
    - Route 02 still relies on round-13 computer data, now needed only for $\{4,5,6,6\}$.
  - FIXABLE: route 08's §4.5 bumped $n=6$ table. Most patterns die, including the "bumped Fibonacci" $\{1,3\}$. **Lead 1 is exactly the question $\nu_8(T^{\otimes6})=5$.**
  - New by hand: $T^{\otimes4}=F(T^{\otimes3})+$ unit is impossible; this kills route 03's $n=8$ row $\{4,3,3,1\}$.
- 2026-09-19 **Route 09 done** (`09-descent-cap.md`). Sharp caps (about 90%).
  - Uniform descent: every term is deletable, including $d=1$ via cat gluing.
  - Sharper criterion: sorted $d_{(t)}\ge2t-1$ for all $t$ implies impossible, and this is exactly the reach of descent.
  - **$k$-term cap:** $\alpha\ge\log_2k/(2k-2)$. **QPG is optimal among all heterogeneous identities with $\le3$ terms, unconditionally**; equality only at $\{4,4,4\}$.
  - Savings $\le5$: $W\ge1$ (no win).
  - Full classification of 2-term patterns and of 3-term patterns with $d_{(2)}\ge3$.
  - Where descent stops (Proved): the 4-term cap is equivalent to killing exactly $\{4,5,6,6\}$ and $\{5,5,5,6\}$ at every $n$; the savings-$\le6$ cap adds $\{6,6,6,6,6\}$. This locates round 16's Theorem U wall precisely.
  - Suggested next step: prove every $\{4,4,4\}$ identity is QPG-like, which would kill $\{4,6,6,6\}$, $\{5,6,6,6\}$ and $\{6,6,6,6\}$.
- 2026-09-19 **Route 04 done** (`04-pencil.md`). About 92%.
  - $F_n(i)=\chi(\mathrm{cat}_n+iD_n)=c_{n+1}$ (parity picture $g_n$).
  - **$\chi(T^{\otimes n})\ge c_{n+1}$ for all $n$** (tight at $n=6$). So $\chi(T^{\otimes8})\le8$ implies $c_9\le8$ unconditionally, and $c_9=9$ implies $\chi(T^{\otimes8})\ge9$.
  - Pencil Theorem L: $F_n(\lambda)\ge F_{n-2}(\lambda)+1$ for all $\lambda$. This unifies Thm L, route 20 and $R^*_4\ge3$.
  - $XX$ projections: $F_4(1+i)=3$, so exotic labels can be cheap. No term of a 4-term $\mathrm{cat}_7$ is fixed by $-X_aX_b$.
  - The hand proof of $\chi(T^{\otimes6})=6$ reduces to a hand proof of $c_7\ge5$ (the two-level lifting bottleneck).
- 2026-09-19 **Route 03 done** (`03-t7-lower.md`). No proof of $\chi(T^{\otimes7})\ge8$, but a reduction from 7 to 5 qubits.
  - The pencil route is capped at 7 for $n=7$, since $R^*_7\le c_8=6$.
  - Thm 2.3: a 7-term $T^{\otimes7}$ has 7 pairwise distinct labels, at least one of them exotic (outside $\{0,\infty,\pm1,\pm i\}$).
  - Lemma 3.1: the projection bound holds on every pencil point.
  - Lemma 3.2: descent maps labels by $\lambda\mapsto\lambda$ or $i/\lambda$ uniformly.
  - Thm 3.3: $\chi(T^{\otimes7})=7$ forces an optimal $T^{\otimes5}$ decomposition with an exotic label. So **$\chi(T^{\otimes7})\ge8\Leftarrow$ (E5): $\chi(\mathrm{cat}_5+\mu D_5)=6$ for all exotic $\mu$.**
  - Conjecture X: exotic rational pencil points have the same rank as $T^{\otimes n}$.
  - Checking (E5′) against the complete rank-6 $T^{\otimes5}$ list would settle it (a lookup).
- 2026-09-19 **Route 12 done** (`12-clifford-symmetry.md`). Negative.
  - $(I+K)/2=\lvert T\rangle\langle T\rvert/2$, so $K$-descent is just contraction with $\langle T\rvert$ and is weaker than the bridge.
  - **Parity theorem (90%):** a unitary Clifford fixing $T^{\otimes n}$ with odd $\omega$-phase swaps $\mathrm{cat}_n\leftrightarrow D_n$ and has no stabilizer eigenvector with eigenvalue 1. So no unitary swap symmetry admits termwise-invariant decompositions; all sharing is antiunitary ($J$).
  - Twisted groups are classified. The suggested twists are permutations in disguise. Twisted involutions force $r\ge\min(2\chi(n-2),2c_n)$.
  - No twisted transitive group works at $n=9$ (85%).
  - Open: order-4 twists at $n=8,9$ (hand bound only $r\ge6$).
- 2026-09-19 **Route 06 done** (`06-catalysis.md`). Negative.
  - Catalysed and plain identities have the same infimal rate.
  - Transfer theorem: a catalysed identity becomes a plain one with savings $d_j+c(R)-c'_i$. Iterating amortises the catalyst.
  - $c(R)\le\nu(R)\le c'(R)$, and the gap is 0 iff $R\cong T^{\otimes c}\otimes$ stabilizer; any other catalyst loses $\ge1$ per term.
  - Nullity descent: route 05's criterion survives catalysis unless a small-saving term has **all** its checks on the catalyst alone. That is the only escape.
  - A catalysed Fibonacci needs a Pauli-free catalyst with gap $\ge2$.
  - Erratum to round-18 route 14, Entry 4: the check must fix the term, not $R$.
  - Open (computation): $R=\mathrm{cat}_6$, $n\le7$, a non-product $d=2$ term fixed by a 2-dim group on the catalyst only.
- 2026-09-19 **Route 14 done** (`14-new-resources.md`). Negative (about 95%).
  - Expansion lemma: fixed-size resources (W, Dicke, $F$-powers, $F$-cats) count as their stabilizer rank in heterogeneous recursions, so round-18 caps apply.
  - $F$-cats also stop at $m\le6$, since the wall is Vandermonde (6 octahedral vertices), not the phase order. The gluing bra is $\langle\Phi^+\rvert(I\otimes H)$, giving the same rate as QPG. $F\to T$ by one map is impossible ($\sqrt2\notin\mathbb Q(\zeta_{12})$).
  - Dicke transfers are exact only if they cost $\ge S(n)$; $\omega$-aware Dicke pieces are circular.
  - Open finite target: terms symmetric on all but one qubit (exists iff $m\le11$). $T^{\otimes11}$ in $\le20$ or $T^{\otimes10}$ in $\le15$ such terms would win. Proved $r\ge m-5$; dictionary size $O(m)$. Estimated $\le5\%$.
- 2026-09-19 **Route 02 done** (`02-n7-A1.md`).
  - **A1 $\{4,6,6,6\}$ and B1 $\{5,6,6,6\}$ are dead** by unit accounting: $\nu\le5<\nu(T^{\otimes7})=6$ (round-13 computer value). **Erratum:** the round-18 synthesis wrongly called A1 the "most plausible" lead; route 02 of round 18 had already listed it as dead by $\nu$.
  - Independent kill: the 3-cheap set of $T^{\otimes7}$ (140 Paulis) contains no isotropic group of dimension $\ge3$ (hand lemma).
  - Descent cannot decide: all descendants exist, and the odd chain $\nu(T^{\otimes(2k-1)})=k$ sits on the boundary.
  - Hand tool: $\nu(\psi\otimes T^{\otimes m})\ge\nu(\psi\otimes T^{\otimes(m-2)})+1$.
  - **A2 $\{4,5,6,6\}$ still open**, but its structure is forced: $\nu$-tight, pairwise signed-disjoint groups, $Z$/$X$/GHZ-type groups. Needs a joint 2-cheap lookup. Estimated $<5\%$.
- 2026-09-19 **Route 01 done** (`01-parity-bump.md`). **Lead 1 closed negatively** (88%; inherits round 13's computer $\nu(T^{\otimes7})=6$).
  - Unit pairing (Lemma 2.1): the lift $L_n$ sends $\mu_8$ units to units for even $n$, so $\nu_8(T^{\otimes2j})=\nu_8(T^{\otimes(2j+1)})$. Hence $6=\nu(T^{\otimes7})\le\nu_8(T^{\otimes6})$, and no $\mu_8$ 5-unit $T^{\otimes6}$ exists.
  - QPG's 3-pair $T^{\otimes5}$ is the lift of the 3-unit $T^{\otimes4}$.
  - Thm 3.1: the bump is not a new mechanism. A $\mu_8$ identity at $n$ becomes an ordinary identity at $n+1$ with savings $2\lceil d_j/2\rceil$. Bumped survivors reduce to A1 at $n=7$, which is dead (route 02).
  - Conjecture: $\nu_8(T^{\otimes n})=c_{n+1}$.
- 2026-09-19 **Route 05 done** (`05-overlapping-blocks.md`). Lead 3 still open.
  - Reduction confirmed, with two cleaner forms:
    - weight-function form $\sum_jh_j(\lvert x\cap A_j\rvert)=1$, where $h(w)+h(w+4)=0$ in the interior;
    - $T$-centred form: stabilizer points are the roots of $t^6-5t^4-5t^2+1$, with an order-6 recurrence.
  - Exact criterion: no solution iff some multilinear $\Phi$ with $\Phi(0)=1$ vanishes on all $t_p\mathbf1_{A_j}$.
  - Corrections to route 13 of round 18: non-$T$ logicals cost 2 terms; "block $\ge14$" holds only for triple-$T$ blocks (single-$T$ blocks from $a=10$).
  - Proved:
    - $\sum_{\rm live}(5/6)^{a_j}\ge1$;
    - uniform blocks in a ground set $<2a-4$ are dead;
    - block-transitive systems are dead;
    - Steiner systems, projective planes and intervals are dead.
  - **Barrier:** block-blind coordinate restrictions are capped at $6/5$ per coordinate, whereas QPG needs $3^{1/4}$.
  - Estimated 80% that no winner exists.
- 2026-09-19 **Route 13 done** (`13-two-adic.md`). No exponent gain (90%).
  - Graded rank $r_k$, with carries (denominators) allowed. $r_{2k}(T^{\otimes n})$ is the joint $(1-i)$-adic rank of $\mathrm{cat}_n$ and $D_n$.
  - **Every fixed level is cheap:** $r_k\le4$ for $k\le4$ (the mod-4 wall), $r_5=O(n)$, and $r_k=O(n^{k-1})$ in general. So no fixed-depth 2-adic argument gives exponential bounds.
  - Carry-free decompositions need $\ge(n-1)/(2\lceil\log_2n\rceil)$ terms, so carries are forced.
  - No Hensel lifting (obstructions are linear; rank is lower semicontinuous).
  - $\mathrm{cat}_6$ = one depth-2 carry pair plus the level-4 correction $2(\ket{0^6}-i\ket{1^6})$. The template reproduces $c_6=3$, $c_7\le6$, $\chi(T^{\otimes5})\le6$, and does not iterate.
  - Open: is $r_5(T^{\otimes n})$ unbounded?
- 2026-09-19 **Route 08 done** (`08-qutrit.md`). Lead 5 narrowed, not closed. Uses the round-16 computer fact that $\Phi_3$ has exactly 3 optimal decompositions.
  - The fibre decompositions of $K_5$ are explicit pairing splits of $T_3^{\otimes2}$-slices.
  - Rigidity: a mixed term fits an optimal decomposition of at most one fibre.
  - **$(2,4)$ (0.451) is impossible**, as is rank-7 $(2,5)$ with split $(3,1,1)$.
  - $(3,3)$ survives only with one pure term per fibre.
  - Still open: $(3,3)$ (0.474), $(4,2)$ (0.498), rank-7 $(2,5)$ with split $(2,2,1)$. The $n=3$ triple targets were not attempted.
  - Estimated about 8%.
- 2026-09-19 **Route 11 done** (`11-lower-growth.md`). No unconditional increment boost.
  - Correction to the brief: $cn\log n$ is not new; Mehraban–Tahmasbi give $\tilde\Omega(n^2)$ exact. Only pointwise statements like $e(n)=\chi(n)-\chi(n-2)\ge2$ are open.
  - Proved (95%):
    - Level-$e$ separation: every signed Pauli other than $\pm Z^{\otimes n}$ fixes at most $e$ terms.
    - **Multi-kill:** $m$ terms whose Lagrangians share an isotropic $U$ of dimension $\ge m+1$ give $\chi(n)\ge\chi(n-2)+m$ (generalises route 20's Thm A).
  - Caps:
    - pigeonhole cannot force sharing for $r<2^n$;
    - the spread cap: mutually unbiased bases show that no Lagrangian-only argument proves $e(n)\ge2$, so a proof must use that the span contains $T^{\otimes n}$.
  - Cheap-set reduction (circular in general).
  - Conditional: Conjecture P at $n$ and $n-2$ gives $e(n)\ge2$.
- 2026-09-19 **Route 07 done** (relaunched after an output-limit crash; `07-cat9-ansatz.md`). Partly decided.
  - Reduction: the ansatz becomes $\sum_j\alpha_j=1$ on the even cube, a finite system over $\mathbb Q(i)$. In the magic frame it reads $\mathrm{GHZ}_9=\sum_j\iota_j(R^{\otimes7}A_j)$ with $R=HT^\dagger$.
  - Lemmas N and 2F.
  - Contraction identity: $g_{\bar S_j}=a_j+\sum_k\Gamma_{jk}$ gives Criterion PT.
  - Killed: $K_4^{(3)}$, the paw, the star, and any configuration with 5 shared pairs.
  - Open: $C_4=\{123,234,345,135\}$ (cheapest next kill), 3 path-type, 3 triangle-type, and all configurations with $\le2$ shared pairs.
  - Estimated about 10% that a solution exists.
- 2026-09-19 **Route 10 done** (relaunched after an output-limit crash; `10-Dj-conjecture.md`).
  - **$D_2(T^{\otimes m})=4$ and $D_3=6$ (Proved, 85%)** via a singlet reduction and $\mathbb F_2$ good-pair arguments (an $S_3$ parity argument; the Fano plane).
  - $D_j\le2j$ for all $Z$-type (code-state) and echelon groups.
  - Open for $j\ge4$: quantum $\mathbb F_4$-Hamming codes ($[[21,15]]$) have no good pair.
  - Route 09's descent already makes every rate consequence of $D_2\le4$ unconditional. No value of $D_j$ can rule out $\{6,6,6,6\}$, $\{4,5,6,6\}$ or $\{5,5,5,6\}$.

## Synthesis of round 19 (2026-09-19)

**No exponent improvement.** 15 pure-math routes (two relaunched after output-limit crashes). Round 18's open leads are now closed or narrowed; the problem sits at a precisely located wall.

**Leads from round 18, status:**
1. Parity bump: **closed** (route 01; lift pairing gives $\nu_8(T^{\otimes6})=\nu_8(T^{\otimes7})\ge6$; inherits round 13's computer $\nu(T^{\otimes7})=6$). The bump is not a new mechanism.
2. $n=7$ survivors: A1 $\{4,6,6,6\}$ and B1 $\{5,6,6,6\}$ are **dead** by $\nu(T^{\otimes7})=6$ (route 02; an erratum to the round-18 synthesis). A2 $\{4,5,6,6\}$ is open but rigidly constrained.
3. Overlapping symmetric blocks: **open** (route 05). There is an exact criterion, many classes are dead, and a barrier shows block-blind arguments cap at $6/5$ per coordinate. Estimated 80% that no winner exists.
4. Catalysis: **closed** (route 06). Same infimal rate; only $T$-powers are lossless.
5. Qutrit: the best target $(2,4)$ (0.451) is **dead**; $(3,3)$, $(4,2)$ and a rank-7 variant are open (route 08, about 8%).

**New theory (proved):**
- **QPG is optimal among all heterogeneous identities with $\le3$ terms**, and among all with savings $\le5$; in general $\alpha\ge\log_2k/(2k-2)$ for $k$ terms (route 09).
- The 4-term question reduces to killing exactly $\{4,5,6,6\}$ and $\{5,5,5,6\}$ at every $n$. This is round 16's Theorem U wall, located precisely; descent provably cannot decide these.
- $\chi(T^{\otimes n})\ge c_{n+1}$, and the pencil Theorem L $F_n(\lambda)\ge F_{n-2}(\lambda)+1$ (route 04).
- The $\chi(T^{\otimes7})\ge8$ question reduces to (E5), a 5-qubit statement about exotic pencil labels (route 03).
- $D_2=4$, $D_3=6$ (route 10).
- Multi-kill lemma and the spread cap (route 11).
- The unitary-symmetry parity theorem (route 12).
- Fixed-depth 2-adic ranks are polynomial (route 13).
- Resource-family caps (route 14).

**Where things stand.** Every mechanism tried by hand is either capped or reduced to a small finite question:
- $\{4,5,6,6\}$ at $n=7$ (joint cheap-set lookup);
- (E5) against the rank-6 $T^{\otimes5}$ list;
- the overlapping-block linear solve;
- the $C_4$ configuration for $\mathrm{cat}_9$ (hand-killable next);
- the qutrit $(3,3)$ shape;
- the near-symmetric $T^{\otimes11}$ family (route 14).

Pure hand work is now at diminishing returns on the exponent. The wall at $\{6,6,6,6\}$-type patterns (many terms with large savings) is exactly where an exponential lower bound would be needed to show QPG optimal.
