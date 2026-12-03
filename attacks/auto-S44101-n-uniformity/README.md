# auto-S44101-n-uniformity (agent E, run 54, 2026-12-03)

**Claim.** Card S44101 (Conj HF_qp). Goal chain S44102 -> S39565 -> S41811 -> S41800.

**Method.** Show that uniformity in $n$ is free. Merge the Lagrangians of a list as in S45180 with a polylogarithmic threshold $T$. The final classes are $T$-far, and their common codes have codimension at most $(k-1)T$. Each class is then a sum of sector lists on at most $(k-1)T$ logical qubits (S45300, Lemma 2), and far classes glue (S45300, Lemma 3, rerun with general windows). So frames of size $2^{\mathrm{polylog}(nk)}$, with $\lambda_{\min}$ at least the inverse, for all $n$ give HF_qp.

**Card ids reserved:** S45700-S45739 (above main's highest block S45660).

## Log

- Run 54 start: PRs 162-167 and 169-172 merged; S45300 and S45420 on main.
