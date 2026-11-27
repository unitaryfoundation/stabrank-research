---
id: S39903
aliases: [S39903]
kind: conjecture
title: Conj LGAIN_(eta,c) - lossy gain, fs(W_m) >= m^eta Q(ceil(cm)) for all large m, some eta > 0 and c in (0,1)
status: stated
priority: parked
date: 2026-11-23
round: attacks/round61-gain
uses: [S0004, S39900]
assumes: []
concludes: []
related: [S39600, S39901, S39902, S39904, S39905, S39752, S2303]
proofs: []
referees: []
superseded_by:
tags: [full-support, W-state, gain, lossy, open, round61]
lean:
statement_sha: 7a16547c9e9f06db
---

## Statement

There are $\eta>0$ and $c\in(0,1)$ such that $\mathrm{fs}(W_m)\ge m^\eta\,Q(\lceil cm\rceil)$ for all large $m$ (notation of S39900).

## Description

The lossy form of the gain allowed by the round 61 brief. A gain of $m^\eta$ may lose a constant fraction of the dimensions. Since $Q$ is nondecreasing, it is the weakest member of the family $\mathrm{fs}(W_m)\ge m^\eta Q(m-d(m))$, $d(m)\le(1-c)m$.

Reductions (PROVED): GAIN$_\eta$ ⇒ LGAIN$_{\eta,c}$ for every $c<1$ (S39904). LGAIN$_{\eta,c}$ ⇒ $\mathrm{fs}(W_m)\ge c^2m^{2+\eta}/(288\log_2m+144)$, hence FSW$_\epsilon$ (S39600) for every $\epsilon<\eta$ (S39905). The inequality along a sequence with bounded ratios $m_{k+1}/m_k$ already suffices (S39905). With S39751$_a$, $a<\eta$, it gives TG$'$ (S39752).

Restatement check.
- Also implied by fast growth of $Q$ alone. If $Q(n)\ge n^\eta Q(\lceil c'n\rceil)$ for large $n$ and some $c'\in(c,1)$, then $\mathrm{fs}(W_m)\ge Q(m-1)$ gives LGAIN$_{\eta',c}$ for all $\eta'<\eta$. So LGAIN is "GAIN, or $Q$ grows faster than every power along dilations".
- If $Q(n)=n^{A+o(1)}$, the world in which FSW is in doubt, then LGAIN, GAIN$_\eta$ and "$\mathrm{fs}(W_m)\ge m^{A+\eta}$" coincide up to $o(1)$ in the exponent. The lossy form buys only constants there.
- Not a restatement of FSW: if $Q(n)=n^{A+o(1)}$ with $A>2$, FSW holds and LGAIN still asks for $m^{A+\eta}$. Nor is it a restatement of TG$'$ or S0023 (single block, no tower). S4484 puts no constraint on it (S39908). Same calibration as S39901.

## Evidence

`attacks/round61-gain/01-formulation-small-cases.md` §1.1, §1.2, §2.

## History

- 2026-11-23 created in round 61 by line 01.
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
