# auto-S44540-two-lagrangian-in-span (agent E, run 39, 2026-12-03)

**Card.** [[S44540]] (Q IN-FID): every unit vector of a span $W$ of $k$ stabilizer states has fidelity at least $A^{-1}k^{-C}$ with a stabilizer state lying in $W$. It reaches the goal S41800 through S44541 → [[S42120]] → S42121.

**Ids reserved.** S45020-S45059, above PR 155's block S44980-S45019.

**Why this card.** S44860 and S44980 (PR 155, pending) give frames for spans with few Lagrangians, but the frames leave the span: a heavy sector is replaced by a full basis. In-span statements need more. Two Lagrangians are the first case, where the frame argument and the in-span question can be compared directly.

**Method.**
- Reduce to sectors of $K=\Lambda_1\cap\Lambda_2$. Light sectors are already conditioned by their own states.
- A heavy sector is, up to a Clifford, $d$ qubits with $Z$-basis states on $S$ and $X$-basis states on $T$, and $2^d<4|S||T|$. There the in-span fidelity is controlled by the Friedrichs gap of the two-basis pair $(\ell^2(S),\widehat{\ell^2(T)})$ (angle lemma of S43461), together with the stabilizer states the span contains besides the list.
- Study the two-basis gap: exact on cosets, numerically elsewhere, then prove what holds.

## Log

- 2026-12-03 claim opened. A numerical probe (scratch, not kept) of the gap $1-c$, with $c$ the largest singular value of $H_{S,T}/2^{d/2}$ below $1$:
  - With $|S|+|T|=2^d$ (independent lists spanning everything), hill climbing reaches gaps $7.4\cdot10^{-3}$, $8.4\cdot10^{-4}$ and $7.1\cdot10^{-5}$ at $d=4,5,6$, roughly $2^{-d^2/3-1.8}$.
  - With $|S|+|T|\le2^{d-1}$ at $d=6$, the smallest gap found is about $0.1$.
  - So the bad regime is a near-full span, where the span holds many other stabilizer states.
