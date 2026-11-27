---
id: S39021
aliases: [S39021]
kind: proposition
title: Weight 5 as legality of maps - admissible maps good for W_m tensor Psi and annihilating or collapsing f_4 tensor Psi, a gain law with constant one ninth whose proof uses the weight-5 vanishing, and the barrier that kill counts through such maps stay at the 2^(-r) scale
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38250, S38252, S38253, S38334, S38605, S38642, S38645, S38820, S38851, S39020]
proofs: [attacks/round59-bk-star/11-weight-five.md]
referees: [attacks/round59-bk-star/14-referee-11.md]
superseded_by:
tags: [W-tower, vanishing, weight, legality, gain-law, barrier, calibration]
lean:
statement_sha: b4072704b5319010
---

## Statement

Let $\Phi=W_m\otimes\Psi$ on $C\cup R$, $f_4=\sum_{|x|\equiv1\,(4)}|x\rangle$ on $C$, $I=\{i,l_1,l_2,l_3,l_4\}\subseteq C$, $1_I=\sum_{a\in I}e_a$, $a\ne b\in C$, $Q$ a Pauli on $R$.
(a) $D=\langle e_i|\otimes I-\langle1_I|\otimes Q$ is admissible, $D\Phi=\Psi$ and $D(f_4\otimes\Psi)=(I-Q)\Psi$. With $x(L)=e_i+\sum_{s\in L}(e_i+e_{l_s})$ for $L\subseteq\{1,2,3,4\}$ and $(\zeta_1,..,\zeta_4)=(i,-i,1,-1)$, the vector $\phi$ supported on $\{x(L)\}$ (the odd strings inside $I$) with $\bar\phi(x(L))=\prod_{s\in L}\zeta_s$ is a stabilizer state, and it satisfies $\langle\phi|W_m\rangle=1$ and $\langle\phi|f_4\rangle=0$. The folds $N^\pm=(\langle00|\pm\langle11|)_{ab}\otimes I$ satisfy $N^\pm\Phi=W_{m-2}\otimes\Psi$, while $N^\pm f_4$ is a stabilizer state.
(b) For $m\ge16$ and every finite set $T$ of stabilizer states with $\Phi\in\mathrm{span}\,T$: $|T|-\chi(\Psi)\ge\frac19\sum_{t\in T}2^{-r_t}-\frac{5|T|}m$, where $2^{r_t}$ is the Schmidt rank of $t$ across $C|R$.
(c) The family $t_\pi=\sum_x|x\rangle|\pi x\rangle|0\rangle$ of S38253, $\pi\in\Pi\subseteq GL_m(\mathbb F_2)$, has no member killed by the bra of (a) or by $N^\pm$, and each map $\langle e_i|+\alpha\langle1_I|\otimes Q$ kills at most $\max_{v\ne0,w}|\{\pi\in\Pi:\pi v=w\}|$ members.

## Description

(a) Lemma C of S38250 at $x=1_I$; in the coordinates $y=1_L$ of the hull $O_I$, $f_4$ has generating polynomial $1+\sum z+z_1z_2z_3z_4$, and $\sum\zeta=0$, $\prod\zeta=-1$; $\langle11|_{ab}W_m=0$, $\langle00|_{ab}f_4+\langle11|_{ab}f_4$ is the uniform state on odd strings, the difference is a $\mathbb Z_4$-linear phase on them. (b) Average Lemma C(i) over $\langle e_i|$ (probability $\frac59$) and $\langle e_i|+\alpha\langle1_I|$ (probability $\frac49$, uniform ordered distinct 5-tuple, uniform $\alpha\in\{\pm1,\pm i\}$, all good for $W_m$). A term complete on $I$ is killed by one $\alpha$ iff its four unit twists $\tau_t(e_{l_s})$ sum to zero in the translation space of $\tau_t(P_t)$ (size $2^{r_t}$); zero-sum 4-tuples have density $\ge2^{-r_t}-6/(n_t-1)$; then $h(\nu)=\frac59(1-\nu)+\frac192^{-r}\nu^5\ge\frac192^{-r}$. The maps with $\alpha=-1$ annihilate $f_4\otimes\Psi$, so the proof uses the weight-5 vanishing; S38252 has the same law with $\frac17$ from weight 3, so the conclusion is not new. (c) Distinct basis vectors; S38253(ii) holds for all $|x|\ge2$. Meaning: reading weight 5 through legality and kill counts gives the $2^{-r}$ scale and no more (with S38334, S38605(d) for bra distributions fixed in advance); the W-specific input must act through merges and dependences (S38820) or through the coefficient vector (S39020). The barrier families violate the vanishing (S38851), so (c) limits the method only.

## Evidence

`attacks/round59-bk-star/11-weight-five.md` §1.2 (Lemma 4, Propositions 5, 6).

## History

- 2026-11-23 created in round 59 by line 11.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/14-referee-11.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
