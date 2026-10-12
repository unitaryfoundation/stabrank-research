# Route 31 (round 29): history lines for existing cards

New cards: S1220 (paired edge count, proved), S1221 (route 23's fans never rank-attaining, proved + computed), S1222 (question: unpairable fans). Ids S1223 to S1239 unused.

- **S1063** (Q, fan chains with doubly non-flat leaves rank-attaining?): answered **no** for route 23's whole family (both questions, all $L$, $s$) by [[S1221]]. Add this History line: "2026-10-10 round 29 route 31 (`attacks/round29-depth/31-fan-rank.md`): no. Parallel leaves fuse ([[S1220]]), and at $L=s=1$ two frames share a parallel line. Every $0/1$ vector has $\chi(t)\le M-1$, including the $M=6$, $10$, $22$ instances; at $M=6$, $3\le\chi(t)\le5$." The coordinator should decide whether to set status `refuted`/answered, or keep `stated` with the residual question moved to [[S1222]], following the ledger's convention for answered questions. The Statement quantifies over a broader class (any fan of child flats), and S1221 covers only the builder family; the remaining case is S1222.
- **S0925** (Conj, 0/1 log depth over all rank-attaining spans): stays `stated`. Add this History line: "2026-10-10 round 29 route 31: route 23's linear-depth obstruction ([[S1063]]) dissolves; no fan $0/1$ vector is rank-attaining ([[S1221]]). Any chain counterexample needs $\ge\#$spine unpairable over-spending leaves ([[S1220]], [[S1222]])." Add S1220, S1221, S1222 to `related`.
- **S1061** (route 23 Lemma 2.1): History: "2026-10-10 round 29 route 31: refined by the cross-leaf pairing [[S1220]]; only unpaired over-spending leaves count."
- **S1062**: History: "2026-10-10 round 29 route 31: the not-excluded vectors at $M=6,10,22$ all have explicit decompositions with fewer than $M$ terms ([[S1221]])."
- **S0627**, **S1000**, **S0628**: untouched. Nothing is refuted.

## Referee notes (round 29 route 34, `attacks/round29-depth/34-referee-31.md` Section 5)

- Agreed: S1063 is answered no for the builder family, and S0925 stays `stated`. In the S1063 History line, "Every $0/1$ vector has $\chi(t)\le M-1$" should carry the scope of S1221: for $s=L=1$ only the root space $\mathbb F_2^5$ ($m=5$) is covered.
- Addition for the S1063 History: Theorem 2.1 ([[S1220]]) alone answers S1063's first question **no for every chain of S1063's class with $s\le L-1$**, not only for the builder. Such a chain has $\#\mathrm{spine}=2L-1$ and $2s\le2L-2$ leaves, so $\chi(t)\le M-(2L-1)+2s\le M-1$. What stays open in S1063's class is $s\ge L$ with parent cells that cannot all be paired in parallel, which is [[S1222]]. The coordinator should keep S1063 `stated` and point to S1221 and S1222.
- At $M=6$ there are $32$ vectors with $e^{\min}(V,t)=4$, not $16$. The $16$ named in the route file are those route 23 left open; the other $16$ were already excluded. Every one of the $32$ has $\chi(t)\le5$.
