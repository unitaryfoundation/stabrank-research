---
id: S1722
aliases: [S1722]
kind: theorem
title: bounded multiplicity - a span with a stabilizer spanning set of multiplicity mu has L_V inside L_S(V') with dim V' at most (4 floor(n/2)+5)^mu times the number of nonempty intersections
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0100, S0541, S0741, S0820, S0821, S0822, S0825]
related: [S0828, S0832, S0983, S0666, S0562, S0714, S0442, S0987, S1723, S1724, S1726]
proofs: [attacks/round30-structure/06-log-enlargement.md]
referees: [attacks/round30-structure/14-referee-06.md, attacks/round36-referee/referee-N37.md]
superseded_by:
tags: [relaxed, atoms, enlargement, multiplicity, integral-rank, round30]
statement_sha: ceddd709aee9b82d
---

## Statement

Let $V$ be spanned by stabilizer states $s_l=\tau_l\mathbf 1_{A_l}$, $l\le M$ (not necessarily independent), on $n$ qubits, such that every point lies in at most $\mu$ of the $A_l$. Let $N=\#\{\emptyset\ne T\subseteq[M]:\bigcap_{l\in T}A_l\ne\emptyset\}$, so $N\le\sum_{k=1}^{\mu}\binom Mk\le(M+1)^\mu$. Then there is a stabilizer-spanned $V'\supseteq V$ with $L_V\subseteq L_S(V')$ and
$$\dim V'\le(4\lfloor n/2\rfloor+5)^{\mu}\,N .$$
In particular every $t\in L_V$ has $e^{(K)}(t)=0$ and $\chi_R(t)\le K$ for $K=(4\lfloor n/2\rfloor+5)^{\mu}N$ ([[S0741]], [[S0820]]).

## Description

Atom closure [[S0825]] made quantitative. At multiplicity $\mu$ a nonzero atom is $a(T,\zeta)=\{x:\{l:x\in A_l\}=T,\ \tau_l(x)=\zeta_l\ (l\in T)\}$ with $|T|\le\mu$, $\zeta\in\mu_4^T$. Inclusion-exclusion over the supersets $T'\supseteq T$ (finite, since $A_{T'}=\emptyset$ for $|T'|>\mu$) gives $\mathbf 1_{a(T,\zeta)}=\sum_{T'}(-1)^{|T'\setminus T|}\mathbf 1_{A_{T'}\cap\{\tau_l=\zeta_l,\,l\in T\}}$. Each set $A_{T'}\cap\{\tau_l=\zeta_l\}$ is a quadric level set on a flat, a sum of $\le\lfloor n/2\rfloor+1$ states by the ladder [[S0822]], and the intersection over $l\in T$ is the pointwise product, a sum of $\le(\lfloor n/2\rfloor+1)^{|T|}$ stabilizer states ([[S0821]](iv)). Summing $4^{|T|}(\lfloor n/2\rfloor+1)^{|T|}$ over $\emptyset\ne T\subseteq T'$ gives $(4\lfloor n/2\rfloor+5)^{|T'|}-1$ per $T'$. Every $t\in L_V$ is an $R$-combination of atom indicators, so $L_V\subseteq L_S(V')$, and $V\subseteq V'$.

Consequences: [[S1723]] (S0828 with exponent $0$ at bounded multiplicity; S0832 at bounded multiplicity), [[S1724]] (layer). Generalises [[S0983]] (sign chains, multiplicity $3$, sharper in $n$) and covers the multiplicity-$3$ spans of [[S0666]] with unbounded $a_{\max}$; uses neither rank-attainment nor the web structure [[S0442]]. It also gives the phased weak division lemma at bounded multiplicity, $\chi_R(f/\varpi)\le(4\lfloor n/2\rfloor+5)^\mu\sum_{k\le\mu}\binom Kk$ (phased form of [[S0987]](d)). It is useless at unbounded multiplicity: towers $V_2^{\otimes m}$ have $\mu=M$.

## Evidence

`attacks/round30-structure/06-log-enlargement.md` Theorem C1. The atom enumeration, the count $\le4^{|T|}$ per $T$ and the inclusion-exclusion identity are checked pointwise on random families ($M=8$, $\mu\le3$ on $5$ bits; $\mu\le2$ on $6$ bits) by `uv run --with numpy python scripts/r30_06_check.py 5 10 3 1` and `... 6 6 2 7`. The ladder step is [[S0822]] (refereed, checked by `scripts/r29_11_ladder.py`).

Independent construction of $V'$ (referee route 14): `uv run --with numpy python scripts/r30_14_c1.py chain 2 1 4 3 0.95`, `... chain 3 2 5 4 0.95`, `... chain 4 4 5 4 0.95`, `... rand 5 6 3 1`, `... rand 6 8 3 5`. The script implements its own Dickson ladder and multiplies the ladders literally. It checks each product state with `r26_04_amax.is_stabilizer` and the inclusion-exclusion identity pointwise for every atom. Smith exponents (`r26_04_amax.smith_exponents`) then confirm that the pieces, all atoms and the target lie in the $R$-span of the product states. On sign chains with $a_{\max}(V)=4,6,4$ and $e^{\min}(V,t)=4,6,4$ (exact, `r29_02_rays.py`), $V'$ has $16$, $20$, $24$ states, and every check passes.

## History

- 2026-10-10 created in round 30 by route 06.
- 2026-10-10 refereed Correct by round 30 route 14 (`attacks/round30-structure/14-referee-06.md`, S1722 section). Every step was re-derived:
  - atoms are the nonempty $a(T,\zeta)$, with no independence needed;
  - the inclusion-exclusion over $T'\supseteq T$ has coefficients $\pm1$;
  - each $A_{T'}\cap\{\tau_l=\zeta_l\}$ is a quadric level set on the flat $A_{T'}\cap\{\lambda_l=a_l\}$, so the ladder of S0822 applies;
  - pointwise products of stabilizer states are stabilizer states or $0$;
  - the binomial count, $N<(M+1)^\mu$, $V\subseteq V'$, and $K\ge\chi(t)$.

  The independent numerical construction is in Evidence. Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N37.md`): Correct. Atoms, inclusion-exclusion, ladders, products and the binomial count all re-derived; last sentence needs S0101, reachable only through S0821. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
