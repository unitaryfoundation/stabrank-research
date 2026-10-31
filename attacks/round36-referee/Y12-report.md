# Y12 report: successors and re-pointing

Agent Y12, round 36, second step. Id block S4280-S4289; used S4280-S4285. Date 2026-10-31. Plan: `attacks/round36-referee/plan-Y12.jsonl`, 21 lines. Cards: `attacks/round36-referee/cards-Y12/`. No `Y12-note.md`: every proof is in a route, a referee file or a card's Description.

## Table

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S3383 | - | - | refuted | S4280 | Clause 4 false in type II under sealed S3203 $\Phi_T$; clauses 1-3 kept; clause 4 now under S4020. |
| S3383 | (1)-(3) on $F_*(T,a)$ | S3385 | re-point | S4280 | $b^*_{\mu_4}$ is defined on $E\subseteq F_*(T,a)$ from the hierarchies; clause 4 never used. Stays stated. |
| S3383 | (1)-(3) on $F_*(T,a)$ | S3388 | re-point | S4280 | Clause 2 needs $b^*(4)$ of the hierarchies; the $F_*(T)$ column cites S4018, S4021. Stays stated. |
| S3383 | (1)-(3) | S3389 | re-point | S4280 | Suite 4 asserts the locks and degree $\le4$; no test of clause 4. Stays stated. |
| S3460 | - | - | refuted | S4281 | "Unique" now for the relation of S3761; $\lambda_l$ defined as linear; all other mathematics kept. No live user: S3464 is deprecated. |
| S3562 | - | - | refuted | S4282 | $\hat q_{1j}$ now that of S3761; part 1 kept, $R_k$ of S3829. |
| S3562 | 1, 2 | S3563 | re-point | S4282 | Script's phases $i^{\lambda+a_j+2q_j}$ give the S3761 sign, not the sealed formula, so its law is S4282(2). |
| S3426 | - | - | deprecated | S4283 | One-line fixes: $\max(0,\cdot)$, first crossings, all terms on $A$, $d\ge k\log_2(d+1)$. |
| S3426 | 2 | S3427 | re-point | S4283 | Item 3 lists first $n$; the script breaks at the first $n$; that is S4283(2). |
| S3501 | - | - | deprecated | S4284 | Added $|D^n_k\rangle\in\mathrm{span}\{|s_l\rangle\}$; made $Q_0$ and $M_{\mathrm{real}}$ explicit. |
| S3501 | definition of $\mathrm{Alt}_n$ | S3516 | drop, add S3500 | S3500 | Proof is S3502 specialized; integrality is immediate there; no clause of S3501 invoked. |
| S3501 | 3 | S3519 | re-point | S4284 | $M'\le3M-1$ for a decomposition of $D^n_k$ (route line 683), the sealed hypothesis. Stays stated. |
| S3501 | 2 | S3747 | re-point | S4284 | Items 2, 3 test Cases A, B; unchanged. |
| S3514 | - | - | deprecated | S4285 | $(-2)^k=i^k\varpi^{2k}$ replaces the false parenthesis; displays and valuations unchanged. |
| S3514 | 2 | S3515 | re-point | S4285 | Pass 4 Minor; uses only the display and valuations. No status line. |
| S3519 | clause 1 flag | S3519 | left alone | - | Flag gives no counterexample to the sealed clause; see below. |

## The S3519 flag: not confirmed

N110 and N45 flag that S3519(1) repeats S3512's bound $D_{\mathrm{fs}}(M')\le M'\log_2M'$. The only explicit example is N45's five-term relation ($n=2$, $k=1$, $B=0$, depth $N$). I rechecked it: $2(-1)^{z_1z_2}=1+(-1)^{z_1}+(-1)^{z_2}-(-1)^{z_1+z_2}$ holds at all four points. It does not refute S3519(1), for two reasons.

- The sealed clause bounds "the S0420 clearing depth" at $L=1$. S0420 bounds $a_{\max}$ of the span. That is [[S4202]](2), on every subflat, with the S2107 clause too. The example attacks the coefficient depth of a fixed dependent relation, which the sealed text does not state. $D_{\mathrm{fs}}$ itself is undefined there.
- In the route (line 683) $M=\chi(D^n_k)$. Here $\chi(D^2_1)=1$, so $M'\le1$ and the five-term relation is not a reduction of the stated length. I found no dependent family of length $\le2\chi-1$ with $F_{B,k}$ in its span; at $n=3$, $k=1$, the natural two-term reduction admits no third phase. That is not a proof that none exists.

So S3519 stays `stated`, no successor. Y4 already re-pointed S3512 to S4202 on this card; I touch only the S3501 edge.

## Choices for the coordinator

- **S4283 clause 2 is narrower than N102's "Clauses that stand".** N102 reads "exceeds $n$" at $61,77,93,113$ as sustained. The script stops at the first $n$, N102 gives no argument for these four, and I could not prove it by hand: an induction with $r=3$ needs four consecutive base cases. I sealed first crossings only; no card needs more.
- **S4280 clause 4 is for $|T|=4$ and $T_*\ge k$ only**, the setting of S4020 (N84 flag). The route's "or core" is not claimed there. No user invokes clause 4.
- **S3460 and S3562 are `refuted`**, on N87's Wrong. N87 notes that deprecating S3460 would also fit, since only one word fails.
- **S3514 goes to `deprecated`** though it was `refereed` and Minor, because the list puts it under step 3 and N110 marks it literal "no".
- S3426 takes four short text changes and S3501 one; I took both as "one-line" under step 3. N97 says `deprecated`, not `refuted`, for S3501; N102 found no counterexample for S3426.

## Real losses

None. No user needed a false clause.

Text lost only: S3383(4) under S3203's $\Phi_T$ in type II; "unique" for the display alone in S3460; the sealed $\hat q_{1j}$ at $a_j=1$ with $\lambda_{l_1}$ moving; "starting at" as sustained in S3426(2); S3426's bound on $2k\le n<k\log_2n$; S3426(3) for a proper subset of the terms on $A$.

## Flags not chased

- `writeup/mod3_dicke_extent_rank.tex`, `thm:dicke-fs-main` and its proof keep the unsigned square and "share the same flat". S3425-type squarings may share the step (N102).
- Route 16 Lemma 2.1 and route 07 Theorem 4.1(4) still print the false forms. Cite S4282, S4280 instead.
- S4020's Description says Branch B "is what S3383(4) needs": read S4280(4).
- S3519, S3515 keep the undefined $D_{\mathrm{fs}}$; S3515's use is a hypothesis only (N110).
- S3427 item 1 is not tested by its script, and the card's verdict stays Unverifiable, script not run (N102, History).
- S3563 item 2 is a synthetic model with a tautological immunity check (History); unchanged.
- S3381, S3382 use $\mathcal N_{\mu_4}$, $\mathcal N_{\varpi^{-1}}$, defined only in deprecated S3380 (N84).
- S4019's sealed text states $g\ne0$ at $e=1$; the unit conclusion S4280(3a) needs is in its note only (N84).
- Sealed S3385, S3388, S3389, S3563, S3519 still name their roots in text; immutable, History points to the successors.
