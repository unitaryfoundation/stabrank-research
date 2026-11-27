---
id: S4351
aliases: [S4351]
kind: theorem
title: Pruned slicing for the shifted web - quartic bound when O is empty, on-layer form, and the empty-top case
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0041, S0047, S3621, S3920, S4342, S4343]
assumes: []
concludes: []
related: [S3335, S3336, S3337, S3931, S4350]
proofs: [attacks/round38-prove/P04-note.md#s4351]
referees: [attacks/round38-prove/referee-Q07.md]
superseded_by:
tags: [round38, layer-slicing, hilbert-function, 5-overlap, pruning]
lean:
statement_sha: d4ea920958aa600b
---

## Statement

In the setting of S4342, with $D_k$ as in S0041, $h$ the Hilbert function of a subset of $\mathbb{F}_2^n$ (S0047), $U := U_{\le T_*}$ and $m := |H_{\mathrm{deep}}|$:

1. If $\mathcal{O} = \emptyset$, in particular if $\mathrm{Ov}_5(H_{\mathrm{deep}}) \subseteq U$, then
$$\binom{n}{k} \le |L|\,D_k(T_*) + \Bigl(4\tbinom{m}{3} + 8\tbinom{m}{4}\Bigr)D_k(T_\#(e_{\mathrm{sh}} + 4)),$$
and if moreover $T_* = T^\flat(k, e_{\mathrm{cut}})$, a decomposition with $M$ pieces has $M^4\,D_k(T_\#(e_{\mathrm{sh}} + 4)) \ge \binom{n}{k}$.
2. If $a_\# = k$ and $\mathrm{Ov}_5(H_{\mathrm{deep}}) \cap \Lambda_k \subseteq U$, then with $E_0 := U \cup \mathcal{E}_3 \cup \mathcal{E}_4$ and $X^+ := \{x \in X : |x| > k\}$,
$$\binom{n}{k} \le |E_0 \cap \Lambda_k| + h_{(E_0 \cup \mathcal{O})^+}(k).$$
3. If $H_{\mathrm{top}} = \emptyset$, then $d = 0$, $\mathcal{R}_3 = \mathcal{R}_4 = \emptyset$, $\mathcal{O} = \emptyset$, and $\binom{n}{k} \le |L|\,D_k(T_*)$.

## Description

Successor of S3335. Sealed S3335 asks for a "polynomial-in-$L$ decomposition" under a 5-overlap condition. Read as an upper bound this says nothing, since the decomposition is given. What is true runs the other way: clause 1 is a lower bound on $M$. For fixed $k$ and $e_{\mathrm{sh}}$ the factor is a constant, so $M \gtrsim n^{k/4}$ under pruning.

Clause 2 is the sealed hypothesis, which is on the layer only. It removes $\mathcal{O}$ from the first term and not from the second, since S3621 needs the web off the layer.

Clause 3 is the sealed setting "shells $1 \le e \le k - 1$" read as a hypothesis: at $e_{\mathrm{sh}} = k - 3$, $k \ge 3$, there is nothing to eliminate, and $|L| \ge \binom{n}{k}/D_k(T^\flat(k, k - 3))$ with no pruning. It is also S3931 at $d = 0$.

What was wrong with S3335: undefined objects, a placeholder, a hull threshold in place of the closure threshold, a solver that no card contains, depth $e_{\mathrm{sh}} + 2$ at Hadamard atoms, an on-layer hypothesis. Its clause 1 is S4342, its slicing form S4343, its hierarchical form S4350. The sealed $e_{\mathrm{sh}}$ is $e_{\mathrm{cut}}$ of S3920.

Proof: 1 is S4343 with $h_{\mathcal{O}} = 0$, $|W_Q| = 2^{|Q|-1}$ and $4\binom{m}{3} + 8\binom{m}{4} = \frac{1}{3}m(m-1)^2(m-2) \le m^4$. 2 is S3621(2) with S4342(1). 3: S3920(a) forces $d = 0$, so every atom is clean.

This proves no lower bound by itself: no card gives $\mathcal{O} = \emptyset$ for a rank-attaining decomposition.

## Evidence

`attacks/round38-prove/P04-note.md`, sections 0, S4351 and S3335.

## History

- 2026-10-31 created in round 38 by agent P04, successor of S3335.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q07.md`): Correct. Clause 1 is S4343 at $h_{\mathcal{O}} = 0$; the identity $4\binom{m}{3} + 8\binom{m}{4} = \frac{1}{3}m(m-1)^2(m-2)$ checks. Clause 2 is S3621(2). Clause 3: S3920(a) forces $d = 0$, so all atoms are clean and $E = U$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
