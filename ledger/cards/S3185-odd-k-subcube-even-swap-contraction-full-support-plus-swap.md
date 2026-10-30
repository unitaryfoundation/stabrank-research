---
id: S3185
aliases: [S3185]
kind: theorem
title: Odd-k subcube even-swap contraction on full-support plus swap-containing pieces
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S2422, S2620, S2720, S2761, S2763, S2764, S2882, S3180, S3181, S3183]
assumes: []
concludes: []
related: [S0023, S0045, S2149]
proofs: [attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#sec-6]
referees: []
tags: [dicke, round31, subcube-self-reduction, even-swap-contraction, odd-k, directional-derivative]
superseded_by: S4001
statement_sha: b8e37b1d0e2f4fd6
---

## Statement

Let $k \ge 3$ be an **odd** integer ($k \in \{3, 5, 7, \dots\}$), so that $k + 1$ is even. Let $\mathcal{Q} = \mathbb{F}_2^{C_0} \times \{0\} \cong \mathbb{F}_2^{s_0}$ be an active coordinate subcube on which a stabilized subset $H \subseteq [M]$ has been decomposed into $H = F_{\mathrm{full}}(\mathcal{Q}) \sqcup F_{\mathrm{prop}}^H(\mathcal{Q})$ with all pieces $l \in H$ containing the origin $0 \in \mathcal{Q}$.

Suppose there is a piece $l' \in F_{\mathrm{prop}}^H(\mathcal{Q})$ (or a subset $L_{\mathrm{code}} \subseteq F_{\mathrm{prop}}^H(\mathcal{Q})$ of $\ell = |L_{\mathrm{code}}|$ proper subflats) sharing a non-zero column class $C \subseteq C_0$ of size $s = |C|$ such that $\mathrm{Even}(C) \subseteq \mathrm{dir}(W_l)$ for all $l \in L_{\mathrm{code}}$.

1. **Simultaneous Even-Swap Support Invariance:** Because every full-support piece $l \in F_{\mathrm{full}}(\mathcal{Q})$ has $W_l = \mathcal{Q}$, we have $\mathrm{Even}(C) \subseteq \mathbb{F}_2^{C_0} = \mathrm{dir}(W_l)$ for *all* $l \in F_{\mathrm{full}}(\mathcal{Q}) \cup L_{\mathrm{code}}$.
2. **Odd-$k$ $(k+1)$-Qubit Even-Swap Dicke Contraction on $\mathcal{Q}$:**
   - **Single-piece threshold ($s \ge k + 1$, e.g., $s \ge 4$ for $k = 3$):** Fix any $(k+1)$-element subset $J \subseteq C$ and set $g = \mathbf{1}_J \in \mathrm{Even}(C)$ (which has even weight $|J| = k + 1$). Applying the $(k+1)$-qubit projector $\langle 0_J |$ on $J$ and leaving all coordinates in $[n] \setminus J$ untouched yields
     $$
     \langle 0_J | D^n_k = D^{n-(k+1)}_k, \qquad \langle 0_J | X^g | D^n_k \rangle = | 0_{[n] \setminus J} \rangle,
     $$
     and hence the even-swap difference operator $\mathcal{K}_{J, g} := \langle 0_J | (I - X^g)$ satisfies
     $$
     \mathcal{K}_{J, g} | D^n_k \rangle = | D^{n-(k+1)}_k \rangle - | 0_{n-(k+1)} \rangle.
     $$
     For the single piece $l'$ (taking $\ell = 1$), the global sign-flip choice $\varepsilon = -\sigma_{l'}(g) \in \{\pm 1\}$ on $\langle 0_J | (I + \varepsilon X^g)$ annihilates $|\psi_{l'}\rangle$ completely when $\sigma_{l'}(g) \in \{\pm 1\}$ is constant on $W_{l'} \cap \{x_J = 0\}$, or reduces $|\psi_{l'}\rangle$ to a codimension-$1$ hyperplane subflat inside $W_{l'} \cap \{x_J = 0\}$ when $\Delta_g q_{l'}(x) \not\equiv 0$.
   - **Multi-piece code threshold ($s \ge \ell + k + 2$):** If $\ell = |L_{\mathrm{code}}| \ge 1$ pieces in $L_{\mathrm{code}}$ share the non-zero swap class $C$ with $s \ge \ell + k + 2$, then over $g \in \mathrm{Even}(C)$ the affine-linear phase differences $(\Delta_g q_l)|_{x_C = 0}$ ($l \in L_{\mathrm{code}}$) have joint kernel coding dimension at least $s - 1 - \ell \ge k + 1$. By the binary code minimum-distance guarantee (`S2764`) or by choosing $J \subseteq C$ of size $k + 1$ together with a cascading sequence of $\ell$ commuting swap projections (`S3183`), all $\ell$ pieces in $L_{\mathrm{code}}$ are simultaneously annihilated or reduced while preserving the active Dicke target on $C_0 \setminus J$.
3. **Rank / Overlap Degree Conservation on $F_{\mathrm{full}}(\mathcal{Q})$:** For every full-support piece $l \in F_{\mathrm{full}}(\mathcal{Q})$, applying $(I + \varepsilon X^g)$ multiplies the component on $W_l = \mathcal{Q}$ by $1 + \varepsilon (-1)^{\Delta_g q_l(x)}$, where $\Delta_g q_l(x) = g^T Q_l x + c_{l,g}$ is an **affine-linear** form on $\mathcal{Q}$. Consequently, on $F_{\mathrm{full}}(\mathcal{Q})$, the operator either annihilates a piece or restricts its support on $\mathcal{Q} \cap \{x_J = 0\} \cong \mathbb{F}_2^{s_0 - (k+1)}$ to a proper hyperplane subflat $\widetilde{W}_l$ of codimension $1$ inside $\mathbb{F}_2^{s_0 - (k+1)}$, without increasing the total stabilizer rank $M$ or the relative-phase degree bound $3(|T|-1)$ of `S2620`.

## Proof Sketch

Full proof in `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md` (`#sec-6`, Theorem 6.1). Because $k$ is odd, $k + 1$ is even, so $g = \mathbf{1}_J$ has even weight $k + 1$ and belongs to $\mathrm{Even}(C) \subseteq \mathrm{dir}(W_l)$ for every $l \in F_{\mathrm{full}}(\mathcal{Q}) \cup L_{\mathrm{code}}$. On $D^n_k$, $\langle 0_J | D^n_k = D^{n-(k+1)}_k$, whereas $\langle 0_J | X^g | D^n_k \rangle = \langle \mathbf{1}_J | D^n_k \rangle = 0$ because every computational basis word in $D^n_k$ has Hamming weight $k < k + 1 = |J|$. (If one instead projects onto weight $k$ via `S2763`, $\langle 0_J | X^g$ produces $|0_{n-(k+1)}\rangle$ up to a singleton rank-1 shift.) On each $l \in F_{\mathrm{full}}(\mathcal{Q}) \cup L_{\mathrm{code}}$, $X^g$ preserves $W_l$ and multiplies amplitudes by $(-1)^{\Delta_g q_l(x)}$ where $\Delta_g q_l(x)$ is affine-linear on $W_l$, so $1 + \varepsilon(-1)^{\Delta_g q_l(x)}$ restricts support to the affine hyperplane $\{\Delta_g q_l(x) \equiv (1-\varepsilon)/2 \pmod 2\}$.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R19.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R19.md`): Wrong. $\langle 0_J \vert X^{\mathbf{1}_J} \vert D^n_k\rangle = 0$, not $\vert 0\rangle$, since $\vert J\vert = k+1$. Clause 3 dichotomy fails ($\tau_l \equiv 1$, $\varepsilon = 1$ stays full support). Route
- 2026-10-30 attacks/round35-repair/W2-K-report.md: carded route Thm 6.1, a different text; $\langle 0_J|X^g|D\rangle = 0$, not $|0\rangle$, and the clause 3 dichotomy is false; successors S4000-S4003.
