# P08 report: extent and QUP constants

Round 38, group P08, ids used S4390-S4394. Proofs: `attacks/round38-prove/P08-note.md`. Plan: `attacks/round38-prove/plan-P08.jsonl`. Cards: `attacks/round38-prove/cards-P08/`.

| card | outcome | target | reason, at most 25 words |
|---|---|---|---|
| S3424 | B | S4390 | Sealed $\beta_{\mathrm{oct}}(c_M^*)\approx0.3016412$ is false, true $0.298809$; inline $f'$ false; everything else proved, with exact second-order clause. |
| S3425 | B | S4392 | Part 1 true; Part 2 rates false. Successor: constant $16$ for $32$, corrected rates, four hand-checked rank bounds. Crossings of $n$ stay script-only. |
| S3440 | B | S4393 | Support coset misnamed (both readings fail), "alternating" and "hyperbolic" false. Identity and cap true; added norm and exact one-step healing. |
| S3443 | B | S4394 | (3)'s hypothesis undefined, S2523 misused. (1) is S3420. (2) and all three constants hold without the hypothesis. |
| S3444 | A | sealed | Proved. Adaptive $r$ (S4391) gives $n\le4\sqrt{s\log_2(2s)}$, then a case split at $s=2n^2$ gives $1/32$. |
| S3519 | B | S4202 | Clause 1 credits S0420 falsely, $D_{\mathrm{fs}}$ undefined, depth unbounded without independence. Clause 2 is true and held by S3502, S3504, S3506, S3515, S3518. |

New cards, all `proved`:

- S4390: successor of S3424.
- S4391: closure of the programs $\mathcal S_{\mathrm{DP}}$, $\mathcal B_{\mathrm{DP}}$. Not asked for, and the main new fact: $\log_2\mathcal S_{\mathrm{DP}}(t)\le2\sqrt2\sqrt{t\log_2(2t)}$ and $\log_2\mathcal B_{\mathrm{DP}}(t)\le4\sqrt{t\log_2(2t)}$. S3420 and S3421 bound the programs through a fixed $r$; choosing $r$ at each $t$ gains $\sqrt2$. So $\xi\le2^{2\sqrt2\sqrt{k\log_2(2k)}}\|v\|^2$, and every rank bound of the form $(\log_2\xi)^2/\log n$ doubles.
- S4392: successor of S3425.
- S4393: successor of S3440.
- S4394: successor of S3443. Theorem A: $\Lambda_{\mathrm{fs}}(v)^2\le2^{t_0}\mathcal B_{\mathrm{DP}}(s)\|v\|^2$, so constant $4$ unconditionally, sharpening S3442's $4\sqrt2$. Theorem B: constant $2\sqrt2$ on Regime I/II runs.

Two findings against earlier reviews.

- The round-32 review called $1/32$ in S3444 unproved and said "ninefold" is at most $4.5$. The case split it faulted does fail through S3442, but $1/32$ is true through the program itself; the coefficient ratio to S2303 is $9$.
- Its verdict on S3443(3), "rounding slack absent", is not the obstacle. The constants $4$, $4\sqrt{\log_2(1+\sqrt2)}$, $2\sqrt2$ are exactly $2\sqrt{2\log_2\gamma}$ for $\gamma=4,\,3+2\sqrt2,\,2$, reached with adaptive $r$ and the plain pair bound, with no tree attachment at all.

## Outcome D

None. What remains open from S3425 is numerical, not mathematical:

- Exact missing fact: $\log_2\mathcal S_{\mathrm{DP}}(t)$ at $t=426,695,504,1246$, to the accuracy of the sharp crossing, and the same check at every smaller $n$ to make $66,79,91,94$ first crossings.
- Tried: exact values of $\mathcal S_{\mathrm{DP}}(t)$ to $t=40$, where $r\ge3$ is irrelevant. That settles the four rank bounds at $n=66,79,91,94$.
- Why it stops: beyond $t\approx100$ the $r=3$ branch enters and the margin is a small fraction of a bit, so a hand estimate cannot certify the integer. No computation was available.

## Flags not chased

- S3427 `uses` S3424 and S3425. Applying this plan taints it unless it is re-pointed to S4390, S4392. The same line is in the plan as a `doubt`.
- S3427 item 3 says $\mathcal S_{\mathrm{DP}}$ and $\mathcal B_{\mathrm{DP}}$ beat single-state elimination at $k=13$ and $s=5$. Those are the stepwise $b_t$ of S3420 and S3421. The programs beat it earlier: $\mathcal S_{\mathrm{DP}}(10)=910<1023$ and $\mathcal B_{\mathrm{DP}}(4)=84<85$.
- S4391 should improve the closed-form constants of the cards built on S3420, S3421: S3422, S3426, S4283 (its $1/64$ should become $1/32$). I read only S4283's Statement. Not carded here.
- S3421's clause "beating $\lfloor n/2\rfloor+1$ at $n=3$" and S4283's first crossings are stated for $\mathcal B_{\mathrm{DP}}$, so they are unaffected by S4391.
- S2385's $1/144$ is now far from optimal: S3444 gives $1/32$. Its N79 repair is no longer needed if S3444 is refereed.
- S3442's card Proof remains false as written, as N87 records; S4394(A) is an independent route to a stronger bound.
- S3444's sealed text cites S2322, S2324 for linear bounds they do not contain, and attributes $1/64$ to S2384, S2385. Recorded in the plan's `doubt`.
- S3425's Proof cites S2441, now refuted; S4392 cites S4301 instead.
