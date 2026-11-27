---
id: S4352
aliases: [S4352]
kind: theorem
title: Pruned 2-3-4 slicing at k = 5 with cutoffs a_sharp+12 and a_sharp+17 and a quadratic budget
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0041, S3920, S4342, S4350, S4351]
assumes: []
concludes: []
related: [S3336, S3932, S3644, S3645]
proofs: [attacks/round38-prove/P04-note.md#s4352]
referees: [attacks/round38-prove/referee-Q07.md]
superseded_by:
tags: [round38, layer-slicing, k5, 234-hypergraph]
lean:
statement_sha: 7161d33d122c83d0
---

## Statement

Let $k = 5$, $n \ge 5$, $e_{\mathrm{cut}} \in \{0, 2\}$, $e_{\mathrm{sh}} := e_{\mathrm{cut}}$, and let $T_* = T^\flat(5, e_{\mathrm{cut}})$ of S3920, that is $a_\# + 12$ at $e_{\mathrm{cut}} = 0$ and $a_\# + 17$ at $e_{\mathrm{cut}} = 2$. Let $\bar{T} := T_\#(e_{\mathrm{sh}} + 4)$ of S4342, that is $a_\# + 17$ and $a_\# + 22$. In the setting of S4342, for every admissible shift and every integer $t \ge T_*$, with $m := |H_{\mathrm{deep}}|$ and $\mathcal{J}_t := \mathcal{J}(t, -1)$ of S4350:

1. $\binom{n}{5} \le \bigl(|L| + \binom{m}{2}\bigr)D_5(t) + h_{\mathcal{J}_t}(5) + h_{\mathcal{O}}(5)$.
2. If $h_{\mathcal{J}_t}(5) + h_{\mathcal{O}}(5) \le (1 - \delta)\binom{n}{5}$ for some $\delta > 0$, then a decomposition with $M$ pieces has $M^2 D_5(t) \ge \delta\binom{n}{5}$.
3. If $\mathcal{O} = \emptyset$, then a decomposition with $M$ pieces has $M^4 D_5(\bar{T}) \ge \binom{n}{5}$.
4. If $e_{\mathrm{cut}} = 2$ and no piece of $H$ has depth above $4$, then $\binom{n}{5} \le |L|\,D_5(a_\# + 17)$.

## Description

Successor of S3336. The two-level form at the same cutoffs is S3932; this is the form with 4-cells. For $n \ge 7$, $a_\# = 5$, so the cutoffs are $17$ and $22$, and clause 2 reads $M = \Omega_\delta(n^{5/2})$ at $t = T_*$, the rate of S3644. The cubic budget would give only $n^{5/3}$, so the pair budget is the one kept here.

What was wrong with S3336: "Type $(3+1)$" cells are empty by S2400(1); $(4,4,4,4)$ at $e_{\mathrm{sh}} = 0$ is a Hadamard depth, so the claim of depth $2$ fails there for phase coefficients (S4341(2)); no "cubic Dicke bound" exists in S2683, and a depth-2 web congruent to $\mathbf{1}_{\Lambda_5}$ is no decomposition of $\mathbf{1}_{\Lambda_3}$; $T_*(2) \ge 4$ allows values below the closure threshold; "$\chi(\psi) \le \mathrm{poly}(L, n)$" has no content. Clause 4 says what "$e_{\max} = 4$" gives if it is a hypothesis: everything, with no pruning. The second application in its clause 2 has no hypothesis of its own: see S4354.

Proof: S4350(1) at $t_2 = t$, $t_3 = -1$. Then $|L| + \binom{m}{2} \le (|L| + m)^2 \le M^2$. Clause 3 is S4351(1), clause 4 is S4351(3).

This does not prove S0045: the hypothesis of clause 2 is open.

## Evidence

`attacks/round38-prove/P04-note.md`, sections S4352 and S3336.

## History

- 2026-10-31 created in round 38 by agent P04, successor of S3336.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q07.md`): Correct. Ceilings $13, 18, 23$ check. Clauses are S4350(1) at $(t, -1)$, S4351(1), S4351(3). $H_{\mathrm{top}} = \emptyset$ at $e_{\mathrm{cut}} = 2$ is depth at most $4$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
