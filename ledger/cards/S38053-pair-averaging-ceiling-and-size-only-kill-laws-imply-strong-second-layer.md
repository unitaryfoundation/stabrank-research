---
id: S38053
aliases: [S38053]
kind: proposition
title: averaging over pairs forces only kappa(a kappa/K - 1)/(a-1) terms at a pair, and a kill law c chi(Phi)^theta uniform over a class containing W_b gives gamma(m,m) >= (c/16) m^(1+theta)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S37661, S0030, S0004]
assumes: []
concludes: []
related: [S37911, S37664, S37914, S38050, S38051, S38054]
proofs: [attacks/round57-layer-three/12-sharing-abs.md]
referees: [attacks/round57-layer-three/15-referee-12.md]
superseded_by:
tags: [Dicke, third-layer, sharing, barrier, averaging]
lean:
statement_sha: 2ce1305405e1a2f7
---

## Statement

(a) Let $\Phi\ne0$, $\kappa=\chi(\Phi)$, and let $T$ be a decomposition of $W_a\otimes\Phi$ ($a\ge2$) into $K\le a\kappa$ stabilizer states. For $t\in T$ let $U_t=\{k:e_k\in\pi_A(\mathrm{supp}\,t)\}$ and for a pair $p$ let $w(p)=|\{t:p\subseteq U_t\}|$. Then
$$\max_pw(p)\ \ge\ \kappa\,\frac{a\kappa/K-1}{a-1}.$$

(b) Let $\theta\in(0,1]$ and $c>0$. Suppose that for every $b\ge1$ and every $a$ with $\lceil b/2\rceil\le a\le b$, some decomposition of $W_a\otimes W_b$ into $\chi(W_a\otimes W_b)$ stabilizer states has a pair map at a pair of the first block (as in [[S37661]]) annihilating at least $c\lceil b/2\rceil^\theta$ terms. Then $\chi(W_m\otimes W_m)\ge\frac c{16}m^{1+\theta}$ for all $m\ge6$.

## Description

Two caps on proving the absolute sharing law [[S37911]] from counting or from the size of the second factor.

**(a) Averaging needs a $\frac32$ second layer.** This is the convexity bound behind "average over pairs". The bound is attained in numbers: $u_t\equiv a\kappa/K$, each slice in $\kappa$ unit sets, each pair in $\kappa(u-1)/(a-1)$, which satisfies all slice and pair identities. So counting gives at most about $\kappa^2/K$ candidates at the best pair.
- In the only regime that matters, $K<c_1ab^{1+\epsilon}$, reaching $c_0b^{1+\epsilon}$ candidates needs $\chi(D^b_2)\gtrsim a^{1/2}b^{1+\epsilon}$, i.e. second-layer exponent $\frac32$ at $a\approx b$. Above the threshold one concludes directly by monotonicity in $a$ (hybrid argument, 12-sharing-abs.md Prop A(b)).
- With [[S37385]] the guaranteed count is $b^{2/5-\epsilon+o(1)}$.
- The candidates still split into twist classes ([[S38050]](c)). A proof must force concentration at one pair, as product decompositions have.

**(b) Size-only laws must exclude $W_b$.** A kill law that sees the second factor only through $\chi(\Phi)^\theta$, uniformly over a class containing the $W_b$, contains a second layer of exponent $1+\theta$. To give S37911 from $\chi(D^b_2)\ge b^{6/5-o(1)}$ alone it needs $\theta>\frac56$, hence exponent $>\frac{11}6$. This complements S37911's restatement check (3), where the $W_b$-analogue of the statement is false, and [[S37914]]. Escapes: laws restricted to $\chi(\Phi)\ge q^{1+\eta}$ ($q$ the qubit count of $\Phi$), or the structure of $D^b_2$.

*Proof idea.*
- (a) $\sum_tu_t\ge a\kappa$ (unit-slice count, [[S37661]](b)) and Jensen for $\binom u2$, divided by $\binom a2$.
- (b) [[S37661]](a) at $\Phi=W_b$ gives increments $\ge c\lceil b/2\rceil^\theta$ for $a\in[\lceil b/2\rceil,b]$. Telescope over $\lfloor b/4\rfloor\ge b/8$ stages from $a=b$, and use $2^\theta\le2$.

## Evidence

`attacks/round57-layer-three/12-sharing-abs.md`, Section 1.4 (Proposition A).

## History

- 2026-11-23 created in round 57 (wave 2) by line 12.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/15-referee-12.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
