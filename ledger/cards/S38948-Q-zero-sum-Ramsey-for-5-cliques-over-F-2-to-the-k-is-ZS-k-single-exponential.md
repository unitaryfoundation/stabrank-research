---
id: S38948
aliases: [S38948]
kind: question
title: Question ZS - zero-sum Ramsey for 5-cliques over F_2^k - is ZS(k) at most 2^(Ck), i.e. does every F_2^k edge colouring of K_N with N >= 2^(Ck) contain a 5-clique whose ten edge colours sum to zero
status: stated
priority: parked
date: 2026-11-23
round: attacks/round59-bk-star
uses: []
assumes: []
concludes: []
related: [S38944, S38945, S38946, S38947]
proofs: []
referees: []
superseded_by:
tags: [Ramsey, zero-sum, combinatorics, question, imitation-rank]
lean:
statement_sha: 42b6dd22f5fbbfd0
---

## Statement

With $\mathrm{ZS}(k)$ as in S38944 (the largest $N$ admitting $\chi:E(K_N)\to\mathbb F_2^k$ with no 5-clique of colour sum $0$): is $\mathrm{ZS}(k)\le2^{Ck}$ for an absolute constant $C$? Or is $\mathrm{ZS}(k)\ge2^{2^{ck}}$ for some $c>0$ and infinitely many $k$?

## Description

Known: $2^{k+1}+2\le\mathrm{ZS}(k)<2^{(k+1)(2^{k+1}+3)}$, $\mathrm{ZS}(1)=6$ (S38944); Cayley colourings of $\mathbb F_2^n$ need $n\le2k+2$ (S38946(b)). A monochromatic 5-clique is zero-sum, so $\mathrm{ZS}(k)<R(K_5;2^k\text{ colours})$; product colourings that avoid monochromatic $K_5$ with $2^{\Theta(2^k)}$ vertices have zero-sum 5-cliques through trie cancellations (route file §1.5).

Consequences. If $\mathrm{ZS}(k)\le2^{Ck}$:
- graph-phase imitators (S38946(a)) have rank $\ge m^{1/C}$;
- imitators whose terms all contain the odd coset have rank $\ge c\log m$ (S38945, subfamily $m\le4^k\mathrm{ZS}(k)$).

If $\mathrm{ZS}(k)\ge2^{2^{ck}}$, then $\iota_5(m)\le(\log m)^{O(1)}$ by S38946(a), answering S38947 in the polylogarithmic direction.

Restatement checks. (1) Pure combinatorics, independent of TG$'$ and CG. (2) It is the edge part of Question S38947; the support part is separate. (3) Not known to me from the literature; zero-sum Ramsey results for cyclic groups (Caro) do not obviously cover $\mathbb F_2^k$ with growing $k$. Not checked, since there is no web access.

## Evidence

`attacks/round59-bk-star/09-imitation-rank.md` §1.3, §1.5, §2.

## History

- 2026-11-23 created in round 59 by line 09.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
