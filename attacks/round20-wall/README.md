# Round 20: the four-term wall (pure math, coordinator log)

Started 2026-09-19. The user asked for pure math only, focused on option 1 (a new invariant for the wall), with 10 agents attacking from different angles. The brief is `00-brief.md`.

**Target:** kill $\{4,5,6,6\}$ and $\{5,5,5,6\}$ (and ideally $\{6,6,6,6\}$) at every $n$, or construct one.

| # | file | angle |
|---|---|---|
| 01 | `01-rigidity-444.md` | classify $\{4,4,4\}$ / tight 3-term identities as QPG-like; use the rigidity against the descendants of the 4-term patterns |
| 02 | `02-two-sided.md` | two-sided descent: use the $\Pi_{+Q}$ sector and several checks at once; two-level lifting |
| 03 | `03-galois-labels.md` | Galois label/pencil theory for images; cost at each $\lambda$ |
| 04 | `04-symplectic-geometry.md` | $\mathbb F_2$-symplectic configurations of the four check groups |
| 05 | `05-bootstrap.md` | self-consistency of iterated recursion-generated decompositions at large $N$ |
| 06 | `06-minimal-n.md` | size-reducing operations and pattern dynamics (can the wall be made finite?); hand kills at the smallest $n$ |
| 07 | `07-construct.md` | constructive: reverse descent, build $\{6,6,6,6\}$ / $\{5,5,5,6\}$ / $\{4,5,6,6\}$ |
| 08 | `08-quantitative.md` | coefficient-sensitive budgets: extent, norms, 2-adic valuations |
| 09 | `09-algebraic.md` | stabilizer-relative flattenings, dimension counts, apolarity |
| 10 | `10-referee-wall.md` | referee the round-19 wall claims; normal forms; can the choice of check (not just the term) decide cases? |

## Log

- 2026-09-19: brief written, 10 agents launched.
- 2026-09-19 **Angle 08 done** (`08-quantitative.md`). Negative, with barriers (about 90%).
  - Lemma 1.1: in a wall identity the four terms are linearly independent (3-term sub-patterns are dead), so the coefficients are unique.
  - Heterogeneous amplitude accounting: $\sum_jF^{d_j}/p_j^2\ge\lambda_{\min}$ and a triangle form, with $F=\cos^2(\pi/8)$.
  - **Archimedean barrier:** the extent-type per-saving factor is $\ge F$, and $\sum F^{d_j}$ is 1.59 even at QPG, so no norm budget is tight at QPG.
  - $\pi$-adic budget: a max, not a sum; splitting-invariant, so it cannot count terms.
  - Heuristic: a tight invariant needs base $3^{-1/4}$, which no single-qubit constant of $T$ provides, so it must be a counting invariant.
  - Remaining sketch: relax each term to its image code (a purely Pauli/dimension question).
- 2026-09-19 **Angle 05 done** (`05-bootstrap.md`). Negative (about 95%).
  - Iteration gives a 4-ary tree with shared check groups. The pattern level is inert: not-dead patterns are closed under iteration and forced descents.
  - The rank level is inert: projections of iterated decompositions are valid decompositions. A clash would need an outside exponential bound (Theorem U), and iteration discards the "only 4 terms" information.
  - Hostile test (assume iterates are optimal): all three targets pass, while Fibonacci fails.
  - Necessary conditions:
    - no term has a weight-1 check, except the $d=6$ term of $\{5,5,5,6\}$;
    - cross-level separation (also holds for QPG).
- 2026-09-19 **Angle 02 done** (`02-two-sided.md`). Negative; route 09's barrier extends to two-sided descent (85%).
  - Multi-check sectors are equivalent to single-check descents; the only extra content is $A_1=P_{\chi_0}(T^{\otimes n}-B)$.
  - The singlet gadget on the $+$ sector gives null identities that pin $\sum A_i$ to the Galois pencil. Everything derivable lies below $\{4,4,4,4\}$, which is realized.
  - Local Kraft kills for product bras on $\le3$ sites, e.g. $A_1,A_2$ in $\{4,5,6,6\}$ cannot carry $-Z_1Z_2$ and $-Z_2Z_3$.
  - Counting cap: every sector/joint-rank invariant follows from the single-check bound.
  - $ZZ$ phase mismatch gives $r_B\ge2\chi(n-2)-4E$, empty for the wall patterns. This explains why lifting worked for $c_7$ but cannot reach all $n$.
  - A kill needs a rigidity theorem (e.g. for $\{2,2\}$ or $\{3,4,4\}$ identities) or Theorem U.
- 2026-09-19 **Angle 01 done** (`01-rigidity-444.md`). No kill; new structure (about 85%).
  - Zero-slack rigidity: a term that ends a descent chain with zero slack is exactly $C(T^{\otimes(n-s)}\otimes\ket{0^s})$.
  - Thm E ($j\le3$): extremal projections use exactly $2j$ qubits. Erratum to round-19 route 10 Thm 2.1: add the condition $a\in C^\perp$.
  - **$\{4,4,4\}$ identities are local:** all stabilizer weights are $\le4$, and every $\{4,4,4\}$ identity is $T^{\otimes(n-c)}\otimes$(core on $c\le15$ qubits). "QPG-like" becomes the finite Conjecture 3.5: $c=5$.
  - $\{6,6,6,6\}$ reduces to cores of $\le42$ qubits.
  - In $\{4,5,6,6\}$ the saving-4 term has weights $\le6$. The $n=7$ lookup of round-19 route 02 shrinks to supports 5–7.
  - Negative: the saving-4/5 terms of the wall patterns escape (near-extremal groups can have unbounded support). Even full QPG rigidity leaves $\{6,6,6,6\}$ needing $\nu(T^{\otimes7})=6$ (computer) and $\chi(T^{\otimes8})\le8$.
- 2026-09-19 **Angle 03 done** (`03-galois-labels.md`). Negative (about 88%).
  - Label torsor $\Theta=\mathbb Q(\omega)^\times/\mathbb Q(i)^\times\cong\mathbb P^1(\mathbb Q(i))$; descent multiplies all labels by an element of $\Omega=\{1,[\omega]\}$.
  - Terminal lemma: Clifford eigenvalues on $T^{\otimes N}$ lie in $\mathbb Q(i)\cup\omega\mathbb Q(i)$. So saving-6 terms of the wall patterns have labels in $\Omega$.
  - All-$\Omega$ identities are the same as pairs of cat identities with shared maps.
  - Barrier: all-$\Omega$ labels satisfy every descent constraint, and pencil counting reduces to $\chi$/$c_n$ counting (Theorem U).
  - An earlier draft's $n=7$ kill was an arithmetic slip; the agent retracted it.
  - Open: Conjecture S ($\Sigma_1$ = the 6 stabilizer points); labels in $\{2,2\}$ identities; invariants of shared-map cat pairs.
- 2026-09-19 **Angle 10 done** (`10-referee-wall.md`). **Lead found.**
  - Round-19 routes 09, 04, 01, 10 CORRECT (90–95%).
  - FIXABLE in route 09: "every descendant is $\{4,4,4\}$" holds only for $\{6,6,6,6\}$ or when the smallest-saving term is deleted. "Excluding $\{(2t-2)^t\}$ is an exponential lower bound" has the implication backwards, **so the 4-term wall is not shown to be as hard as Theorem U.**
  - Normal form: terms are $C_j(\ket{0^{d_j}}\otimes\Pi_{G_j}T^{\otimes m_j})$ with stabilizer dimension $\le6$. So $d=6$ terms have no postselection, $d=5$ at most one, $d=4$ at most two.
  - $\{6,6,6,6\}$ is exactly "$T^{\otimes n}$ in the span of 4 Clifford images of $\ket{0^6}\otimes T^{\otimes(n-6)}$".
  - Rigidity lemma for $d=6$ terms.
  - Robust: no savings- or stabilizer-dimension-only argument decides the wall.
  - **Degeneracy principle (new):** killing three terms at once by commuting checks gives an exact vanishing test. With $D_3=6$, every commuting check triple must project $T^{\otimes n}$ to zero or a $D_3$-extremal state, which general-position groups violate. It also applies to the code-space relaxation.
  - **Next step:** classify rank-3 vanishing groups and $D_3$-extremal groups. Estimated 50% that this kills $\{6,6,6,6\}$.
- 2026-09-19 **Angle 06 done** (`06-minimal-n.md`). No hand kill.
  - Loss/absorption lemma for size reducers. Cheap descent through weight-1 checks: no term of $\{4,5,6,6\}$ or $\{6,6,6,6\}$ has a weight-1 check at any $n$; in $\{5,5,5,6\}$ only the 6-term can, and then it forces an extremal $\{4,4,4\}$ at $n-1$.
  - Multi-kill constraints for size-2 and size-3 reducers.
  - **Barrier (Thm 3.1):** pattern dynamics cannot bound the minimal size for $\{4,5,6,6\}$ and $\{5,5,5,6\}$, since $P-1\le\{4,4,5,5\}$, which is realized at $n=5$.
  - Exception: $\{6,6,6,6\}$ at $n$ gives $\{5,5,5,5\}$ at $n-1$, a genuine one-step reduction.
  - **Leverage:** $\chi(T^{\otimes7})\ge9$ alone kills $\{5,5,5,6\}$ at $n\le7$, $\{6,6,6,6\}$ at $n\le8$ and $\{5,5,5,5\}$ at $n\le7$.
  - $\{4,5,6,6\}$ at $n=6$ reduces to classifying $T^{\otimes4}=$ pair $+$ 2 rays with no single-qubit factor (unfinished).
- 2026-09-19 **Angle 09 done** (`09-algebraic.md`). No kill; barriers plus a new framework.
  - **Monotone barrier (90%):** any subadditive stabilizer monotone kills a wall pattern only if it jumps infinitely often (e.g. $g(N)>2g(N-4)$), which for regular growth is an exponential bound at rate about 0.38. This extends round 7's flattening barrier to all stabilizer maps. A kill must be identity-to-identity (descent-like), not counting.
  - Dimension counts and apolarity are empty.
  - **Code relaxation** (require $T^{\otimes n}\in\sum_jC_j$ with $\dim C_j\le2^{n-d_j}$): descent holds verbatim. New invariant $\rho^\infty_d$: $\rho^\infty_2=2$, $\rho^\infty_4=3$, $4\le\rho^\infty_5,\rho^\infty_6\le6$. **$\rho^\infty_6\ge5$ kills $\{6,6,6,6\}$ and $\rho^\infty_5\ge5$ kills $\{5,5,5,6\}$.**
  - By hand: $T^{\otimes6}$ is not 3 pairs, even with arbitrary coefficients.
  - Local covering lemma: $\sum_j2^{-z_j(b)}\ge1$ for every product basis $b$.
- 2026-09-19 **Angle 04 done** (`04-symplectic-geometry.md`). No kill, no construction.
  - The spread cap covers "coincidence" constraints: a direct-sum configuration meets them all once $2n\ge21$.
  - It does not cover vanishing: $\Pi_{G,\chi}T^{\otimes n}=0$ iff a signed weight enumerator over the $Z$-free elements vanishes (not symplectically invariant).
  - Rank-2 annihilators are local ($\Psi^-$, $\Gamma$ on one pair).
  - **2-term rigidity (Thm 3.4, 90%):** if $T^{\otimes N}=B+B'$ and both check groups have dimension $\ge2$, both are exactly 2-dim with weight-2 checks on a pair or triangle.
  - **$\{4,5,6,6\}$ good-pair exclusion (Thm 4.1):** both 6-groups have dimension exactly 6, and every depth-2 descent killing the 4- and 5-terms lands on $(\mathrm{cat}_2+\omega\Psi^+)\otimes T^{\otimes(n-6)}$.
  - Stops because rank-$\ge3$ annihilators are nonlocal (e.g. $\langle XXXX,YYYY,XXYY\rangle$ annihilates $T^{\otimes4}$).
  - Leads:
    - (1) a pair normal form at size $n$, turning $\{4,5,6,6\}$ into two $\{2,3,4\}$ identities sharing parent terms plus two vanishing conditions;
    - (2) classify rank-3 annihilators (overlaps with angle 11).
- 2026-09-19 **Angle 07 done** (`07-construct.md`). No construction. (One accidental shell pipe into `python3` errored; no computation happened.)
  - Rational ($\mathbb Q(i)$) coefficients fail at small $n$ ($c_n\le\sum c_{m_j}$): rational $\{4,5,6,6\}$ and $\{5,5,5,6\}$ die at $n=7$, rational $\{6,6,6,6\}$ at $n=8$.
  - QPG's $T^{\otimes5}$ = one logical qubit in each of the $X$-, $Y$-, $Z$-GHZ codes.
  - Merging iterated-QPG terms into $T^{\otimes2}$-images fails (no Pauli partners with ratio in $\omega\mu_4$).
  - Block-GHZ product codes give $W\ge1$.
  - The rank-9 $T^{\otimes7}$ is not A2 (its rays fill the $(4,3)$ GHZ grid once each).
  - $\{6,6,6,6\}$ at $n=8$ fills its label budget exactly: $F_8(\pm1)=F_8(\pm i)=c_9$, and it needs $c_9=7$ with every pencil bound tight.
  - The inverse gadget is written as exact coupled slice equations.
  - A $\mu_8$ rank-8 $T^{\otimes7}$ from four $T^{\otimes2}$-images would give $\{6,6,6,6\}$ at $n=8$.
- 2026-09-19 **Angle 11 done** (`11-degeneracy.md`). No kill; locality principle (about 85%).
  - Thm 1.3: an admissible triple either kills $T^{\otimes n}$ or is $D_3$-extremal, with the survivor's commuting checks forming a rank-3 group on the same 6 qubits.
  - Vanishing rank-3 groups: either contain a Bell block, or all sites have rank 2 and support $\le6$ (e.g. $\langle Z_1Z_2,Z_3Z_4,-X_1Y_2X_3Y_4\rangle$).
  - Extremal groups are block products of sizes $(2,2,2)$, $(4,2)$, $(6)$.
  - **Pair locality (Lemma 4.1, all three patterns):** a generic commuting pair of checks from two non-survivor terms has joint support $\le6$. **Spread-out magic is impossible; only magic clustered on about 6 qubits survives.**
  - Negative: a 6-qubit core satisfies the principle automatically, so a kill needs $\chi(T^{\otimes6})\ge5$ by hand (currently computer-only) and the $n=8$ core. Angle 10's 50% estimate revised to under 10%.
  - Next: bound the core of clustered configurations by 8, leaving finite checks at $n=6,7,8$.

## Synthesis of round 20 (2026-09-19)

**The wall stands:** $\{4,5,6,6\}$, $\{5,5,5,6\}$, $\{6,6,6,6\}$ are neither killed nor constructed. 11 agents (10 planned + one follow-up), all pure math.

**What is now known about the wall:**
1. **Counting cannot kill it.** Barriers proved for:
   - norm/extent budgets (never tight at QPG; angle 08);
   - every subadditive stabilizer monotone, i.e. flattenings, catalecticants, Galois ranks (angle 09; would need an exponential-type jump);
   - Galois labels (angle 03);
   - bootstrap / iteration (angle 05);
   - multi-check sectors and two-sided descent (angle 02; everything lies below the realized $\{4,4,4,4\}$);
   - pattern dynamics for bounding the minimal size (angle 06);
   - coincidence constraints (spread cap, angle 04).
2. **Correction (angle 10):** the claim "4-term wall is as hard as Theorem U" had its implication backwards; it is **not** known to be that hard.
3. **What does bite: vanishing / locality.** Exact vanishing conditions are not symplectically invariant (angles 04, 10, 11). They give:
   - 2-term rigidity (angle 04);
   - $\{4,4,4\}$ identities are $T^{\otimes(n-c)}\otimes$(core $\le15$), and $\{6,6,6,6\}$ reduces to cores $\le42$ (angle 01);
   - pair locality: spread-out wall configurations are impossible; only magic clustered on about 6 qubits survives (angle 11);
   - normal forms: stabilizer dimension $\le6$, bounded postselection (angle 10);
   - no weight-1 checks (angles 05, 06).
4. **Convergent picture.** Every surviving wall configuration is essentially a **small core** tensored with idle $T$'s. If the core size can be bounded (target $\le8$), the wall becomes a **finite** set of checks at $n=6,7,8$. These are finite checks, but not hand-decidable with current tools: they need $\chi(T^{\otimes6})\ge5$-type statements, $c_9=7$ tests, and $\nu(T^{\otimes7})=6$.
5. **Most leveraged single facts:**
   - $\chi(T^{\otimes7})\ge9$ kills $\{5,5,5,6\}$ ($n\le7$), $\{6,6,6,6\}$ ($n\le8$) and $\{5,5,5,5\}$ (angle 06);
   - the code-relaxation invariants $\rho^\infty_5,\rho^\infty_6\ge5$ (angle 09);
   - the pair normal form for $\{4,5,6,6\}$ (angle 04).

**Recommended next pure-math step:** a **core-bound theorem**, i.e. that every wall identity is $T^{\otimes(n-c)}\otimes$(core) with $c\le8$. The tools are pair locality (angle 11), the $\{4,4,4\}$ locality proof (angle 01) and 2-term rigidity (angle 04). This would make the wall finite. The finite remainder then needs either hand proofs of small exact ranks or a lifted no-computing rule.

## Write-up (2026-09-20)

Rounds 13 (second half) to 20 are consolidated in `writeup/tclass/note.tex` (builds clean, 23 pp):
- Section 7: Theorem `thm:nu7` ($\nu(T^{\otimes6})\ge5$, $\nu(T^{\otimes7})=6$), the $\nu_2$ fold paragraph, updated target table.
- Section 9: Corollary `cor:sandwich`, $\nu(T^{\otimes n})\le\chi(\mathrm{cat}_{n+1})\le\chi(T^{\otimes n})$.
- New Section 11 (`sec:sym`): symmetric stabilizer states are 4-periodic in the interior (full proof for all $m$ via the CNOT reduction), the window theorem, the block theorem, the exact model results for $\mathrm{cat}_{10}$.
- New Section 12 (`sec:hetero`): stabilizer maps, heterogeneous recursions, projection bound for all $Q\ne Z^{\otimes n}$ (singlet and $\bra{00}$ gadgets), complement bound, descent, the criterion $d_{(t)}\ge2t-1$, the $k$-term cap, optimality of QPG for $\le3$ terms and savings $\le5$, unit accounting, the $n\le6$ statement, Remark on other framings (quoted without proof).
- Section 12.1 (`sec:wall`): the six four-term winners, Corollary `cor:wall`, Proposition `prop:nosharing` (proved), and the round-20 results recorded as claims with a pointer here.
- Open questions: round-17 search results under item 5; new items for the wall / core bound and for (E5).

Not written up: the qutrit campaign (`round16-qutrit/`), the pencil theorem and $D_j$ results, the round-16 caps on structured mechanisms.
