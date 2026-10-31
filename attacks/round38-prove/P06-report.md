# P06 report: single-flat log law

Round 38, group P06, ids S4370-S4377 used of the block S4370-S4379. Proofs: `attacks/round38-prove/P06-note.md`. Cards: `attacks/round38-prove/cards-P06/`. Plan: `attacks/round38-prove/plan-P06.jsonl`.

| card | outcome | target | reason, at most 25 words |
| --- | --- | --- | --- |
| S2465 | D | S4373, S4376 | Case 3 $\rho_{\max}\le4$ stays open; radical reduction and rank-4 fibres with four non-Hadamard columns proved. |
| S2904 | B | S4372 | Clause 3 false at rank 5 (explicit $M=7$ family); clause 2 undefined lattice, false lift. Core: S2902, S3794, S3795, S4372. |
| S3463 | B | S4371 | Sealed $s_{\mathbb R}$ tuple false at $m=3,5$; $M=6,7,8$ unproved. S4371 holds the proved clauses. |
| S3406 | B | S4370 | Clause 2 false: $\mathbf 1_Kt'\notin V$ on an explicit family; clauses 1, 3 proved, clause 1 by hand without script. |

New cards, all `proved`:

| card | content | role |
| --- | --- | --- |
| S4370 | Smith form $(0,1,1,1,1,1,4)$ of every rank-7 $P_z$; corank-1 congruence closure at $M=8$ | successor of S3406 |
| S4371 | fibre factorization, true $s_{\mathbb R}$ through 8, real law $M\le8$, $\mu_4$ law $M\le5$ | successor of S3463 |
| S4372 | corank-1 fibre, weight 2 or 4 relation, $\epsilon_0\le2$, gives $a_{\max}\le6$ | successor of S2904 |
| S4373 | $M=6$: non-trivial joint radical gives $a_{\max}\le6$ or a quotient | partial on S2465 |
| S4374 | Pfaffian symbol: necessary conditions for depth $e$, all $M$ | tool |
| S4375 | two independent differences of $\mu_4$ functions: depth at most 4 | tool |
| S4376 | $M=6$, rank-4 fibre with four distinct non-Hadamard columns: $e_B\le6$ | partial on S2465 |
| S4377 | a character pair needs no bound on its own coefficients | tool |

## S2465: the missing lemma

Open family after S3792, S3793, S4373, S4376: $\rho_{\max}\le4$, $\bigcap_l\mathrm{rad}(B_l-B_1)=0$, every ratio a function of the others, no rank-4 fibre with exactly four distinct non-Hadamard columns.

Let $K$ be a fibre of maximal rank, normalised at $0\in K$, and $\Psi=\{g\in V:g|_K=0\}\cap R^A$.

Missing lemma. (a) If $K$ has rank 4 in alternative 1 of S3790: $\varpi^4\big(\Psi\cap(L_B+\varpi^2R^A)\big)\subseteq L_S(V)$. (b) If $K$ is an $H_4$-fibre: $\varpi^2\big(\Psi\cap(L_B+\varpi^4R^A)\big)\subseteq L_S(V)$. (c) If $\rho_{\max}\le3$: statement (a) with a kernel of rank at least 3.

Each implies $\varpi^6L_V\subseteq L_S(V)$, since S3790 gives $\varpi^2t$ or $\varpi^4t\in L_B+\Psi$.

What was tried, and why it stops.

1. Size. S3792 and S3795 bound a single $S$ by its $\ell^1$ norm. With a two-dimensional kernel the coefficient $\kappa$ in $S_2+\kappa S_1$ has no size bound. S4375 replaces size by rigidity of $\mu_4$ modulo $\varpi^3$, which needs the values in $\{0\}\cup\varpi\mu_4\cup2\mu_4$. Weight-4 relations leave this set, for instance $3+i=\varpi(2-i)$.
2. Kernel types at rank 4, alternative 1. Viewed in $AG(3,2)$ the six columns have 4 distinct points (S4376), 5 (a pair and a coplanar quadruple, relation of weight 4 or of profile $(2,1,1,1,1)$), or 6 (three parallel pairs). A valuation chase in the pair-plus-weight-4 type looks to close, with rays and the linear-form digit of Lemma 9.1 of `attacks/round35-repair/W2-A-note.md`. It is not written and not claimed. The other types were not done.
3. Rank at most 3. The kernel has rank at least 3. Whether three differences obey the bound of S4375 is not known to me.
4. $H_4$. S3790 gives only $\varpi^4$ on $c'$, and $\frac14(S_2-uS_1)$ can be integral with support not a flat, so the ray step of sealed Subcase 3a fails, as R02 noted for $\frac12S_k$.
5. Depth analysis. For a dual vector with all coordinates units, $\sum_l\tau_l$ takes values in $\{0,\pm4,\pm4i\}$ or in $\{\pm2\pm2i\}$ after scaling, and S4374 gives more. The casework over $\dim W\le4$ and over unit supports of size 2, 4 is large and was not completed.
6. The row lattice alone cannot suffice: $e_B$ exceeds the log law at $M=4$ on families with $a_{\max}=0$ (S2100, S4241), so a proof must produce rays in the bad cases.

## Flags not chased

- S2904 has live users. S3024 (`refereed`) lists it in `uses`, but its proof uses only rank at most 3 rays (R12, Y8 history), so the edge can be dropped. S3400, S3404, S3405, S3564, S3565 (`stated`) cite S2904(1) or S2904(2): re-point to S2902, S4372, or drop. Without this they go tainted.
- S3404(4) and the closure claims of S3405 rest on the same step; S3404 is flagged by its own History. Not chased.
- S2902 is `refereed` but carries N14's Gap in Case C. S2904(1) is that card. S4372 does not use it, and S4371 avoids it.
- S2901(1) carries N14's Unverifiable. S4370(1) makes the Smith form independent of it. The count of 37 sets and $|P_z|\le8$ still rest on S2162's script.
- S3464 (deprecated) took $\bar e_{\rm acell}$ from S3463: $e_{\max}=10$ at $\mu_0=8$ is below the proved ceiling 12. It is deprecated, so nothing is tainted.
- S2466 and S3224 use S2465: both are refuted already. S3564 uses S2465 too, stated.
