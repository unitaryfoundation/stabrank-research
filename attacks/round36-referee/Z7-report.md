# Z7 report

Round 36 second step, group Z7, id block S4140-S4149 (used S4140-S4147). Referee files N10, N11. Plan: `attacks/round36-referee/plan-Z7.jsonl`, 33 lines. Cards: `attacks/round36-referee/cards-Z7/`. Proofs not in a repository file: `attacks/round36-referee/Z7-note.md`.

## Successors

| root | verdict | new card | what is dropped or corrected |
|---|---|---|---|
| S2783 | Wrong | S4140 | Clause 1 guarded by $Z\ge0$; 2(a) capped at level 130; unused Ov hypothesis gone |
| S2784 | Wrong | S4141 | Clause 3 split: $e_1\ge e_{\mathrm{sh}}+3$ with $\mathrm{Ov}_4(H_{\mathrm{deep}})$ and no $D_k$; $e_{\mathrm{sh}}=0$ with $\mathrm{Ov}_4(H)$ |
| S2825 | Wrong | S4142 | "In particular" dropped; hypothesis of clause 2 read on flats $A_{T\cup\{l'\}}$ |
| S3222 | Wrong | S4143 | $\Delta_3$ at cutoff 2; clause 4 sized; clause 5 needs a layer point; clause 7 sunflower count needs $|E_T|\ge f(k,3)+1$ |
| S3223 | Wrong | S4144 | Forcing of clauses 2, 3 dropped; clause 1 and the facts on the flats kept |
| S2785 | Overclaimed | S4145 | Clause 3 reduced to what the script asserts; run record taken from route 25 section 6 |
| S2827 | Overclaimed | S4146 | Three phrases cut: degree preservation, $D_{k-r_1}$ at $r_1=0$, array shape |
| S3220 | Overclaimed | S4147 | $\tilde D_k$ sentence deleted; $c_l\in\mathbb Q(i)$ stated; S2346 no longer named |

Roots go to `refuted` (the five Wrong) or `deprecated` (the three Overclaimed), each with `superseded_by`.

## Table

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S2783 | none (thresholds are S2782's) | S2785 | deprecate user | S4145 | S4145 cites S2782 for the threshold table; no clause of S2783 is needed. |
| S2783 | name only, in parenthesis | S2962 | drop edge | none | Cutoff is defined in its own Statement; branch (i) is monotonicity of dimension; no proof step invokes S2783. |
| S2783 | route remark only | S2964 | drop edge | none | The remark is outside the sealed text; the card rests on S2962(2). |
| S2784 | clause 2 | S2785 | deprecate user | S4145 | Linear locks stand; S4145 tests S4141(2). |
| S2784 | none | S2963 | drop edge | none | Route 34 section 4 reruns the hyperplane count on $E_0$; S2784 is named only in the Description. |
| S2784 | none | S2982 | drop edge | none | Route 35 never names S2784; $c_j\ge2$ is the hull law. |
| S2784 | none | S3382 | drop edge | none | Route 07 of round 32 never names S2784; the leader lock is S3769. |
| S2784 | aside to clause 2 | S4017 | drop edge | none | W2-L note derives the parity from (0.1), (F2); "(also S2784(2))" is an aside. |
| S2825 | first implication | S3225 | re-point | S4142 | Route A uses the single pruning step only, through S3222(6); the In particular is not used. |
| S3222 | clauses 1, 6 | S3225 | re-point | S4143 | Both stand; $d_{\mathrm{cut}}^{\mathrm{hull}}(3)$ keeps the value $d_4^{\mathrm{hull}}+k+8+\lceil\log_2M\rceil$. |
| S3223 | none | none | no user | S4144 | No live user. |
| S3220 | clauses 1, 2 | S3221 | re-point | S4147 | Uses the slicing inequality and the $D_k(T_*)$ bound, both kept. |
| S3220 | clauses 1, 2 | S3225 | re-point | S4147 | Same two clauses; no use of $\tilde D_k$. |
| S3220 | clause 1 | S3746 | re-point | S4147 | Uses only $D_k(T_*)=O_k((\log n)^k)$. |

S3222's other edges in the deprecated and refuted cards S3464, S3540, S3548, S3553 need no line, and likewise S3220's in S3550, S3552. No card outside S3220 mentions $\tilde D_k$. No card lists S2827.

## `uses` corrections for N10, N11

| card | removed | added | remark |
|---|---|---|---|
| S2780 | S0100, S2100, S2480 | | |
| S2781 | S2241 | | S2421 is Z2's line |
| S2782 | S2142 | | S2420, S2421 Z2's; S2545 Z3's |
| S2783 | S2780 | S2240 | on the refuted root |
| S2784 | S2242, S2780, S2781 | | on the refuted root; S2781 stays in S4141 for the degrees |
| S2820 | S0047, S2140 | | S2420 Z2's; S2540, S2541 Z3's |
| S2821 | S0740 | S2542 | S2540, S2541 Z3's; S2542 has no path back to S2821 |
| S2822 | S2140, S2542, S2820 | | S2541 Z3's |
| S2823 | S2568 | | Z4 may emit the same; marked `doubt` |
| S2824 | S0425 | | S2420, S2421 Z2's; S2541 Z3's |
| S2825 | S2240, S2421, S2422, S2545 | | S4142 uses S2621 for the notation, not S2420 |
| S3220 | S0065, S0623 | | on the deprecated card |
| S3221 | S0065, S3220 | S4147 | S2422 is Z2's. S0047, S0052, S2342, S2343, S2880 enter through S3220 only; left in place |
| S3222 | S2687 | | on the refuted root |
| S3223 | S2560, S2562, S2568 | S3888 | on the refuted root |

S2785, S2827: no correction.

## Real losses

None among live cards. No user needed a false clause.

Claims that no longer stand, none of them used by a live card:
- S2825 "In particular": the downward induction to $O_{\mu_0,k}(\log(nM))$ from a base hypothesis on active cells. S3968 already avoided it.
- S2783(2a) at levels $\ge131$; S2783(1) at $Z<0$.
- S2784(3) with $\mathrm{Ov}_4(H_{\mathrm{deep}})$ at $e=(2,2,1)$, $e_{\mathrm{sh}}=0$.
- S3222(4) without size hypotheses.
- S3223(2),(3) forcing without the term $|L|2^{T_*}$.
- $\tilde D_k$ of S3220. This was the only route to a capacity of order $(\log n)^{\lfloor k/2\rfloor}$, and it is false as a capacity.

## Flags not chased

- S3225 Route A takes $e_3\ge3$, the cutoff-2 locus. Its slicing needs $T_*\ge a_N-1+\lceil7k/2\rceil$ (S2880(3) at $e_{\mathrm{sh}}=2$), and the sealed $T_*$ has $\lceil5k/2\rceil$. Exponents do not change and the card is `stated`, so I left it, marked `doubt`.
- S4143 changes two things N10 did not. Clause 7 carries $|E_T|\ge f(k,3)+1$ from N12. Clause 4 cites S4153, which N10 did not know, and is unaffected by the failure of S2862.
- S4140, S4141, S4143 use S4080, S4090, S4151, S4153, S4156 of Z1, Z2, Z8, read as they stood at this report. If those groups change them, these need a second look. S2861 is no longer used by S4143.
- S4143 keeps S2682, S2681, S2880 as used; they rest on S2401, which Z1 re-points. I did not check those re-points.
- S2962's sealed Statement still names refuted S2783(2) and S2622(2) in a parenthesis, and S2963's Description names S2784. Harmless; recorded in History notes.
- S4145, S4146 list their subjects in `uses`, as the roots do. N12 raises the same point for S2845: such a card is tainted if a subject is refuted.
- S4141 keeps the root's $F_*(T)=\mathrm{aff}(C_T^H\setminus U_{\le T_*})$, the full cell hull. S3760 uses $F_*(T)$ for the in-layer hull. Same symbol, different set.
- Route 25's table has the crossover at $m=116$; the true crossover is $m=131$. Not sealed.
- Route 34 line 282 cites S2783(2) and S2825(2) for $d^{(k)}(A_T)\le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|)$; neither gives it as stated. Not sealed.
- From N10, unchased: S4062 may repeat the capacity problem of S2346's $D_k(T)$; reductions assuming S2149-type hypotheses may repeat the gap S4063 records.
- From N11, unchased: S2561, S2562 cite S0740 for a bound that is the last clause of S1640(b); S2422(2) cites S2142 for $P_T^{\ne0}$; other round-31 computation cards may seal a hard-coded print as S2827 did.
