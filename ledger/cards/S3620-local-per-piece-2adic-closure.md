---
id: S3620
aliases: [S3620]
kind: lemma
title: Local per-piece 2-adic closure - pieces large inside a flat W through y, congruence on W off E
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S4170]
assumes: []
concludes: []
related: [S3261, S3621, S0620, S3000]
proofs: [attacks/round35-repair/succ-01-note.md#sec-1]
referees: [attacks/round36-referee/referee-N15.md]
superseded_by:
tags: [round35, 2-adic, closure, per-piece-threshold, exactness]
lean:
statement_sha: 5233a57a1b9fe358
---

## Statement

Let $k\ge2$, $R=\mathbb Z_{(2)}[i]$, $\varpi=1+i$, $v=v_\varpi$. Let $\widetilde G=\sum_{\alpha\in I}b_\alpha\tau_\alpha\mathbf 1_{F_\alpha}$ be a finite sum on $\mathbb F_2^n$ with $b_\alpha\in\mathbb Q(i)$, $F_\alpha$ affine flats and $\tau_\alpha$ Clifford phase functions on $F_\alpha$, and put $e_\alpha=\max(0,-v(b_\alpha))$. Let $E\subseteq\mathbb F_2^n$, let $W$ be an affine flat and let $y\in W\setminus E$. Suppose that for every $\alpha$ either $F_\alpha\cap W\subseteq E$ or $\dim(F_\alpha\cap W)\ge\frac k2(e_\alpha+3)$, and that for every $x\in W\setminus E$ one has $\widetilde G(x)\in R$ and $\widetilde G(x)\equiv\delta_{x,y}\pmod\varpi$. Then every $\mathbb F_2$-polynomial of degree $\le k$ vanishing on $E\cap W$ vanishes at $y$, that is, $y\in\mathrm{cl}_k(E\cap W)$.

## Description

The true form of S3261(1). Sum $\widetilde G$ against a would-be witness $p$ over $W$. Off $E$ the congruence gives $\Sigma\equiv1\pmod\varpi$, on $E$ the witness vanishes, and each large piece contributes valuation $\ge1$ by Lemma 4.1 of round 24 route 04 (the ingredient of S0052): $v(\Sigma_\alpha)\ge2\dim(F_\alpha\cap W)/k-2\ge e_\alpha+1$ against $v(b_\alpha)\ge-e_\alpha$. The depth cancels piece by piece, so no scaling by $\varpi^{e_{\max}}$ is needed.

What was wrong with the root: S3261 asked for exactness on $S_t$ only. The hypothesis has to hold on all of $W\setminus E$, off-layer points included. The review's example $\widetilde G=\mathbf 1_{x\supseteq x_*}$ fails it at every point of $W=\{x\supseteq x_*\}$ other than $x_*$. Low pieces need not be low here: the condition is on $F_\alpha\cap W$, and a flat missing $W$ costs nothing.

Taking $W=W_y=\{x\supseteq y\}$ for $y\in\Lambda_k$, $n\ge2k+1$: the conclusion puts a nonzero word of $\mathrm{RM}(n-2k-1,n-k)$ on $\{y\}\cup(E\cap W_y)$, so $|E\cap W_y|\ge2^{k+1}-1$.

## Evidence

Proof: `attacks/round35-repair/succ-01-note.md` Section 1, Lemma 1.1. Same pairing analysis, reached independently: `attacks/round35-repair/referee-R11.md`, section "The S3000(2) pairing question".

## History

- 2026-10-30 created in round 35 by agent succ-01, successor of S3261(1).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N15.md`): Correct. Pairing over $W$: left side has valuation 0, each large piece has valuation $\ge1$ by Lemma 4.1 of S0052, pieces with $F_\alpha\cap W\subseteq E$ vanish. Every clause re-derived. |
- 2026-10-30 $k\ge2$: the Gauss-sum bound is S4170(1); attacks/round36-referee/Y1-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
