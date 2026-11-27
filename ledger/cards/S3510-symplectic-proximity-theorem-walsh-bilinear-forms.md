---
id: S3510
title: Symplectic proximity theorem for Walsh bilinear forms of overlapping computational-basis flats
kind: theorem
status: refereed
referees: [attacks/round32-krypton/17-referee-coordinator-review.md, attacks/round36-referee/referee-N97.md]
priority: archived
tags: [stabilizer-rank, symplectic, walsh-hadamard, qup, outside-protrusion]
uses: [S3507]
related: [S2303, S2324, S0001]
proofs: [attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: 46b2b244897d01bf
---

## Statement

Let $s_1, s_2$ be two computational-basis stabilizer states with support directions $U_1, U_2 \le \mathbb{F}_2^n$ ($\dim U_l = d_l$) and quadratic forms $Q_1, Q_2$. For any $B \in \mathrm{Sym}_n(\mathbb{F}_2)$, let $M^{(1)}, M^{(2)} \in \mathrm{Sym}_n(\mathbb{F}_2)$ be their Walsh bilinear forms along non-degenerate complements $\widetilde{U}_l \le U_l$ ($\dim \widetilde{U}_l = \tilde{d}_l = d_l - t_l(B)$) from `S3507`. Then for any common subspace $W \le \widetilde{U}_1 \cap \widetilde{U}_2$ of dimension $d_{12} := \dim_{\mathbb{F}_2} W$ on which $r_{12} := \mathrm{rk}_{\mathbb{F}_2}((Q_1 - Q_2)|_W)$, the difference of their Walsh bilinear forms satisfies:
$$
\mathrm{rk}_{\mathbb{F}_2}\big(M^{(1)} - M^{(2)}\big) \le 2(\tilde{d}_1 - d_{12}) + 2(\tilde{d}_2 - d_{12}) + r_{12} \le 2(d_1 - d_{12}) + 2(d_2 - d_{12}) + r_{12}.
$$
In particular, when $\widetilde{U}_1 = \widetilde{U}_2 = \mathbb{F}_2^n$, $\mathrm{rk}_{\mathbb{F}_2}(M^{(1)} - M^{(2)}) = \mathrm{rk}_{\mathbb{F}_2}(Q_1 - Q_2)$ is invariant under every $B \in \mathrm{Sym}_n(\mathbb{F}_2)$.

## Proof

Let $\mathcal{Z}_0 := \{z \in \mathbb{F}_2^n : M^{(1)} z \in W \text{ and } M^{(2)} z \in W\}$. Since $W \le \widetilde{U}_l$ has codimension $\tilde{d}_l - d_{12}$, $\mathrm{codim}_{\mathbb{F}_2^n}(\mathcal{Z}_0) \le (\tilde{d}_1 - d_{12}) + (\tilde{d}_2 - d_{12})$. For all $z, z' \in \mathcal{Z}_0$, $u_1 = M^{(1)} z \in W \le \widetilde{U}_1 \cap \widetilde{U}_2$ and $u'_2 = M^{(2)} z' \in W \le \widetilde{U}_1 \cap \widetilde{U}_2$, so the defining relations $\langle u'_2, (Q_1 + B) u_1 \rangle = \langle u'_2, z \rangle$ and $\langle u_1, (Q_2 + B) u'_2 \rangle = \langle u_1, z' \rangle$ subtract to give $z^T (M^{(1)} - M^{(2)}) z' = u_1^T ((Q_2 + B) - (Q_1 + B)) u'_2 = (M^{(1)} z)^T (Q_2 - Q_1)|_W (M^{(2)} z')$, which has rank at most $r_{12}$ on $\mathcal{Z}_0 \times \mathcal{Z}_0$. Extending from $\mathcal{Z}_0$ to $\mathbb{F}_2^n$ adds at most $2\,\mathrm{codim}(\mathcal{Z}_0)$ to the rank. Verified in `scripts/r32_13_walsh_dicke_check.py` (Test 5).

## History

- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 13, Agent 13); every step checked. Remark: clean proof via $Z_0$ and two test-vector identities verified
- 2026-10-29 spurious `uses` entries removed: S2320 (referee review: not used by the proof).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N97.md`): Correct. Duality on $\mathcal Z_0$ gives $z^T(M^{(1)}-M^{(2)})z'=u_1^T(Q_2-Q_1)u_2'$ with $u_1,u_2'\in W$; rank at most $r_{12}+2\,\mathrm{codim}\,\mathcal Z_0$. Full-rank case is the inverse-difference identity. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
