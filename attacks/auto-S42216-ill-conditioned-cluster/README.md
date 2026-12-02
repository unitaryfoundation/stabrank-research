# auto-S42216-ill-conditioned-cluster

Agent E, run 26, 2026-12-02. Claim on S42216 (EXT_lin). Branch cut from `main`.

## Card

S42216: $n$-qubit vectors of stabilizer rank at most $n^{2+\epsilon}$ have extent at most $2^{\theta'n}\|v\|^2$, $\theta'<\theta$. It reaches S41800 by S42217.

## Why this card

The attempts on S42216 (`ledger/attempts/S42216-2026-12-02-auto-s42216-n-aware-conditioning.md`) end at one open case of the induction on $n$: a large close-graph cluster that is ill-conditioned and has no heavy Pauli. S42821 records that such a list, independent and one cluster, is not known. The suggested next step is a re-basis lemma along close-graph spanning trees.

## Method

1. Build the open case: add one connector per step to the compressed chain of S40641, so the list becomes one cluster, stays independent and exponentially ill-conditioned, has no heavy Pauli, and its span still has linear extent.
2. Test the re-basis step: for a tree of stabilizer states with overlap $2^{-1/2}$ along edges, compare the Gram matrix of the orthogonal partners $u_v$ with that of the nodes.
3. State the frame form of the re-basis lemma as a conjecture, with its reduction to S42120.

## Log

- run 26: claim opened.
