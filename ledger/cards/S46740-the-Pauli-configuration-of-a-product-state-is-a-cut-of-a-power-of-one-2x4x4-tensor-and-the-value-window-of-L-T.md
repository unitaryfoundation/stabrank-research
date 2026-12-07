---
id: S46740
aliases: [S46740]
kind: lemma
title: one small tensor - the Pauli configuration of psi^b is a coordinate cut of L_psi^b for the 2 x 4 x 4 tensor L_psi, L_T is the Z_4 structure tensor cut to {0,1} at A, L_|0> is two copies of E_BC, and every spectral point has max(2^(1+t_A), 2^(t_B), 2^(t_C)) <= phi(L_T) <= min(4, 2^(2 t_A + t_B), 2^(2 t_A + t_C))
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S43146-configuration-degenerations
uses: [S41561, S43100, S44023]
related: [S43146, S43147, S43102, S0001]
proofs: [attacks/auto-S43146-configuration-degenerations/README.md#01-agent-config]
referees: [attacks/auto-S43146-configuration-degenerations/referees.md#02-referee-s46740]
superseded_by:
tags: [T-state, asymptotic-spectrum, tensor, matrix-multiplication]
lean:
statement_sha: 1ec79f56aac531ac
---

## Statement

Use the spectral points, the tensors $E_{ab}$ and the notation $d_\phi$ of [[S41561]], on the parties $\{A,B,C\}$, and the tensors $\Lambda_G\psi$ of [[S43146]]. Write $E_{BC}(m)=\sum_{j=1}^m|j\rangle_B|j\rangle_C$ and $t_A=d_\phi(B,C)$, $t_B=d_\phi(A,C)$, $t_C=d_\phi(A,B)$. For $\psi\in\mathbb C^2$ let $L_\psi=\sum_{\sigma\in\{I,X,Y,Z\}}(\sigma\psi)_A\otimes|\sigma\rangle_B\otimes|\sigma\rangle_C$, a $2\times4\times4$ tensor.
1. Let $G$ be a set of pairwise non-proportional $b$-qubit Paulis $P_g=\lambda_g\sigma_{g,1}\otimes\dots\otimes\sigma_{g,b}$. Then $\Lambda_G(\psi^{\otimes b})=(1\otimes\Pi_B\otimes\Pi_C)L_\psi^{\otimes b}$ after reordering tensor factors. Here $\Pi_C|\sigma_1\dots\sigma_b\rangle=|g\rangle$ if $(\sigma_1,\dots,\sigma_b)=(\sigma_{g,1},\dots,\sigma_{g,b})$ for some $g\in G$ and $0$ otherwise, and $\Pi_B$ is $\Pi_C$ followed by $|g\rangle\mapsto\lambda_g|g\rangle$.
2. $L_T$, with $T=|T\rangle$, is isomorphic under invertible local maps to $\Pi=\sum_{g\in\{0,1\}}\sum_{h\in\mathbb Z_4}|g\rangle_A|h\rangle_B|g+h\rangle_C$, the structure tensor of $\mathbb Z_4$ cut to $\{0,1\}$ at $A$.
3. $L_{|0\rangle}$ is isomorphic to the direct sum of $|0\rangle_A\otimes E_{BC}(2)$ and $|1\rangle_A\otimes E_{BC}(2)$, so $\phi(L_{|0\rangle})=2^{1+t_A}$ for every spectral point $\phi$.
4. Every spectral point $\phi$ satisfies $\max(2^{1+t_A},2^{t_B},2^{t_C})\le\phi(L_T)\le\min(4,2^{2t_A+t_B},2^{2t_A+t_C})$.

## Description

**What it says.** Every Pauli-configuration tensor of a power $\psi^{\otimes b}$ is a cut, at $B$ and $C$, of a tensor power of one $2\times4\times4$ tensor; the proof works the same way for $\bigotimes_jL_{\psi_j}$. For $T$ (as in [[S0001]]) that tensor is a cut of the group tensor of $\mathbb Z_4$, a pencil of two simultaneously diagonalizable $4\times4$ matrices. All distances are at most $1$, since $E_{ab}$ is a restriction of $\langle2\rangle$, so the lower bound in part 4 is just $2^{1+t_A}$; the bounds $4^{t_A}$, $2^{t_B}$ and $2^{t_C}$ are implied. So the questions about CONF ([[S43146]]) become questions about $L_T$ and about the cost of cutting. Part 4 is the window for the value of $L_T$; the lower bound $2^{1+t_A}$ uses Li's inequality ([[S43100]]), since $L_T$ is the semidirect sum of two unit tensors $\langle2\rangle$ along $A$ (the letters $\{0,2\}$ and $\{1,3\}$ of [[S44023]]).

**Proof** (`README.md#01-agent-config`, sections P0, P1, P2).
- Part 1: non-proportional Paulis have distinct letter strings.
- Part 2: the Fourier lemma P0 and the orbit form of [[S44023]].
- Part 3: direct computation.
- Part 4: restrictions of $\Pi$ to $E_{AB}(2)$ and $E_{AC}(2)$; restrictions of $E_{AB}(2)\otimes E_{BC}(4)$ and $E_{AC}(2)\otimes E_{BC}(4)$ to $\Pi$; and Li's inequality.

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S43146, run 97, PR 199, ids S46740-S46779); awaiting a referee.
- 2026-12-07 fresh-context referee `02-referee-S46740`: Correct, no required fixes. It recomputed every part independently: the letters at $b=1$, the slices $I$ and $\mathrm{diag}(1,i,-1,-i)$ against $I$ and the cyclic shift, the $-i$ rescaling, and all six bounds of part 4 with the right distance for each pair; dropping $4^{t_A}$ loses nothing. Optional fixes 1 to 4 applied in the Description. Novelty: routine Fourier computations, and the Li mechanism of [[S43102]]; useful as a normal form. Status refereed.
