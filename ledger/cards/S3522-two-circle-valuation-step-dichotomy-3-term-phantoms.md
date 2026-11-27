---
id: S3522
slug: two-circle-valuation-step-dichotomy-3-term-local-phantom-clusters
kind: theorem
status: refereed
priority: archived
round: 32
agent: 14-loopy-poset-01-depth-s0925-and-lifts-s1322
tags: ["phantom-clusters", "3-cell", "two-circle", "valuation-step", "01-depth"]
uses: [S3970, S3979]
title: Two-circle valuation-step dichotomy for 3-term local phantom clusters in deep towers
proofs: [attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md, attacks/round35-repair/W2-J-note.md#sec-9]
referees: [attacks/round36-referee/referee-N74.md]
statement_sha: fa1de6fb607f45fd
related: [S0925]
---

# S3522: Two-circle valuation-step dichotomy for 3-term local phantom clusters in deep towers

## Statement
Suppose three pieces $\{l_1, l_2, l_3\} \subseteq T$ form a primitive 3-term local phantom cluster (`S3161`) on the affine hull $W_T = \operatorname{aff}(\Omega_T)$ of a realised cell $\Omega_T \ne \emptyset$:
$$c_{l_1} \tilde{s}_{l_1}(x) + c_{l_2} \tilde{s}_{l_2}(x) + c_{l_3} \tilde{s}_{l_3}(x) = 0 \qquad \forall x \in W_T,$$
with no proper 2-subset vanishing on $W_T$. Order their valuations as $e_{l_1} \ge e_{l_2} \ge e_{l_3} \ge 1$. Then:
1. **(Top Tie):** $e_{l_1} = e_{l_2} =: e$.
2. **(Bounded Step $\delta \in \{1, 2\}$ for Non-Colinear Triples):** If $\tilde{s}_{l_1}$ and $\tilde{s}_{l_2}$ are not proportional on $W_T$, then $e_{l_3} = e - \delta$ with **$\delta \in \{1, 2\}$**. Specifically, $\delta = 0$ is impossible by odd Gaussian parity ($1 + 1 + 1 \equiv 1 \not\equiv 0 \pmod{\varpi R}$), and $\delta \ge 3$ forces $\tilde{s}_{l_1} = \zeta_{12} \tilde{s}_{l_2}$ on $W_T$ by `S3521`(3), which reduces $\{l_1, l_2, l_3\}$ to a colinear effective pair $(c_{l_1}\zeta_{12} + c_{l_2})\tilde{s}_{l_2} + c_{l_3}\tilde{s}_{l_3} = 0$.
3. **(Equivalent $(2+1)$ Step Law):** Every non-colinear 3-term local phantom cluster on $W_T$ splits $W_T = Q^+ \sqcup Q^-$ into two codimension-1 half-flats and acts as an exact downward $(2+1)$ step of size $\delta \in \{1, 2\}$.

## Proof Summary
Multiplying by $\varpi^{e_{l_1}}$ and reducing modulo $\varpi R$ forces $e_{l_1} = e_{l_2} = e$ (otherwise a single unit remains) and excludes $e_{l_3} = e$ (since three units sum to $1 \pmod{\varpi R}$). If $e - e_{l_3} \ge 3$, reducing modulo $\varpi^2 R$ forces $\tilde{s}_{l_1}/\tilde{s}_{l_2} = \zeta_{12}$ to be constant on $W_T$ (`S3521`), collapsing $\{l_1, l_2\}$ to a single state proportional to $\tilde{s}_{l_3}$. Thus non-colinear two-circle 3-term phantoms (`S3161`) necessarily have $\delta = e - e_{l_3} \in \{1, 2\}$.

## Source
- `attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md`, Theorem 1.3.

## History

- 2026-10-29 round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 14, Agent 14): verdict Minor: top tie, parity, gap $\ge3$ collapse check; $\delta=2$ impossible by S3162 Status unchanged.
- 2026-10-30 attacks/round35-repair/succ-14-report.md: the sealed citation of S3521(3) now means S3720 with $D=W_T$; S3162 added for clause 3, it gives $\delta=1$.
- 2026-10-30 attacks/round35-repair/W2-B-report.md: top tie is direct parity; the route cites S2502, S2506 only as a closing remark, and no clause of S2506 is used.
- 2026-10-30 attacks/round35-repair/W2-J-report.md: citations "(S3161)" name the wrong card; note section 9 reproves all three clauses from S3979, and $\delta=1$ on non-colinear triples, so $\delta\in\{1,2\}$ holds.
- 2026-10-30 attacks/round35-repair/W3-E-report.md: S3162 dropped; S3979 is already in `uses`, and attacks/round35-repair/W2-J-note.md section 9 proves all three clauses from it.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N74.md`): Correct. W2-J section 9 with S3979 proves all three clauses. A hand re-derivation of the two-circle case gives $\delta=1$ and hyperplane level sets. Route 14's mod $\varpi^2$ step is wrong but not needed. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
