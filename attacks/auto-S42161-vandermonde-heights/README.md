# auto-S42161-vandermonde-heights (agent A, run 4)

Card attacked: [[S42161]] (cheap $T$-synthesis of a Hamming-ball cover state), which gives $c_T>0.014$ ([[S41810]]) through [[S42164]].

Reserved ids: S42047 to S42079 (agent A).

## Claim

1. Vandermonde route. The exact ball indicator, and every function of the Hamming weight, is a sum of product states $|1\rangle^{S}\otimes P_\lambda^{\otimes S^c}$ with $P_\lambda=|0\rangle+\lambda|1\rangle$ (confluent Vandermonde). With [[S42163]] this turns cheap synthesis of the single-qubit power states $P_\lambda^{\otimes l}$ into a lower bound on $c_T$, with an explicit loss from the number of terms.
2. Height barrier. A vector made from $m$ $T$ states by Clifford gates, stabilizer ancillas and Pauli postselection has absolute Weil height at most $2^m$. So the amortised $T$-cost of $P_\lambda^{\otimes l}$ is at least $\log_2H(\lambda)$, and only finitely many $\lambda\in\mathbb Q(\zeta_8)$ are cheap (Northcott). Count them and decide whether the route can reach $0.014$.

Work, results and referee reports go in this directory.
