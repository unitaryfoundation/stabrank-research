---
id: S38603
aliases: [S38603]
kind: theorem
title: Conj BK* (kill or merge, ray count) implies Conj BK*_dim (dimension of the image span) with the same constants
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: [S38501]
concludes: [S38601]
related: [S38503, S38600, S38602]
proofs: [attacks/round59-bk-star/01-linear-merge-law.md]
referees: [attacks/round59-bk-star/07-referee-01.md]
superseded_by:
tags: [reduction, W-tower, kill, merge, kernel]
lean:
statement_sha: 7ab5f542b81972f7
---

## Statement

If Conjecture S38501 holds with constants $\delta',\epsilon,m_0$, then Conjecture S38601 holds with the same $\delta',\epsilon,m_0$.

## Description

Proof. Take $T$, $R'$, $F$ from S38501 and put $V=\mathrm{span}\,T$. An optimal decomposition is linearly independent (otherwise a proper subset spans $W_m^{\otimes(j+1)}$), so $\dim V=|T|=\chi(W_m^{\otimes(j+1)})$. $F(V)$ is spanned by one representative of each ray among the nonzero $Ft$, so $\dim F(V)\le(1-\delta')|T|=(1-\delta')\dim V$. The range, cap and image condition are identical.

The converse is not known and fails as an implication between the two counts: three pairwise non-parallel images can be linearly dependent, which BK$^*_{\dim}$ counts and BK$^*$ does not. Chain: BK (S38335) $\Rightarrow$ BK$^*$ (S38503) $\Rightarrow$ BK$^*_{\dim}$ (this card) $\Rightarrow$ BK$^*_\theta$ (S38612) $\Rightarrow$ PG$_\theta$ (S38611).

## Evidence

`attacks/round59-bk-star/01-linear-merge-law.md` §1.1(b).

## History

- 2026-11-23 created in round 59 by line 01.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/07-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
