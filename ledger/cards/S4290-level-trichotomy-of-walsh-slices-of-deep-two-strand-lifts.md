---
id: S4290
aliases: [S4290]
kind: lemma
title: level trichotomy of Walsh slices of deep two-strand lifts - uncollapsed, collapsed, or a shared coset of D_1 + D_2
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0562, S0662, S1680, S2280]
assumes: []
concludes: []
related: [S2281, S1322, S1546]
proofs: [attacks/round36-referee/Y13-note.md, attacks/round30-structure/31-referee26-off-support-lifts.md]
referees: [attacks/round36-referee/referee-N120.md]
superseded_by:
tags: [chain, lossless-lifts, direction-space, round36]
lean:
statement_sha: 731a337c888ea461
---

## Statement

Under the hypotheses and notation of [[S2280]], fix $z\in\mathbb F_2^k$ and $1\le j\le L$. Put $D_a=\mathrm{dir}(T^j_a)$, $\Delta_j=(j-1)\oplus j$, $o_l=s'_l(\cdot,z)$ and $s_a=\mathbf 1_{\mathrm{supp}(o_{B^{j-1}_a})}\oplus\mathbf 1_{\mathrm{supp}(o_{u'^j_a})}$, and suppose $\mathbf 1_E=s_1\oplus s_2$ for a set $E\subseteq\mathbb F_2^m\times\{\kappa\}$, possibly empty. Then exactly one of the following two cases holds.

1. Each strand $a$ is in configuration (A) or (B). (A): $o_{B^{j-1}_a}\ne0$, $o_{u'^j_a}\ne0$, $\mathrm{supp}(o_{B^{j-1}_a})$ consists of one coset of $D_a$ on level $\kappa$ and one on level $\kappa\oplus\Delta_j$, and the latter equals $\mathrm{supp}(o_{u'^j_a})$. (B): $o_{B^{j-1}_a}=0$ and $\mathrm{supp}(o_{u'^j_a})\subseteq\mathbb F_2^m\times\{\kappa\}$.
2. (C): all four slices are non-zero, $\dim(D_1+D_2)=\dim D_1+1$, and there is a coset $Q$ of $D_1+D_2$ such that for $a=1,2$ the part of $\mathrm{supp}(o_{B^{j-1}_a})$ on level $\kappa\oplus\Delta_j$ and $\mathrm{supp}(o_{u'^j_a})$ are the two cosets of $D_a$ in $Q\times\{\kappa\oplus\Delta_j\}$, and the rest of $\mathrm{supp}(o_{B^{j-1}_a})$ is one coset of $D_a$ on level $\kappa$.

If $E=\emptyset$, all four slices vanish.

## Description

What stands of clause (1) of [[S2281]], which is refuted through its clause (2). The sealed dichotomy applied a one-coset lemma to a xor of two cosets per strand, so the third pattern (C) was never excluded; no lift realising (C) is known. Dropped: the exclusion of (C), and the residual claims "When $j<L$" (ratio, hyperplane $\tilde F^j$), which the route does not prove when the strands overlap and which no surviving card needs. Clause (2) of [[S2281]] is false: collapses at $j=1,3$ cancel, since $\Delta_1=\Delta_3$, and bring a strand back to level $3$. Apply this with $E=\tilde Z_{j-1,z}$ when the equation of [[S2280]](3) holds on one level. The case $E=\emptyset$ is what root non-vanishing needs ([[S4291]]).

## Evidence

`attacks/round36-referee/Y13-note.md` Sections 1 and 3. Source of the decoupling: `attacks/round30-structure/31-referee26-off-support-lifts.md` Section 2.3. Needs a referee.

## History

- 2026-10-31 created in round 36 by agent Y13 as successor of S2281.
- 2026-10-31 Successor of S2281. attacks/round36-referee/Y13-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N120.md`): Correct. Y13 Section 3 is complete: invariance under $D_1+D_2$ plus coset sizes gives (A)/(B)/(C); exclusivity through $g_{\kappa\oplus\Delta_j}$; $E=\emptyset$ forces all four slices to zero since $D_1\ne D_2$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
