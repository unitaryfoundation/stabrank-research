---
id: S46860
aliases: [S46860]
kind: theorem
title: two stabilizer codes are a far sum, and the second stabilizer Renyi moment of a two-cluster sum is at least the cube-root parallel sum (psi_g^(-1/3) + psi_h^(-1/3))^(-3) of the cluster moments up to an error 2^(-rho/2), sharply
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S43108-separated-renyi
uses: [S41400]
related: [S43108, S44140, S44141, S42225]
proofs: [attacks/auto-S43108-separated-renyi/README.md#01-agent-renyi]
referees: [attacks/auto-S43108-separated-renyi/referees.md#02-referee-s46860]
superseded_by:
tags: [stabilizer-renyi, pauli-spectrum, clusters, NORM-BASED]
lean:
statement_sha: c26f8515476e7a08
---

## Statement

Let $\Psi_2$ be as in [[S41400]]: $\Psi_2(f)=2^{-n}\sum_P\langle f|P|f\rangle^4$ over the $4^n$ Hermitian Pauli strings. For stabilizer codes $\mathcal C_A,\mathcal C_B$ with unsigned stabilizer groups $K_A,K_B\subseteq\mathbb F_2^{2n}$, let $\rho$ be the rank of the commutation pairing $K_A\times K_B\to\mathbb F_2$.
1. There is a Clifford $U$ with $U\mathcal C_A=\mathcal C_A'\otimes|0^\rho\rangle$ and $U\mathcal C_B=\mathcal C_B'\otimes|{+}^\rho\rangle$, where $\mathcal C_A',\mathcal C_B'$ are stabilizer codes on $n-\rho$ qubits.
2. Let $f=g\otimes|0^a\rangle+h\otimes|{+}^a\rangle$ be a unit vector with $g,h$ any nonzero vectors on $n_c$ qubits and $a\ge1$. Put $W=\|g\|^2+\|h\|^2$, $\psi_g=\Psi_2(g/\|g\|)$, $\psi_h=\Psi_2(h/\|h\|)$ and $\epsilon=2^{-a/2}$. Then $W\ge(1+\epsilon)^{-1}$ and
$$\Psi_2(f)\ \ge\ (1-2^{-a})\,W^4\,\big(1-\epsilon(\psi_g^{-1/4}+\psi_h^{-1/4})\big)_+^4\,\big(\psi_g^{-1/3}+\psi_h^{-1/3}\big)^{-3}.$$
3. In particular, if $f$ is a unit vector with $f=g+h$, $g\in\mathcal C_A$, $h\in\mathcal C_B$, the bound of part 2 holds with $a=\rho$.
4. (Sharpness.) For fixed nonzero $g,h$ on $n_c$ qubits with $\|g\|^2+\|h\|^2=1$, the vectors $f_a=g\otimes|0^a\rangle+h\otimes|{+}^a\rangle$ satisfy $\Psi_2(f_a/\|f_a\|)\to\|g\|^8\psi_g+\|h\|^8\psi_h$ as $a\to\infty$. The minimum of $w_g^4\psi_g+w_h^4\psi_h$ over $w_g+w_h=1$ is $(\psi_g^{-1/3}+\psi_h^{-1/3})^{-3}$.

## Description

The Renyi analogue of a parallel-sum law. The right combination of cluster moments is the cube-root parallel sum $(\sum_a\psi_a^{-1/3})^{-3}$. Two far product states give $1/8$, the orthogonal degree-3 value of [[S44140]] at $k=2$. Part 1 says that any two clusters, each inside a stabilizer code, are a far sum after one Clifford, whatever their sizes; only the pairing rank of the two codes matters. This feeds the lossless induction [[S46861]] for the degree question [[S43108]].

**Proof** (`01-agent-renyi.md`, Lemma 1.1 and Theorem F).
- Part 1: dual bases of the pairing span a symplectic block $V$, both groups split along $V\oplus V^\perp$, and sign fixes are made with local Paulis.
- Part 2: expand $\langle f|A\otimes B|f\rangle$ and keep only the strings $B\ne I$ in $\{I,Z\}^a\cup\{I,X\}^a$. The cross term has $N_4$-norm at most $\epsilon W$ by Pauli completeness. Then apply Minkowski, and Holder over the two weights.
- Part 4: the remaining strings contribute $O(2^{-a})$.

## Evidence

Proof file above, with a one-qubit check and a check against the rank-2 calibration of [[S41480]].

## History

- 2026-12-07 proved by agent B (claim S43108, run 99, PR 202, ids S46860-S46899); awaiting a referee.
- 2026-12-07 fresh-context referee `02-referee-S46860`: Correct. It re-derived Lemma 1.1 for codes (the signed group splits as a direct product) and every step of Theorem F: matrix elements, the kept strings and the factor $1-2^{-a}$, $N_4(\varepsilon)\le\epsilon W$, Minkowski, Holder, and the sign cases. It also checked part 3 (Clifford invariance and multiplicativity of $\Psi_2$), the limit and minimisation of part 4, and check (ii) ($0.06642\le65/686$). Implicit in part 3: $g,h\ne0$ and $\rho\ge1$ (at $\rho=0$ the bound is trivial); the statement is unaffected. Novelty: part 1 folklore; parts 2 and 4 elementary, literature not checked. Status refereed.
