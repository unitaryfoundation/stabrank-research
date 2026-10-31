# P03 report: zero-crosstalk and 4-cell extinction

Agent P03, round 38. Id block S4340-S4349; used S4340-S4347. Proofs: `attacks/round38-prove/P03-note.md`. Cards: `attacks/round38-prove/cards-P03/`. Plan: `attacks/round38-prove/plan-P03.jsonl`. Nothing was run. `ledger/`, `attacks/dicke-program/` and `writeup/dicke-proxy/` were not touched.

| card | outcome | target | reason, at most 25 words |
|---|---|---|---|
| S3325 | B | S4340 (deep regime S3672) | Boundary formula $D\tau_{l_4}$ is false: $\tau_{l_4}\overline{\tau_{l_3}}$ takes both signs on one slice. S4340 uses $\tau_{l_3}$, $\tau_{l_1}$ there, on all shells. |
| S3331 | B | S4342, S4343 | $c_0(x)$ undefined, layer points only, residuals omitted. Shifted telescoped web proved; depth $e_{\mathrm{sh}}+2$ fails only at Type $(4)$ Hadamard atoms. |
| S3322 | B | S3673 | $c_0(x)$ undefined, and two readings differ in truth value; S2953 has no such periodicity. Constancy is the refereed S3673. |
| S3323 | B | S4344, S3663 | Sealed $\eta$ lies in the wrong class, clause 1b fails literally by example, 1a overclaims. Corrected shell lock and exclusion proved; clause 3 is S3663. |
| S3332 | B | S4345, S4346 | Type A proved at every $p \ge 3$. Type B index misses slices, and its effective-type claim fails by an S3688 example; core S4346. |
| S3333 | B | S4347, S3925, S3673, S4342 | Item 1 true, 2-cells in S4347. Item 2 assumes $d_u \in R$, $e_{\max} = k-1$, no residual; true form S4342. Barrier undefined. |

New cards, all `status: proved`:

| card | content |
|---|---|
| S4340 | One-term discrepancy and one ambient flat on every atom of a Type $(2+1+1)$ cell, boundary shells included. |
| S4341 | Leader ratio constant on atoms of Type $(2+1+1)$ and $(2+2)$ cells; among cells meeting depth $\ge e_{\mathrm{sh}}+3$, Hadamard atoms occur only in Type $(4)$, at depth $e_{\mathrm{sh}}+3$ or $e_{\mathrm{sh}}+4$. |
| S4342 | Shifted telescoped web on 3-atoms and 4-atoms, exact off unclean low atoms and the unclean part of $\mathrm{Ov}_5$. Settles the accounting S3693 left open. |
| S4343 | Slicing inequality for that web, at the threshold $T^\flat$ of S3931. |
| S4344 | Fourth-piece shell lock on all branches of a top triple, every $e_4 \ge e_{\mathrm{sh}}+1$; pure 3-cell and 4-cell excluded on the primary root. |
| S4345 | Chain cascade: lock, single shallow term, $\mu_4$ shift form, parity injectivity, for every $p \ge 3$. |
| S4346 | Pair collapse on tiered $(2+2+\dots+2)$ cells on all $4^m$ slices; even top multiplicity. |
| S4347 | Indicator constant on any full-web slice of fixed relative phases, and on full-web deep 2-cells. |

## Still open (D)

None of the six cards is D. What the successors leave open:

- Type $(4)$ Hadamard atoms. On such an atom $f = c$ is forced, so an ambient atom correction has depth $e \in \{e_{\mathrm{sh}}+3, e_{\mathrm{sh}}+4\}$. Whether corrections on branch hulls could do better is open: S3666 shows that the parity flat does not separate branches of Type $(4)$.
- A bound on $\mathcal{O}$, $\mathcal{E}_3$, $\mathcal{E}_4$ of S4342. No card bounds them, so these results give nothing yet on S0622 or S0023.

## Flags not chased

1. Deprecating the six cards taints dependents unless re-pointed: S3335, S3336, S3337 use S3331 (and S3337 uses S3332); S3339 uses S3322, S3325. Map: S3325 to S4340, S3331 to S4342 and S4343, S3322 to S3673, S3332 to S4345 and S4346. S3333 uses S3322, S3331, but is itself deprecated here.
2. S3335 could be restated on S4343. I did not attempt it; it is outside this list.
3. S3625 and S3626 use $T_4 = T_*(e_{\mathrm{sh}}+4)$ for all 4-atoms. By S4341 this is needed only at Type $(4)$ cells at two depths, so their caps can be sharpened on other types.
4. Route 04 Theorem 4.4(2), degree $\le 2$ on boundary branches, has no card and rests on S2620, S2945. Not examined.
5. S4340 at $\delta_{34} = 1$, $e_4 = e_{\mathrm{sh}}+2$ uses parity of $\tau_{l_4}\overline{\tau_{l_3}}$ on flats of the same kind as S3930 uses at $e_{l_3} = e_{\mathrm{cut}}+2$. The 3-cell cards could be restated on atoms in the same way.
6. S3920 is a definition card with status `stated`; S4340-S4346 use it, as S3921 and S3931 do.
