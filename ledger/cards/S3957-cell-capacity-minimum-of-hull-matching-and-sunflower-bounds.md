---
id: S3957
aliases: [S3957]
kind: proposition
title: Cell capacity bounded by the minimum of the hull, swap, matching and Erdos-Rado bounds
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S2820, S2821, S3950, S3955, S4302]
assumes: []
concludes: []
related: [S3125, S3954, S3956, S2802]
proofs: [attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md#thm-61]
referees: [attacks/round37-referee/referee-R29.md]
superseded_by:
tags: [round35, Dicke, fixed-k, erdos-rado-sunflower, cell-capacity]
lean:
statement_sha: 5bb2141146ddea42
---

## Statement

Let $T$, $\Omega$ be as in `S3950`, let $E := \Omega \cap \Lambda_k \ne \emptyset$ ($k \ge 2$), $F := \mathrm{aff}_{\mathbb{F}_2}(E)$, $d := \dim F$, $r_1 := r_1(F)$, $s := s_{\max}^{(k)}(F)$ (`S2821`), and let $p_{\max}$ be the largest size of a sunflower in $E$. With $c_k := \frac{k-1}{2} + \frac{1}{k}$,
$$h_E(k) \le |E| \le \min\Big(D_{k - r_1}(d),\ \ (1 + c_k s)\, D_{k-1}(d),\ \ k\, p_{\max}\, D_{k-1}(d),\ \ k!\, p_{\max}^k\Big).$$

## Description

What survives of S3125, which is refuted. Only the per-cell bound of clause (1) stands.

- Clause (2) is false. Ex B of `attacks/round35-repair/referee-R16.md`: split the complement of $\Lambda_k$ into at most $n\binom{n}{k} + 1$ subcubes by a decision tree and add the cube, $T = \{l\}$. No $T'$ of size $\mu_0 + 1 \ge 4$ is active, so the hypothesis is vacuous, while $p_{\max}(T) \ge n - k + 1$ against the claimed $O(\log nM)$. The induction confuses $p_{\max}(T')$ with $\dim(A_{T'} \cap F_p)$; see S3954.
- The sum in clause (1) is not proved. Route 26 Theorem 3.1(2) gives $h$ of full-cell covers, not of the in-layer sets $E_T$: the pairing behind S0052 needs the identity at off-layer points too (`attacks/round35-repair/referee-R11.md`, conditions on citing S3000, and R16, S3125). The filter $d_T^{(k)} \le T_* + 1$ assumes that high cells are empty, and route 26 proves only that they are corrected. So no successor is given for the sum.

Proof of the display: $h_E(k) \le |E|$ by definition of $h$; $|E| \le |F \cap \Lambda_k|$ with S2820(3), S2821(3) at $A = F$ (for $r_1 = k$ the set $E$ is one point); the last two terms are S3955 with $\nu(E) \le p_{\max}$, and S3124(1).

## Evidence

Route 42 Theorem 6.1(1), first bullet. Referee: `attacks/round35-repair/referee-R16.md`, S3125, last item.

## History

- 2026-10-30 created in round 35 by agent W2-I as the successor of the surviving clause of S3125.
- 2026-10-31 The term $k!\,p_{\max}^k$ is S3124(1), which stands in S4302(1); attacks/round36-referee/Y14-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R29.md`): Correct. $F=\mathrm{aff}(E)$ is its own layer hull, so S2820(3), S2821(3) bound $|F\cap\Lambda_k|$; S3955 with $\nu(E)\le p_{\max}$; S4302(1) is Erdos-Rado. Case $r_1=k$ is one point. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
