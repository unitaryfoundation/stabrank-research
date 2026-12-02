# auto-S41800: block-local decompositions of T powers through orthogonal Pauli-split frames

## Card

[[S41800]] (goal): $\chi_\delta(T^{\otimes n})\ge n^{2+\epsilon}$ at fixed error. Agent E, run 27, 2026-12-02.
Reserved ids: S43820-S43859 (PR 116 holds S43780-S43819).

## Why

The rank-extent route stops at lists with no heavy Pauli ([[S4544]], Limit; the
compressed chain [[S40641]]). In the restricted model where every term is a product of
stabilizer states over one fixed partition of the qubits into blocks of at most $b$ qubits
(the shape of every tensor-power construction), a heavy Pauli always exists hereditarily:
on a block of $b$ qubits some Pauli fixes a fraction $1/(2^b+1)$ of the letters.
[[S4544]] uses the number $A$ of letters per block and an $n$-free count, and gets
$s\ge2^{\Omega(\sqrt n)}$ for $A=O(1)$. Counting with the qubit number instead should give
$\exp(\Omega(n/(2^b\log n)))$, superpolynomial up to $b\approx\log_2n-3\log_2\log_2n$.

## Method

1. Orthogonal Pauli split: $V\subseteq\Pi_+V\oplus\Pi_-V$ for a block Pauli $P$; both halves
   are spans of block-product states on $n-1$ qubits; leaves are single rays. The
   frame is orthonormal, of size at most $\sum_{i\le d}\binom ni$ with $d=O(2^b\log k)$.
2. Extent of the span at most the frame size; compare with $F(T^{\otimes n})$.
3. Card the frame theorem and the restricted lower bound; one referee each (neither
   concludes a goal).

## Log

- 2026-12-02 run 27: claimed.
