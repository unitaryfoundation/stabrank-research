---
id: S37914
aliases: [S37914]
kind: proposition
title: regime-aware uniformity barrier - a product law chi(W_a (x) W_b) >= c a^theta ceil(b/2) for b >= 2 a^(1+eta) gives chi(D^n_2) >= (c/18) n^(1 + theta/(1+eta)); at eta < 1/5 this exceeds 5/3 for theta > 4/5
status: proved
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0320, S0030, S0004]
assumes: []
concludes: []
related: [S37664, S37910, S37911, S33303, S37385, S0339]
proofs: [attacks/round57-layer-three/08-referee-01.md]
referees: []
superseded_by:
tags: [barrier, product, second-layer, third-layer, W-state]
lean:
statement_sha: 06d07175b3fcd226
---

## Statement

Let $\theta\in(0,1]$, $\eta\ge0$, $c>0$, and suppose $\chi(W_a\otimes W_b)\ge c\,a^\theta\lceil b/2\rceil$ for all integers $a\ge1$ and $b\ge2a^{1+\eta}$. Then $\chi(D^n_2)\ge\frac c{18}\,n^{1+\theta/(1+\eta)}$ for all $n\ge3$.

## Description

Corrects the reading of [[S37664]](b). That card shows MW$(\theta)$ at $\Phi=W_b$, $a\le b$, is a second layer of exponent $1+\theta$, and concludes that a $\Phi$-uniform proof of MW$(\theta>\frac45)$ at $D^b_2$ is a $\frac95$ second layer. But MW at $D^b_2$, $a\le b$, lives in the regime $\chi(\Phi)\ge a^{6/5-o(1)}$ ([[S37385]]), while $W_b$ at balanced shapes has $\chi(\Phi)=\lceil b/2\rceil$. A uniform bound valid only when $\chi(\Phi)\ge a^{1+\eta}$ reaches $W_b$ only at $b\ge2a^{1+\eta}$, and this card computes what it then gives: exponent $1+\frac\theta{1+\eta}$, which for $\eta<\frac15$ (needed to cover $D^b_2$) and $\theta>\frac45$ exceeds $1+\frac56\theta>\frac53$. So the barrier survives, at $\frac53$ instead of $\frac95$ (still far above the present $\frac65$). A bound that uses $\chi(\Phi)\ge q^{1+\eta}$, $q$ the number of qubits of $\Phi$ (true for $D^b_2$ and $W_b\otimes W_c$, false for $W_b$), escapes it entirely; and the absolute sharing law [[S37911]] is false at $W_b$, so no uniform proof of it exists to be caught by the barrier.

*Proof.* Let $x=(n/3)^{1/(1+\eta)}\ge1$, $a=\lfloor x\rfloor\ge x/2$, $b=n-a$. Then $a^{1+\eta}\le n/3$ and $a\le n/3$, so $b\ge2n/3\ge2a^{1+\eta}$. By [[S0320]] (bipartition into $a$ and $b$ coordinates) and the hypothesis, $\chi(D^n_2)\ge\chi(W_a\otimes W_b)\ge c\,a^\theta\frac b2\ge c\,2^{-\theta}(n/3)^{\theta/(1+\eta)}\frac n3\ge\frac c{18}n^{1+\theta/(1+\eta)}$, using $2^{-\theta}3^{-\theta/(1+\eta)}\ge\frac16$. $\square$ At $\eta=0$ it is S37664(b) up to the shape. The hypothesis is implied by the open [[S0339]] at $\theta=1$, so this is a difficulty transfer, not evidence against [[S37910]].

## Evidence

`attacks/round57-layer-three/08-referee-01.md`, Section 1.2 (b).

## History

- 2026-11-23 created in round 57 by the referee of line 01 (file 08).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
