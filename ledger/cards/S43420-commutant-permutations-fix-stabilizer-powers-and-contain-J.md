---
id: S43420
aliases: [S43420]
kind: proposition
title: commutant permutations fix stabilizer tensor powers - R(O) s^(t) = s^(t) for every orthogonal weight-mod-4 O, so J_(k,d) lies in W_(d+1) Sym^(k-d-1)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42202-full-commutant-relaxation
uses: [S0001, S42200]
assumes: []
concludes: []
related: [S42202, S42207, S42201, S42205, S42211]
proofs: [attacks/auto-S42202-full-commutant-relaxation/README.md]
referees: [attacks/auto-S42202-full-commutant-relaxation/referees.md#01-referee-s43420]
superseded_by:
tags: [T-state, polynomial-method, fat-points, clifford-commutant]
lean:
statement_sha: 5b69359a14a50521
---

## Statement

Let $n,t\ge1$. For $M\in GL_t(\mathbb F_2)$ let $R(M)$ act on $(\mathbb C^{2^n})^{\otimes t}\cong\mathbb C^{\mathbb F_2^{n\times t}}$ by $R(M)|X\rangle=|XM^{\mathsf T}\rangle$. Let $\mathcal O_t^{(4)}$ be the set of $O\in GL_t(\mathbb F_2)$ with $O^{\mathsf T}O=I$ and $|Ox|\equiv|x|\pmod4$ for all $x\in\mathbb F_2^t$.

(1) $R(O)\,s^{\otimes t}=s^{\otimes t}$ for every $O\in\mathcal O_t^{(4)}$ and every $n$-qubit stabilizer state $s$.

(2) Let $\mathcal H\subseteq\mathcal O_t^{(4)}$ be any subset and $W^{\mathcal H}_t=\{v\in\mathrm{Sym}^t(\mathbb C^{2^n}):R(O)v=v\ \forall O\in\mathcal H\}$. For $k>d\ge1$ with $t=d+1$, the space $J_{k,d}$ of [[S42200]] is contained in the span of the symmetric products $v\cdot y$ with $v\in W^{\mathcal H}_{d+1}$ and $y\in\mathrm{Sym}^{k-d-1}(\mathbb C^{2^n})$. In particular, for every vector $\psi$, $\mathrm{dist}(\psi^{\otimes k},J_{k,d})$ is at least the distance from $\psi^{\otimes k}$ to that span.

## Description

What it says. Every permutation of $\mathbb F_2^{n\times t}$ that acts on the slots by an orthogonal, weight-mod-4-preserving matrix fixes every stabilizer tensor power. Examples are slot swaps, the transvections $T_b$ with $|b|\equiv2$ mod 4, and the anti-identity of [[S42201]]. So the directional-degree space of [[S42200]] sits inside an ideal cut out by these symmetries, and distance lower bounds for Conjecture DD ([[S42202]], [[S42207]]) may be proved there. [[S43421]] shows that at small $n$ the containment loses nothing.

Proof (`attacks/auto-S42202-full-commutant-relaxation/README.md`, section 01).
- (1): $s=\omega C|0^n\rangle$ with $C$ a word in $H$, $S$ and CNOT, and $R(O)$ fixes $|X=0\rangle$. Check commutation generator by generator. CNOT acts by row operations on $X$, which commute with column operations. $S$ gives the phase $i^{|X_q|}$, preserved since $|OX_q^{\mathsf T}|\equiv|X_q|$ mod 4. $H$ on row $q$ is a Fourier transform over $\mathbb F_2^t$, which commutes with $y\mapsto yO^{\mathsf T}$ because $O$ is orthogonal.
- (2): the generators $s^{d+1}\cdot y$ of $J_{k,d}$ have $s^{\otimes(d+1)}\in W^{\mathcal H}_{d+1}$ by (1).

This is the qubit case of the Gross–Nezami–Walter statement that $R(O)$ lies in the commutant of Clifford tensor powers (arXiv:1712.08628), written out with an elementary proof. Before this card, the ledger had only the anti-identity case ([[S42201]]).

## Evidence

At the sizes of [[S43421]], `attacks/auto-S42202-full-commutant-relaxation/relaxation_dims.py` finds $\dim V_t=\dim W^{\mathcal H}_t$. At $n=3$ it also checks $\dim(V_t+W^{\mathcal H}_t)=\dim V_t$ numerically. The condition $O^{\mathsf T}O=I$ is implied by the weight-mod-4 condition, because $|x+y|=|x|+|y|-2|x\wedge y|$ determines $x\cdot y$ mod 2. It is kept because it is what the $H$ step uses.

## History

- 2026-12-02 created by agent E (pull request 112).
- 2026-12-02 refereed: a fresh-context referee found it Correct with minor remarks (`attacks/auto-S42202-full-commutant-relaxation/referees.md#01-referee-s43420`). The referee checked commutation with $H$, $S$ and CNOT by hand, and checked $n=1$, $t=6$ with the anti-identity on $|{+}i\rangle$ (fixed space of dimension 6). The remarks were cosmetic: the condition $O^{\mathsf T}O=I$ is redundant, and the README overclaimed generation and stochasticity. Both points are now noted in Evidence and the README. Status set to refereed.
