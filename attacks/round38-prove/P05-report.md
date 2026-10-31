# P05 report: isotropy and phantom-immune slicing

Round 38, group P05, date 2026-10-31. Id block S4360-S4369; used S4360-S4366. Proofs: `attacks/round38-prove/P05-note.md`. Cards: `attacks/round38-prove/cards-P05/`. Plan: `attacks/round38-prove/plan-P05.jsonl`.

| card | outcome | target | reason, at most 25 words |
| --- | --- | --- | --- |
| S3066 | B | S3902 (live; with S3693, S3750, S3903, S3904, S3905) | Law 3 uses undefined objects; all sources dead; Laws 1, 4 false without optimality, which no proof uses. Truth for optimal decompositions unknown. |
| S3354 | B | S4364 (new) | "Exact hyperplane" false: lock can be constant on a leaf, explicit example. Depth $+2$ too low. Clause 2 rests on refuted S3348, S3351. |
| S3385 | B | S4361, S4362 (new) | $\hat q_{\mathrm{lock}}$ undefined; line $P^{\in R^\times}\equiv1$, $b=0$ false top-down, explicit decomposition. All other rows proved, including $e_1=2$, by one certificate polynomial. |
| S3388 | B | S4363 (new) | $\mathrm{Ov}^{\mathrm{vis}}$, $d_0^*$ undefined; cites refuted S3386, S3387; size-two cores unproved below depth $+5$. Bounds sharpened and proved; table entries all verified. |
| S3560 | B | S4360 (new) | Clauses 1, 2 true. Clause 3 has no closure threshold, no named ceiling, and readings differ in truth value. Precise web and slicing proved. |
| S3564 | B | S4366, S4365 (new) | Last sentence has no quantifier on $x$: "for all $x$, some $v$" true, "some $v$, all $x$" false at $M=8$. Clause 1 proved. |

New cards:

| card | kind | content | root |
| --- | --- | --- | --- |
| S4360 | theorem | ambient telescoping web, all levels on $A_{T,a}$, slicing inequality | S3560 |
| S4361 | theorem | certificate polynomial slicing on flats of a parity sub-hull | S3385 |
| S4362 | theorem | certificates of degree 1, 2 on deep 3-cells, 4-cells, with explicit lock bits | S3385 |
| S4363 | theorem | $M$-free hull bound; table of $d_0^*(D,k)$; half-density | S3388 |
| S4364 | theorem | leafwise affine leader-pair lock; $M$-free cover of the atoms | S3354 |
| S4365 | lemma | 4-term unit-pivot shift with any pivot | S3564 |
| S4366 | theorem | derivative splitting, weight drop with exact quantifier, counterexample to the swap | S3564 |

## Still open (D)

None in my list by outcome, but S3066 hides an open question; the coordinator may prefer D there.

**Missing lemma for S3066 (if taken as D).** For an optimal decomposition of $D^n_k$, $k\in\{3,5,7\}$, $n\ge2k+2$, and a pair with $\dim A_{12}\ge6$ and quadratic rank $\ge4$: $\Delta q_{12}\equiv0$ on $A_{12}$. Tried: searching the ledger for a step deriving a quadratic part from minimality; none exists. Deleting a vanishing sub-sum does not apply to X3 of R14. A refutation needs a known optimal decomposition with a large overlap; none is known. Law 3 would still have to be re-defined first.

## Flags not chased

1. **Dependents that are live.** Deprecating the roots taints: S3561 (`proved`, uses S3560), S3565 (`stated`, uses S3564), S3389 (`stated`, uses S3385, S3388). Suggested re-pointing, not done since they are outside my list: S3561 to S4360; S3565 to S4365, S4366; S3389 to S4361, S4363. S3565's table column "Min non-zero $|I_1|$" fits the reading of S4366(2). The other users (S3356, S3357, S3359, S3387, S3540, S3544) are already refuted or deprecated.
2. **S3388 preamble has $M=\chi(D^n_k)$.** So the depth-4 example of R18, lifted in the note to $k\in\{3,5,7\}$, is not a literal refutation. Whether optimality rescues clause 2's first sentence at depths $e_{\mathrm{sh}}+3$, $+4$ is unknown. S3985 proves depth $+5$.
3. **Sealed second display of S3388 ($e_1,e_3\ne2$) with invisible pieces allowed.** S4363 proves it under the stronger hypothesis that no high piece meets the hull off $U_{\le T_*}$. With phantom pieces present I did not decide it.
4. **Sharpness of S4362.** $b=4$ in cases (d), (e) comes from a two-point certificate. Whether extra lock bits give $b=2$ there is not chased. No lower-bound examples for $b$ were built.
5. **S4366(3)** is at $M=8$, weight 8. Examples at $M=7$ or at weights 6, 7 were not sought; the sealed claim quantifies over all, so one suffices.
6. **S4360 at $\mu_0\ge9$.** $(\mathrm R^{\mathrm{amb}})$ holds at the Hadamard-type ceiling of S2100(ii). Exact values of $s_{\mathbb R}$ above $8$ are not carded, and the closure threshold grows with it.
7. **S3354's $\tilde L_{12}$.** S4364 treats both fibres of $\ell_{12}$ the same way; route Theorem 6.1 is a different statement and is covered by S3904, S3905 and restatements of S2882, S2883.
8. **`uses` of S3066 stays as is.** It lists S3971, S4261, S4262 and more that only record earlier re-pointing; I changed nothing there.
