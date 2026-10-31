---
id: S2382
aliases: [S2382]
kind: theorem
title: Intrinsic n-qubit full-support rank-extent and QUP bound via support codimension
status: refuted
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2380, S2381]
assumes: []
concludes: []
related: [S0040, S1482, S1700, S1702, S1703]
proofs: [attacks/round31-argon/05-qup2-warning-sigma-clustering.md]
referees: []
superseded_by: S4271
tags: [full-support, extent, quadratic-phases, qup2, sinha-lovitz, round31]
statement_sha: a225135bf221ea0d
---

## Statement

For $|v\rangle \in (\mathbb{C}^2)^{\otimes n}$, define the full-support stabilizer coefficient norm
$$\Lambda_{\mathrm{fs}}(|v\rangle) := \min\left\{ \sum_\alpha |\beta_\alpha| : |v\rangle = \sum_\alpha \beta_\alpha |\psi_\alpha\rangle,\ |\psi_\alpha\rangle \in \mathrm{Stab}_n^{\mathrm{fs}} \right\},$$
where $\mathrm{Stab}_n^{\mathrm{fs}}$ is the set of normalized full-support stabilizer states on $n$ qubits ($t(|\psi\rangle) := \log_2 |G_\psi \cap \mathcal{Z}_n| = 0$). If $|v\rangle = \sum_{j=1}^s c_j |\phi_j\rangle$ is a linear combination of $s \ge 1$ normalized stabilizer states on $n$ qubits with support codimensions $t(|\phi_j\rangle) \le t_0$, then for every integer $2 \le r \le s$,
$$\Lambda_{\mathrm{fs}}(|v\rangle)^2 \le 2^{t_0} (2s)^{4r} \frac{4^{\lfloor s/r \rfloor + 1} - 1}{3} \||v\rangle\|_2^2 \le 2^{t_0} 2^{12\sqrt{s\log_2(2s)}} \||v\rangle\|_2^2,$$
and for all $s \ge 1$, $\Lambda_{\mathrm{fs}}(|v\rangle)^2 \le 2^{t_0} \frac{4^s - 1}{3} \||v\rangle\|_2^2$. In particular, for any combination $g(x) = \sum_{j=1}^s c_j i^{a_j(x)}$ of $s$ quadratic phases on $\mathbb{F}_2^n$ ($t_0 = 0$),
$$\|g\|_\infty^2 \le \Lambda_{\mathrm{fs}}(|v\rangle)^2 \le \min\left( \min_{2 \le r \le s} (2s)^{4r} \frac{4^{\lfloor s/r \rfloor + 1} - 1}{3},\ \frac{4^s - 1}{3} \right) \mathbb{E}_x |g(x)|^2.$$

## Description

Provides an elementary, purely $n$-qubit proof of the full-support rank-extent inequality and the Quadratic Uncertainty Principle (Sinha-Lovitz Corollary 5.4), completely bypassing $2n$-qubit Choi states, the bipartite stabilizer normal form of [FCY+04], and the entanglement-entropy step bound of [DJJ+26, Lemma 3.4]. Instead of bipartite entanglement deficit across an $n:n$ cut, the proof tracks the computational support codimension $t(|s\rangle) = \log_2 |G_s \cap \mathcal{Z}_n|$ directly on $n$ qubits:
1. Every $|s\rangle \in \mathrm{Stab}_n$ with $t(|s\rangle) = t$ expands into $2^t$ full-support quadratic phases with coefficient sum $2^{t/2}$ (Lemma A.1(ii)).
2. Under any Pauli projection $Q_g = (I-g)/2$, the new phase-free group $\langle G_s^0, \bar{g} \rangle$ has intersection with $\mathcal{Z}_n$ of size at most $2|G_s^0 \cap \mathcal{Z}_n| \le 2|G_s \cap \mathcal{Z}_n|$, so $t(Q_g |s\rangle / \|Q_g |s\rangle\|) \le t(|s\rangle) + 1$.
3. Every $n$-qubit code $\mathcal{C}$ containing a state $|s\rangle$ has an orthonormal stabilizer basis of Pauli translates $P_y |s\rangle$; since Pauli conjugation acts trivially on $\overline{\mathcal{P}}_n$, $G_{P_y |s\rangle} = G_s$ and $t(P_y |s\rangle) = t(|s\rangle)$ for every basis vector.

## Evidence

Proved in `attacks/round31-argon/05-qup2-warning-sigma-clustering.md` Section 2.1 (Theorem 2.1).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N79.md`, under this card.

## History

- 2026-10-22 created in round 31 by agent 05.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N79.md`): Wrong. Main bounds verified, but the chain "for every $r$" has a false second link: $s=r=4$ gives $5\cdot2^{48}>2^{12\sqrt{12}}\approx2^{41.6}$. Endpoint holds only through a good $r$. |
- 2026-10-31 The link to $2^{12\sqrt{s\log_2(2s)}}$ fails at $r=s=4$ (attacks/round36-referee/referee-N79.md); endpoint and the rest kept in S4271; attacks/round36-referee/Y11-report.md.
