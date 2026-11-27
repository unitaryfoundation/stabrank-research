---
id: S38721
aliases: [S38721]
kind: theorem
title: BK* splits - small spanning sets never collapse; BK* restricted to stall steps is equivalent to TG-prime; BK* = TG-prime and BK*-high, and BK*-high contains the step j = 1, where TG-prime is a theorem
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38502, S38723, S38725, S38726, S37385, S38720, S38501, S38190]
proofs: [attacks/round59-bk-star/04-calibration-adversary.md]
referees: [attacks/round59-bk-star/05-referee-04.md]
superseded_by:
tags: [W-tower, BK-star, TG-prime, target, restatement]
lean:
statement_sha: 7d65c64215f678c0
---

## Statement

Fix $\delta'\in(0,1)$, $\delta=\frac{\delta'}{1-\delta'}$, $\epsilon\in(0,1]$, $m_0$. Call $(m,j)$ a window step if $m\ge m_0$, $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$ and $\chi(W_m^{\otimes(j+1)})<m^{2+\epsilon}$; it is a stall step if moreover $\chi(W_m^{\otimes(j+1)})<(1+\delta)\chi(W_m^{\otimes j})$, and a high step otherwise. Let BK$^*_{\rm stall}$ (resp. BK$^*_{\rm high}$) be the conclusion of [[S38501]] (with these constants) required only at stall (resp. high) window steps, and BK$^*_{\dim}$ the form of S38501 with "at most $(1-\delta')|T|$ distinct rays" replaced by "$\dim\mathrm{span}\{Ft\}\le(1-\delta')|T|$". Then:
(i) if $\Psi\ne0$, $W_m\otimes\Psi\in\mathrm{span}\,T$ and $|T|<(1+\delta)\chi(\Psi)$, every linear map $F$ sending stabilizer states to stabilizer states or $0$ with $\chi(F(W_m\otimes\Psi))\ge\chi(\Psi)$ has $\dim\mathrm{span}\{Ft:t\in T\}>(1-\delta')|T|$;
(ii) BK$^*_{\rm stall}$, BK$^*_{\dim,\rm stall}$ and TG$'$ ([[S38190]], same $\delta,\epsilon,m_0$) are equivalent;
(iii) BK$^*\iff$ (TG$'$ and BK$^*_{\rm high}$), and BK$^*_{\dim}\iff$ (TG$'$ and BK$^*_{\dim,\rm high}$);
(iv) there is $m_1(\delta)$ such that $(m,1)$ is a high window step for every $m\ge\max(m_0,m_1)$.

## Description

Answers "can BK$^*$ fail while TG$'$ holds?": exactly when BK$^*_{\rm high}$ fails. By (iv) BK$^*$ contains a statement about optimal decompositions of $W_m\otimes W_m$ (Question [[S38723]]), where TG$'$ is already a theorem ([[S37385]]). The reduction [[S38502]] uses BK$^*$ only at stall steps, where it is equivalent to TG$'$ itself. So BK$^*$ is not the right target as stated. The right target is the stall form, i.e. TG$'$, proved by contradiction from a hypothetical decomposition with fewer than $(1+\delta)\chi(\Psi)$ terms. That form may use everything such a decomposition is forced to satisfy (near-full service, near-optimal slices, high entanglement, incoherent twists), none of which holds at a high step. A collapse law that finishes and is not vacuous under TG$'$ must speak about all decompositions of a size range; see [[S38725]].

Proof. (i) $F(W_m\otimes\Psi)\in\mathrm{span}\{Ft\}$, with a basis among the $Ft$, so the dimension is $\ge\chi(\Psi)>(1-\delta')|T|$. (ii) At a stall step an optimal $T$ has $|T|<(1+\delta)\chi(\Psi)$, so by (i) no collapse exists. Hence BK$^*_{\rm stall}$ (either form) holds iff there are no stall steps, iff TG$'$ (steps with $\chi\ge m^{2+\epsilon}$ are outside the window and satisfy TG$'$ trivially). (iii) S38502 (and brief remark 1 of round 59 for the dimension form) gives BK$^*\Rightarrow$ TG$'$; restriction gives BK$^*_{\rm high}$. Conversely, under TG$'$ every window step is high. (iv) $\lceil m/2\rceil^2<m^{2+\epsilon}$, and $\chi(W_m^{\otimes2})\ge m^{6/5}2^{-O(\sqrt{\log m})}\ge(1+\delta)\lceil m/2\rceil$ for large $m$ (S37385).

Restatement check: (ii) is a tautology by design. Its content is that no stall-form statement can be logically different from TG$'$, whatever class of maps it allows.

## Evidence

`attacks/round59-bk-star/04-calibration-adversary.md` §1.3 (Lemma 3, decision).

## History

- 2026-11-23 created in round 59 by line 04 (calibration and adversary).
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); open card S38501 moved from uses to related; open card S38190 moved from uses to related; refereed by attacks/round59-bk-star/05-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
