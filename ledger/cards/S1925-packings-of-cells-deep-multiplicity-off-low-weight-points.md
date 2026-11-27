---
id: S1925
aliases: [S1925]
kind: proposition
title: packings of small layer decompositions keep the cell multiplicity at points of weight >= k but have deep multiplicity M at the origin - the best known k=2 asymptotics have mu_W = M
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0041, S0371]
related: [S0301, S0309, S0064, S1922, S1924, S1926, S0760, S0765]
proofs: [attacks/round30-structure/16-layer-multiplicity.md]
referees: [attacks/round30-structure/20-referee-16.md]
superseded_by:
tags: [Dicke, upper-bound, multiplicity, construction, round30]
statement_sha: 64abc9dd29c7d188
---

## Statement

Let $D$ be a decomposition of $\mathbf 1_{\Lambda_k}$ on $s$ qubits with $M_D$ terms, let $V_1,\dots,V_b\subseteq[n]$ be $s$-sets such that every $k$-set lies in at most one $V_i$, and let $D'$ be the sum of the copies of $D$ on the qubits $V_i$ (tensored with $|0\rangle$ elsewhere) and of the point states $|x\rangle$ for the $x\in\Lambda_k$ whose support lies in no $V_i$. Then $D'$ is a decomposition of $\mathbf 1_{\Lambda_k}$ on $n$ qubits with $bM_D+\binom nk-b\binom sk$ terms, and with $m,m_W$ as in [[S1924]]: $m(x)\le\max_ym_D(y)$ and $m_W(x)\le\max_ym_{W,D}(y)$ for $|x|\ge k$, and $m_W(x)=\sum_{i:\,\mathrm{supp}\,x\subseteq V_i}m_{W,D}(x|_{V_i})$ for $|x|<k$. For $D$ the unique optimal decomposition of $D^5_2$ and $\{V_i\}$ the lines of a $2$-$(n,5,1)$ design, $D'$ has $M=\binom n2/5$ terms, $m_W(0)=M$ and $m_W(x)\le2$ for every $x\ne0$.

## Description

Proof: the pieces of the $i$-th copy lie in $\{x_j=0,\ j\notin V_i\}$, so $x$ meets copy $i$ only if $\mathrm{supp}\,x\subseteq V_i$; for $|x|\ge k$ at most one block qualifies, and point states sit on layer points outside every block. The $D^5_2$ decomposition is $\frac12(\mathbf 1_E-(-1)^{e_2}\mathbf 1_E)$ on $\mathbb F_2^5$ ([[S0371]], uniqueness), both pieces through $0$, and two even-weight sets on blocks meeting in one coordinate meet only in $0$. Such designs exist for infinitely many $n$ ($n=21$: $PG(2,4)$), and $1/5$ is the best known rank-to-edge ratio at $k=2$ ($D^5_2$, $D^6_2$, and the $(10,2)$ witness [[S0760]] all have ratio $1/5$). With $D^7_3$ or $D^8_4$ cells (sieve pairs on the odd resp. even vectors) and Steiner-type packings the exceptional points are those of weight $1$ resp. $\le2$. Reading: max-form deep multiplicity is unbounded on the best known large-$n$ decompositions, but only on $\sum_{j<k}\binom nj=O_k(n^{k-1})$ points, which the exceptional-set count [[S1922]] tolerates. So multiplicity hypotheses on layer decompositions must allow a sparse exceptional set ([[S1926]]). Whether such packings are rank-attaining is unknown.

## Evidence

`attacks/round30-structure/16-layer-multiplicity.md` Proposition 3.1 and Example. The $(9,2)$ and $(10,2)$ witnesses ([[S1924]](1)) show the same shape at small $n$.

## History

- 2026-10-10 created in round 30 by route 16.
- 2026-10-10 refereed Correct by round 30 route 20 (`attacks/round30-structure/20-referee-16.md` Section 7): disjointness of the block indicators, the multiplicity bounds at weight $\ge k$ and the low-weight formula, the $D^5_2$ identity, $M=\binom n2/5$, $m_W(0)=M$, and $m_W\le2$ off $0$ re-derived. Computed independently by `uv run --with numpy python scripts/r30_20_pack.py`, which builds $PG(2,4)$, checks the design and sums the 42 pieces exactly: identity holds, $m_W(0)=42$, $\max_{x\ne0}m_W=2$. Existence: Hanani, $S(2,5,n)$ for all $n\equiv1,5\pmod{20}$. The Description's remarks on $k=3,4$ cells are not part of the Statement. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
