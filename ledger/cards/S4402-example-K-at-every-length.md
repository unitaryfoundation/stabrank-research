---
id: S4402
aliases: [S4402]
kind: theorem
title: Example K at every L >= 3 - a 0/1 chain vector of depth 2L+2 with a lift in V that collapses B^0 and shifts levels 1 and 2
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0562, S0662, S1541, S1680]
assumes: []
concludes: []
related: [S3536, S2281, S4291, S4292, S1322, S1546]
proofs: [attacks/round38-prove/P09-note.md]
referees: [attacks/round38-prove/referee-Q17.md]
superseded_by:
tags: [chain, lossless-lifts, counterexample, round38]
lean:
statement_sha: 67992ea2be62cfff
---

## Statement

Let $L\ge3$, $m\ge L+3$, and let $V$ be the span of the explicit chain of [[S0662]] on $\mathbb F_2^m\times\mathbb F_2^r$ with levels in binary, all translations $0$ and all signs $e^k_a=1$. Let $c=\mathbf 1_{N_0\times0}+\mathbf 1_{Z_L\times L}$. Then $e^{\min}(V,c)=2L+2$, $\gamma=1$, and $\tilde t=c\otimes\delta_0$ is a lift of $c$ in $V$ ([[S1680]]) through $\varphi=(1,1)$ with $b_1=b_0=c$ and $s'_{B^0_a}(\cdot,1)=0$ for $a=1,2$, while $s'_{u^0}(\cdot,1)=u^0$. In particular $\mathrm{supp}(b_z)\subseteq S_V$ for all $z$, $\gamma\notin B_1(0)$, and support preservation (S) fails.

## Description

Example K of `attacks/round36-referee/referee-N72.md` lives at $L=3$. The same slices work at every $L\ge3$: only the five coordinates of $B^0_a,u'^1_a,B^1_a,u'^2_a,B^2_a$ are rerouted, by the level swap $\ell\mapsto\ell\oplus1$, and every piece above level $3$ is untouched. The mechanism is $\Delta_1=\Delta_3$ in the binary level encoding. Consequences: [[S3536]] is false as sealed ($L=5$ has depth $12>2\log_222+2$), and no depth condition of the form $E_{\max}>2\log_2M+2$ can restore support preservation. The vector $c$ has small rank, so nothing here touches [[S1546]].

## Evidence

`attacks/round38-prove/P09-note.md`, section S4402.

## History

- 2026-10-31 created in round 38 by agent P09.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q17.md`): Correct. Coordinates, depth, the five rerouted pieces and $S_1=S_0$ recomputed level by level for all $L\ge3$; the explicit $\tilde s_l$ sum to $c\otimes\delta_0$. |
- 2026-10-31 Counterexample to S3536; Example K at every $L\ge3$, attacks/round38-prove/P09-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
