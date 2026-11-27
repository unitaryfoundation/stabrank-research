---
id: S38687
aliases: [S38687]
kind: theorem
title: Conj BK* (S38501) with constants delta', epsilon, m_0 implies Conj BK*_dim,ell (S38685) with the same delta', epsilon, every theta in [0, epsilon/2), and m_0' = max(m_0, ceil(2(1 + delta))) - the multi-block kernel form is the weaker target
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: [S38501]
concludes: [S38685]
related: [S38502, S38503, S38680, S38686, S38190, S38297]
proofs: [attacks/round59-bk-star/03-choice-of-decomposition.md]
referees: [attacks/round59-bk-star/06-referee-03.md]
superseded_by:
tags: [reduction, W-tower, BK-star, kernel, multi-block]
lean:
statement_sha: 4898f572fa126d9d
---

## Statement

If Conjecture S38501 holds with constants $\delta',\epsilon,m_0$, then for every $\theta\in[0,\frac\epsilon2)$ Conjecture S38685 holds with constants $\delta',\epsilon,\theta$ and $m_0'=\max(m_0,\lceil2(1+\delta)\rceil)$, where $\delta=\frac{\delta'}{1-\delta'}$.

## Description

Proof. Write $r_i=\chi(W_m^{\otimes i})$, nondecreasing in $i$ (contract a block with $\langle e_1|$).
- By [[S38502]], TG$'$ holds with $\delta$. Put $J_0=\frac{3\log_2m}{\log_2(1+\delta)}$.
- Induction with TG$'$ at heights $1,\dots,\lfloor J_0\rfloor$ gives $r_{1+i}\ge\min\{(1+\delta)^ir_1,m^{2+\epsilon}\}$ for $0\le i\le\lfloor J_0\rfloor$.
- At $i=\lfloor J_0\rfloor$: $(1+\delta)^ir_1\ge(1+\delta)^{J_0-1}\frac m2=\frac{m^4}{2(1+\delta)}\ge m^{2+\epsilon}$, since $m^{2-\epsilon}\ge m\ge2(1+\delta)$. So $r_J\ge m^{2+\epsilon}$ for every $J\ge1+\lfloor J_0\rfloor$.
- Let $m\ge m_0'$, $\ell=\lceil m^\theta\rceil$, $1\le j$, and $r_{j+\ell}<m^{2+\epsilon}$. Then $j+\ell\le\lfloor J_0\rfloor$, so $j'=j+\ell-1$ satisfies $1\le j'\le J_0$ and $r_{j'+1}<m^{2+\epsilon}$.
- S38501 at $j'$ gives an optimal $T$ for $W_m^{\otimes(j+\ell)}$ and an admissible $F$ with $\chi(F\,W_m^{\otimes(j+\ell)})\ge r_{j'}\ge r_j$, whose nonzero images lie on at most $(1-\delta')|T|$ rays. A basis of $\mathrm{span}\{Ft\}$ can be taken among one representative per ray, so $\dim\mathrm{span}\{Ft\}\le(1-\delta')|T|$ ([[S38680]](1)).

The proof uses BK$^*$ only through the kernel consequence and the growth it implies. It therefore works verbatim from the kernel form BK$^*_{\dim}$ (S38685 at $\theta=0$ on the range $j\le\frac{3\log_2m}{\log_2(1+\delta)}$). Chain: BK ([[S38335]]) $\Rightarrow$ BK$^*$ ([[S38503]]) $\Rightarrow$ BK$^*_{\dim}$ $\Rightarrow$ BK$^*_{\dim,\ell}$ $\Rightarrow$ TG$''$ ([[S38686]]) $\Rightarrow$ [[S0023]].

## Evidence

`attacks/round59-bk-star/03-choice-of-decomposition.md` §2.1 (reduction S38687).

## History

- 2026-11-23 created in round 59 by line 03.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/06-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
