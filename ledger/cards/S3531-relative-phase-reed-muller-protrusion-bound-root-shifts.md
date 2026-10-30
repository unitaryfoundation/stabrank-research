---
id: S3531
slug: relative-phase-reed-muller-protrusion-bound-eliminating-root-shifts-bridge-forest-lifts
kind: theorem
status: refuted
referees: []
round: 32
agent: 14-loopy-poset-01-depth-s0925-and-lifts-s1322
tags: ["reed-muller", "relative-phase", "root-shift", "bridge-forest", "lossless-lifts"]
uses: [S2280, S2620]
title: Relative-phase Reed-Muller protrusion bound (via S2620) eliminating root level shifts on general bridge-forest lifts
proofs: [attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md]
statement_sha: 46e3311cb46650d9
related: [S1322]
---

# S3531: Relative-phase Reed-Muller protrusion bound (via S2620) eliminating root level shifts on general bridge-forest lifts

## Statement
Let $V = \operatorname{span}_K(B)$ be a cluster hypergraph on $\mathbb{F}_2^n$ with a root cluster $C_0$ at maximum depth $E_{\max}$ supported on an affine flat $A_0$ of dimension $m = \dim A_0$, with unique-coverage root atom $N_0 = A_0 \setminus \bigcup_{p \ne 0} A_p \ne \emptyset$. Let $b_z(x) = \sum_{l=1}^M \gamma_l s'_l(x, z)$ be a Walsh slice of a $k$-ancilla lift such that $\mathrm{supp}(b_z) \subseteq S_V := \bigcup_p A_p$ (or $v_\varpi(b_z(x)) > -E_{\max}$ on $\mathbb{F}_2^n \setminus S_V$).
Suppose the root cluster $C_0$ consists of $|T_0| \ge 1$ pieces sharing a common shifted flat $A_0 + a_0(z)$ at frequency $z \in U_0$.
1. By `S2620`, the non-cancelling top-shell locus $(A_0 + a_0(z)) \setminus Z_{C_0, z}$ where $v_\varpi(\sum_{l \in C_0} \gamma_l s'_l(x, z)) = -E_{\max}$ is the support of a non-zero Boolean polynomial of degree $\le 3(|T_0| - 1)$ on $A_0 + a_0(z) \cong \mathbb{F}_2^m$, hence has cardinality at least $2^{m - 3(|T_0|-1)}$ by the Reed–Muller minimum distance bound.
2. Whenever $(A_0 + a_0(z)) \cap S_V$ has cardinality strictly less than $2^{m - 3(|T_0|-1)}$ for every non-zero shift $a_0(z) \notin W_0$ (in particular, whenever $A_0 + a_0(z)$ is disjoint from $A_0$ and meets lower cluster flats on a subspace of codimension $\ge 3(|T_0|-1) + 1$, e.g., $m \ge 4$ for $|T_0| = 2$ and $m \ge 7$ for $|T_0| = 3$), the non-cancelling top-shell locus strictly protrudes outside $S_V$ unless $a_0(z) = 0$. Hence $\mathrm{supp}(s'_l(\cdot, z)) = A_0$ for all $l \in C_0$.

## Proof Summary
By `S2620`, the indicator of the relative-phase non-cancellation locus for $|T_0|$ stabilizer states on $\mathbb{F}_2^m$ has algebraic degree $\le 3(|T_0|-1)$ and weight $\ge 2^{m - 3(|T_0|-1)}$. Any shift $a_0(z) \notin W_0$ for which $|(A_0 + a_0(z)) \cap S_V| < 2^{m - 3(|T_0|-1)}$ leaves at least one point $x^* \notin S_V$ with $v_\varpi(b_z(x^*)) = -E_{\max}$, a contradiction.

## Source
- `attacks/round32-krypton/14-loopy-poset-01-depth-s0925-and-lifts-s1322.md`, Theorem 2.2.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 14, Agent 14): for $|T_0|=2$ the locus "$v=-E_{\max}$" is empty

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-14-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-14-report.md: no successor, the correct count is S2620(3); clause 2's proof ignores that lower pieces shift with $z$ and can cancel the protrusion.
