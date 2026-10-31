---
id: S3536
slug: universal-mod-varpi-valuation-tower-cascade-branching-bridge-forest-lifts
kind: theorem
status: refuted
referees: []
round: 32
agent: 14-loopy-poset-01-depth-s0925-and-lifts-s1322
tags: ["lossless-lifts", "bridge-forest", "valuation-tower", "reed-muller", "S1322"]
uses: [S2280, S2620, S3727, S4290, S4291]
title: Universal mod-varpi valuation-tower cascade and direction-space decoupling for general branching bridge-forest lifts
proofs: [attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md]
statement_sha: 44af72a99d60d1a4
related: [S1322, S4402]
---

# S3536: Universal mod-varpi valuation-tower cascade and direction-space decoupling for general branching bridge-forest lifts

## Statement
Let $c \in V \cap \{0,1\}^{2^n}$ be a target $0/1$ vector on a general branching bridge-forest hypergraph with clusters $C_0, C_1, \dots, C_K$ ordered along a directed step tree $T_{\mathrm{step}}$ from root $C_0$ at depth $E_{\max} > 2\log_2 M + 2$. Suppose each cluster $C_p$ has a unique-coverage complement atom $N_p = A_p \setminus \bigcup_{q \ne p} A_q$ satisfying the Reed–Muller protrusion condition of `S3531` ($\dim A_p \ge 3(|C_p|-1) + d_{\mathrm{overlap}}$) and that the cluster flats $A_p$ occupy distinct level cosets or linearly independent direction spaces.
Then for any $k$-ancilla lift $\tilde{t}(x, y) = \sum_{l=1}^M \gamma_l \tilde{s}_l(x, y) \in \{0,1\}^{2^{n+k}}$ whose Walsh slices $b_z$ satisfy $\mathrm{supp}(b_z) \subseteq S_V$ (or whose root slice coefficient satisfies $\gamma \notin B_z(0)$ with step slack $\delta = 2$), top-down induction along $T_{\mathrm{step}}$ forces
$$U_l = U_0 \qquad \text{and} \qquad \mathrm{supp}(s'_l(\cdot, z)) = A_l \qquad \forall l \in [M], \; \forall z \in U_0,$$
and hence $\mathrm{supp}(\tilde{s}_l) \subseteq A_l \times \mathbb{F}_2^k$ for all $l \in [M]$.

## Proof Summary
At the root cluster $C_0$, `S3531` prevents any non-zero shift $a_0(z) \notin W_0$ from covering the protruding non-cancelling top-shell points of $A_0 + a_0(z)$ inside $S_V$, locking $a_l(z) = 0$ for $l \in C_0$. Inductively, once all ancestor clusters above $C_p$ have $\mathrm{supp}(s'_l(\cdot, z)) = A_l$, their contributions vanish outside $\bigcup_{q \prec p} A_q$ and leave the bridge step into $C_p$ uncancelled at valuation $e(C_p)$, which by `S3531` locks $z \in U_l$ and $a_l(z) = 0$ for all $l \in C_p$.

## Source
- `attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md`, Theorem 2.6(1).

## Evidence

Refuted in round 38: the counterexample is in `attacks/round38-prove/P09-report.md`, under this card.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 14, Agent 14): verdict Gap: relies on S3531 at every cluster
- 2026-10-30 attacks/round35-repair/succ-14-report.md: S3729 is the two-strand case only, general bridge forests remain open; missing: control of lower pieces, whose slices shift too.
- 2026-10-31 Stated card, no proof. False clauses replaced by the trichotomy, root non-vanishing and Walsh inversion for the cylinder step. Missing step unchanged. attacks/round36-referee/Y13-report.md.
- 2026-10-31 False: chain with $L=5$, $M=22$, depth $12$; $c\otimes\delta_0$ has $s'_{B^0_a}(\cdot,1)=0$. S4402, attacks/round38-prove/P09-report.md.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q17.md` confirmed the refutation on the readings named there. Route 14's hypothesis $\chi(\tilde t)=M$ is not sealed; with it the statement stays open.
