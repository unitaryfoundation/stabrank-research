---
id: S39721
aliases: [S39721]
kind: proposition
title: single-block price vacuity - a stall in the window whose optimal decomposition has mean single-block price at most m^a forces fs(|0^(m-2)>) < 2(1+delta) m^(2+eps+a); so SBP_a is TG-prime modulo AND
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S39443]
assumes: []
concludes: []
related: [S39444, S39445, S39446, S39562, S39722, S38190, S39405, S39401, S38721]
proofs: [attacks/round60-skeleton-uncertainty/10-referee-05.md]
referees: [attacks/round60-skeleton-uncertainty/12-referee-referee-cards.md]
superseded_by:
tags: [barrier, W-tower, full-support, AND, vacuity, restatement, round60]
lean:
statement_sha: 05ea41cacfb961a7
---

## Statement

Let $Q(c)=\mathrm{fs}(|0^c\rangle)$ with $\mathbb Z_4$ phases, $g_j=\chi(W_m^{\otimes j})$, and let $\sigma_{t,b}$ be the single-block price of [[S39443]] for a term $t$ and block $C_b$ (after the parity projection $\Pi_{C_b}$). Suppose $m\ge3$, $j\ge1$, $\delta>0$, $\epsilon>0$, $a\ge0$ satisfy:
- $g_j<m^{2+\epsilon}$ and $\chi(W_m^{\otimes(j+1)})<(1+\delta)g_j$;
- some optimal decomposition $T$ of $W_m^{\otimes(j+1)}$ and some block $C_b$ have $\frac1{|T|}\sum_{t\in T}\sigma_{t,b}\le m^a$.

Then $Q(m-2)<2(1+\delta)\,m^{2+\epsilon+a}$.

## Description

Proof: [[S39443]] with $C=C_b$, $\Psi=W_m^{\otimes j}$ gives
$$\tfrac12Q(m-2)\le\sum_t\sigma_{t,b}\le|T|m^a=\chi(W_m^{\otimes(j+1)})\,m^a<(1+\delta)g_jm^a<(1+\delta)m^{2+\epsilon+a}.\ \square$$

Meaning:
- A *non-vacuous* instance of line 02's SBP$_a$ ([[S39444]]) at size $m$ makes the point indicator polynomially cheap at $m-2$. So SBP$_a$ asserts, for each $m$ in range, "no stall in the window, or $Q(m-2)<2(1+\delta)m^{2+\epsilon+a}$".
- Together with [[S39722]] (TG$'$ implies SBP$_a$ vacuously, with $\epsilon$ slightly lowered) and [[S39446]] (SBP$_a\wedge$AND$_A\Rightarrow$TG$'$ for $A>2+a+\epsilon$), the split SBP$_a\wedge$AND$_A$ sits between TG$'(\epsilon'')\wedge$AND$_A$ and TG$'(\epsilon)\wedge$AND$_A$. It is correct, but it is TG$'$ modulo AND, not a separation of the two.

This is the single-block analogue of [[S39562]](2): there, a polynomial *whole-tower* full-support conversion forces $c_Q=0$; here a polynomial *single-block* price at a stall forces polynomial $Q(m-2)$. The two statements are consistent; neither refutes [[S39446]].

The same mechanism applies to line 01's CMP$_{\rm abs}$ ([[S39405]]). By [[S39401]], a decomposition with $|T|<m^{2+\epsilon}$ and the compressed flat $D$ give $\mathrm{fs}(m)\le K^D_{\rm eff}<m^{2+\epsilon+\zeta(m)}$. So any hypothesis of the form "decompositions below $m^{2+\epsilon}$ admit a cheap reduction to a point problem" is, given AND, the statement that no such decomposition exists ([[S38721]] pattern).

Depends on line 02's Claim 4 (S39443). Its frame step was re-derived in [[S39720]]'s proof; the rest was read, not refereed.

## Evidence

`attacks/round60-skeleton-uncertainty/10-referee-05.md`, §2.1. Line 02's own restatement check 1 (`02-full-support-reduction.md`, Claim 5) records the vacuous direction.

## History

- 2026-11-23 created in round 60 by referee 10 (refereeing line 05).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/12-referee-referee-cards.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
