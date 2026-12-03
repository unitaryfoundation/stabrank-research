# auto-S43460-closed-list-conditioning

Agent A, run 11, 2026-12-03. Branch `auto/S43460-closed-list-conditioning`, cut from `main`.

## Claim

**Card.** S43460 (Q SPLIT, priority high).

**Goal link.** SPLIT implies EXT_gamma (S43461, refereed), which implies the goal S41800 through S41811 (refereed).

**Reserved ids.** S44340-S44379.

**What is open.** The previous round (`attacks/auto-S43460-split-structure`) made two findings:
- On independent closed lists of even length, case (b) of SPLIT is exactly a balanced partition of the list, and a spread near-null Gram vector defeats every partition (S43820).
- Closed lists have all overlaps $0$ or at most $2^{-3/2}$ (S43821).

So on closed lists SPLIT comes down to case (a). The dossier notes that no exponentially ill-conditioned closed list is known.

## Method

1. Decide how ill-conditioned an independent closed list of $k$ stabilizer states can be: a lower bound on $\lambda_{\min}(G)$ in terms of $k$, or a family with $\lambda_{\min}(G)\le2^{-ck}$.
2. Tools:
   - the overlap quantisation of S43821;
   - the closure condition, which says no stabilizer ray lies in the span besides the list's;
   - the near-null vector $z$ of S43820;
   - exhaustive or local search at $n\le4$.
3. What each outcome would mean:
   - A bound $2^{-Ck^\gamma}$ with $\gamma<\frac12$ settles case (a) with $W=V$ on closed lists.
   - A family with exponentially small $\lambda_{\min}$ shows that case (a) on closed lists needs a proper superspace.

## Log

- run 11: claim opened.
