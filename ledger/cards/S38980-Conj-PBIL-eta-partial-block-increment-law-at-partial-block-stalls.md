---
id: S38980
aliases: [S38980]
kind: conjecture
title: Conj PBIL_eta - PBIL with hypothesis f(c) < (1+eta) chi(W_m^j) in place of f(c) <= 2 chi(W_m^j); weaker than PBIL (S38761), still implies TG' (S38981), and every stage where it is used is a partial-block stall
status: stated
priority: high
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38761, S38762, S38763, S38981, S38982, S38983, S38190, S38609, S38683]
proofs: []
referees: []
superseded_by:
tags: [W-tower, partial-block, increment-law, conjecture, stall-form]
lean:
statement_sha: 98bdb1cdb47fe67f
---

## Statement

There are $c_0>0$, $\eta\in(0,1]$, $\epsilon\in(0,1]$ and $m_0$ such that for all integers $m\ge m_0$ and $j\ge1$ with $\chi(W_m^{\otimes(j+1)})<m^{2+\epsilon}$, writing $\Psi=W_m^{\otimes j}$, $g=\chi(\Psi)$ and $f(c)=\chi(\Psi\otimes W_c)$, the following holds: for every integer $c$ with $\frac m2+1\le c\le m$ and $f(c)<(1+\eta)g$ there is an integer $r$ with $1\le r\le c-1$ and $f(c)-f(c-r)\ge c_0\,r\,g/m$.

## Description

The restart telescoping of S38763(a) invokes PBIL (S38761) only at partial blocks $b$ with $f(b)\le f(m)<(1+\delta)g$. So the hypothesis $f(c)\le2g$ may be strengthened to $f(c)<(1+\eta)g$ for a fixed $\eta$, which makes the conjecture weaker. PBIL implies it for every $\eta\in(0,1]$, and it still implies TG$'$ with $\delta=\min\{\eta,c_0/4\}$ (S38981).

What it buys: each stage where it is invoked is a *partial-block stall*, $\Delta_c=f(c)-g<\eta g$. So the stall rigidity S38609 and the profile S38683 hold at that stage with $\kappa_0=\Delta_c$, for a fresh optimal span of $\Psi\otimes W_c$ (their proofs use only $\langle e_i|_C(\Psi\otimes W_c)=\Psi$). Every move then has kernel at most $\Delta_c$, while the demand $c_0rg/m$ sits a factor about $m$ lower: a fine-scale statement.

Restatement checks.
1. Not TG$'$ in disguise: it constrains $f$ below every partially stalled block, and TG$'$ does not mention $f(c)$ for $c<m$.
2. Vacuous at steps with $f(\lceil m/2\rceil+1)\ge(1+\eta)g$. So it lies between TG$'$ and half-block $(1+\eta)$-growth, and below PBIL.
3. A rank statement, not a collapse witness. At a TG$'$ stall it must fail at some stage of every chain, which is how it gives TG$'$; this is the per-stage format the round accepted for PBIL.
4. The $T$-analogue is not asked (no partial-block vanishing structure).

## Evidence

`attacks/round59-bk-star/10-shared-moves.md` §1.1, §2.1.

## History

- 2026-11-23 created in round 59 (wave 2) by line 10.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`).
