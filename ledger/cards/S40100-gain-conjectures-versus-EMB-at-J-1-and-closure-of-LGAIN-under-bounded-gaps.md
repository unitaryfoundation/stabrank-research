---
id: S40100
aliases: [S40100]
kind: proposition
title: gain conjectures versus EMB at J = 1 - GAIN_eta implies the no answer of S39526 at J = 1 (not conversely known), EMB at J = 1 forces G(m) <= m^o(1), and LGAIN along a sequence with bounded ratios is LGAIN with c replaced by c/C
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round61-gain
uses: [S39900, S39906, S4483]
assumes: []
concludes: []
related: [S39526, S39901, S39902, S39903, S39905, S39909, S39600, S39522]
proofs: [attacks/round61-gain/05-referee-01.md]
referees: [attacks/round61-gain/09-referee-referee-cards.md]
superseded_by:
tags: [full-support, W-state, gain, ball, EMB, reduction, round61]
lean:
statement_sha: aee3cb3a80d5ce96
---

## Statement

Notation of S39900. Let EMB$_1$ be the statement $\rho(n)\le n^{o(1)}$ as $n\to\infty$ (this is S39526 at $J=1$, since there $F_1(m)/\mathrm{fs}(|0^{m-2}\rangle)=\beta(m-1)/Q(m-2)=\rho(m-1)$).
(a) If $\eta>0$ and $G(m)\ge m^\eta$ for all $m\ge m_0$, then $\rho(n)\ge n^\eta/2$ for all $n\ge m_0-1$; in particular EMB$_1$ fails.
(b) If $\eta>0$, $c\in(0,1)$, $C\ge1$, and integers $m_1<m_2<\cdots$ satisfy $m_{k+1}\le Cm_k$ and $\mathrm{fs}(W_{m_k})\ge m_k^\eta\,Q(\lceil cm_k\rceil)$ for all $k$, then $\mathrm{fs}(W_m)\ge C^{-\eta}m^\eta\,Q(\lceil cm/C\rceil)$ for all $m\ge m_1$.
(c) If EMB$_1$ holds, then $G(m)\le m^{o(1)}$, and for every $\epsilon>0$, $\mathrm{fs}(W_m)\ge m^{2+\epsilon}$ for all large $m$ implies $Q(n)\ge n^{2+\epsilon-o(1)}$.

## Description

Proof.
- (a) $\rho(m-1)\ge\frac12G(m)$ by S39906(a), so $\rho(n)\ge\frac12(n+1)^\eta\ge\frac12n^\eta$.
- (b) For $m\ge m_1$ let $k$ be maximal with $m_k\le m$. Then $m<m_{k+1}\le Cm_k$, so $m_k>m/C$. By monotonicity of $\mathrm{fs}(W_\cdot)$ (S39906(c)) and of $Q$ (S4483): $\mathrm{fs}(W_m)\ge\mathrm{fs}(W_{m_k})\ge m_k^\eta Q(\lceil cm_k\rceil)\ge(m/C)^\eta Q(\lceil cm/C\rceil)$.
- (c) $G(m)\le2\rho(m-1)$ (S39906(a)), and $Q(m-1)=\mathrm{fs}(W_m)/G(m)$. $\square$

Meaning.
- (a) GAIN$_\eta$ (S39901) is the *eventual* form of the no answer to EMB$_1$. The no answer is only "$\rho(n)\ge n^\eta$ infinitely often". By itself that gives $\mathrm{fs}(W_m)\ge m^{2+\eta-o(1)}$ infinitely often, which is not FSW (S39600). So S39901 is not a duplicate of S39526 and is strictly stronger as a statement.
- GAIN$_\infty$ (S39902) is related to EMB$_1$ by no known implication. $G(m)\asymp\log m$ would satisfy both.
- (b) The bounded-gap form of LGAIN is LGAIN$_{\eta',c/C}$ for every $\eta'<\eta$. So S39905(b) is a corollary of S39905(a), and LGAIN (S39903) is the weakest statement of its family that gives FSW by these arguments.
- (c) A yes to EMB$_1$ (and a fortiori to Question BALL, S39909) makes FSW the AND bound on $m-1$ bits up to $o(1)$ in the exponent. The gain line then has nothing to contribute.
- Range: GAIN$_\eta$ is possible only for $0<\eta<1$, since $G(m)\le\lfloor m/2\rfloor+2<m$ for $m\ge5$ (S39601(a)).

## Evidence

`attacks/round61-gain/05-referee-01.md` §1.5, §1.7.

## History

- 2026-11-23 created in round 61 by referee 05 (of line 01).
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`); refereed by attacks/round61-gain/09-referee-referee-cards.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
