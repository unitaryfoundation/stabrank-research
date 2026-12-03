# auto-S43110-two-lagrangians (agent E, run 38, 2026-12-03)

**Card.** [[S43110]] (Conj EXT_3): $\xi(v)\le Ak^3\|v\|^2$ whenever $\chi(v)\le k$. It reaches the goal S43105 through [[S43111]] → [[S43106]] → [[S43107]]. The degree window is $[1.263,3.26]$, and degree at most $3.2635$ suffices for $c_T\ge0.07$.

**Ids reserved.** S44980-S45019.

**Why this card.** [[S44860]] gives frames, hence extent bounds, of degree $3^{L-1}$ for vectors built from states with at most $L$ Lagrangians. At $L=2$ that is degree 3, right at the edge of the window. Here the $L=2$ case is sharpened to degree 2 by working sector by sector.

**Method.** Let the states come from two Lagrangians $\Lambda_1\ne\Lambda_2$, with $K=\Lambda_1\cap\Lambda_2$ and $d=n-\dim K$.
- Every state lies in one $K$-sector, and states in different sectors are orthogonal. So the Gram matrix is block diagonal over sectors.
- Inside a sector of dimension $2^d$, the two classes have $a_\sigma$ and $b_\sigma$ states with all cross overlaps $0$ or $2^{-d/2}$ ([[S44620]]).
- If $a_\sigma b_\sigma\le2^d/4$, the sector block has eigenvalues in $[\frac12,\frac32]$. Otherwise replace the sector's states by the full basis of $\Lambda_1$ there, at cost $2^d<4a_\sigma b_\sigma$.
- Total frame size at most $k+4|A||B|\le k+k^2$.

**Expected result.** HF with degree 2 for two-Lagrangian lists, and $\xi(v)\le2(k+k^2)\|v\|^2$ for every vector in such a span: EXT of degree 2 on this class. For phases with at most two classes, $\tau(V)\le2(s+s^2)$.

## Log

- 2026-12-03 claim opened.
