# P02 report: sunflower and ambient slicing

Round 38, group P02. Ids used: S4330-S4335. Proofs: `attacks/round38-prove/P02-note.md`. Cards: `attacks/round38-prove/cards-P02/`. Plan: `attacks/round38-prove/plan-P02.jsonl`.

| card | outcome | target | reason, at most 25 words |
|---|---|---|---|
| S3366 | A | | Both clauses proved; clause 2 counts off-layer support directly with S2620(3) and S4103(3)(a), so the review's pinning gap and $g_{\mathrm{full}}$ issue do not arise. |
| S3369 | B | S4330, S3706, S3708 | Clause 1 false twice: narrowed $d_{\max}$ fails at $n=4096$; $\mathrm{Ov}_5$ forcing fails at $e_{\mathrm{sh}}=2$. Clauses 2, 3 are S3708 summed. |
| S3265 | C | S4331, S4332, S4335 | $z_2$ not locked by classes; second lock fails at depths $(2,2,1,1)$, $(3,3,2,1)$; Hadamard atom at depth $4$. Locks need gap at least 2. |
| S3276 | B | S4333, S3624 | Web of S3263 not exact off layer; depth false at $m=4$; $D_k(d)\le\binom dk$ false. True ceiling is $s_{\mathbb R}(m)$. |
| S3277 | B | S4334, S3626, S3844, S4332 | Rests on deprecated webs and refuted S3265; 3-cell cap off by one; $\binom d5$ no capacity. Hilbert low-pair inequality holds at every $k$. |

## New cards

| card | kind | content |
|---|---|---|
| S4330 | theorem | S3708 summed over any family of hubs, with $d$ over all of $H\setminus T_0$, and the $o(\binom nk)$ rate. |
| S4331 | lemma | Leader gap at least 2 gives two locks, at most two active atoms, no Hadamard atom. No coherence hypothesis. |
| S4332 | theorem | Reduced top-level flats on locked 4-cells: S3624's inequality with cap $T_*(e_{\mathrm{sh}}+2)+\Delta_4+1$. |
| S4333 | theorem | Caps at every $\mu_0\le8$ with ceiling $s_{\mathbb R}(m)$, capacity inequality, and $2M^{\mu_0}D_k(t)\ge\delta\binom nk$. |
| S4334 | theorem | Low-pair residual inequality at every $k$; at $k=5$ the sealed residual list of S3277 as Hilbert functions. |
| S4335 | lemma | A Hadamard atom has four equal depths or all depths at most $e_{\mathrm{sh}}+2$, so 4-cells with unequal depths cap at $T_*(e_{\mathrm{sh}}+2)+\Delta_4+3$. |

## Outcome D: missing lemmas

None. No card in this group stays open.

## Notes for the coordinator

- S3366 reading: $\dim\emptyset=-1$, $\max\emptyset=-1$, as in the route and S3708. `uses` becomes S2620, S2621, S3360, S3703, S4103, S4302.
- S3265 and S3369: both have explicit counterexamples. I gave S3265 outcome C, because its locks, the core of the card, are false in every reading. I gave S3369 outcome B, because the fault is a range and clauses 2, 3 stand, the treatment S3367 got. See `doubt` in the plan.
- S3265 readings: $[v_l]$ is defined nowhere. Reading P takes classes of $q_l$ modulo affine forms, the one property the route uses. Reading V adds the valuation Types. Under V the lock of $z_2$ is S2943(2), and the depth sentence is true in phase form by S4335 with S3622. The collapse $\tau_1+\tau_2\in\{0,2\tau_1\}$ and clause 2 fail under both.
- All cards that use S3265, S3276, S3277 are already deprecated or refuted (S3266, S3271, S3272, S3279), and so are S3367 and S3369 for S3366. No live card changes status.

## Flags not chased

1. With S3366(2) proved, the Sinha-Lovitz branch of S3367(2) is available at $m_0\ge132$. S3707 stops at the Reed-Muller branch. A restatement with $\psi_*$ would be one line; no current user needs it.
2. The displayed sum over triples in S3369(1) rests on the false per-hub line, but my example has large $M$, so the sum itself is not refuted. I did not try. S4330 replaces it.
3. S2943(2), last bullet: S4331(b) shows the coherence hypothesis $c_{l_1}-c_{l_2}\in\varpi^{-e_{\mathrm{sh}}}R$ is unnecessary when $e_{l_1}-e_{l_3}\ge2$, $e_{l_3}\ge e_{\mathrm{sh}}+2$. S2943 is unchanged.
4. At gap $1$ the sign of $\tau_{l_2}/\tau_{l_1}$ is coupled to the second parity. When $q_1-q_2$ is affine this is an affine equation on $A_Q$, though not a relation on $W_Q$. Whether it lowers a cap at gap $1$ was not examined. Not carded.
5. S4335 could lower $T_4$ in S3625 for cells with unequal depths: only Type (4) needs $T_*(e_{\mathrm{sh}}+4)$. No exponent depends on it.
6. S3275 (`stated`, not in my list) uses the same web and depth $e_{\mathrm{sh}}+3$ as S3276; Example D applies to its threshold at $k=9$.
7. S4333 and S4334 inherit the cutoff $T_*(e_{\mathrm{sh}}+2)$ with $a_\#$ from S3624. Versions at the larger cutoff with $a_N$, as in the sealed S3277, are not carded.
