---
id: S43146
aliases: [S43146]
kind: question
title: Q CONF - does the Pauli-configuration tensor of a T power degenerate to a matrix multiplication tensor with few Paulis, 32 log2|G| <= 32Q + 37P
status: stated
priority: high
date: 2026-12-02
round: attacks/auto-S43146-configuration-tensors
uses: [S0001, S41561]
related: [S43102, S43104, S43105, S43147, S43148, S43101]
proofs: []
referees: []
superseded_by:
tags: [T-state, lower-bound, exponent, asymptotic-spectrum, tensor, matrix-multiplication, question, open]
lean:
statement_sha: 930895d1bc396c6e
---

## Statement

For $b\ge1$, a set $G$ of pairwise non-proportional $b$-qubit Pauli operators $P_g$ and $\psi\in(\mathbb C^2)^{\otimes b}$, let $\Lambda_G\psi=\sum_{g\in G}(P_g\psi)_A\otimes|g\rangle_B\otimes|g\rangle_C$, a tensor on the parties $A,B,C$ ([[S41561]]) with $V_A=(\mathbb C^2)^{\otimes b}$ and $V_B=V_C=\mathbb C^G$. A tensor $W$ is a degeneration of $V$ if, for some $e\ge0$ and tensors $W_1,\dots,W_e$, $W+\sum_{j=1}^e\epsilon^jW_j$ is a restriction of $V$ for every $\epsilon\ne0$. Let $M_{P,Q}=(E_{AB}\otimes E_{AC})^{\otimes P}\otimes E_{BC}^{\otimes Q}$ with $E_{ab}$ as in [[S41561]]. Are there integers $P\ge1$, $Q\ge0$ and such a set $G$ of $2P$-qubit Pauli operators with $32\log_2|G|\le32Q+37P$ for which $M_{P,Q}$ is a degeneration of $\Lambda_G(|T\rangle^{\otimes2P})$?

## Description

**Why it matters.** A positive answer gives $c_T\ge\frac{121}{1728}>0.07$, the goal [[S43105]], through [[S43148]]. That reduction uses the configuration bound [[S43147]] and the spectral point [[S43101]], an unchecked import. The tensor $\mathcal L_n$ of [[S43102]] is capped near $0.0656$ ([[S43104]] and the S43105 Description), and S43146 asks for a different tensor of the same kind:
- blocks of $2P$ qubits;
- any Pauli set $G$;
- a matrix multiplication tensor as the degeneration target.

**What the sizes allow.**
- The $B$ flattening of $M_{P,Q}$ forces $|G|\ge2^{P+Q}$.
- If the claimed lower bound $\omega(1,k,1)\ge1+k+\frac1{4k}$ also holds at $k=Q/P>1$ (outside the range of [[S43101]], not imported here), then $|G|\ge2^{P+Q+P^2/(4Q)}$. A positive answer would then need $Q\ge\frac85P$.
- The claimed matching upper bound says only that border rank alone does not forbid the condition asymptotically, from $Q/P\ge1.6$ on (`attacks/auto-S43146-configuration-tensors/README.md#03-matmul-targets`).

**What is not known.** Whether the fixed configuration of the points $P_g|T\rangle^{\otimes2P}$ allows these degenerations. $\Lambda_G\psi$ is the unit tensor $\langle|G|\rangle$ projected at $A$ by that configuration. Its orbit closure is smaller than the set of tensors of border rank $\le|G|$ once the configuration has moduli ($|G|>2^{2P}+1$).

**Small cases.** Koszul flattenings close the small targets tried: two-qubit $\langle2,2,R\rangle$ mixtures and middle layers (`attacks/auto-S43146-configuration-tensors/README.md#02-thresholds-and-koszul`; script `attacks/auto-S43146-configuration-tensors/koszul.py`). At $P=1$, $\underline R\langle2,2,2^Q\rangle\ge3\cdot2^Q$ by Strassen's equations, so $32\log_2|G|\ge32Q+50.7>32Q+37$. The answer is no at $P=1$.

## Evidence

None yet: a question. Notes in `attacks/auto-S43146-configuration-tensors/`.

## History

- 2026-12-02 stated by agent B (round `attacks/auto-S43146-configuration-tensors`), as the realizability question left by the border-rank accounting of notes 02 and 03. Searched before stating: the cards around [[S43102]], [[S43104]] and the `asymptotic-spectrum` tag; none asks for a different tensor of this kind.
