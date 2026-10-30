# Round 35 succ-05b: roots S3343, S3348, S3351, S3356, S3357, S3358, S3359

Six cards, S3690-S3695 (`cards-succ-05b/`); ids S3696-S3699 unused. Proofs: `succ-05b-note.md`. S3691 and S3692 use succ-05a's S3680-S3682, so add those first. Parts 1 and 3 of S3343 need no card here: they are succ-05a's S3683 and S3684 at $m=4$. No script was run.

## Report table

| root | successor id(s) | root verdict | dependent | action | reason, at most 30 words |
|---|---|---|---|---|---|
| S3343 | S3683, S3684 (05a), S3690 | refuted | - | - | Part 2 count fails for a point and for a full slice; "+1" false; part 3 vacuous under $U$; part 1 needs $e_1\ge e_{\mathrm{sh}}+3$. |
| S3343 | S3683 | - | S3350 | (a) re-point | Clause 1 first bullet is S3683 at $m=4$, for $e_1\ge e_{\mathrm{sh}}+3$. 05a refutes S3350 at $+2$ on its own account. |
| S3343 | S3690 | - | S3350 | (b) demote | Clause 1 second bullet: S3690 is weaker. Missing step: a lower bound on the density of $\Omega_{T_4}^\circ$ in $A_{1234}$. "+1" must go. |
| S3343 | S3683 | - | S3352 | (a) re-point | Part 2 forcing bullets are S3683 at $m=3,4$ with the floor $e_1\ge e_{\mathrm{sh}}+3$; part 1 never uses S3343. |
| S3343 | S3683 | - | S3353 | (a) re-point | Regime I first bullet is S3683 with $\rho=r^{(4)}$, at the floor $+3$. |
| S3343 | S3690 | - | S3353 | (b) demote | Regime I second bullet: S3690 gives $2^{r^{(4)}}|S|/|A_{1234}|$ only. Missing: density of $\Omega_{T_4}^\circ$. |
| S3343 | S3683 | - | S3355 | (a) re-point | Used only through S3353 Regime I for the last sentence; cite S3683 at $m=4$ directly. |
| S3343 | S3695 | - | S3359 | none | Refuted root of this list; S3695 has empty `uses`. |
| S3348 | S3691, S3692, S3693 | refuted | - | - | Exact collapse false in $\mu_4$: $(1,1,1,-i)$ gives $4$, $(1,i,i,1)$ gives $4i$; part 3 false: $\Delta_{T_4}=c_{l_1}$ on the atom, realised. |
| S3348 | none needed | - | S3349 | (a) re-point | Neither Statement nor Proof Summary invokes S3348. Drop it from `uses`. |
| S3348 | none | - | S3350 | (c) refute | Clause 3 first bullet is S3348(3): $\Delta_{T_4}=c_{l_1}$, realised on $\tau=(1,-1,1,-1)$ (note section 7). Answers 05a's open point. |
| S3348 | S3691, S3692, S3693 | - | S3351 | none | Root refuted on its own account; its use of S3348 lapses. |
| S3348 | none | - | S3353 | (c) refute | Regime III's vanishing discrepancy at zero 4-way cost is S3348(3), false by the same decomposition. |
| S3348 | none needed | - | S3354 | (b) demote | Part 2's hypothesis names S3348/S3351 locks; S3693 supplies no pairwise leaf flats. Missing: any valid surgery on leaves. Part 1 needs neither. |
| S3348 | S3693, S3694 | - | S3356 | none | Root; see below. |
| S3348 | S3683, S3694 | - | S3357 | none | Root; see below. |
| S3348 | none | - | S3358 | none | Root; see below. |
| S3351 | none (S3693 replaces its aim) | refuted | - | - | Crosstalk on $B_{l_1l_j}\setminus Q$ and a deep term on $Q$, both realised. Route 5.2(1) is S3260. Clauses 1, 2 true, unused. |
| S3351 | none | - | S3353 | (c) refute | Regime III cites S3351 for the same false absorption. |
| S3351 | none | - | S3354 | (b) demote | Part 2 rests on S3351 surgery inside leaves. Same missing step as above. |
| S3351 | none | - | S3355 | (c) refute | Clause 2 "absorbed by $B_{l_1l_2},B_{l_1l_3}$ with no 3-way flat" is S3351(3), false. Drop the sentence; S3346, S3694 keep the rest. |
| S3351 | S3693 | - | S3356 | none | Root; clause 2 false, see below. |
| S3351 | none | - | S3357 | none | Root; absorption clauses false. |
| S3351 | none | - | S3358 | none | Root; absorption clause false. |
| S3356 | S3694, S3693 | refuted | - | - | (1) true, now S3694. (2) false. (3) restates S3346. (4) needs $r\le k-1$, unjustified. Route 6.3 has a gap on low fibres with high sub-tuples. |
| S3356 | S3693 | - | S3357 | none | Root; see below. |
| S3356 | S3693 | - | S3358 | none | Root; see below. |
| S3357 | none | refuted | - | - | Toy $2k=14$, $M\le6$; $r_{12}\le5$ false by S3689 with $r=6$. True clauses are S3683, S3694, S3346. Route 7.1 rests on route 6.3. |
| S3358 | none | refuted | - | - | Toy ranges; $r_{12}\le2$ false by S3689 with $r=3$. True content is S3346; route 7.2(1) is S2947(1). |
| S3357, S3358 | S3695 | - | S3359 | none | Refuted root of this list. |
| S3359 | S3695 | refuted | - | - | Card claims $\varpi^5$ units, $64^4$ states, ranks to 10, leapfrog counts; none in the script. S3695 states what it asserts. |

`superseded_by` (roots stay `refuted`): S3343 to S3690; S3348 to S3693; S3351 to S3693; S3356 to S3693; S3359 to S3695; S3357, S3358 none.

Re-point map for `uses` of the dependents: S3343 to S3683, and S3690 where a cover count is read; S3348 and S3351 out, with S3693 only if the clause is rewritten as discrepancy; S3345(1)-style locks to S3694 or S2240.

## Root notes

### S3343

Part 1 is true at $e_1\ge e_{\mathrm{sh}}+3$: succ-05a's S3683, with the sharper $\rho$ in place of $r_{12}-c$. S3689 shows the floor is needed. Part 3: the hypotheses hold vacuously when $A_{1234}\subseteq U_{\le T_*}$, so only the density form survives, which is S3684. Part 2 fails three ways (note section 2): a point; the full level set of $x_1x_2+x_3x_4$ is three planes, $3<4$; and the "+1" fails when $\ell_{12}$ is constant. S3690 is the volume form. The second failure is about the quadric: no decomposition realising such a cell is claimed.

### S3348

Part 1. The review's two faults stand, and more: the congruence does not force collapse even for units in $\mu_4$. S3691 is the identity for phases $\tau_l(x)$, at $e_1\ge e_{\mathrm{sh}}+5$, with coefficient hypotheses, and $+5$ is sharp by a decomposition from S3688. Branch 1 is dropped: with $\omega_{13}$ restored it is vacuous modulo $\varpi^3$ and unused. Part 2: S3692, threshold $e_4\ge e_{\mathrm{sh}}+3$, one above the sealed one and sharp. Part 3 as sealed computes to $c_{l_1}$. S3693 is the replacement: an arbitrary shift $d$, every uncancelled point charged to $\Delta_d$. This is the S2880 proof with a general $d$.

Route Thm 4.1 is not re-carded whole. It has three defects (note section 5): undirected forests lose the depth bound, sealed S3062 is not the congruence cited, and (2b) overreaches at $e_3=e_{\mathrm{sh}}+3$. The parent-map version of its coefficient claim is in S3693's Description, with proof in the note.

### S3351

No successor. Literal surgery changes the value by $-c_{l_j}\tau_{l_j}$ on cells through $l_1,l_j$ outside $Q$, and leaves $c_{l_1}\tau_{l_1}$ on $Q$. The "adjustment" is shallow only because it counts $j=1$; the term needed is $\equiv-c_{l_1}$. Example: $\tau=(1,-1,1,-1)$, $l_1,l_2$ on $\mathbb F_2^n$, $l_3,l_4$ on $\{w=0\}$. Clauses 1, 2 are true and nothing uses them. Route 5.2(1) is the refereed S3260; route 5.2(2),(3) sit with S3262, S3264 and the S2981 successors. If the coordinator wants a pointer, S3693 replaces the aim of the card, not any clause.

### S3356

Clause 1 is S3694, for every $m$, with no depth floor. Clause 3 is S3346. Clause 2 falls with S3351. Clause 4 assumes $r\le k-1$. Route 6.3 is a different theorem and has its own gap: a low fibre with a high sub-tuple receives that sub-tuple's correction, so $\Delta_T\equiv0$ does not give exactness, and $\mathcal F^{\max}_{\mathrm{lo,unlinked}}$ is unjustified. S3693 carries no high corrections and claims nothing there. Combining shifts with S2942 is open.

### S3357

No successor. Clause 1 is false by S3689 at $r=6$. Clause 2 first bullet is S3683, second bullet half S3694, half false. Clauses 3, 4 rest on those. Route 7.1's inequality with "unlinked" inherits the route 6.3 gap; S2955(2) with "unpaired" is the proved form and stays.

### S3358

No successor. The rank and dimension ranges are toy and false by S3689 at $r=3$. Leapfrog is S3346. Route 7.2(1) is S2947(1).

### S3359

S3695 lists the four groups the script asserts. I read the script and checked several assertions by hand, but did not run it: no log exists, and route 7.3's record is the only evidence of exit code 0. Please re-run it before adding S3695 as `proved`; the command is in the card. Route 7.3 says 15 profiles, the script has 16. Group 4 is weak: tuples built to satisfy the identity, or bare existence.

## Dependents

All cards whose `uses` holds a root: S3349, S3350, S3351, S3352, S3353, S3354, S3355, S3356, S3357, S3358, S3359. No card outside S3349-S3359 uses a root, or uses S3349-S3355. Verdicts on S3349, S3350, S3352-S3355 cover my roots only; succ-05a gives the card verdicts. Combined, where we meet: S3350, S3353, S3355 refuted on both accounts; S3352 refuted by 05a only, its S3343 link re-points; S3349 refuted by 05a only, its S3348 link is deleted; S3354 stays stated, part 2 unproved.

## For the coordinator

- Order: 05a's cards first, then S3690-S3695.
- S3693's last step is the S0052 application of S2880(3), trusted as refereed there.
- S3692's Description cites note section 5 for the link on 3-cells; that link uses S2401 and is not a card.
- S3691-S3693 could get a referee; each proof is under 15 lines.
