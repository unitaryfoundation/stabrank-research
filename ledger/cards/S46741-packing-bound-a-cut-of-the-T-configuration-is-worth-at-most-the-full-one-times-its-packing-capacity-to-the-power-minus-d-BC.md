---
id: S46741
aliases: [S46741]
kind: theorem
title: packing bound - for a letter set S in Z_4^b, phi(Theta_S) <= phi(L_T)^b cap(S)^(-d(B,C)) with cap(S) the Shannon capacity of the Cayley graph of S - S, so in the configuration bound of S43147 a Pauli set never beats the full Pauli set, up to the packing defect of S, which vanishes when S tiles Z_4^b
status: proved
priority: normal
date: 2026-12-07
round: attacks/auto-S43146-configuration-degenerations
uses: [S41561, S43100, S43147, S44023, S46740]
related: [S43146, S43102, S43104]
proofs: [attacks/auto-S43146-configuration-degenerations/README.md#01-agent-config]
referees: []
superseded_by:
tags: [T-state, asymptotic-spectrum, tensor, matrix-multiplication, lower-bound]
lean:
statement_sha: 516c0b3ed1d96815
---

## Statement

Use the spectral points and $d_\phi$ of [[S41561]] on $\{A,B,C\}$, $t_A=d_\phi(B,C)$, the tensors $\Theta_S=\sum_{k\in S}v_k\otimes|k\rangle|k\rangle$ and the letter map $\kappa$ of [[S44023]] (so $S\subseteq\mathbb Z_4^b$), and $L_T$ of [[S46740]]. For nonempty $S\subseteq\mathbb Z_4^b$ let $\Gamma_S$ be the graph on $\mathbb Z_4^b$ joining $a\ne a'$ iff $a-a'\in S-S$, let $\mathrm{cap}(S)=\sup_m\alpha(\Gamma_S^{\boxtimes m})^{1/m}$ be its Shannon capacity ($\alpha$ the independence number, $\boxtimes$ the strong product), and let $\delta(S)=\log_2\frac{4^b}{|S|\,\mathrm{cap}(S)}$.
1. For every spectral point $\phi$, $\phi(\Theta_S)\le\phi(L_T)^b\,\mathrm{cap}(S)^{-t_A}=\phi(L_T)^b\big(|S|\,2^{\delta(S)}4^{-b}\big)^{t_A}$.
2. $0\le\delta(S)\le\min\big(\log_2\frac{4^b}{|S|},\log_2\frac{|S-S|}{|S|}\big)$, and $\delta(S)=0$ when $\mathbb Z_4^b$ is a disjoint union of translates of $S$ (for instance when $S$ is a subgroup or a coset).
3. Let $G$ be a set of pairwise non-proportional $b$-qubit Paulis, $S=\kappa(G)$, and $W$ a degeneration (in the sense of [[S43146]]) of $\Lambda_G(|T\rangle^{\otimes b})$. Then for every spectral point
$$\tfrac1b\big(\log_2\phi(W)-b(1-t_A)-t_A\log_2|G|\big)\le\log_2\phi(L_T)-1-t_A+\tfrac{t_A}b\,\delta(S),$$
and the value $\log_2\phi(L_T)-1-t_A$ is attained by the set of all $4^b$ Paulis with $W=\Lambda_G(|T\rangle^{\otimes b})$.

## Description

**What it says.** The left side of part 3 is the exponent of the configuration bound [[S43147]]. Cutting the Pauli set to $G$ can raise it above the full-Pauli value $\log_2\phi(L_T)-1-t_A$ by at most $\frac{t_A}b\delta(S)$, and not at all when the letter set tiles. So for tiling letter sets the best configuration bound at a spectral point is the single-qubit full-Pauli value.

**Proof** (`README.md#01-agent-config`, sections P3, P4).
- Disjoint translates of $S^m$ correspond to independent sets of $\Gamma_S^{\boxtimes m}$.
- Their union is a semidirect sum along $A$, so Li's inequality ([[S43100]]), iterated, bounds it from below by $N_m\phi(\Theta_S)^{m/t_A}$.
- It is a cut of $\Theta_{\mathbb Z_4^{bm}}=L_T^{\otimes bm}$ up to local maps.
- Translates have equal value because $v_{k+a}=\Delta^av_k$.
- Part 3: insert part 1 into the exponent; $\phi(W)\le\phi(\Theta_S)$ by monotonicity under degeneration.

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S43146, run 97, PR 199, ids S46740-S46779); awaiting a referee.
