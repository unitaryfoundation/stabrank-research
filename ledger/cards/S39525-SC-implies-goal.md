---
id: S39525
aliases: [S39525]
kind: theorem
title: reduction - slice concentration SC_J(eps) (S39524) implies chi(W_m^(x)J) >= m^(2+eps) at a fixed height J, hence the goal S0023 through the height lemma S38018
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S39520, S38018]
assumes: [S39524]
concludes: [S0023]
related: [S39522, S38191]
proofs: [attacks/round60-skeleton-uncertainty/04-embedding-adversary.md]
referees: [attacks/round60-skeleton-uncertainty/07-referee-04.md]
superseded_by:
tags: [W-tower, reduction, uncertainty, AND, slice]
lean:
statement_sha: 5e1a2131fec3ed0f
---

## Statement

If S39524 holds with constants $(J,\epsilon,m_0)$, then $\chi(W_m^{\otimes J})\ge m^{2+\epsilon}$ for all $m\ge m_0$, and S0023 holds.

## Description

Proof.
- Take $T$ and $(q_b)$ from S39524. By S39520 (with $R=\emptyset$), $\mathrm{fs}(|0^{J(m-2)}\rangle)\le\sum_{t:\Sigma t\ne0}\mathrm{fs}(|0^{c'_t}\rangle)\le|T|\max_t\mathrm{fs}(|0^{c'_t}\rangle)$.
- With S39524 this gives $\chi(W_m^{\otimes J})=|T|\ge m^{2+\epsilon}$.
- The height lemma S38018 applies with the constant height $J(m)=J\le m^{\eta}$ for any $\eta\in(0,\epsilon/2)$ and $m$ large. It gives S0023.

Reading. This is the absolute form of skeleton uncertainty made exact on the AND slice. By S39524 item 1 its hypothesis contains line 05's AND bound beyond quadratic. So this chain is direction 2 (the AND exponent) plus a structural statement about optimal tower decompositions, not an independent route.

## Evidence

`attacks/round60-skeleton-uncertainty/04-embedding-adversary.md` §1.8.

## History

- 2026-11-23 created in round 60 by line 04 (embedding adversary).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/07-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
