---
id: S3848
aliases: [S3848]
kind: theorem
title: Tiered domino absorption of (2+2+...+2) deep cells by the congruence-class pair web
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S2240, S2342, S2952]
assumes: []
concludes: []
related: [S2953, S2943, S2683, S3846]
proofs: [attacks/round35-repair/W2-D-note.md#sec-4]
referees: [attacks/round36-referee/referee-N88.md]
superseded_by:
tags: [domino-cascade, even-cells, congruence-class-exchange, successor]
lean:
statement_sha: 00ee600f3faf54b8
---

## Statement

In the $\varpi^3$-normalized setting of `S2952`, with $\equiv_{\mathrm{sh}}$, $\tilde c_l$ and $\widetilde G_H^{(2)}$ as there, let $m\ge1$ and $T=\{l_1,\dots,l_{2m}\}\subseteq H_{\mathrm{deep}}$ with depths $e_{2j-1}=e_{2j}$ $(1\le j\le m)$ and gaps $\delta_j:=e_{2j}-e_{2j+1}\ge2$ $(1\le j\le m-1)$. Suppose $l_{2j-1}\equiv_{\mathrm{sh}}l_{2j}$ for $1\le j\le m-1$. Then at every $x\in\Omega_T^\circ$:

1. $\tau_{l_{2j}}(x)=-\tau_{l_{2j-1}}(x)$ for $1\le j\le m-1$;
2. $c_{l_{2m-1}}\tau_{l_{2m-1}}(x)+c_{l_{2m}}\tau_{l_{2m}}(x)\in\varpi^{-e_{\mathrm{sh}}}R$, and if $e_{2m}\ge e_{\mathrm{sh}}+3$ then also $\tau_{l_{2m}}(x)=-\tau_{l_{2m-1}}(x)$ and $l_{2m-1}\equiv_{\mathrm{sh}}l_{2m}$;
3. $\widetilde G_H^{(2)}(x)=\mathbf 1_{\Lambda_k}(x)$.

## Description

Clause 1 of S2953 with its false parenthetical removed. The parenthetical said that $l_{2j-1}\equiv_{\mathrm{sh}}l_{2j}$ is forced for $\delta_j\ge3$ by $l_1\equiv_{\mathrm{sh}}l_2$ alone. R09 gives six pieces on one flat with $\delta_1=\delta_2=3$, $l_1\equiv_{\mathrm{sh}}l_2$ and $c_3-c_4\notin R$. So every upper tier needs its own congruence, and that is the hypothesis here. The bound $e_{2j}\ge e_{\mathrm{sh}}+3$ for $j\le m-1$ of the root is automatic from the gaps. The route's proof reduced modulo $\varpi^{-e_{2j}+2}R$, which leaves $\tau_{l_{2j}}=\pm\tau_{l_{2j-1}}$; the proof in the note reduces modulo $\varpi^{-e_{2j}+3}R$.

Clause 3 concerns $\widetilde G_H^{(2)}$ alone. Inside a web with high 3-cell corrections the fibre is exempt only if it is zero-residual in the sense of S3846.

## Evidence

Proof: `attacks/round35-repair/W2-D-note.md#sec-4`. Repair and counterexample: `attacks/round35-repair/referee-R09.md`, section S2953.

## History

- 2026-10-30 created in round 35 by agent W2-D as successor of clause 1 of S2953.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N88.md`): Correct. Tier step mod $\varpi^3$ rechecked: lower pairs land in $\varpi^{\delta_j+1}R$, $e_{2j}\ge e_{\mathrm{sh}}+3$ follows from the gaps, each stated congruence closes its tier, and clause 3 follows. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
