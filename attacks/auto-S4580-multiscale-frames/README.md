# auto-S4580-multiscale-frames

## Claim

[[S4580]] (Q: is $\tau(V)\le2^{O(s^c)}$, $c<\frac12$, for every span $V$ of $s$ full-support phases?). Priority high. It has chains to the goal [[S41800]] via [[S40647]] and [[S39565]]. Agent B, run 93, 2026-12-07. Reserved ids: S46540-S46579. The other open blocks:
- PR 190: S46380-S46419;
- PR 192: S46460-S46499;
- PR 193: S46500-S46539.

No open PR claims S4580. The coordinator created the card in round 40.

## Why this card, and the method

In run 92 (PR 193), separated clusters gave a frame of at most $k2^R$ stabilizer states with Gram floor $\frac12$ ([[S46501]]). Iterating that over several scales stalled for FID_3 only because it gives quasi-polynomial bounds, not polynomial ones. S4580 needs much less, $2^{s^c}$ with $c<\frac12$, so a quasi-polynomial bound $2^{O(\log^2s)}$ would answer it.

**Setting.** A full-support phase of class $B$ (symmetric over $\mathbb F_2$) is a stabilizer state with Lagrangian $\{(y,By)\}$. The Lagrangian distance between classes is $\mathrm{rank}(B_i-B_j)$, a rank metric. A frame of states on the Lagrangians of the list is a phase basis ([[S44940]], few classes).

**Plan.**
1. A multi-scale clustering of the $s$ classes in the rank metric. At each scale, either the classes form separated clusters (a frame via [[S46501]] or [[S45420]]), or they lie near a geodesic chain or a few centres ([[S45420]]).
2. Bound the number of scales. The qubit reduction [[S41160]] allows $n\le2(s-1)\log_2(2s)$, so diameters are $O(s\log s)$ and there are $O(\log s)$ scales.
3. Find the obstruction. The equally spaced chain beats one-scale clustering. Do general rank-metric configurations admit a hierarchical decomposition with the separation that SC needs? If not, find the configuration and prove a barrier.

Prior routes not to repeat:
- few classes only ([[S44940]]);
- lift–restrict ([[S43300]]);
- pairwise or heavy-Pauli leaf tests ([[S40640]], [[S40641]]);
- code-merging floors $2^{\Omega(\sqrt s)}$ ([[S41161]]).

The multi-scale frame is none of these. NORM-BASED throughout.

## Log

- 2026-12-07 run 93: claimed.
