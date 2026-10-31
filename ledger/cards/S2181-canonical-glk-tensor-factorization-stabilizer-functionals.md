---
id: S2181
aliases: [S2181]
kind: theorem
title: Canonical GL_k(F_2) Tensor Factorization of Stabilizer Functionals and Factored-Contraction Descent
status: refuted
priority: high
date: 2026-10-14
round: attacks/round30-structure
uses: [S0144, S1320, S1680, S1681, S1684]
related: [S1322, S1546, S2180, S2182, S2183]
proofs: [attacks/round30-structure/26-general-lossless-lifts.md]
referees: [attacks/round30-structure/31-referee26-off-support-lifts.md]
superseded_by: S4193
tags: [lossless-lift, ancilla-contraction, functional-classification, subspace-quotient, tensor-factorization, round30]
statement_sha: 62c2b935a5fa777c
---

## Statement

Let $\varphi \in \mu_4^{2^k}$ be a full-support $k$-ancilla stabilizer state (`S1681`).

1. **Canonical $\mathrm{GL}_k(\mathbb{F}_2)$ tensor factorization into 1-ancilla and 2-ancilla blocks.** Write $\varphi(y) = \lambda i^{\ell(y)}(-1)^{q(y)}$ (`S0144`) where $\lambda \in \mu_4$, $\ell : \mathbb{F}_2^k \to \mathbb{F}_2$ is linear (viewed with values in $\{0,1\}$), and $q : \mathbb{F}_2^k \to \mathbb{F}_2$ is quadratic with $\mathbb{F}_2$-polarization $\Omega(u,v) = q(u+v) + q(u) + q(v) \pmod 2$. There exists an invertible linear map $A \in \mathrm{GL}_k(\mathbb{F}_2)$ (a CNOT-only circuit on the $k$ ancillas, which permutes $\{0,1\}^{2^{n+k}}$ and preserves stabilizer rank and lifts in $V$) such that
   $$\varphi \circ A \;=\; \lambda \cdot \varphi_{\mathrm{core}} \otimes \varphi_{\mathrm{CZ}}^{\otimes r} \otimes (1,-1)^{\otimes \epsilon} \otimes (1,1)^{\otimes s},$$
   where $\varphi_{\mathrm{CZ}} = (1,1,1,-1)$, $\epsilon \in \{0,1\}$, $r,s \ge 0$, and $\varphi_{\mathrm{core}}$ is an irreducible $\ell$-core of size $k_0 \in \{0,1,2\}$:
   - $k_0 = 0$: $\varphi_{\mathrm{core}} = 1$ (when $\ell = 0$);
   - $k_0 = 1$: $\varphi_{\mathrm{core}} = (1, \pm i)$ (when $\ell \ne 0$ and $\mathrm{rad}(\Omega) \not\subseteq \ker(\ell)$);
   - $k_0 = 2$: $\varphi_{\mathrm{core}} = (1,1,i,-i)$ (when $\ell \ne 0$ and $\mathrm{rad}(\Omega) \subseteq \ker(\ell)$).
   In particular, at $k=2$ the partitions $k_0 + 2r + \epsilon + s = 2$ recover the exact $6$ $\mathrm{AGL}_2(\mathbb{F}_2) \times \mu_4$ classes of `S1681`, and **for every odd $k \ge 1$** (in particular $k = 3$), $\varphi \circ A = \varphi_{k-1} \otimes \varphi_1$ splits off at least one 1-ancilla tensor factor $\varphi_1 \in \{(1,1), (1,-1), (1,\pm i)\}$.
2. **General factored-contraction descent (extending `S1684`(1) to arbitrary factored $\varphi$).** Suppose $\varphi = \varphi_j \otimes \varphi_{k-j} \in \mu_4^{2^j} \otimes \mu_4^{2^{k-j}}$ ($1 \le j < k$) and $\tilde{t} \in \{0,1\}^{2^{n+k}}$ is a $k$-ancilla $0/1$ lift of $c \in \mathbb{Z}[i]^{2^n}$ through $\varphi$. Then the partial contraction $t^{(j)}(x, u) := \sum_{w \in \mathbb{F}_2^{k-j}} \varphi_{k-j}(w)\tilde{t}(x, u, w)$ on $\mathbb{F}_2^n \times \mathbb{F}_2^j$ satisfies:
   - $t^{(j)} \in D_{\varphi_{k-j}}^{2^{n+j}}$, $\Phi_{\varphi_j} t^{(j)} = c$, and $\chi(c) \le \chi(t^{(j)}) \le \chi(\tilde{t})$;
   - if $\tilde{t}$ is a lift of $c$ in $V$ (`S1680`) with Walsh slices $\{b_z\}_{z \in \mathbb{F}_2^k}$, then $t^{(j)}$ is a lift of $c$ in $V$ through $\varphi_j$ whose $2^j$ Walsh slices are the subspace restriction $\{2^{k-j} b_{(u,0)}\}_{u \in \mathbb{F}_2^j}$;
   - dually, viewing $\tilde{t}$ on $\mathbb{F}_2^{n+j} \times \mathbb{F}_2^{k-j}$, $\tilde{t}$ is a $(k-j)$-ancilla $0/1$ lift of $t^{(j)}$ through $\varphi_{k-j}$.

## Description

(1) If $\ell = 0$, $\varphi/\lambda = (-1)^q$ is a quadratic sign over $\mathbb{F}_2$; by Dickson's classification of quadratic forms over $\mathbb{F}_2$ (noting $y_1^2 + y_1 y_2 + y_2^2 = (y_1+y_2)y_1 + y_2^2$), $q$ is $\mathrm{GL}_k(\mathbb{F}_2)$-equivalent to $\sum_{m=1}^r y_{2m-1}y_{2m} + \epsilon y_{2r+1}$ ($\epsilon \in \{0,1\}$), giving $\varphi_{\mathrm{CZ}}^{\otimes r} \otimes (1,-1)^{\otimes \epsilon} \otimes (1,1)^{\otimes s}$. If $\ell \ne 0$, set $H := \ker(\ell)$ ($\dim H = k-1$). If $\mathrm{rad}(\Omega) \not\subseteq H$, choose $e_1 \in \mathrm{rad}(\Omega) \setminus H$; then $\mathbb{F}_2^k = \langle e_1 \rangle \oplus H$ is $\Omega$-orthogonal and $\varphi/\lambda$ splits as $(1, i(-1)^{q(e_1)}) \otimes (-1)^{q|_H}$, reducing to the $\ell=0$ case on $H$. If $\mathrm{rad}(\Omega) \subseteq H$, then $\dim(\mathrm{rad}(\Omega|_H)) = \dim(\mathrm{rad}(\Omega)) + 1$, so there exists $e_1 \in \mathrm{rad}(\Omega|_H) \setminus \mathrm{rad}(\Omega)$ and $e_2 \in \mathbb{F}_2^k \setminus H$ with $\Omega(e_1,e_2) = 1$. Putting $P := \langle e_1, e_2 \rangle$, $\Omega|_P$ is non-degenerate and $P^{\perp_\Omega} \subseteq e_1^{\perp_\Omega} = H = \ker(\ell)$, so $\mathbb{F}_2^k = P \oplus P^{\perp_\Omega}$ splits $\varphi/\lambda$ into a 2-ancilla factor on $P$ (equivalent to $(1,1,i,-i)$ or $(1,-1)\otimes(1,\pm i)$ by `S1681`) tensored with $(-1)^{q|_{P^{\perp_\Omega}}}$ on $P^{\perp_\Omega} \subseteq \ker(\ell)$, to which the $\ell=0$ case applies. Since $k_0 \in \{0,1,2\}$ and $2r$ is even, $k = k_0 + 2r + \epsilon + s$ odd forces $k_0 = 1$ or $\epsilon + s \ge 1$, yielding a 1-ancilla factor.

(2) Since $\Phi_\varphi = \Phi_{\varphi_j} \circ \Phi_{\varphi_{k-j}}$, `S1320`(1) gives $\chi(c) \le \chi(t^{(j)}) \le \chi(\tilde{t})$. For a lift in $V$, the Walsh transform on $\mathbb{F}_2^j$ of $\varphi_j(u) t^{(j)}(x,u) = \sum_{w \in \mathbb{F}_2^{k-j}} \varphi_j(u)\varphi_{k-j}(w)\tilde{t}(x,u,w)$ at frequency $u^* \in \mathbb{F}_2^j$ equals $2^{-j}\sum_{u,w} (-1)^{u^*\cdot u + 0\cdot w}\varphi(u,w)\tilde{t}(x,u,w) = 2^{k-j} b_{(u^*,0)}(x) \in V$. $\square$

## Evidence

Proved in `attacks/round30-structure/26-general-lossless-lifts.md` (Theorem 2.1, Corollary 2.2) and verified on all 2048 full-support $k=3$ states by `scripts/r30_26_check.py`.

**Referee Note (`31-referee26-off-support-lifts.md`):** The $k_0 = 2$ core $\varphi_{\mathrm{core}}(y_1,y_2) = (1,1,i,-i) = i^{y_1}(-1)^{y_1 y_2}$ factors further under the CNOT $(y_1,y_2) \mapsto (y_1 \oplus y_2, y_2) \in \mathrm{GL}_2(\mathbb{F}_2)$ into $(1,i) \otimes (1,-i)$. Thus every full-support stabilizer functional with $\ell \ne 0$ (as well as every functional for odd $k$) splits off a 1-ancilla tensor factor under $\mathrm{GL}_k(\mathbb{F}_2)$, and $(Z^{c_1}\otimes Z^{c_2})\varphi_{\mathrm{CZ}}$ are the only indecomposable 2-ancilla blocks.

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N41.md`, under this card.

## History

- 2026-10-14 created in round 30 by Agent 5 (Route 26).
- 2026-10-14 refereed with CNOT factorization sharpening by round 30 route 31 (attacks/round30-structure/31-referee26-off-support-lifts.md Section 1.3). Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N41.md`): Wrong. $\varphi=(1,-1,-1,-1)$ is fixed by $\mathrm{GL}_2(\mathbb F_2)$ and is not in the list: the elliptic reduction is false. The odd-$k$ split and clause 2 stand, the latter with a corrected factor. |
- 2026-10-30 Referee N41: $(1,-1,-1,-1)$ is fixed by $\mathrm{GL}_2$ and is not in the list; the factor $2^{k-j}$ is wrong. S4193 uses $\mathrm{AGL}_k\times\mu_4$. attacks/round36-referee/Y3-report.md.
