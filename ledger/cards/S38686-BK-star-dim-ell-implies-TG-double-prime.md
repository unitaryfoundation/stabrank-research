---
id: S38686
aliases: [S38686]
kind: theorem
title: Conj BK*_dim,ell (S38685) implies TG'' (S38297) with delta = delta'/(1 - delta') and the same epsilon, theta, m_0, hence the goal S0023 through S38298; at theta = 0 it gives TG-prime directly
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: [S38685]
concludes: [S38297]
related: [S38298, S38502, S38190, S0023, S38687]
proofs: [attacks/round59-bk-star/03-choice-of-decomposition.md]
referees: [attacks/round59-bk-star/06-referee-03.md]
superseded_by:
tags: [reduction, W-tower, BK-star, kernel, multi-block]
lean:
statement_sha: 9ceb13598f492bb2
---

## Statement

If Conjecture S38685 holds with constants $\delta',\epsilon,\theta,m_0$, then TG$''$ (S38297) holds with $\delta=\frac{\delta'}{1-\delta'}$ and the same $\epsilon,\theta,m_0$: for all $m\ge m_0$, with $\ell=\lceil m^\theta\rceil$ and $s=\lceil\frac{3\log_2m}{\log_2(1+\delta)}\rceil$, and all $1\le j\le\ell s$, $\chi(W_m^{\otimes(j+\ell)})\ge\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon}\}$.

## Description

Proof. Write $r_i=\chi(W_m^{\otimes i})$ and $\Phi=W_m^{\otimes(j+\ell)}$. If $r_{j+\ell}\ge m^{2+\epsilon}$, the minimum is at most $r_{j+\ell}$. Otherwise S38685 gives an optimal $T$ and an admissible $F$. Since $\Phi=\sum_tc_tt$, $F\Phi$ lies in $\mathrm{span}\{Ft:t\in T\}$, which is spanned by stabilizer states (a basis can be chosen among the nonzero $Ft$). Hence
$$r_j\ \le\ \chi(F\Phi)\ \le\ \dim\mathrm{span}\{Ft\}\ \le\ (1-\delta')|T|\ =\ (1-\delta')r_{j+\ell},$$
that is, $r_{j+\ell}\ge\frac1{1-\delta'}r_j=(1+\delta)r_j$. The ranges of $m$, $j$, $\epsilon$, $\theta$ are those of TG$''$ verbatim. [[S38298]](ii) then gives [[S0023]], through the height lemma [[S38018]], since $\theta<\frac\epsilon2$.

At $\theta=0$ ($\ell=1$) the conclusion contains TG$'$ ([[S38190]]) on its range $j\le\frac{3\log_2m}{\log_2(1+\delta)}$, with the same proof as [[S38502]] (dimension of the image in place of the number of rays).

## Evidence

`attacks/round59-bk-star/03-choice-of-decomposition.md` §2.1 (reduction S38686).

## History

- 2026-11-23 created in round 59 by line 03.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/06-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
