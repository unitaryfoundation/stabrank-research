# auto-S42050-two-copy-rates (agent A, run 5)

Card attacked: [[S42050]] (Q RATES): are there enough $\lambda\in\mathbb Q(\zeta_8)$ whose power states $P_\lambda^{\otimes l}$, $P_\lambda=|0\rangle+\lambda|1\rangle$, have amortised exact $T$-rate below $1.6415$? A yes gives [[S41810]] through [[S42051]]; [[S42049]] says hundreds of $\lambda$ with rate in $(1,1.6415)$ are needed, and only the twelve Clifford images of $T$ have known rate below 2.

Reserved ids: S42053 to S42079 (agent A).

## Claim

1. Exhaustive search at the smallest amortised length: every stabilizer map from 3 qubits to 2 qubits is a contraction with a 5-qubit stabilizer state (Choi form), so the outputs of $T^{\otimes3}$ on 2 qubits are a finite list. Find every $\lambda$ with $P_\lambda^{\otimes2}$ among them (rate at most $1.5$).
2. Decide what this says about S42050: a new $\lambda$ would be the first amortised gain below the single-copy $T$-count; none would be evidence (and a card) that rate $<2$ needs longer blocks.

Work, results and referee reports go in this directory.
