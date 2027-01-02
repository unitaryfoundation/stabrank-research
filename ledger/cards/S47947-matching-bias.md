---
id: S47947
aliases: [S47947]
kind: lemma
title: "Opposite tags suppress agreement at small marked weights"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S47938, S47939, S47940, S47945]
assumes: []
concludes: []
related: [S47946]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/TILTS.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/verify_tilts.py, attacks/auto-S47922-two-sided/tilts.json, attacks/auto-S47922-two-sided/MATCHING.md, attacks/auto-S47922-two-sided/verify_matching.py, attacks/auto-S47922-two-sided/marks.cpp]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based]
statement_sha: f4f59f8e6162bbbe
---

## Statement

Use the two sets of marks in [[S47938]]. Give the first and last twelve marks in each block tags $-1$ and $+1$ in the orders in marks.cpp, with tag zero on a remaining mark. For the two lists $u,v$ give the matching $\pi$ probability proportional to $\prod_i(1-\gamma u_i v_{\pi(i)})$, where $\gamma=19/500$. Revealing the sets of ones, designations, returns and remaining zeros in [[S47945]] costs at most a polynomial factor times
$$
       \exp\left(-\gamma\sum_i S_iT_i/n_i\right)
$$
relative to the uniform matching, where $S_i,T_i$ are the two tag sums in a nonempty class of size $n_i$. Use exchangeable orders within blocks for partial selections. For the unselected tails of [[S47946]] with $0.016\le t\le0.03$ the tilted marked-weight sum at $j=600mt^2/(1+t^2)$ is bounded, up to a polynomial, by the uniform polynomial majorant times $\exp(-jD)$, with $D>0$ given by (5) in MATCHING.md.

## Description

A matching that favors opposite tags makes the two sparse sets of marked ones less likely to agree. A second-moment calculation inside a single block controls the fluctuations on this interval.

## Evidence

MATCHING.md, Sections 1–3. The two signed enumerators come from marks.cpp. The tests of the exponential moments and of positivity use rational coefficients in verify_matching.py.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
