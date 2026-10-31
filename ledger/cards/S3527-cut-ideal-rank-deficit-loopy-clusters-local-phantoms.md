---
id: S3527
slug: cut-ideal-rank-deficit-theorem-loopy-cluster-hypergraphs-local-phantom-multiplicity
kind: theorem
status: refuted
referees: []
round: 32
agent: 14-loopy-poset-01-depth-s0925-and-lifts-s1322
tags: ["cut-ideal", "rank-deficit", "loopy-hypergraph", "phantom-pairs", "stabilizer-rank"]
uses: [S2203, S3721, S4272, S4273]
title: Cut-ideal rank-deficit theorem for loopy cluster hypergraphs with local phantom multiplicity
proofs: [attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md]
superseded_by: S4410
statement_sha: fcc9ef51c663c2a5
related: [S0925, S4410]
---

# S3527: Cut-ideal rank-deficit theorem for loopy cluster hypergraphs with local phantom multiplicity

## Statement
Let $t = \sum_{l=1}^M c_l s_l \in \{0,1\}^{2^n}$ be decomposed into clusters $C_1, \dots, C_K$ ($r_p = |C_p|$, $M = \sum_{p=1}^K r_p$) where each cluster $C_p$ is supported inside an affine flat $A_p \subseteq \mathbb{F}_2^n$. Suppose that on each bridge cell $\Omega_b$ incident to an interior cluster $C_p$ ($r_p \ge 2$), the active pieces $T_b$ consist of the cluster pieces from $C_p$, a single non-phantom bridge piece $l_b \in C_{q(b)}$ from the neighboring cluster, and $2s_b \ge 0$ additional global pieces that form $s_b$ exact local phantom pairs (`S3521`) on $\Omega_b$.
If $C_p$ has a non-empty unique-coverage atom $N_p \ne \emptyset$ and its $d_p$ incident reduced bridges are linearly independent ($r_p \ge d_p + 1$, or $d_p = 2$ with $r_p \ge 2$ via edge-gluing `S2202`), then the local cut ideal $I_p = \langle 1 - \chi_{A_p} \rangle$ annihilates $C_p$ and replaces it by at most $d_p - 1$ (or $1$ for $d_p = 2$) stabilizer states, yielding the strict rank deficit
$$\chi(t) \le M - (r_p - 1) < M.$$

## Proof Summary
On each incident bridge cell $\Omega_b$, the $s_b$ exact local phantom pairs sum to zero identically (`S3521`), so the restriction of $\sum_{l \notin C_p} c_l s_l$ to $\Omega_b$ coincides with the single non-phantom bridge piece $c_{l_b} s_{l_b}|_{\Omega_b}$. Consequently, the boundary values of $\sum_{l \in C_p} c_l s_l$ on $\Omega_b$ are identical to those of a pure $(1,2,3)$-hypergraph bridge (`S2509`), and the coordinate-free cut-ideal block elimination (`S2202`–`S2203`) applies verbatim.

## Source
- `attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md`, Theorem 1.7(3).

## Evidence

Refuted in round 38: the counterexample is in `attacks/round38-prove/P10-report.md`, under this card.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 14, Agent 14): verdict Gap: "S2202/S2509 apply verbatim" without their hypotheses
- 2026-10-30 attacks/round35-repair/succ-14-report.md: uses clause 2 only, now S3721; its own gap stands, hypotheses of S2202, S2509 unchecked.
- 2026-10-31 Regrouping and first inequality stand in S4272, S4273; S3525 is not invoked; its own gap stands. attacks/round36-referee/Y11-report.md.
- 2026-10-31 Refuted: a rank-attaining $W_6$ target with $M=3$, $r_p=2$, $d_p=1$ and $W_7$ with $M=4$, $d_p=2$ break the bound; successor S4410; see attacks/round38-prove/P10-report.md.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q19.md` confirmed the rejection of the sealed text.
