# P09 report: deep two-strand lifts

Agent P09, round 38, date 2026-10-31. Id block S4400-S4409, used S4400-S4405. Proofs: `attacks/round38-prove/P09-note.md`. Cards: `attacks/round38-prove/cards-P09/`. Plan: `attacks/round38-prove/plan-P09.jsonl`. Everything by hand, nothing run.

| card | outcome | target | reason, at most 25 words |
|---|---|---|---|
| S2283 | D | none | All clauses open. Under (S) they hold for every $\gamma$ (S4403). Missing: exclude non-preserving lifts when $\chi(c)=M$. |
| S3733 | D | none | Holds under (S). Both clauses open without it. Example S4404 shows unit values fail, so the sealed route to $2L+3$ is dead. |
| S3536 | C | none | Chain at $L=5$, $M=22$, depth $12$: lift $c\otimes\delta_0$ with $s'_{B^0_a}(\cdot,1)=0$ meets every hypothesis as sealed. S4402. |
| S3537 | B | S4401 | Twisted pieces can be dependent (Example P), so S3520 fails at a slice. True: cells are constant; a third alternative, an exact unit relation. |

New cards, all `proved`:

- S4400: pinning for $R$-valued targets, no independence, third alternative (c) an exact unit relation.
- S4401: true core of S3537.
- S4402: Example K at every $L\ge3$.
- S4403: under (S), $\chi(c)<4L+2$ for every $\gamma$. Strengthens S4295.
- S4404: Example K$'$, $\gamma=1$ at $\varphi=\mathbf 1_1$ with $c$ taking the value $2$.
- S4405: a block with quiet points in both atoms is degenerate; with $\chi(c)=M$ almost no block is.

## Outcome D details

### S2283

The sealed proof runs through S2281(2), S2282(2), both false. The hypothesis $\chi(c)=M$ is never used there, and every known counterexample to support preservation has small rank, so the card itself is neither proved nor refuted.

**Missing lemma.** If $c$ is deep with $\chi(c)=M$ and $\tilde t$ is a lift of $c$ in $V$ under the hypotheses of clause (1) or (2), then (S) holds.

By S4403 this gives (1) and (2), and (3) follows from (1), (2) with S1320(3) and S0381 as in route 31. Tried: the cascade with $E_j=\{v(Y_j)=v_j\}$ holds at every $j$ unconditionally (note, section S2283). S4405 forces foreign pieces onto almost every block. A hand model with the swap $\ell\mapsto\ell\oplus1$ gives at most one non-degenerate block per pair of levels, which would finish. It does not cover other offsets, pattern (C) of S4290, or tilts of the root quadric, and I could not close these.

### S3733

Two clauses, (i) $\gamma=1$, (ii) $\chi(c)\le2L+3$. Both hold under (S): S4293, S4295, S4403.

**Missing lemma.** (i) At $\varphi=\mathbf 1_k$ a deep $c$ with a lift in $V$ has $\gamma\in\{0,1\}$. (ii) The rank bound, or a counterexample with a lower bound.

Tried for (i): if a point of $N_0\times0$ meets no other piece at any $z$, then $\gamma=2^{\mathrm{rk}\,k_0}$, so $\gamma=1$ when the root stays on level $0$. Energy balance between levels $0$ and $1$ gives $\gamma=1$ on every pattern I checked by hand, but I have no complete list of patterns.

## Flags not chased

- S3733(ii) may be false. Two independent K-blocks ($L=7$, $k=2$, $\varphi=\mathbf 1_2$) appear to give $\gamma=1$ and block count $21>17$. I checked the blocks separately and have no rank lower bound.
- S3536: route 14 defines a lift with $\chi(\tilde t)=M$; the sealed Statement does not, and the counterexample has $\chi(\tilde t)<M$. With that extra hypothesis the statement is different and open. See `doubt` in the plan. Under $d_{\mathrm{overlap}}$ I took the codimension reading of S3531's own example.
- S3537, Example P: $c$ is one stabilizer state, so the basis does not attain $e^{\min}(V,c)$, and $\chi(\tilde t)<8$. The sealed Statement assumes neither. I have no example with the basis attaining $e^{\min}$.
- S3520 is sealed for $0/1$ targets; S4400 is the form slices need. Its Evidence could point there.
- S4291(2),(3) at quiet points need no global (S): S4405 is that local form. S4294 might have a local form too; not written.
- Level encoding: K needs $\Delta_1=\Delta_3$. For chains whose offsets $\Delta_j$ are independent (any $L\le2$, or a thermometer code) re-entry is impossible and (S) may be provable in regimes (a), (b). I began this and stopped at pattern (C) and at residual left on the lower coset of $B$.
- S2281(2), S2282(2) at $L\le2$ stay open for the same reason.
- S3538's Statement cites S3536 as a label only, not in `uses`.
