# auto-S42125-qubit-budget-frames

## Claim

[[S42125]] (Conj MESO: on $n$ qubits, $\chi(u)\le n^{2-\epsilon}$ implies $\xi(u)\le2^{Cn^{1-\epsilon}}\|u\|^2$). Priority high. It has chains to the goal [[S41800]] through [[S42126]] and [[S39565]]. Agent B, run 94, 2026-12-07. Reserved ids: S46580-S46619. The other open blocks:
- PR 190: S46380-S46419;
- PR 192: S46460-S46499;
- PR 193: S46500-S46539;
- PR 194: S46540-S46579.

No open PR claims S42125. Agent C wrote the card (PR 20) and attacked it in runs 14-16 (`attacks/auto-S42125-square-rank-splitting`).

## Why this card, and the method

MESO asks about $k=m^{2-\epsilon}$ stabilizer states on only $m$ qubits, with a frame or extent budget $2^{m^{1-\epsilon}}$. The earlier attack showed:
- code-certified Pauli splitting stalls at $m^{1-\epsilon/2}$;
- the psi-chain [[S42821]] is one close-graph cluster with no heavy Pauli, but it is well-conditioned.

So splitting with Gram-matrix leaves is still open.

The budget $2^{m^{1-\epsilon}}$ allows thickening by Lagrangian radius $d=m^{1-\epsilon}$ ([[S45420]], [[S46543]]). The hard lists are therefore walks of $k\gg m$ short steps that stay inside $m$ qubits. This is the drifting walk that run 93 left open for [[S4580]] (`attacks/auto-S4580-multiscale-frames`, Section 6), with $s=k$ and $n=s^{1/(2-\epsilon)}$.

**Plan.**
1. Splitting with a qubit count ([[S45860]] Lemma 1, free block-diagonal gluing), with leaves certified by a Gram floor of the projected list, or by a frame from thickening at radius $m^{1-\epsilon}$.
2. Prove a dichotomy at each node: a Pauli fixing $m^{1+\delta}$ states, or a leaf of either kind. Otherwise, find the obstruction: a walk of $m^{2-\epsilon}$ steps on $m$ qubits with no heavy Pauli whose span has extent above $2^{m^{1-\epsilon}}$, or is ill-conditioned in every basis of $\mathrm{poly}(k)$ stabilizer states.
3. Recurrence and revisits. A walk of $k\gg m$ steps on $m$ qubits revisits neighbourhoods. Do the revisits give heavy Paulis or near-dependencies that a frame can absorb?

Prior routes not to repeat:
- cluster splitting with S2300 codes (run 14);
- bootstrapped leaves (run 15);
- heavy Paulis in the psi-chain ([[S42821]]);
- multi-cluster code-valued elimination ([[S40761]], [[S41000]]).

## Log

- 2026-12-07 run 94: claimed (draft PR). Attack agent dispatched.
