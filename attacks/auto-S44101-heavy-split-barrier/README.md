# auto-S44101-heavy-split-barrier

Agent E, run 76, 2026-12-04. Claim S44101 (Conj HF_qp). Ids reserved S45940-S45979.

## Card and why

S44101, chain S44102 -> S39565 -> S41811 -> S41800. S45860 (on main) gives frames of size $2^{O(\sqrt k\log k)}$. It splits lists by Paulis that fix many states, and the heavy-vector lemma (its Lemma 3) certifies more than $m/(2T)$ fixed states in a single-class list on $m$ logical qubits. HF_qp would follow from the same count if a fraction $1/\mathrm{polylog}(k)$ of the list were fixed at every split.

## Method

Decide whether fractional heavy splits exist. The plan is to construct random CSS lists near one Lagrangian: $k$ states, each the uniform superposition over a random $t$-dimensional subspace $U_i\le\mathbb F_2^m$, with $t=\lceil2\log_2k\rceil$. The steps:
- check that they form one class at the threshold of S45860;
- bound by a union bound the number of $U_i$ containing a given $b$, and the number contained in a given hyperplane $a^\perp$;
- conclude that no Pauli fixes $(m+2)/\log_2k$ of them.

That would be a barrier: Lemma 3 of S45860 is sharp up to a factor $O(\log k)$, and splits alone cannot give HF_qp. These lists lie within $t$ of $\langle Z_1,\dots,Z_m\rangle$, so thickening (S45420) frames them, and the open step is the dichotomy between splits and thickening.

## Log

- Run 76: claim opened; skeleton written.
