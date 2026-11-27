---
id: S3997
aliases: [S3997]
kind: definition
title: Phantom-resetting free-cone subcube cascade
status: stated
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2560, S2882]
assumes: []
concludes: []
related: [S3184, S2886, S2884]
proofs: []
referees: []
superseded_by:
tags: [Dicke, subcube-cascade, phantom-reset, round35]
statement_sha: 66f89b0be78f6976
---

## Statement

Fix an exact decomposition $\mathbf{1}_{\Lambda_k^n} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ ($n \ge k \ge 2$), integers $T_* \ge k$ and $t \ge 1$, and a function $s_1 : \mathbb{Z}_{\ge 0} \to \mathbb{Z}_{\ge 0}$. A **cascade** is a sequence of coordinate subcubes $\mathcal{Q}_j = \mathbb{F}_2^{S_j} \times \{0\}$ with $n_j := |S_j|$, pools $\mathcal{M}_j \subseteq [M]$, and sets $D_j \subseteq \mathcal{M}_j$, $T_{j+1} \subseteq \mathcal{M}_j$, built as follows from $S_0 = [n]$, $\mathcal{M}_0 = [M]$.

Step $j$. If $n_j \le T_*$, put $D_j := \emptyset$, $\mathcal{M}_j^+ := \mathcal{M}_j$, and stop with $R := j$.

If $n_j > T_*$, partition the pieces of $\mathcal{M}_j$ meeting $\mathcal{Q}_j$ into $L(\mathcal{Q}_j)$, $F_{\mathrm{full}}^H(\mathcal{Q}_j)$, $F_{\mathrm{prop}}^H(\mathcal{Q}_j)$ as in [[S2882]] at $F = \mathcal{Q}_j$. If $F_{\mathrm{full}}^H(\mathcal{Q}_j) \ne \emptyset$ and $\sum_{l \in F_{\mathrm{full}}^H(\mathcal{Q}_j)} c_l \tau_l \equiv 0$ on $\mathcal{Q}_j$, put $D_j := F_{\mathrm{full}}^H(\mathcal{Q}_j)$; otherwise $D_j := \emptyset$. Put $\mathcal{M}_j^+ := \mathcal{M}_j \setminus D_j$ and $F_{\mathrm{prop}}^{H,(0)}(\mathcal{Q}_j) := \{l \in F_{\mathrm{prop}}^H(\mathcal{Q}_j) : 0 \in A_l\}$. If some $t$-subset $T_{j+1} \subseteq F_{\mathrm{prop}}^{H,(0)}(\mathcal{Q}_j)$ has $|S_j \cap C_0(A_{T_{j+1}})| > s_1(n_j)$, choose one and put $S_{j+1} := S_j \cap C_0(A_{T_{j+1}})$, $\mathcal{M}_{j+1} := \mathcal{M}_j^+$. Otherwise stop with $R := j$.

Write $M_{\mathrm{del}} := \sum_{i=0}^R |D_i|$, and when $n_R > T_*$, $s_{\mathrm{full}}^{\mathrm{act}} := |F_{\mathrm{full}}^H(\mathcal{Q}_R) \setminus D_R|$.

## Description

The construction of [[S3184]], made a definition so that the theorems can cite it. Three differences from the sealed text, all forced by referee R19's notes. The partition of [[S2882]] exists only on flats of dimension $> T_*$, so the case $n_j \le T_*$ is stated separately and stops the cascade. The function $s_1$ is unrestricted: the root's $k \le s_1(m) < m$ cannot hold at $m = k$, and the adaptive choice $s_1(m) = \lfloor \alpha m \rfloor$ of [[S3999]] leaves that class anyway; the proofs use neither bound. The tuple order is any $t \ge 1$.

Each step strictly shrinks the cube: a piece $l$ with $0 \in A_l$ and $S_j \subseteq C_0(A_l)$ contains $\mathcal{Q}_j$ and so is not proper on it. Since $0 \in A_{T_{j+1}}$, [[S2560]](2) gives $\mathcal{Q}_{j+1} \subseteq A_{T_{j+1}}$ with $C_0(A_{T_{j+1}})$ the meet of the $C_0(A_l)$.

Results: [[S3998]] (exactness and banking), [[S3999]] (terminal depletion and adaptive ratio).

## Evidence

- `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md`, Theorem 5.1, construction.
- `attacks/round35-repair/referee-R19.md`, notes on S3184.

## History

- 2026-10-30 created in round 35 by agent W2-K, from the construction in S3184.
