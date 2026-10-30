---
id: S3482
title: Hull swap-class uniqueness, partial Steiner packing, and RREF joint incidence synthesis
kind: theorem
status: refuted
referees: []
priority: high
tags: [dicke-state, layer-hull-compression, swap-class, steiner-system, rref-information-set, incidence-bound, synthesis]
uses: [S2560, S2820, S2821, S3140, S3141, S3142, S3242]
related: [S0045, S2149, S3480, S3481, S0001, S0004, S0041]
proofs: [attacks/round32-krypton/12-writeup-dicke-hull-codes-and-sunflowers.md, writeup/dicke_hull_codes_and_sunflowers.tex]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S3751
statement_sha: 525b46a9b9e93228
---

## Statement

Let $A \subseteq \mathbb{F}_2^n$ be an affine flat with $A \cap \Lambda_k \neq \emptyset$ ($k \ge 2$), let $A^{(k)} = \operatorname{aff}(A \cap \Lambda_k)$ be its layer-$k$ hull with non-constant swap classes $C_1(A^{(k)}),\dots,C_{q^{(k)}(A)}(A^{(k)})$ of sizes $s_\alpha^{(k)} = |C_\alpha(A^{(k)})| \ge 1$ and $s_{\max}^{(k)}(A) := \max_\alpha s_\alpha^{(k)}$, let $\widetilde{A} := A \cap \Lambda_k$, and let $\bar{A}^{(k)} \subseteq \mathbb{F}_2^{q^{(k)}(A)}$ be the reduced hull quotient code. Then:

1. **Hull $(k-1)$-Subset Swap-Class Uniqueness (`S3140`)**: For any $(k-1)$-element subset $S \in \binom{[n]}{k-1}$, define its layer-$k$ completion set $\operatorname{Ext}_{\widetilde{A}}(S) := \{w \in [n] \setminus S : S \cup \{w\} \in \widetilde{A}\}$. Whenever $\operatorname{Ext}_{\widetilde{A}}(S) \neq \emptyset$, there exists a unique hull swap class $C_{\alpha(S)}(A^{(k)})$ such that
   $$
   \operatorname{Ext}_{\widetilde{A}}(S) = C_{\alpha(S)}(A^{(k)}) \setminus S,
   $$
   and hence $|\operatorname{Ext}_{\widetilde{A}}(S)| = s_{\alpha(S)}^{(k)} - |S \cap C_{\alpha(S)}(A^{(k)})| \le s_{\max}^{(k)}(A)$. Moreover, if $S_1, S_2 \in \binom{[n]}{k-1}$ are distinct with $\operatorname{Ext}_{\widetilde{A}}(S_1) \cap \operatorname{Ext}_{\widetilde{A}}(S_2) \neq \emptyset$, then $\operatorname{Ext}_{\widetilde{A}}(S_1) \cup S_1 = \operatorname{Ext}_{\widetilde{A}}(S_2) \cup S_2$ and $C_{\alpha(S_1)}(A^{(k)}) = C_{\alpha(S_2)}(A^{(k)})$.

2. **Partial Steiner $(r-1,r,q)$-System Packing and Cross-Layer Exclusion in $\bar{A}^{(k)}$ (`S3141`)**: Let $r \ge 1$, and let $\bar{X}_r := \{\bar{x} \in \bar{A}^{(k)} : |\bar{x}|_{\mathrm{Ham}} = r, \; w_s(\bar{x}) = k'\}$ be the family of quotient weight-$r$ codewords in $\bar{A}^{(k)}$ having weighted hull mass $w_s(\bar{x}) = \sum_{\alpha} s_\alpha^{(k)} \bar{x}_\alpha = k' := k - |C_{\mathrm{fix}}^{(1)}(A^{(k)})|$. Then:
   - *(Partial Steiner $(r-1,r,q)$-System)*: No two distinct codewords $\bar{x}_1, \bar{x}_2 \in \bar{X}_r$ can share $r-1$ support coordinates. Consequently, $\bar{X}_r$ forms a partial Steiner $(r-1,r,q^{(k)}(A))$-system and satisfies $|\bar{X}_r| \le \frac{1}{r}\binom{q^{(k)}(A)}{r-1}$.
   - *(Cross-Layer Exclusion)*: For every $\bar{x} \in \bar{X}_r$ and every $\bar{y} \in \bar{A}^{(k)}$ with $|\bar{y}|_{\mathrm{Ham}} = r-1$ and $w_s(\bar{y}) = k'$, one has $\operatorname{supp}(\bar{y}) \not\subset \operatorname{supp}(\bar{x})$.

3. **RREF Information-Set Joint Incidence Bound (`S3142`, `S3242`)**: Let $d = d^{(k)}(A) = \dim \bar{A}^{(k)}$, choose a reduced row-echelon information set $I_{\mathrm{info}} \subseteq [q^{(k)}(A)]$ of size $|I_{\mathrm{info}}| = d$ so that $\pi_{I_{\mathrm{info}}}: \bar{A}^{(k)} \xrightarrow{\sim} \mathbb{F}_2^d$ is a bijection, and for an integer $r_1 \in \{0,1,\dots,k-1\}$ let $m_w := |\{\bar{x} \in \bar{A}^{(k)} : w_s(\bar{x}) = k',\; |\bar{x}|_{I_{\mathrm{info}}}| = w\}|$ be the number of layer-$k$ hull points of information-set weight $w$. Whenever every swap class outside $I_{\mathrm{info}}$ has size $s_\beta^{(k)} = 1$ (e.g., when $I_{\mathrm{info}}$ contains all swap classes of size $\ge 2$, or when $s_{\max}^{(k)}(A) = 1$), the joint consecutive-weight incidence bound holds:
   $$
   m_{k'-1} + (k' - r_1) m_{k'} \le s_{\max}^{(k)}(A) \binom{d}{k' - r_1 - 1}.
   $$
   In particular, for a simple hull ($s_{\max}^{(k)}(A) = 1$ and $C_{\mathrm{fix}}^{(1)}(A^{(k)}) = \emptyset$) at $r_1 = 0$, $m_{k-1} + k\,m_k \le \binom{d^{(k)}(A)}{k-1}$.

## Proof

Full self-contained proofs of all three parts are given in Section 3.2 (Theorems 3.7 and 3.9 and Corollary 3.8) of [`writeup/dicke_hull_codes_and_sunflowers.tex`](../../../writeup/dicke_hull_codes_and_sunflowers.tex), synthesizing `S3140`, `S3141`, `S3142`, and `S3242`.

## Notes

- Compiled in Round 32 (`krypton`) by Agent 12 as Pillar 3 (Section 3.2) of `writeup/dicke_hull_codes_and_sunflowers.tex`.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 11 and 12, Agents 11 and 12): "Moreover" clause false (explicit 2-flat); cross-layer exclusion uses $r-1$ where S3142 has $r-2$

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-10-12-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-10-12-report.md: S3751, S3752 carry the true clauses because S3140, S3141 are Wrong elsewhere; the 'Moreover' of clause 1 is false; Steiner clause is S3142.
