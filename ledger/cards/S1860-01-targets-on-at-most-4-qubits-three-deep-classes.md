---
id: S1860
aliases: [S1860]
kind: computation
title: 0/1 targets on at most 4 qubits - chi <= 3 always; e_min = 2 exactly for u' tensor u', 1_{|x|<=2} and the 10-point quadric 1_{Lambda_2 u Lambda_3}, else 0
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0100, S0101, S0180, S0181, S1760]
related: [S0589, S0183, S0583, S0584, S0585, S0588, S1761]
proofs: [attacks/round28-amax/03-target-relative.md, attacks/round28-amax/06-referee-r28.md, attacks/round30-structure/08-symmetric-01-targets.md, attacks/round30-structure/13-referee-08.md]
referees: [attacks/round30-structure/13-referee-08.md]
superseded_by:
tags: [exact, computation, 0/1-target, exchange, classification, correction]
statement_sha: 2784e3e4f45ed1a1
---

## Statement

Every nonzero $t\in\{0,1\}^{2^n}$ with $n\le4$ has $\chi(t)\le3$. Under $AGL(4,2)$ there are $32$ classes of subsets of $\mathbb F_2^4$, of which $11$ have $\chi(\mathbf 1_S)=3$ (sizes $5,7,7,8,9,9,10,11,11,12,13$) and the rest $\chi\le2$. Exactly three classes have $e^{\min}(\mathbf 1_S)=2$: $S=\{x_0x_1=0=x_2x_3\}$ ($u'\otimes u'$, $\chi=3$, two rank-attaining spans), $S=\{|x|\le2\}$ ($\chi=3$, a unique rank-attaining span, $\mathbf 1_S=\frac12(\mathbf 1-(-1)^{e_1+e_2})+\delta_{0000}$) and $S=\Lambda_2\cup\Lambda_3=\{\binom{|x|}2\equiv1\ (2)\}$ ($\chi=2$, a unique optimal decomposition $\mathbf 1_S=\frac12(\mathbf 1-(-1)^{e_2})$); every other $0/1$ target on $\le4$ qubits has $e^{\min}=0$. Every rank-attaining span $V$ of every such target has $e^{\min}(V,t)\le2$. On $3$ qubits every $0/1$ target has $\chi\le2$ and $e^{\min}=0$.

## Description

Supersedes [[S0589]], whose Statement listed only the first two deep classes: its span enumeration covered the 11 classes with $\chi=3$ and assigned $e^{\min}=0$ to every $\chi\le2$ class, but the $\chi=2$ class of the 10-point quadric has only the same-flat (sieve pair) decomposition of [[S0180]] and so $e^{\min}=2$ ([[S1760]]: hand proof by [[S0181]], no decomposition of type (N) or (X) exists for $|S|=10$ with $m(S)=2$). All other clauses are S0589's, unchanged. The quadric class contains $\Lambda_2\cup\Lambda_3$ and $\Lambda_1\cup\Lambda_2=\{e_1+e_2=1\}$ (a translate). The constant $C=2$ of [[S0925]] is attained at $M=2$ by this class.

## Evidence

- $\chi=3$ classes and their spans: [[S0589]] (`attacks/round28-amax/03-target-relative.md` §2.2-2.5), refereed independently in `attacks/round28-amax/06-referee-r28.md`.
- $\chi\le2$ classes: round 30 route 13 (`attacks/round30-structure/13-referee-08.md` Section (b)): own orbit computation of the 32 $AGL(4,2)$ classes and exhaustive rank-2 lists over all 36720 rays (`scripts/r30_13_base.py agl`, box log `~/stabrank-research/logs/r30_13_agl.log`): among the 20 nonempty $\chi\le2$ classes exactly the quadric (mask 6014, size 10) has $e^{\min}=2$; every span has depth $\le2$. Route 08 found the class (`attacks/round30-structure/08-symmetric-01-targets.md` Prop 2.1).

## History

- 2026-10-10 created in round 30 by route 13 (referee of route 08) as the replacement of S0589.
- 2026-10-10 refereed Correct by round 30 route 13 (`attacks/round30-structure/13-referee-08.md`).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
