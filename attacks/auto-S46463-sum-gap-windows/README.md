# S46463 (FF): the Friedrichs gap of a sum, and windows that are conditioned one at a time

## 01 Claim

- Card: S46463 (Conj FF), the Friedrichs floor between the container $U_r$ and spans of stabilizer states.
- Date: 2026-12-09, agent E, run 153.
- Ids reserved: S47820-S47859. These lie above main, above PR 226 (S47740-S47779) and above PR 227 (S47780-S47819).
- Why: two floors are now known, and each pays a price.
  - The multi-scale floor ([[S47660]], and S47740 in PR 226) needs no conditioning, but consecutive windows of support dimensions must be about $\sqrt{k\log k}$ apart. That gap comes from the peak bound.
  - The conditioned floor (S47780, PR 227, not on main) needs no gaps, but it needs the whole list to be well conditioned.
- Method:
  1. A general lemma on the Friedrichs gap of a sum. If $A\subseteq W$, $V_1\subseteq W$, and every $b\in V_2$ has $\|P_Wb\|^2\le\theta\|b\|^2$, then $\mu(A,V_1+V_2)\ge\mu(A,V_1)(1-\theta)/16$.
  2. Apply it window by window, with $W$ the sum of coordinate subspaces on $K_r$ together with the supports of the lower windows. The bound for $V_2$ is the Gram and pointwise Cauchy–Schwarz bound, with $K_r$ enlarged to these supports.
- Target: FF for lists whose windows are conditioned one at a time, with gaps of only $\log_2(k/\lambda)+O(1)$ and up to $\delta n/5$ windows.
- Goal link (exploratory): FF gives mixed LOWCAP ([[S46465]]) through [[S46464]]. The lemma is a reusable tool for gaps of sums of stabilizer spans, which SPLIT ([[S43460]]) also needs.
- S47780 is not on main, so I restate its two-line coefficient bound in the proof and cite it only in prose.

## Log

- Run 153: claimed.
- Run 153: proved S47820 and S47821 (`02-proof-sum-gap.md`).
  - S47820: if $A,V_1\subseteq W$ and $V_2$ is $\theta$-far from $W$, then $\mu(A,V_1+V_2)\ge\mu(A,V_1)(1-\theta)/16$.
  - S47821: windows of minimal support dimension $m(u)$, each conditioned on its own with floor $\lambda_i$, are glued by S47820. $W$ is the coordinate subspace of $K_r$ enlarged by the lower supports, each in its own minimal basis. Gaps of $\log_2(k^2/\lambda_i)+5$ suffice, and the loss is $2^{-4.5}$ per window. A fresh referee is checking both.
