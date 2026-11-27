---
id: S4291
aliases: [S4291]
kind: theorem
title: root slices never vanish, and under support preservation the sign laws and single-flat fibres hold on deep chain atoms
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0562, S0662, S1541, S1680, S2280, S4290]
assumes: []
concludes: []
related: [S2282, S2283, S1322, S1546]
proofs: [attacks/round36-referee/Y13-note.md, attacks/round30-structure/31-referee26-off-support-lifts.md]
referees: [attacks/round36-referee/referee-N120.md]
superseded_by:
tags: [chain, lossless-lifts, deep-atoms, round36]
lean:
statement_sha: be8df1ad29123ecd
---

## Statement

Under the hypotheses and notation of [[S2280]], let $A_l=\mathrm{supp}\,r_l$, $\gamma=c|_{N_0\times\{0\}}$ and $n^j_a=c|_{N^j_a\times\{j\}}$ for $1\le j\le L-1$.

1. For every $z\in\mathbb F_2^k$, $s'_{u^0}(\cdot,z)\ne0$ and $s'_{u'^0}(\cdot,z)\ne0$.
2. Assume (S): $\mathrm{supp}(s'_l(\cdot,z))=A_l$ for all $l\in\mathcal B$ and all $z\in\mathbb F_2^k$. Then for all $z$: $s'_{u'^0}(x,z)=-s'_{u^0}(x,z)$ on $N_0\times\{0\}$ and $s'_{u'^0}(x,z)=s'_{u^0}(x,z)$ on $Z_0\times\{0\}$; and for $1\le j\le L-1$, $a\in\{1,2\}$: $s'_{u'^j_a}(x,z)=-s'_{B^{j-1}_a}(x,z)$ on $N^j_a\times\{j\}$ and $s'_{u'^j_a}(x,z)=s'_{B^{j-1}_a}(x,z)$ on $H^j_a\times\{j\}$.
3. Under (S): $\tilde t(x,\cdot)=(\gamma/\sigma_{u^0})\,\tilde s_{u^0}(x,\cdot)$ for $x\in N_0\times\{0\}$, and $\tilde t(x,\cdot)=(e^j_an^j_a/\sigma_{B^{j-1}_a})\,\tilde s_{B^{j-1}_a}(x,\cdot)$ for $x\in N^j_a\times\{j\}$. So each such fibre is $\mathbf 1_{F_x}$ with $F_x$ an affine flat or empty, and $\gamma,n^j_a\in\{0\}\cup\mu_4\varpi^{\{0,\dots,k\}}$.

## Description

Successor of [[S2282]], which is refuted. Clause (2) of the root, elimination of root level shifts, is false: Example K3 of `attacks/round36-referee/Y13-note.md` ($L=3$, $\varphi=(1,1)$, $k=1$, $\gamma=1$, both regimes (a), (b)) has $k_0(1)=01$, with $u^0,u'^0$ on level $1$ at $z=1$. It is dropped. Clause (1) stands, with [[S4290]] at $E=\emptyset$ in place of the misapplied Lemma 2.3. Clause (3) stands with (S) as a real hypothesis: the root wrote "(by [[S2281]](2))", and that clause is false. The sign laws here need only the valuations of [[S1541]](3) and integrality of $b_z$. Under (S), $k_0(z)=0$ is automatic. The list of values is sharper than the root's: Parseval gives $|F_x|=|\gamma|^2$, so $f=\dim F_x\le k$ and $\gamma\in\mu_4\varpi^f$.

(S) is not a consequence of regimes (a), (b): Example K of `attacks/round36-referee/referee-N72.md` and Example K3 violate it.

## Evidence

`attacks/round36-referee/Y13-note.md` Sections 2, 4 and 5. Source: `attacks/round30-structure/31-referee26-off-support-lifts.md` Theorem 3.1. Needs a referee.

## History

- 2026-10-31 created in round 36 by agent Y13 as successor of S2282.
- 2026-10-31 Successor of S2282. attacks/round36-referee/Y13-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N120.md`): Correct. (1) by induction with S4290 at $E=\emptyset$ and leaf parity; (2) by valuations of $x_B+\rho x_{u'}$ for $\rho\in\mu_4$; (3) by Walsh inversion and Parseval. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
