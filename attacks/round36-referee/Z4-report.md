# Round 36, group Z4: successors and re-pointing

Date 2026-10-30. Id block S4110-S4119, all ten used. Referee files N04, N05. Cards in `cards-Z4/`, plan in `plan-Z4.jsonl` (55 lines), proofs not in a repository file in `Z4-note.md`.

## Table

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S2564 | Part 3 boundary is the false step | root | successor | S4110 | Parts 1, 2 kept. Strict bound $N+1>\frac\eta22^{n-d}$ and $\max(1,\cdot)$ replace the chain that fails at $2^{n-d}=2/\eta$. |
| S2564 | Part 1 (Parseval) | S2569 | re-point | S4110 | Script tests Parseval only, which stands. S2569 stays Overclaimed. |
| S2565 | none | no live users | successor | S4111 | Part 2 display and triple sum kept. In-particular refuted. Part 1 inequality has no proof and is dropped. |
| S2566 | none | no live users | successor | S4112 | Part 1, Moreover kept. Part 2 gains $W_{12}\cap\Lambda_k=\emptyset$, and the bound rises to $\frac14$. Support clause now proved. |
| S2568 | degree claim is false | root | successor | S4113 | Counts and containment on any flat. Degree $\ge|T|$, and $\ge|T|+1$ only with non-zero $T$-sum. |
| S2568 | none | S2740 | drop | - | Proof invokes no card (N08). Same as Z6 line. |
| S2568 | none | S2760 | drop | - | Never invoked (N09). Same as Z6 line. |
| S2568 | none | S2761 | drop | - | Never invoked (N09). Same as Z6 line. |
| S2568 | none | S2764 | drop | - | Never invoked (N09). Same as Z6 line. |
| S2568 | (2) coset counts | S2765 | re-point | S4113 | Counts need no decomposition (N09), and S4113(2) is on a general flat. |
| S2568 | none | S2766 | drop | - | Script tests nothing of it (N09). Same as Z6 line. |
| S2568 | none | S2823 | drop | - | Never invoked (N11). Same as Z7 line. |
| S2568 | none | S2960 | drop | - | Route 34 never cites it. |
| S2568 | none | S3041 | drop | - | Route 38 never cites it; containment is S2560(1). |
| S2568 | none | S3042 | drop | - | Route 38 never cites it; containment is S2560(1). |
| S2568 | none | S4042 | drop | - | Proof is S2560(1) plus the weight of $(y,0)$; route 30 lists S2568 in prose. |
| S2623 | (1) uniqueness, (3) "drops out" are false | root | successor | S4114 | All displays stand. Uniqueness is for cells; (3) removes the pair only, not the flat. |
| S2623 | (2) | S2958 | re-point | S4114 | Clause 2 stands in full. |
| S2623 | (1) cell terms | S3165 | re-point | S4114 | Works on cells $\Omega_T^\circ$, which is the corrected form. |
| S2623 | none | S3460 | drop | - | Its three clauses are S2620, S2621, the anchor formula. |
| S2624 | (2) at $\mu_0\ge3$ on $H_{\ge e_{\mathrm{sh}}+3}$ is unproved | root | successor | S4115 | Clause 1 kept. Web and counts on $H_{\mathrm{deep}}$, same threshold. $\mu_0=2$ unchanged. |
| S2624 | (2) at $\mu_0=2,3$ | S2625 | corrected card | S4116 | See below. |
| S2624 | (2) third display at $\mu_0\ge3$ needs false form | S3021 | narrow successor | S4119 | Real loss of that display only. See doubt in the plan line. |
| S2624 | none | S3460 | drop | - | Same line as S2623. |
| S2624 | (2) at $e_{\mathrm{sh}}=2$ | S3913 | re-point | S4115 | Family now on $H_{\ge3}$, not $H_{\ge5}$; the arithmetic uses only $|H_{\ge3}|\le M$. Statement stands. |
| S2644 | Moreover is false | root | successor | S4118 | Clause 1 and inclusion kept. What stands of Moreover is S2422(2), cited, not restated. |
| S2625 | Overclaimed | root | deprecated | S4116 | $N_3^{\mathrm{lo}}$ over $H_{\mathrm{deep}}$; $\chi$ clauses need $M=\chi$; rate $(n/\log n)^{2+\epsilon}$; (1) on cells relative to $H_{\ge3}$. |
| S2643 | Overclaimed | root | deprecated | S4117 | $a_N$ for undefined $a_{N_{\mathrm{eff}}}$, by S4060. Two false brackets of clause 2 removed. |
| S2643 | setting | S3085 | re-point | S4117 | Cutoff setting, unchanged. |
| S2643 | setting | S3086 | re-point | S4117 | Unchanged. |
| S2643 | named in Route A | S3225 | re-point | S4117 | Card is `stated`; edge kept live. |
| S2643 | setting | S3564 | re-point | S4117 | Card is `stated`; edge kept live. |
| S2569 | Overclaimed | root | left | - | Not a one-line fix, script not rerun, no users. Only `uses` corrected. |
| S3021 | deprecated by this group | S3022 | re-point | S4119 | Phantom-hub clauses stand. |
| S3021 | same | S3025 | re-point | S4119 | Regime (i) only. |
| S3021 | same | S3885 | re-point | S4119 | First display of (2). |
| S3021 | same | S3887 | re-point | S4119 | Second display of (2), with $a_N$. |
| S3021 | same | S3888 | re-point | S4119 | (1) and first display of (2). |
| S3021 | same | S3889 | re-point | S4119 | Phantom step. |

`uses` corrections, one plan line each, from N04 and N05: S2560, S2561, S2562, S2563, S2567, S2620, S2621, S2640, S2642, and on the root lines S2564, S2565, S2566, S2568, S2569, S2623, S2624, S2625, S2643, S2644.

## Real losses

1. **S2624(2) at $\mu_0\ge3$ on $H_{\ge e_{\mathrm{sh}}+3}$ at threshold $T_*(\mu_0)$.** Unproved, and the sentence confining the web is refuted by E3. S4115 pays by counting $S\subseteq H_{\mathrm{deep}}$. At $e_{\mathrm{sh}}+2$ the old family returns, with $e_*$ raised by $2$, so $T_*$ grows by $k$. Consequences:
   - S2625(3) at $k\in\{3,4,5\}$ counts triples of all pieces of depth $\ge1$, not depth $\ge3$. The hoped bound on $N_3^{\mathrm{lo}}$ is harder to meet. The conditional $k=7$ exponent $7/3$ is unaffected.
   - S3021(2c), third display: lost as sealed. No live user cites it. This is the only user that needed a false clause.
   - S3913 keeps its Statement.
2. **S2566(2) without a layer-free 2-cell.** False. No live user.
3. **S2565(1) inequality.** No proof; no live user. Its "in particular" of Part 2 is false.
4. **S2568 degree $\ge|T|+1$, S2623(3) "drops out", S2644 Moreover.** False. No user needed them.

Among the users in this list, none reaches S0622 or S0023 through a lost clause: S3913 and S4116 stay conditional on their Hilbert hypotheses, as before.

## Successor map, for cards of other groups

S2564 to S4110, S2565 to S4111, S2566 to S4112, S2568 to S4113, S2623 to S4114, S2624 to S4115, S2625 to S4116, S2643 to S4117, S2644 to S4118, S3021 to S4119.

- `cards-Z9/S4161` has S2568 in `uses` and cites `[[S2568]](2)` in its Statement. It needs S4113(2), and it is not yet sealed.
- Cards here use the successors already on disk: S4080, S4081, S4090, S4104.
- Z1 and Z2 lines on S2625, S2643, S3021 are moot once those are deprecated. Merge them.
- Z6 and Z7 emit the same S2568 removal on S2740, S2760, S2761, S2764, S2766, S2823. Apply once. The plan lines say so in `doubt`.

## Coordinator decisions, in `doubt`

- **S3021.** The brief's default is `stated`. I wrote narrow successor S4119 instead, since six live users take only clauses that stand. To revert: set S3021 `stated`, drop S4119 and the six re-points.
- **S2624.** `refuted` follows the Wrong verdict, but the inequality at $\mu_0\ge3$ is unproved, not false.
- **S2569.** Left `refereed` with an Overclaimed verdict. A corrected card needs several changes and a rerun.

## Flags not chased

- `writeup/flat_web_slicing_and_log_law.tex`, Theorem S2624 already has the $H_{\mathrm{deep}}$ family, but its ceilings ($\bar e_{\mathrm{acell}}(\mu_0)\le6$ for $\mu_0\le7$) disagree with $s_{\mathbb R}(7)\le8$ of S4104. Its Theorem S2623 should be read in cell form.
- S3913's Description and `attacks/round35-repair/W2-G-note.md` section 6 still say $H_{\ge5}$. The plan note records the change.
- S2625(1c): the route proves it through S2421(2)-(3), the false reading. S4116 uses S2620(3) directly and says the stabilizer states may live on subflats (`Z4-note.md`, section 2).
- S4117 last bullet rests on S4081(3); route 18 cited the refuted range.
- S4119 inherits $a_2=a_N$ for S2669 from S3906 and the closure on $F$ from S3783; I did not recheck either.
- A corrected third display of S3021 would be S4115 on $F$. Not carded: no user.
- A deep version of S2566(2), route 14 Theorem 5.2, is not carded: no user.
- N05 flag 1: $\lceil\log_2N\rceil$ may be replaceable by $k$ in S0047, S0052, S4060.
- N05 flag 3: other cards running truncated Moebius on a sub-web of $H_{\mathrm{deep}}$ may repeat the S2624 step.
- N04 flag: S1640(b) has removable slack in its $\frac k2$ coefficient.
- Sealed text of live users still names S2623, S2643, S3021 (S2958, S3165, S3225, S3885); the History notes cover this.
