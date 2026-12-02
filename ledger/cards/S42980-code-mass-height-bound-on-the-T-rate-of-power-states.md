---
id: S42980
aliases: [S42980]
kind: theorem
title: code-mass height bound - the amortised T-rate of (|0>+lambda|1>)^l is at least rho*(lambda), the least rho with 4 rho - sum_v max(log2(1+x_v) + (rho-1) phi, log2 max(1,x_v) + rho phi) >= log2 Den(lambda)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42050-l2-fidelity-heights
uses: [S42047, S42052, S42780, S4550]
related: [S42050, S42049, S42053, S42781, S42782]
proofs: [attacks/auto-S42050-l2-fidelity-heights/README.md#01-rate-bound]
referees: [attacks/auto-S42050-l2-fidelity-heights/referees.md#03-referee-s42980-s42981, attacks/auto-S42050-l2-fidelity-heights/referees.md#04-referee-s42980-s42981]
superseded_by:
tags: [T-state, T-count, lower-bound, norm-based]
lean:
statement_sha: 66fba13f8940b9f9
---

## Statement

Notation of [[S42047]] and [[S42052]]: $\mathbb K=\mathbb Q(\omega)$ with $\omega=e^{i\pi/4}$, $P_\lambda=|0\rangle+\lambda|1\rangle$, $m_l(\lambda)$ and $r(\lambda)=\inf_lm_l(\lambda)/l$, and $\sigma_j:\omega\mapsto\omega^j$. For $\lambda\in\mathbb K\setminus\{0,\pm1,\pm i\}$ write $\lambda=\alpha/\beta$ with $\alpha,\beta\in\mathbb Z[\omega]$ coprime, and put $\mathrm{Den}(\lambda)=|\sigma_1\beta|^2|\sigma_3\beta|^2$, $x_v=|\sigma_v\lambda|^2$ for $v\in\{1,3\}$, and $\varphi=\log_2\frac{4}{2+\sqrt2}$. Let
$$f_\lambda(\rho)=4\rho-\sum_{v\in\{1,3\}}\max\Big(\log_2(1+x_v)+(\rho-1)\varphi,\ \log_2\max(1,x_v)+\rho\varphi\Big).$$
1. For every $l\ge1$ and $m\ge m_l(\lambda)$, $f_\lambda(m/l)\ge\log_2\mathrm{Den}(\lambda)$.
2. $f_\lambda$ is strictly increasing. Hence $r(\lambda)\ge\rho^*(\lambda)$, the least $\rho$ with $f_\lambda(\rho)\ge\log_2\mathrm{Den}(\lambda)$, and $\rho^*(\lambda)\ge\log_2H(\lambda)$ with $H$ the Weil height of [[S42052]].
3. $r(\lambda')=r(\lambda)$ whenever $P_{\lambda'}$ is proportional to $DP_\lambda$ or to $D\overline{P_\lambda}$ for a one-qubit Clifford $D$. Hence $r(\lambda)\ge\max_{\lambda'}\rho^*(\lambda')$ over these 48 images.

## Description

What it says. It is a sharper form of the height bound [[S42052]]. That bound estimates each output amplitude by a sum of at most $2^m$ roots of unity. Here the normal form [[S42780]] writes the output as $(\langle0^k|\otimes I)C|T\rangle^{\otimes m}$ with $C$ a Clifford on exactly $m$ qubits, and two norm estimates replace the sup bound (NORM-BASED):
- the whole projected vector has squared norm at most $2^mF^{m-l}$;
- each amplitude has squared modulus at most $2^mF^m$.

Here $F=\cos^2(\pi/8)$, and both are instances of the code-mass bound [[S4550]]. Both hold under every Galois conjugate. Integrality at every prime of $\mathbb Z[\omega]$ then gives $N(\beta)^l\le|N(c)|$ for the amplitude $c$ at $0^l$.

Examples. $\rho^*(\omega)=0.436$ and $\rho^*(\sqrt2+1)=0.718$, both below the true rate 1. For the values with $m_1=2$ of [[S42053]] the orbit maximum is at most $1.4355$, below their single-copy rate 2.

Meaning. Much larger than the Weil-height bound for small heights. Through the census [[S42981]] it settles [[S42050]] in the negative.

Proof: `attacks/auto-S42050-l2-fidelity-heights/README.md#01-rate-bound`, Theorem 2.1 and Corollary 2.2.

Does not move [[S41800]] or [[S41810]].

## Evidence

`attacks/auto-S42050-l2-fidelity-heights/README.md#01-rate-bound`.

## History

- 2026-12-02 created by agent A (claim PR #90, ids S42980-S43019).
- 2026-12-02 refereed Correct by two independent fresh-context referees (`attacks/auto-S42050-l2-fidelity-heights/referees.md#03-referee-s42980-s42981`, `attacks/auto-S42050-l2-fidelity-heights/referees.md#04-referee-s42980-s42981`). Minor fixes applied in the proof file: Lemma 1.2(2) restricted to real $Q$ (products of $Z$, the only ones used), the global phase absorbed into $c'$, and the 48 images counted with multiplicity.
