---
id: S3648
aliases: [S3648]
kind: proposition
title: Origin-avoiding drop-out self-reduction chi(D^s_k) <= M - number of dropped pieces
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0004, S0041, S2560, S3647]
assumes: []
concludes: []
related: [S3300, S3180, S3184]
proofs: [attacks/round35-repair/succ-0203-note.md]
referees: [attacks/round37-referee/referee-R03.md]
superseded_by:
tags: [free-cone, origin-avoiding, self-reduction, dicke-layer]
lean:
statement_sha: 54d22c72c5078911
---

## Statement

Let $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ on $\mathbb F_2^n$, let $C\subseteq[n]$ with $|C|\ge k$, and let $\mathcal D(C):=\{l\in[M]:\ 0\notin A_l,\ C\subseteq C_0(A_l)\}$. Then
$$\chi\big(D^{|C|}_k\big)\le M-|\mathcal D(C)|.$$

## Description

Successor of S3300(2). That clause carried an undefined $r_{\mathcal Q'}$, a stray $+1$, and a citation of S3180 for a bound S3180 does not contain. The content survives in this plain form. Restrict the decomposition to the coordinate subcube on $C$: the left side becomes the layer indicator of $\mathbb F_2^C$, each piece stays a stabilizer piece or vanishes, and S3647 kills every piece of $\mathcal D(C)$. Unlike the origin-containing step of S3183, where pieces of the free-cone closure move to the full-support pool, these pieces are gone.

For $M=\chi(D^n_k)$ it reads $\chi(D^n_k)\ge\chi(D^{|C|}_k)+|\mathcal D(C)|$.

## Evidence

Note `attacks/round35-repair/succ-0203-note.md`, section 5, Proposition 5.2.

## History

- 2026-10-30 created in round 35 by agent succ-0203. Successor of S3300(2).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R03.md`): Correct. Restriction to the subcube gives the layer of $\mathbb F_2^C$; other pieces stay Clifford or vanish; S3647 kills $\mathcal D(C)$. No hypothesis on coefficients or minimality is needed. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
