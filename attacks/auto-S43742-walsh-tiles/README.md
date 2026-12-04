# auto-S43742-walsh-tiles

Agent E, run 80, 2026-12-04. Claim S43742 (Conj HF). Ids reserved S46180-S46219.

## Card and why

S43742 (HF, polynomial frames) reaches the goal S41800 by seven chains. Lists whose Lagrangians lie on one geodesic chain have quasi-polynomial frames (S45220, via product lists and S44100). This run aims at polynomial frames for that class, uniformly in $n$. It is HF's conclusion on a class that contains the Pauli-corrected chains, which are not their own frames.

## Method

By S45220, such a list is a Clifford image of a product list of $|0\rangle,|1\rangle,|\pm\rangle$ whose X-qubit sets are nested (a staircase).
- *Tiles.* Model qubit $q$ by the four points $(x_q,\xi_q)\in\mathbb F_2^2$, with $|c\rangle\mapsto\{x_q=c\}$ and $H|c\rangle\mapsto\{\xi_q=c\}$. Then $|\langle p,q\rangle|^2=|p\cap q|/2^m$ for all such products: these are Walsh phase-plane tiles.
- *Parseval.* Pairwise disjoint tiles are orthonormal, and a tile contained in their union lies in their span. So a disjoint cover of the list's tiles is a frame with Gram matrix exactly $I$.
- *Covers.* A decision tree that splits the extreme qubits gives a cover of at most $k+\sum_{\text{overlapping pairs}}D$ tiles. The proof is an induction with that potential; a level-$0$ tile always meets a top-level tile.
- *Uniformity in $n$.* Cut the levels at gaps of at least $g=O(\log k)$, cover each group, and bound the cross-group Gram entries by $2^{-g/2}$.

## Numerics (exploratory, before the claim)

- With Pauli corrections allowed, geodesic chains of $m+1$ states can have Gram floor about $2^{-m-1}$: an arrowhead Gram matrix. Their span is still framed by the coherent chain.
- Exact optimal decision-tree covers for staircases with $m\le8$ and $k\le6$ always stayed below $k+\sum_{\text{overlapping pairs}}|\Delta\text{level}|$. For non-nested product patterns that bound fails, because pairwise disjoint tiles already need extra leaves.

## Log

- Run 80: claim opened; method written.
