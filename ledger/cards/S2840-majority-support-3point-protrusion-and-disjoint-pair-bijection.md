---
id: S2840
aliases: [S2840]
kind: theorem
title: "Majority-Support Three-Point Affine Sum Weight Identity and Disjoint-Pair Translation Bijection on Dicke Layers"
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
agent: 28
uses: [S4101]
assumes: []
concludes: []
related: [S0351, S0622, S2149]
proofs: [attacks/round31-argon/28-affine-plane-3point-protrusion-k3-k5.md#thm-11, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N12.md]
tags: [Dicke, affine-plane-protrusion, majority-support, disjoint-pair, third-layer, fifth-layer, round31]
statement_sha: 13bac8072a86eb49
---

## Statement

Let $k \ge 1$ and let $x_1, x_2, x_3 \in \Lambda_k \subseteq \mathbb{F}_2^n$ be three weight-$k$ vectors with supports $X_i := \operatorname{supp}(x_i) \in \binom{[n]}{k}$. For $t \in \{0, 1, 2, 3\}$, let $\alpha_t := |\{j \in [n] : x_{1,j} + x_{2,j} + x_{3,j} = t\}|$ and define the majority support $\operatorname{Maj}(x_1, x_2, x_3) := (X_1 \cap X_2) \cup (X_1 \cap X_3) \cup (X_2 \cap X_3) = (X_1 \cap X_2) \sqcup \big(X_3 \cap (X_1 \triangle X_2)\big)$.
1. **(Exact Majority-Support and Symmetric-Difference Weight Identities):** The fourth point $y := x_1 + x_2 + x_3$ of the affine plane $P(x_1, x_2, x_3) = \operatorname{aff}_{\mathbb{F}_2}(x_1, x_2, x_3)$ satisfies
   $$|x_1 + x_2 + x_3| = 3k - 2\big|\operatorname{Maj}(x_1, x_2, x_3)\big| = 3k - 2(\alpha_2 + \alpha_3) = 3k - 2|X_1 \cap X_2| - 2\big|X_3 \cap (X_1 \triangle X_2)\big| \equiv k \pmod 2.$$
   Consequently, $y \in \Lambda_k \iff |\operatorname{Maj}(x_1, x_2, x_3)| = k \iff |X_3 \cap (X_1 \triangle X_2)| = k - |X_1 \cap X_2|$; $|y| \ge k + 2 \iff |\operatorname{Maj}(x_1, x_2, x_3)| \le k - 1$; $|y| \le k - 2 \iff |\operatorname{Maj}(x_1, x_2, x_3)| \ge k + 1$; and for every odd $k \ge 1$ (in particular $k = 3$ and $k = 5$), $x_1 + x_2 + x_3 \ne 0$ universally.
2. **(Complete $k = 3$ Three-Edge Hypergraph Protrusion Dichotomy):** At $k = 3$, any three distinct triples $x_1, x_2, x_3 \in \Lambda_3$ have $|\operatorname{Maj}(x_1, x_2, x_3)| = \alpha_2 + \alpha_3 \in \{0, 1, 2, 3, 4\}$ and $|x_1 + x_2 + x_3| = 9 - 2(\alpha_2 + \alpha_3) \in \{9, 7, 5, 3, 1\}$. Every triple with $\alpha_2 + \alpha_3 \ne 3$ protrudes into $\Lambda_1 \cup \Lambda_5 \cup \Lambda_7 \cup \Lambda_9 \subseteq \mathbb{F}_2^n \setminus \Lambda_3$; in particular, every triple sharing a common pair ($\alpha_3 = 2$) has $\alpha_2 = 0$ and protrudes into $\Lambda_5$.
3. **(Disjoint-Pair Injective Translation Protrusion Law):** If an affine flat $A \subseteq \mathbb{F}_2^n$ contains a disjoint-support pair $x_1, x_2 \in A \cap \Lambda_k$ ($X_1 \cap X_2 = \emptyset$), then for every $x_3 \in A \cap \Lambda_k$, $|x_1 + x_2 + x_3| = 3k - 2|X_3 \cap (X_1 \sqcup X_2)| \ge k$, with equality if and only if $X_3 \subseteq X_1 \sqcup X_2$ (at most $\binom{2k}{k}$ vectors, $= 20$ at $k = 3$ and $= 252$ at $k = 5$). The translation $x_3 \mapsto (x_1 + x_2) + x_3$ maps $A \cap \Lambda_k \setminus \{x_3 : \operatorname{supp}(x_3) \subseteq X_1 \sqcup X_2\}$ injectively into $A^{(k)} \cap (\Lambda_{k+2} \cup \Lambda_{k+4} \cup \dots \cup \Lambda_{3k}) \subseteq A^{(k)} \setminus \Lambda_k$, forcing
   $$\big|A^{(k)} \cap (\Lambda_{k+2} \cup \Lambda_{k+4} \cup \dots \cup \Lambda_{3k})\big| \ge |A \cap \Lambda_k| - \binom{2k}{k}.$$

## Description

Extends the $k=2$ three-edge affine-plane protrusion law (`S2542`) to all $k \ge 1$ (and specifically odd $k = 3, 5$). Because $\alpha_1 + 2\alpha_2 + 3\alpha_3 = 3k$ and $|x_1 + x_2 + x_3| = \alpha_1 + \alpha_3$, the fourth point $y = x_1 + x_2 + x_3$ of the affine plane $\operatorname{aff}_{\mathbb{F}_2}(x_1, x_2, x_3)$ has weight $3k - 2|\operatorname{Maj}(x_1, x_2, x_3)| = 3k - 2|X_1 \cap X_2| - 2|X_3 \cap (X_1 \triangle X_2)|$. Whenever $A \cap \Lambda_k$ contains a single disjoint pair $(x_1, x_2)$, translating by $u_{12} = x_1 + x_2 \in \operatorname{dir}(A^{(k)})$ maps all but at most $\binom{2k}{k}$ points of $A \cap \Lambda_k$ bijectively into the upper outside layers $\Lambda_{k+2} \cup \dots \cup \Lambda_{3k}$ inside $A^{(k)}$.

## Evidence

Proved in `attacks/round31-argon/28-affine-plane-3point-protrusion-k3-k5.md` Section 1 (Theorem 1.1).

## History

- 2026-10-22: Created in Round 31 Wave 2 (branch `argon`) by Agent 28.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N12.md`): Correct. All three clauses follow from $|y|=\alpha_1+\alpha_3$ and $\alpha_1+2\alpha_2+3\alpha_3=3k$; translation is injective. |
- 2026-10-30 S2541 supplied $A^{(k)}$ only (N12), now S4101. See attacks/round36-referee/Z3-report.md.
- 2026-10-30 Referee N12: these are never invoked; S2542 only for a graph list the sealed text does not need; attacks/round36-referee/Z8-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
