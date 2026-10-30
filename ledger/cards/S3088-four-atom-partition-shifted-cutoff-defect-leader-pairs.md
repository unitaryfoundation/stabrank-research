---
id: S3088
title: "Exact Four-Atom Partition of the Shifted-Cutoff Defect Locus on Leader Pairs"
kind: proposition
status: refuted
priority: high
tags: [dicke-state, stabilizer-rank, four-atom-partition, leader-pair, defect-locus]
uses: [S0001, S0041, S0164, S2342, S2343, S2401, S2402, S2681, S2682, S2683, S3082, S3921, S3922, S3750, S3923]
related: [S0023, S0351, S0622]
proofs: [attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md]
created: 2026-10-22
history:
  - {date: 2026-10-22, author: round31-argon-40, summary: "Prove the exact four-atom partition of A_12 cap E_{e_cut+2} into weight-pure atoms, pure 2-cell collapsed atoms, 3-cell branch atoms, and >=4-overlap cells."}
superseded_by: S3927
statement_sha: 2ad4e7db82fa98f7
---

## Statement

Let $\{l_1, l_2\} \subset L$ be any overlapping leader pair at common depth $e_1 = e_2 \ge e_{\mathrm{cut}} + 2$ with $e_{\mathrm{diff}}(l_1, l_2) \ge e_{\mathrm{cut}} + 2$, and normalize $u_1 \equiv u_2 \equiv 1 \pmod{\varpi^2}$ (`S2343`). When $\Phi_{l_1, l_2}(x) = \tau_{l_2}(x)\overline{\tau_{l_1}(x)}$ is non-constant on $A_{12} := A_{l_1} \cap A_{l_2}$, it partitions $A_{12}$ into four affine atoms $Q_{12}(\zeta) := \{x \in A_{12} : \Phi_{l_1, l_2}(x) = \zeta\}$ for $\zeta \in \{+1, -1, +i, -i\}$ (either two codimension-1 hyperplanes when $\Phi_{l_1, l_2}$ takes values in $\{\pm 1\}$ or $\{\pm i\}$, or four codimension-2 flats connected by the carry bit $q_1(x) q_2(x)$ when isotropic and non-isotropic directions coexist). Each atom $Q_{12}(\zeta)$ is classified in the shifted-cutoff decomposition at cutoff $e_{\mathrm{cut}}$ as follows:

1. **Atom $Q_{12}(+1)$ ($b = 2$):** Since $v_\varpi(c_{l_1} + c_{l_2}) = -(e_1 - 1)$, every point $x \in Q_{12}(+1) \setminus \Lambda_k$ must be covered by at least a third piece $l_3 \in L \setminus \{l_1, l_2\}$ (so $Q_{12}(+1) \cap \Omega_{\{l_1, l_2\}}^\circ \subset \Lambda_k$ is strictly weight-pure on the pure 2-cell core). Any 3-cell $T = \{l_1, l_2, l_3\}$ active on $Q_{12}(+1) \setminus \Lambda_k$ has $\delta = 1$ ($e_3 = e_1 - 1$) and requires $s_{12} = 0$ (`S2682`).
2. **Atom $Q_{12}(+i)$ ($b = 3$) and Atom $Q_{12}(-i)$ ($b = 4$):** Since $v_\varpi(c_{l_1} \pm i c_{l_2}) = -(e_1 - 1)$, both $Q_{12}(+i) \cap \Omega_{\{l_1, l_2\}}^\circ$ and $Q_{12}(-i) \cap \Omega_{\{l_1, l_2\}}^\circ$ are contained in $\Lambda_k$. Any 3-cell $T = \{l_1, l_2, l_3\}$ active on $Q_{12}(\pm i) \setminus \Lambda_k$ has $\delta = 1$ ($e_3 = e_1 - 1$) and $s_{12} \ge 1$ (`S2683`), is phase-locked by Theorem `S3081`, and by Theorem `S3082` cannot meet both $Q_{12}(+i) \setminus \Lambda_k$ and $Q_{12}(-i) \setminus \Lambda_k$ unless $c_{l_1} - c_{l_2} \in \varpi^{-(e_{\mathrm{cut}}+1)} R$ (which forces $e_{\mathrm{diff}}(l_1, l_2) \le e_{\mathrm{cut}} + 1$, contradicting $\{l_1, l_2\} \subset \mathcal{E}_{e_{\mathrm{cut}}+2}$!). Thus for **every** pair $\{l_1, l_2\}$ contributing to $\mathcal{E}_{e_{\mathrm{cut}}+2}$, any $\delta = 1$ third piece $l_3$ is **strictly confined to a single atom** $Q_{12}(+i)$ or $Q_{12}(-i)$.
3. **Atom $Q_{12}(-1)$ ($b = 1$):** Here $v_\varpi(c_{l_1} - c_{l_2}) = -e_{\mathrm{diff}}(l_1, l_2)$ with $\delta = e_1 - e_{\mathrm{diff}}(l_1, l_2) \ge 2$:
   - If $e_{\mathrm{diff}}(l_1, l_2) \le e_{\mathrm{cut}} + 1$, then $Q_{12}(-1)$ has already collapsed out of $\mathcal{E}_{e_{\mathrm{cut}}+2}$ on its pure 2-cell core;
   - If $e_{\mathrm{diff}}(l_1, l_2) \ge e_{\mathrm{cut}} + 3$ and $Q_{12}(-1) \cap \Omega_{\{l_1, l_2\}}^\circ \setminus \Lambda_k \ne \varnothing$, then $l_1, l_2$ are 2-cell locked in the same component $\mathcal{K} \in \operatorname{Comp}(G_{\ge e_{\mathrm{cut}}+2})$ (`S2643`), so the component shift eliminates $Q_{12}(-1) \cap \Omega_{\{l_1, l_2\}}^\circ$ identically;
   - If $Q_{12}(-1) \setminus \Lambda_k$ is covered by a 3-cell $T = \{l_1, l_2, l_3\}$ with $e_3 = e_{\mathrm{diff}}(l_1, l_2) \ge e_{\mathrm{cut}} + 3$, then $T$ is locked on branch $b = 1$ by Theorem `S3081` and collapsed by Theorems `S3085`–`S3087`.

## Proof Sketch

Combine the Four-Branch Decomposition (`S2401`, `S2402`) with Theorems `S3081` and `S3082` at $e_{\mathrm{sh}} = e_{\mathrm{cut}}$. In particular, if $\{l_1, l_2\}$ is an active defect pair in $\mathcal{E}_{e_{\mathrm{cut}}+2}$, then $e_{\mathrm{diff}}(l_1, l_2) = -v_\varpi(c_{l_1} - c_{l_2}) \ge e_{\mathrm{cut}} + 2 > e_{\mathrm{cut}} + 1$, so the dual-branch condition $c_{l_1} - c_{l_2} \in \varpi^{-(e_{\mathrm{cut}}+1)} R$ of Theorem `S3082`(3) is impossible! Hence every $\delta = 1$ 3-cell on a defect pair in $\mathcal{E}_{e_{\mathrm{cut}}+2}$ is strictly confined to at most one of the two atoms $Q_{12}(+i)$ or $Q_{12}(-i)$.

## Verification

Full proof in `attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md` (Proposition S3088).

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R15.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R15.md`): Wrong. Clause 1: $v_\varpi(c_{l_1}+c_{l_2})=-(e_1-2)$, and 3-cells on $Q_{12}(+1)$ have $\delta=2$ (S2403, route 9.1(2)); explicit example below. Atoms are quadrics, not flats. |
- 2026-10-30 attacks/round35-repair/W2-H-report.md: Wrong; $\zeta=+1$ has gap 2 and atoms are not flats; S3927 extends the pointwise classification to boundary shells, rest of route 9.1 already carded.
