---
id: S3950
aliases: [S3950]
kind: lemma
title: A sunflower in a punctured cell spans a subflat of the cell layer hull, and external pieces miss its petals
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S2240, S2621, S2841, S3360]
assumes: []
concludes: []
related: [S3120, S2844, S3951]
proofs: [attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md#thm-11]
referees: [attacks/round36-referee/referee-N32.md]
superseded_by:
tags: [round35, Dicke, sunflower-subflat, W-state-pullback, deep-cell]
lean:
statement_sha: 92a2bab6567b0151
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$, fix $T_* \ge 0$ and $e_{\mathrm{sh}} \ge 0$, let $L, H, U_{\le T_*}, H_{\mathrm{deep}}$ be as in `S2240`, and let $\emptyset \ne T \subseteq H$. Take one of:

- (H) $\Omega := C_T^H \setminus U_{\le T_*}$ and $\mathcal{E} := L \cup (H \setminus T)$;
- (D) $T \subseteq H_{\mathrm{deep}}$, $\Omega := C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ with $C_T^{\mathrm{deep}} := A_T \setminus \bigcup_{l \in H_{\mathrm{deep}} \setminus T} A_l$, and $\mathcal{E} := L \cup (H_{\mathrm{deep}} \setminus T)$.

Let $\mathcal{X} = \{x_1, \dots, x_p\} \subseteq \Omega \cap \Lambda_k$ be a $p$-sunflower ($p \ge 2$) with $\iota$ and $F_p$ as in `S3360`, and put $W_l := \iota^{-1}(F_p \cap A_l)$. Then
$$F_p \subseteq \mathrm{aff}_{\mathbb{F}_2}(\Omega \cap \Lambda_k) \subseteq A_T^{(k)} := \mathrm{aff}_{\mathbb{F}_2}(A_T \cap \Lambda_k),$$
$W_l = \mathrm{Odd}(\mathbb{F}_2^p)$ for every $l \in T$, and $W_{l'} \cap \Lambda_1(\mathbb{F}_2^p) = \emptyset$ for every $l' \in \mathcal{E}$.

## Description

Replaces S3120, which is deprecated. S3120(1) and (2) hold and are not restated: the weight law is S2841(1) and S3360(1), the outside subflat is S2822(2), and the pullback formula is S3360(3). What S3120 adds is the cell content, and two parts of it were wrong.

- On the deep branch the sealed clause (3) says every piece outside $T$ misses the petals. A deep cell excludes only deep pieces, so a shallow high piece can contain them: Ex A of `attacks/round35-repair/referee-R16.md` has $n = 4$, $k = 1$, a shallow $\psi \notin T$ containing every $x_i$. Here the index set on branch (D) is $\mathcal{E}$, as in S2844.
- The sealed chain $F_*(T) \subseteq A_T^{(k)}$ is false when $F_*(T)$ is the hull of the whole cell (Fourier expansion of $\mathbf{1}_{\Lambda_1}$ on $\mathbb{F}_2^3$, R16). The chain above uses the in-layer hull, which is what every later step needs.

Proof: the petals lie in $A_T$, so their hull does (S2841(1) gives $F_p \subseteq A_T^{(k)}$ directly); each $x_i$ avoids every $A_{l'}$ with $l' \in \mathcal{E}$ by definition of $\Omega$, and $\iota(e_i) = x_i$.

## Evidence

Route 42 Theorem 1.1(3), proof of (3), read with the index set $\mathcal{E}$ on branch (D). Referee: `attacks/round35-repair/referee-R16.md`, S3120.

## History

- 2026-10-30 created in round 35 by agent W2-I as the successor of S3120.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N32.md`): Correct. Set-theoretic on both branches; $p=2$ is covered through S3360. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
