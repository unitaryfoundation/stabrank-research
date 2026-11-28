---
id: S41821
aliases: [S41821]
kind: theorem
title: Ramond zero-mode collapsed crossing and pure-unitary Clifford reduction to a single binary Dicke state
status: refereed
date: 2026-11-28
round: attacks/round66-exponent-push
uses: [S0001, S0004, S41801, S41805, S41806]
related: [S41810, S41822, S41823]
proofs: [attacks/round66-exponent-push/15-khoruzhii-shifted-crossing-and-oai26-explicit-tensors.md, attacks/round66-exponent-push/21-blocked-and-structured-ramond-crossings.md, attacks/round66-exponent-push/23-boosting-ramond-crossing-numerator-and-tetrahedral-T4.md, attacks/round66-exponent-push/verify_line15.py, attacks/round66-exponent-push/verify_line21.py, attacks/round66-exponent-push/verify_line23.py]
referees: [attacks/round66-exponent-push/25-referee-line15-ramond-ternary-dicke-breakthrough.md, attacks/round66-exponent-push/30-referee1-line21-binary-dicke-exponential-rank.md, attacks/round66-exponent-push/32-referee2-line19-records-and-line21-23-binary-dicke.md]
tags: [Dicke, free-fermion, crossing, spectral-point, Clifford, round66]
statement_sha: baa0b1223850339e
---

## Statement

Let $K=2N$ ($N\ge 1$) independent Majorana fermion species act in the Ramond sector with Hermitian zero modes $\psi_0^{(1)},\ldots,\psi_0^{(2N)}$ on $\mathcal H_0 = (\mathbb C^2)^{\otimes N}$ and integer-energy excited modes $c_{r,a}, a_{r,a}$ ($r\ge 1$). Fix $1\le m\le 2N$ and $0\le t\le m-1$.
1. **Exact collapsed crossing and local $Z$-equivalence:** Extracting $[z^{m-1-t}w^t]$ from $(z-w)^{m-1}(Y_I(z)Y_J(w)-(-1)^{m^2}Y_J(w)Y_I(z))$ on $\mathcal H_0$ yields
$$
(-1)^{\binom{m}{2}} 2^m E_{X_+X_-}\!\left(\binom{2N}{m}\right) E_{Y_+Y_-}(2^N) \;=\; \sum_{q=0}^t \tilde c_q^+ (U_{m,q}\circ_C V_{m,q}) \;+\; \sum_{q=0}^{m-1-t} \tilde c_q^- (U_{m,q}^{\mathrm{col}}\circ_{C'} V_{m,q}^{\mathrm{col}}),
$$
where all excited modes $r\ge 1$ collapse into a single species-indicator bitstring $S\subseteq I$ of weight $q=|S|$, and $V_{m,q}$ is locally Clifford-equivalent to $U_{m,q}$ via single-qubit $Z$ gates on the even-indexed Majoranas of $A$ and $C_2$ (hence $P_\triangle(V_{m,q}) = P_\triangle(U_{m,q})$ on every triangle $\triangle$).
2. **Local-Clifford decoupling and pure-unitary reduction to a single binary Dicke state:** There exists an explicit 0-$T$ local Clifford unitary $W_C$ on $C=(C_1,C_2)$ (using $S^\dagger(u_a)$ in controlled-$\psi_0^{(2j)}$ and conjugating by $\overline{P_S}$) that cancels all Jordan–Wigner signs $(-1)^{\mathrm{invs}(S, I\setminus S)+\binom{q}{2}}$ and decouples $\prod_{a\in I}\psi_0^{(a)}$ from $S$. Leaving register $A=|+\rangle^{\otimes 2N}$ unconstrained (and enforcing $|I|=m$ purely by local linear restriction inside the spectral proof), for every linear hash $h : \mathbb F_2^{2N}\to\mathbb F_2^\ell$ of [[S41805]] and every $0\le d\le 2N$, the hashed tripartite witness $|V_h^{(d)}\rangle$ satisfies a **zero-postselection pure-unitary Clifford equivalence**
$$
|V_h^{(d)}\rangle \;=\; U_{\mathrm{Clifford}}\Bigl(|D^K_d\rangle \otimes |0^\ell\rangle \otimes |\mathrm{EPR}\rangle^{\otimes N}\Bigr).
$$
3. **Real-Clifford Neveu–Schwarz analogue:** For every integer $K\ge 1$ (even or odd), the decoupled Neveu–Schwarz $R=0$ collapsed crossing satisfies an analogous pure-unitary **real-Clifford** (no $S$-gates) equivalence to $|D^K_d\rangle \otimes |0^\ell\rangle \otimes |\mathrm{EPR}\rangle^{\otimes K}$.

## Description

Shatters the $\Omega(n^2)$ $T$-count barrier of single-species Khoruzhii free-fermion crossings by lifting to $K=\Theta(n)$ independent fermion species and collapsing all excited modes $r\ge 1$ into a single species-indicator bit $S_a\in\{0,1\}$. In the Ramond sector, the ground register $B=\mathcal H_0$ is completely unconstrained ($0$ $T$-gates); applying the local-Clifford decoupling unitary $W_C$ removes both the Jordan–Wigner signs and Line 15's $u_a S_a = 0$ constraint, while leaving $A=|+\rangle^{\otimes 2N}$ unconstrained turns the entire `S41805`-hashed crossing witness into a **pure-unitary Clifford image of a single binary Dicke state $|D^K_d\rangle$**.

Directly yields the exponential exact stabilizer rank of explicit binary Dicke states and the best non-partial-swap $c_T$ bound in [[S41822]].

## Evidence

Proved across `attacks/round66-exponent-push/15-khoruzhii-shifted-crossing-and-oai26-explicit-tensors.md` (Theorem 3.1), `attacks/round66-exponent-push/21-blocked-and-structured-ramond-crossings.md` (Theorems 1.1 and 2.1), and `attacks/round66-exponent-push/23-boosting-ramond-crossing-numerator-and-tetrahedral-T4.md` (Theorem 5.2), verified by `verify_line15.py`, `verify_line21.py`, and `verify_line23.py`. Independently refereed PASS WITH MINOR FIXES (the $S^\dagger(u_a)$ and $\overline{P_S}$ sign fixes are incorporated directly above, with literal gate-by-gate Clifford simulations matching to $\le 4.4\times 10^{-16}$) in `25-referee-line15-ramond-ternary-dicke-breakthrough.md`, `30-referee1-line21-binary-dicke-exponential-rank.md`, and `32-referee2-line19-records-and-line21-23-binary-dicke.md`.

## History

- 2026-11-28 Adopted double-refereed Ramond collapsed crossing and zero-postselection pure-unitary Clifford decoupling to a single binary Dicke state.
