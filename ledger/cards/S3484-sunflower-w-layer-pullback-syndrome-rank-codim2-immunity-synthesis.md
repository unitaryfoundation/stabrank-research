---
id: S3484
title: Sunflower W-layer pullback isomorphism, syndrome rank codimension, and cell-hull puncture synthesis
kind: theorem
status: refuted
referees: []
priority: high
tags: [dicke-state, sunflower-lemma, w-state-pullback, majority-support, cell-hull-puncture, syndrome-rank, synthesis]
uses: [S0030, S2801, S2822, S2840, S2841, S2842, S2844, S3120, S3121, S3122, S3123, S3124, S3125, S3244]
related: [S0045, S2149, S3480, S3481, S3483, S0001, S0004, S0041]
proofs: [attacks/round32-krypton/12-writeup-dicke-hull-codes-and-sunflowers.md, writeup/dicke_hull_codes_and_sunflowers.tex]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S3244
statement_sha: c8f8ac402ecc9e88
---

## Statement

Let $A \subseteq \mathbb{F}_2^n$ be an affine flat intersecting $\Lambda_k$ ($k \ge 2$). Then:

1. **Majority-Support 3-Point Weight Identity and Codimension-$\ge 2$ Cell-Hull Puncture Law (`S2801`, `S2822`, `S2840`, `S2841`, `S2842`, `S2844`)**:
   - For any three points $x_1,x_2,x_3 \in \mathbb{F}_2^n$, the fourth point $x_4 = x_1 + x_2 + x_3$ of the 2-dimensional affine plane $\Pi = \operatorname{aff}(x_1,x_2,x_3)$ satisfies
     $$
     |x_1 + x_2 + x_3| = |x_1| + |x_2| + |x_3| - 2\,\big|\operatorname{Maj}(x_1,x_2,x_3)\big|,
     $$
     where $\operatorname{Maj}(x_1,x_2,x_3) = \{j \in [n] : x_{1,j} + x_{2,j} + x_{3,j} \ge 2\}$. In particular, if $x_1,x_2,x_3 \in A \cap \Lambda_k$, then $x_4 \in A \cap \Lambda_{3k - 2|\operatorname{Maj}(x_1,x_2,x_3)|}$ protrudes out of $\Lambda_k$ whenever $|\operatorname{Maj}(x_1,x_2,x_3)| \neq k$.
   - On any cell $C \subseteq [n]$ of size $s = |C| \ge 3$ where $A \cap \Lambda_k$ achieves only weight-1 realizations ($\{x|_C : x \in A \cap \Lambda_k\} = \Lambda_1(\mathbb{F}_2^s)$), the affine hull $H_C = \operatorname{aff}(\Lambda_1(\mathbb{F}_2^s)) = \operatorname{Odd}(\mathbb{F}_2^s)$ is a single hyperplane of codimension $1$ in $\mathbb{F}_2^s$ (giving universal codimension-1 puncture immunity inside $\mathbb{F}_2^s$), whereas $\operatorname{aff}(A \cap \Lambda_k)|_C$ has codimension at least $s-1 \ge 2$ inside any full subcube $\mathbb{F}_2^s$ whenever the weight-3 plane completions are prohibited.

2. **Sunflower-to-$\Lambda_1(\mathbb{F}_2^p)$ Affine Isomorphism (`S3120`, `S3121`)**: Suppose $K_0 \in \binom{[n]}{k-1}$ is a core of size $k-1$ and $Q_1,\dots,Q_p \subseteq [n] \setminus K_0$ ($p \ge 2$) are pairwise disjoint petals of sizes $|Q_i| \ge 1$ such that every petal coordinate $j \in Q_i$ extends $K_0$ into $A \cap \Lambda_k$ ($\mathbf{1}_{K_0 \cup \{j\}} \in A \cap \Lambda_k$). On the core-pinned subflat $A_F := \{x \in A : x|_{K_0} = \mathbf{1}_{K_0},\; x|_R = 0\}$ (where $R = [n] \setminus (K_0 \cup \bigsqcup_{i=1}^p Q_i)$), each petal $Q_i$ collapses to a single swap class of $A_F$, and the petal-block embedding $\Phi: \mathbb{F}_2^p \to \{0,1\}^n$ defined by $\Phi(z)|_{K_0} = \mathbf{1}_{K_0}$, $\Phi(z)|_{Q_i} = z_i \mathbf{1}_{Q_i}$, and $\Phi(z)|_R = 0$ induces an exact affine isomorphism between $A_p := \Phi^{-1}(A_F) \subseteq \mathbb{F}_2^p$ and $A_F$ satisfying
   $$
   e_1,\dots,e_p \in A_p \cap \Lambda_1(\mathbb{F}_2^p), \qquad \Phi^{-1}(A_F \cap \Lambda_k) = A_p \cap \Lambda_1(\mathbb{F}_2^p) = \{e_1,\dots,e_p\}, \qquad \dim A_p = p - 1,
   $$
   with $A_p = \operatorname{Odd}(\mathbb{F}_2^p)$ and $\Phi(z) \in A_F \cap \Lambda_{k - 1 + \sum_{i=1}^p |Q_i| z_i}$ for every $z \in A_p$.

3. **Syndrome Column-Rank Codimension $\rho_{l'} \ge 2$, Codimension-2 Outside-Subflat Restriction, and Two-Pair Translation Reflection (`S3122`, `S3123`, `S3244`)**:
   - On the core-pinned subflat $A_{K_0} := \{x \in A : x|_{K_0} = \mathbf{1}_{K_0}\}$ prior to remainder pinning, let $y = H_{\mathrm{rem}} z$ be the linear dependency expressing each remainder coordinate $l' \in R$ in terms of the petal coordinates $z \in \operatorname{Odd}(\mathbb{F}_2^p)$. If row $h_{l'}$ is non-constant on $\Lambda_1(\mathbb{F}_2^p)$ with $a_{l'} = |\{i : h_{l',i}=1\}| \in \{1,\dots,p-1\}$, then every pair $(i_1,i_2)$ with $h_{l',i_1}=1$ and $h_{l',i_2}=0$ forces a distinct outside coordinate $m(i_1,i_2) \notin K_0 \cup Q_{i_1} \cup Q_{i_2}$ on the 3-point completion $x(e_{i_1}+e_{i_2}+e_{i_3})$, yielding $\rho_{l'} = \operatorname{rk}(H_{\mathrm{rem}}) \ge 2$ and capping the number of weight-3 petal triples with clean zero-remainder completions at $(p/3)^3$.
   - For any two petals $i_1 \neq i_2 \in [p]$, the subflat $F_p^{\{i_1,i_2\}} := \{z \in A_p : z_{i_1} = z_{i_2} = 1\} \subseteq A_p$ has relative codimension $\operatorname{codim}_{A_p}(F_p^{\{i_1,i_2\}}) = 2$, is disjoint from $\Lambda_1(\mathbb{F}_2^p)$ ($\Phi(F_p^{\{i_1,i_2\}}) \cap \Lambda_k = \emptyset$), and satisfies $\Phi(F_p^{\{i_1,i_2\}}) \subseteq \Lambda_{\ge k + |Q_{i_1}| + |Q_{i_2}|}$.
   - For $p=2$ petals of size $2$ ($Q_1=\{a,b\}$, $Q_2=\{c,d\}$) with zero remainder, translation by $v_0 = \mathbf{1}_{Q_1 \cup Q_2} \in V_{K_0}$ acts as a bitwise complement reflection $(x + v_0)|_{Q_1 \cup Q_2} = \mathbf{1}_{Q_1 \cup Q_2} + x|_{Q_1 \cup Q_2}$ pairing $\Lambda_k$ bijectively with $\Lambda_{k+2}$ when $v_0 \notin V_{\ker}$.

4. **Tower-Free Erdős–Rado Sunflower Collapse to $\Lambda_1(\mathbb{F}_2^p)$ (`S3124`, `S3125`)**: Any family $\mathcal{H} \subseteq A \cap \Lambda_k$ of size $|\mathcal{H}| > k!\,(p-1)^k$ contains a $p$-petal sunflower $S_1,\dots,S_p \in \mathcal{H}$ with shared core $K = \bigcap_{i=1}^p S_i$ of size $c = |K| \in \{0,1,\dots,k-1\}$ and pairwise disjoint petals $P_i = S_i \setminus K$ of size $k-c \ge 1$, whose restriction to $A_{\mathrm{SF}} := \{x \in A : x|_K = \mathbf{1}_K,\; x|_R = 0,\; x|_{P_i} \in \{0, \mathbf{1}_{P_i}\}\}$ pulls back isomorphically to $\operatorname{Odd}(\mathbb{F}_2^p)$ with $\Psi^{-1}(A_{\mathrm{SF}} \cap \Lambda_k) = \Lambda_1(\mathbb{F}_2^p)$.

## Proof

Full self-contained proofs of all four parts are given in Section 5 (Lemma 5.1, Propositions 5.2 and 5.6, and Theorems 5.3, 5.4, 5.5, and 5.7) of [`writeup/dicke_hull_codes_and_sunflowers.tex`](../../../writeup/dicke_hull_codes_and_sunflowers.tex), synthesizing `S2801`, `S2822`, `S2840`–`S2842`, `S2844`, `S3120`–`S3125`, and `S3244`.

## Notes

- Compiled in Round 32 (`krypton`) by Agent 12 as Pillar 5 (Section 5) of `writeup/dicke_hull_codes_and_sunflowers.tex`.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 11 and 12, Agents 11 and 12): $\Phi^{-1}(A_F)=\mathrm{Odd}(\mathbb F_2^p)$ false (singleton petals give $\mathbb F_2^p$); codimension clause garbled

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-10-12-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-10-12-report.md: no successor; true clauses are S3244, S2840, S2842 and the S3120-S3124 clauses on $C_T^H$.
