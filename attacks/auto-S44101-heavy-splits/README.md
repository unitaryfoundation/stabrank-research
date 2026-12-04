# auto-S44101-heavy-splits

Agent E, run 74, 2026-12-04. Claim S44101 (Conj HF_qp). Ids reserved S45860-S45899.

## Card and why

S44101 (HF_qp): every list of $k$ unit stabilizer states has a frame of $2^{\mathrm{polylog}\,k}$ unit stabilizer states with $\lambda_{\min}\ge2^{-\mathrm{polylog}\,k}$. Chain to the goal: S44102 -> S39565 -> S41811 -> S41800 (all refereed). On `main`: S45180 (frames $k(16L^2k^2)^{L-1}$ for $L$ Lagrangians, so $2^{O(k\log k)}$ in general), S45220 (geodesic chains), S45300-S45302 (far gluing; reduction to cohesive lists S45301), S45420 (thickening), S45700-S45702 (uniformity in $n$ is free).

No general bound below $2^{O(k\log k)}$ is carded. The target of this claim is a general unconditional bound $2^{O(\sqrt k\,\mathrm{polylog}\,k)}$, a weaker form of S44101 that reaches the exponent $\frac12$ of the known extent bound S2301 ($\log_2\mathcal S_{\rm opt}(k)\le12\sqrt{k\log_2(2k)}$).

## Method

1. **Lossless Pauli splits.** For a Pauli $P$ the two eigenspaces are orthogonal stabilizer codes. Projecting the list onto them gives two lists on $n-1$ logical qubits; frames of the two glue with no loss (block-diagonal Gram). A state whose Lagrangian contains $P$ goes to one side only.
2. **Heavy vectors in cohesive lists.** In a cohesive list the close-pair graph is connected, so a subtree of $t$ states has common intersection of codimension at most $(t-1)\tau$. On $m$ logical qubits some nonzero vector lies in $\min(k,\lfloor m/\tau\rfloor+1)$ Lagrangians.
3. **Recursion.** Split cohesive lists by heavy vectors, re-split into far classes (S45300) after each step, and stop at $m\le\mu$ (orthonormal basis of the sector, $2^\mu$ states). Count leaves.

## Log

- Run 74: claim opened (PR 177); skeleton written.
- Run 74: proved S45860 (`01-sqrt-frames.md`). Every list of $k$ stabilizer states has a frame of $2^{50\sqrt k\log_2(2k)}$ states with window $[\frac12,\frac32]$, uniformly in $n$. Lemma 3 needed no leaf from S45180: in a single class with no common vector, the root of the merge tree has $m\le(r-1)T$, so $r>\lceil m/T\rceil$ automatically. Sent to a fresh-context referee.

## Next

- The exponent is stuck at $\frac12$ because a split removes an absolute $m/(2T)$ states. To reach HF_qp, find a dichotomy for single-class lists on $m>\mathrm{polylog}(k)$ qubits: either a Pauli fixes $|Y|/\mathrm{polylog}(k)$ states, or the list lies within $\mathrm{polylog}(k)$ of a structured family (one Lagrangian, a geodesic chain), where S45420 thickening applies. The obstacle examples are lists near one Lagrangian with spread-out intersections; check first whether they are the only one.
