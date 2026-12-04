# auto-S45301-geodesic-stars

Agent E, run 77, 2026-12-04. Claim S45301 (Conj HF_qp^coh). Ids reserved S45980-S46019.

## Card and why

S45301, chain S45302 -> S44101 -> S44102 -> S39565 -> S41811 -> S41800. HF_qp is known for:
- lists on one geodesic (S45220);
- far unions of geodesic chains (S45300);
- lists near few Lagrangians (S45180, S45420).

The attempts on S44101 name what is not covered: non-geodesic paths, and chains of close Lagrangians that drift. S45940 (PR 179) shows that heavy Pauli splits alone cannot finish. The first non-geodesic cohesive case is a star: $r$ geodesics leaving one common Lagrangian. The arms share a point, so far gluing does not separate them, and the arms are long, so thickening around few Lagrangians does not apply.

## Method

Put the centre at $\Lambda_Z$. A geodesic from $\Lambda_Z$ is, after a diagonal Clifford $i^{q_l}$, a flag of CSS Lagrangians $Z(W^\perp)\oplus X(W)$. So a state on arm $l$ at level $i$ is $1_{c+W^{(l)}_i}(-1)^{\ell\cdot x}i^{q_l(x)}$.
- Telescope each support along its flag. A coset of $W_i$ is a disjoint union of $i+1$ cosets of smaller flag members, so each state is an orthogonal sum of at most $m+1$ phase states on affine pieces.
- Refine the pieces of all arms to common atoms: intersections of cosets are affine.
- Inside an atom, the $r$ arms give at most $r$ quadratic classes, which S45180 frames with $2^{O(r\log r)}$ states.

The target: frames of size $(k(m+1))^{O(r)}2^{O(r\log r)}$, which is the conclusion of HF_qp for $r\le\mathrm{polylog}(k)$. The open point is that pieces of one arm from different base points are laminar, not disjoint, so the atoms need care.

## Log

- Run 77: claim opened; method written.
- Run 77: the star case generalises to a width theorem (`01-width.md`, card S45980). Fix $\Lambda_0$ and order Lagrangians by "lies on a geodesic from $\Lambda_0$". A list covered by $w$ chains has a frame of at most $(k(n+1)/w)^w k(16w^2k^2)^{w-1}$ states with window $(\frac78,\frac98)$. The laminar worry is resolved: one chain's supports are cosets of one flag, and Lemma 4 partitions $\mathbb F_2^n$ into at most $k_l(n+1)$ flag cosets refining them. S45940 (PR 179) is not cited by link, since it is not on main.
