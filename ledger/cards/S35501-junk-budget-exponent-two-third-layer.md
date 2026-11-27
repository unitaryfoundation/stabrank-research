---
id: S35501
aliases: [S35501]
kind: theorem
title: junk budget one power lower at the third layer - a combination vanishing on E is nonzero on at most (9/2)|T|(log2(1 + B/|T|) + 7)^2 triples
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S34132, S34733, S35500]
assumes: []
concludes: []
related: [S35304, S35310, S34734, S33281, S35502, S35503, S35506]
proofs: [attacks/round53-pg/09-superlinear-third-layer.md]
referees: [attacks/round53-pg/11-referee-09.md]
superseded_by:
tags: [Dicke, third-layer, junk, dimension, restricted-class, counting]
lean:
statement_sha: 0d747f4e321e3db7
---

## Statement

Let $E=\{x\in\mathbb F_2^n:|x|\equiv3\ (4),\ |x|\ge7\}$. Let $T$ be a finite set of stabilizer states on $n$ qubits and $f=\sum_{s\in T}c_ss$ a combination with $f(x)=0$ for every $x\in E$. Let $Y=\{y:|y|=3,\ f(y)\ne0\}$ and $B=\sum_{s\in T}|\mathrm{supp}\,s\cap E|$. Then
$$|Y|\le\frac92\,|T|\Big(\log_2\big(1+\tfrac B{|T|}\big)+7\Big)^2 .$$
In particular $\binom n3\le\frac92|T|(\log_2(1+B/|T|)+7)^2$ for every $T$ with $\delta_{n,3}=\sum_{|x|=3}|x\rangle\in\operatorname{span}T$.

## Description

The junk budget of [[S34733]] with the exponent $3$ lowered to $2$. Proof: odd projection; $g=f\mathbf 1_{\{|x|\equiv3\,(4)\}}$ is then supported on the weight-3 layer with support $Y$ and is a combination of the $2|T'|$ states $s$, $S^{\otimes n}s$ ([[S34132]]), $T'$ the terms meeting $\{|x|\equiv3\ (4)\}$; block dimension reach [[S35500]] gives $|Y|\le\frac92\sum_{T'}(d_s+2)^2$; every odd term meeting that class has $d_s\le\log_2(1+J_s)+5$ ([[S34733]](a) if it has a weight-3 point, the Reed-Muller bound $J_s\ge2^{d_s-2}$ for the quadratic indicator $\binom{|x|}2\bmod2$ otherwise); Jensen for the concave $(\log_2(1+J)+7)^2$.

Consequences, with $\Lambda=\log_2(1+B/|T|)$: $|T|\ge\frac{n^3}{27(\Lambda+7)^2}(1-o(1))$, better than [[S34733]] once $\Lambda\ge30$. A decomposition with $|T|\le Cn$ has $\Lambda\ge\frac n{\sqrt{27C}}(1-o(1))-7$: average junk $2^{\Omega(n)}$ (covering gave $2^{\Omega(n^{2/3})}$). Average junk $2^{n^{1-\theta}}$ forces $|T|\ge cn^{1+2\theta}$, superlinear for every $\theta>0$ and superquadratic for $\theta>\frac12$ (covering needed $\theta>\frac13$ for anything superlinear). Unconditionally ($\Lambda\le n$) only $|T|\ge n/27$. The class collapse of line 03 ([[S35310]]) persists: the basis decomposition is junk-free.

## Evidence

`attacks/round53-pg/09-superlinear-third-layer.md`, Section 1.3 (Lemma 1.0, Theorem 1.4).

## History

- 2026-11-22 created in round 53 by line 09.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/11-referee-09.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
