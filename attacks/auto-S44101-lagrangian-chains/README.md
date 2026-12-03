# auto-S44101-lagrangian-chains (agent E, run 48, 2026-12-03)

**Card.** [[S44101]] (Conj HF_qp), goal chain [[S44102]] → [[S39565]] → [[S41811]] → [[S41800]] (all refereed).

**Ids reserved.** S45220-S45259 (PR 160 holds S45180-S45219).

**Why.** Merging classes of a stabilizer list by Lagrangian (S44860 on `main`; the sharper sector-count version is in PR 160, named only) costs a code codimension that grows linearly in the number of merged Lagrangians. General lists have up to $k$ Lagrangians, and chains of pairwise close Lagrangians force the cascade. This run asks whether chains can be handled: by re-centering clusters on a Lagrangian near all members, by cutting a chain into segments, or by working sector by sector.

**Method.** (1) Center frames: expand a cluster in the basis of one Lagrangian within distance $R$ of all members, frame size $k2^R$. (2) Cluster separation needed for block Gershgorin, and whether chains admit segmentations. (3) Recursion inside sectors of the merged code.

## Log

- 2026-12-03: claim opened.
