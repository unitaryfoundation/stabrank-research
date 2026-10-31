# Round 36, group Z8: successors and re-pointing

Id block S4150-S4159, used S4150-S4157; S4158, S4159 free. Referee files: `referee-N12.md`, `referee-N13.md`. Cards in `cards-Z8/`, plan in `plan-Z8.jsonl` (41 lines). No `Z8-note.md`: every repair is in a repository file or in the card's Description.

| root | successor | what changed |
|---|---|---|
| S2843 | S4150 | exact density replaced by $\ge\frac14$; index set $\mathcal E$ explicit |
| S2844 | S4151 | cubic bound needs $|E_T|\ge f(k,3)+1$; S2422(2) deleted; branch (H) uses $H\setminus T$ |
| S2861 | S4152 | clause 3 hypothesis on $X=C^{\mathrm{deep}}\setminus U_{\le T_*}$; side condition on $\delta$ dropped |
| S2862 | S4153 | second alternative is $c<r_{12}+\gamma$ |
| S2865 | S4155 | three conditional clauses, no disjunction, no $a_2$ |
| S2842 | S4156 | false inclusion removed; clause 2 for any non-empty $E\subseteq\Omega_T$ |
| S2845 | S4157 | clause 3 says what the script asserts; `uses` empty |
| S2863 | S4154 | mass bound and 4-tuple dropped |

Existing cards reused: S4152 rests on S3681 and S3684 at $m=3$, which already held the lock and the corrected isotropy clause. S4151 uses S4081, S4090. So S4150 to S4157 do not cite S2401, S2402, S2420 or S2541.

## Table

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S2843 | none | S2845 | drop | related | Subject of the script, not a premise. |
| S2843 | (1), form $\widetilde B_l$ | S3360 | re-point | S4150 | Sealed formula uses $\widetilde B_l$; clause 1 stands in full. |
| S2844 | none | S2845 | drop | related | Subject of the script, not a premise. |
| S2844 | none | S3368 | drop | related S4151 | Route 06 Thm 5.1 proof: same-side functional and S2840(3). S2844 only in the preamble. |
| S2844 | (1) Case 2 | S3956 | re-point | S4151 | Route 42 applies S2844(1); stands, with the index set of S3950. |
| S2861 | (3), (2) | S2863 | re-point | S4154 via S4152 | Clause 1 first sentence is corrected clause 3, exactly on $X$. |
| S2861 | none | S3066 | drop | none | Range citation; route 39 Thm 5.2 names none; no proof of its laws. Stays stated. |
| S2862 | (2) alternative | S2863 | drop | S4154 | Used only for the unproved mass bound, which S4154 drops. |
| S2862 | none | S3066 | drop | none | Range citation, as above. |
| S2862 | none | S3345 | drop, add S2860 | S2860 | Route 05 Thm 3.1 never cites it (Thm 2.1 does); bits $\ell,\beta$ come from S2860. Stays stated. |
| S2865 | none | S3066 | drop | none | Range citation, as above. |
| S2865 | none | S3225 | drop | none | Route 47 Thm 4.5 proof never invokes S2865. Stays stated. |
| S2863 | none | S3066 | drop | none | Range citation, as above. |
| S2863 | (1) | S2865 | re-point | S4155 via S4154 | Isotropic count stands. |
| S2842 | none | S3368 | drop | related S4156 | Named only in the preamble of Thm 5.1. |
| S2842 | (2) | S3956 | re-point | S4156 | Route 42 and W2-I note use (2) with $\mathcal I=\mathcal E$. |
| S2842 | (1), (2), (3) | S3868, S3363, S3245, S3165, S3381, S2964, S3382, S3124, S2982, S3364, S3383, S3244, S3126, S3865, S3866 | re-point | S4156 | Conclusions unchanged. S3165, S2964, S3866, S3868 take $E$ off the layer, which S4156(2) now covers. |

Refuted or deprecated users of S2842 and the roots get no line: S3202, S2984, S3386, S2980, S3545, S2986, S3121, S3205, S3484, S3204, S3120, S2983, S3206, S3203, S2985, S3122, S3201, S2981, S3123, S3200, S3380, and for the roots S3060 to S3065, S3340 to S3344, S3348, S3357, S3540.

`uses` corrections from N12, N13 are in the plan lines of S2840 to S2845 and S2860 to S2865. S2841 also needs a `literature:` pointer for Erdos-Rado, which the plan format cannot carry: see its `doubt`. Root S2842 gets S4101 in place of S2541, following Z3.

## Real losses

No live card needed a false clause, so no user changes status. Lost at statement level:

1. S2863(2) mass bound $\frac{1}{16m}2^{d_{12}}$ and the 4-tuple $J$: unproved, not refuted. N13 notes give them under the extra hypothesis $|A_{123}\cap(\Lambda_k\cup U_{\le T_*})|\le\frac18|A_{123}|$ for the chosen $l_3$. Only dead cards used them.
2. S2865 Regime III and the trichotomy itself. False as a disjunction. S3066 and S3225 did not invoke it.
3. S2844 item "flat-closed cells by S2422(2)": cited backwards, so no cell above $d_{\mathrm{cut}}$ is known to be outside-void from that card.
4. S2861(3) with hypothesis on $C^{\mathrm{deep}}$: now on $X$, so a cell with many $U_{\le T_*}$ points gives no isotropy.
5. S2843 exact density $\frac12\mp2^{-s-1}$: holds only when $q_{12}$ is constant on radical cosets.

## Flags not chased

1. **Z7, S3222:** it lists S2842, S2844, S2861, S2862. Its successor should cite S4156, S4151, S4152, S4153. I gave no line for it.
2. **S2842 deprecation:** the coordinator may prefer to keep it with a History note (see `doubt`). Then drop the 15 re-point lines and the S2842 parts of the S3368, S3956 lines.
3. **Effective status:** S4150, S4152, S4154 rest on S2403, which Z1 re-points to S4080. S4152 rests on S3681, S3684, which are `proved`, not refereed.
4. **S2864** stays Minor: at $c_{\mathrm{atom}}=2$ the sets $Q_{12}(\pm i)$ need not be cosets of $F_{12}$ (N13).
5. **False-inclusion pattern:** S3964 (live), S2825 (Z7) contain $F_*\subseteq A_T^{(k)}$ by grep. Unchecked whether $F_*$ there is the hull of the whole cell.
6. **N12 flags stand:** other cards citing S2422(2) for $\Omega_T\setminus\Lambda_k=\emptyset$; cards reading "cannot meet both sides" as "no outside points"; cards treating $C_T^H$ and $C_T^{\mathrm{deep}}$ as equal at $e_{\mathrm{sh}}=0$.
7. **S3368** other edges (S2241, S3956) were not audited. **S4155** drops $a_2$; S3906 still reads S2865's $a_2$, harmless.
8. **Routes 28, 29** still carry the sealed false text and cite refuted cards; cards outrank them.
9. **S3066** Statement cites the range S2860-S2865 in prose; sealed, so it stays. Only the `uses` edges go.
