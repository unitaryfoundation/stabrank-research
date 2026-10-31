# Y13 report: successors and re-pointing

Agent Y13, round 36, second step. Date 2026-10-31. Id block S4290-S4299, used S4290-S4295. Plan: `attacks/round36-referee/plan-Y13.jsonl`, 17 lines. Cards: `attacks/round36-referee/cards-Y13/`. Proofs and Example K3: `attacks/round36-referee/Y13-note.md`.

## Roots

| root | verdict here | successor | what stands |
|---|---|---|---|
| S2281 (flagged) | Wrong, Example K confirmed | S4290 | clause (1) as a trichotomy with a third pattern (C); clause (2) gone |
| S2282 (flagged) | Wrong, new Example K3 | S4291 | clause (1); clause (3) with (S) as a hypothesis; clause (2) gone |
| S3729 | Wrong | S4292 | cylinder under (S); the referee's root-pair remainder falls by K3 |
| S3730 | Wrong | S4293 | phase-sum formula, unconditional; size law under (S) |
| S3731 | Wrong | S4294 | both clauses under (S) |

(S) means $\mathrm{supp}(s'_l(\cdot,z))=A_l$ for all $l$, $z$. It does not follow from regime (a) or (b).

**The flags hold.** S2281: I rechecked Example K entry by entry (note Section 1). S2282: the flags named gaps, not a counterexample, so I built one. Example K3 (note Section 2): chain of K2, $k=1$, $\varphi=(1,1)$, $x_{u^0}=-\frac1{16}$, $x_{u'^0}=-\frac{17}{16}$, $c=\mathbf 1_{N_0\times0}+\mathbf 1_{Z_0\times1}+\mathbf 1_{Z_3\times3}$, $\gamma=1$, $\delta=2$, $b_1=b_0=c$, and at $z=1$ the root pair sits on level $01$. Regimes (a) and (b) both hold and $k_0(1)\ne0$.

## Table

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S2281 | (1), (2) | S2282 | none | S4291 | S2282 is itself refuted; its successor uses S4290 only |
| S2281 | (2) | S2283 | set `stated`, re-point | S4291 | Needs support preservation at every $z$, which is false in general |
| S2281 | decoupling | S3536 | re-point | S4290 | Stated card; only the corrected trichotomy is available |
| S2282 | (2), (3) | S2283 | set `stated`, re-point | S4291 | Clause (2) false; (3) now needs (S), which S2283 does not assume |
| S2282 | root lock | S3536 | re-point | S4291 | Stated card; root non-vanishing is what stands |
| S2282 | (3) | S3732 | re-point, `doubt` | S4291 | Pass 4 Correct, but sealed text is false; see below |
| S2282 | (2), (3) | S3733 | set `stated`, re-point | S4291 | Regime (a) no longer gives (S) |
| S3729 | cylinder | S3536 | re-point | S3727 | Final "hence" of the Statement is Walsh inversion; S3729 is not needed |
| S3729 | hypothesis only | S3537 | drop edge | none | Support preservation is a hypothesis of the Statement |
| S3729 | setting, regime | S3732 | re-point, `doubt` | S4292 | Setting moves to S4292; regime (R) no longer gives (S) |
| S3729 | regime (a) | S3733 | set `stated`, re-point | S4292 | Same; missing step named in the plan line |
| S3730 | $\lvert F_x\rvert=\lvert\gamma\rvert^2$ | S3732 | re-point, `doubt` | S4293 | Size law stands only under (S) |
| S3730 | $\gamma=1$ at $\mathbf 1_k$ | S3733 | set `stated`, re-point | S4293 | False step for S3733: no proof of $\gamma=1$ without (S) |
| S3731 | hypothesis only | S3534 | drop edge, related | S4294 | Equal fibres on overlaps is a hypothesis of the Statement |
| S3731 | $d$ common, $\sigma_l$ | S3732 | re-point, `doubt` | S4294 | Alignment stands only under (S) |

A search of the `uses:` lines of `ledger/cards/` finds no other live card with S2281, S2282, S3729, S3730 or S3731 (S3530, S3532, S3533, S3535 are refuted).

## Real losses

- **S2281(2) and S2282(2).** There is no unconditional support preservation for deep two-strand lifts, and root level shifts are not excluded. Both fail at $L=3$; the mechanism is $\Delta_1=\Delta_3$ in the binary level encoding.
- **S2283** (refereed) drops to `stated`, all three clauses: the exclusions (1), (2) and strict lossiness (3) all ran through support preservation. Neither a proof nor a counterexample stands now; the hypothesis $\chi(c)=M$ was not tested against the examples.
- **S3732** as sealed is false (Example K: $\gamma=1$, both regimes, $\sigma_{B^0_a}=2$). The list marks it pass 4 Correct, so I gave it no status line and used `doubt`. Pass 4 took S3729-S3731 as given. Recommendation: `refuted`, `superseded_by: S4295`. Clauses $c(x)\in\{0\}\cup\mu_4$ and $\chi(c)\le2L+3$ in regime (R) are then unproved, not refuted.
- **S3733** drops to `stated`: $\gamma=1$ at $\varphi=\mathbf 1_k$ without (S) is open. Example K2 does not reach it, since K2 needs a functional with zero-sum flats. Under (S) it is S4293 plus S4295.
- All round-35 results on lifts in regime (R) are now conditional on (S).

## Flags not chased

- S3733 keeps its edge to S3732, not my root; if S3732 is refuted that edge should go to S4295 (in the `doubt` of the S3733 line).
- S3532, S3533, S3535 are refuted with `superseded_by` S3730, S3729, S3732, which are now refuted or doubted. The chain still ends at live cards, but the coordinator may want to shorten it.
- S2281(1): whether pattern (C) occurs in an actual lift is open, so the sealed dichotomy is recorded as a Gap inside a refuted card.
- S2281(2), S2282(2) at $L\le2$ are open. The script evidence on those cards covers only $L\le2$ at support level, which is why $L=3$ escaped it.
- Example K3 corrects referee-N72 Section 2, which let the root pair of S3729 stand on S2282(2), and sharpens the N80 flag on route 31 line 217: that case is real at $L=3$.
- S3536: K and K3 are not claimed as counterexamples. It needs depth above $2\log_2M+2$ and a protrusion condition with $d_{\mathrm{overlap}}$, which I did not check on chains. Its chain analogue, S2281(2), is false, so its method has no support.
- S3537 keeps its own gap, independence of the twisted pieces. Not touched.
- Y9 plan lines for S2281, S2282 re-point S2180 to S4254; they stay harmless once these two cards are refuted. S4290-S4295 use S1680 for the slice form and need no S2180 or S4254 directly.
- S4291(3) gives $\gamma\in\mu_4\varpi^{\{0,\dots,k\}}$, sharper than the $\{0,\dots,2k\}$ of S2282(3).
