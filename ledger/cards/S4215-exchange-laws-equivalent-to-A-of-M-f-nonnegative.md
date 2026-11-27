---
id: S4215
aliases: [S4215]
kind: proposition
title: the universal exchange laws S0156 and S0157 and hypothesis E-star for nondecreasing f >= 0 are equivalent to growth bounds on A(M)
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0381, S0392, S0151, S0152, S4211, S0105]
assumes: []
concludes: []
related: [S0382, S0106, S0132, S0125, S0156, S0157]
proofs: [attacks/round26-towers/02-tall-towers.md, attacks/round36-referee/Y5-note.md]
referees: [attacks/round36-referee/referee-N112.md]
superseded_by:
tags: [exact, 2-adic, exchange, lattice, successor, round36]
lean:
statement_sha: f11217635989daf7
---

## Statement

(1) [[S0156]] holds with constants $(C,\theta)$ iff $A(M)\le CM^\theta$ for all $M$. (2) [[S0157]] holds with constant $C$ iff $A(M)\le C(1+\log_2M)$ for all $M$. (3) For nondecreasing $f:\mathbb Z_{\ge1}\to\mathbb R_{\ge0}$, hypothesis (E$^\ast_f$) of [[S4211]] holds iff $A(M)\le f(M)$ for all $M$. (4) For every $m\ge1$ there is an integral $t$ with $\chi(t)=2^m$ and $e^{\min}(t)=m$ (from the rigid tower span $V_1^{\otimes m}$ of [[S0105]]), without any assumption on $\chi(t_1^{\otimes m})$.

## Description

Corrected form of [[S0382]]: one word, $f\ge0$ in (3). (1), (2), (4) are unchanged. S0382(3) has the failure of S0155 for the same reason: at $f(1)=-1$, $f(m)=m\log_2m$ for $m\ge2$, (E$^\ast_f$) holds while $A(1)=0>f(1)$. See `attacks/round36-referee/Y5-note.md`, N1. The form with $f\ge0$ is the one the round 26 referee recorded on [[S0152]].

Proof of (3). If $A\le f$, every totally deep exchange-stable web $W$ has depth $e^{\min}(V_W,t^\ast)\le a_{\max}(V_W)\le A(|W|)\le f(|W|)$ ([[S0151]]). Conversely let $\dim V=M$, $a=a_{\max}(V)$. If $a=0$ then $a\le f(M)$ as $f\ge0$; this is the step S0382 missed. If $a>0$, [[S0381]] gives $t$ with unique rank-attaining span $V$ and $e^{\min}(t)=a$; [[S0152]] gives a totally deep exchange-stable web of depth $a$ and size at most $M$, so $a\le f(M)$. (1), (2), (4): route 02 Cor 1.5, from [[S0381]].

The obstruction of round 25 is exactly a stabilizer span with $a_{\max}(V)\ge C(\dim V)^\theta$, with no rigidity or rank condition to check.

## Evidence

- `attacks/round26-towers/02-tall-towers.md`, section 1, Corollary 1.5.
- `attacks/round36-referee/Y5-note.md`, N1.

## History

- 2026-10-31 created in round 36 by agent Y5 as the corrected form of S0382.
- 2026-10-31 Corrected form of S0382: $f\ge0$ in (3), since $A(1)=0$; attacks/round36-referee/Y5-report.md and attacks/round36-referee/Y5-note.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N112.md`): Minor. (3) both ways, $a=0$ by $f\ge0$; (4) is S0381 at $t_0=t_1^{\otimes m}$ with S0105; (1), (2) are S0381 for $t\ne0$, and need S0156, S0157 read off $t=0$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
