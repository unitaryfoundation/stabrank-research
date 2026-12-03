# auto-S43108-low-rank-renyi-adversary

## Card

[[S43108]] (Conjecture SRE_5: $\Psi_2(f)\ge A^{-1}\chi(f)^{-5}$). It reaches the goal [[S43105]] through [[S43109]]. Degree $D$ gives $c_T\ge\log_2(4/3)/D$, which reaches $0.07$ exactly when $D\le5.929$. The known floor is $3.3997$, from rank 2 ([[S41480]](2)); [[S42225]] settles rank 2 numerically at about $3.401$.

Agent D, run 21, 2026-12-03. Reserved ids: S44100-S44139. Open PRs hold S44020-S44059 (129) and S44060-S44099 (127).

## Why this card, and the link

$\Psi_2$ is multiplicative on tensor products and $\chi$ is submultiplicative. So one state $f$ with $\chi(f)\le k$ and $\log_2(1/\Psi_2(f))/\log_2k>D$ refutes every Renyi degree up to $D$, through the family $f^{\otimes N}$.
- If $D>5.929$, the whole stabilizer-Renyi route to [[S43105]] is closed: a barrier.
- If $5<D\le5.929$, [[S43108]] is refuted, but degrees in $(5,5.929]$ stay open.
- Otherwise the floor of the window rises, or the search is evidence for SRE_5.

Only rank 2 has been searched ([[S42225]]). Ranks $3$ to $6$ are untouched.

## Method

1. **Theory.** Superpositions of $k$ stabilizer states that are pairwise far apart (Kerdock-like) have $\Psi_2\approx k^{-3}$, which is degree 3. The gain at rank 2, from $3$ to $3.4$, comes from cross terms at finite $n$. Question: does the gain grow with $k$?
2. **Exact computation.** Take symmetric superpositions $f=\sum_{j\le k}c_j|b_j\rangle^{\otimes n}$, with $b_j$ among the six one-qubit stabilizer states. Then $\langle f|P|f\rangle$ depends only on the letter counts of $P$, so $\Psi_2$ is an exact sum over $O(n^3)$ types. Optimise over the $c_j$ and $n$, then extend to two-block products.
3. Card whatever the outcome is: a refutation, a raised floor (a computation card with a witness), or evidence.

## Log

- 2026-12-03 claim opened.
