---
id: S41162
aliases: [S41162]
kind: theorem
title: Projected Fidelity-Extent-SDP duality, exponential separation between projected SDP (FID) and full SDP (EXT) at dim V = 1, and qubit reduction for EXT, FID_fs, and FID_lin
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2300, S2301, S2305, S40642, S41160, S42129]
assumes: []
concludes: []
related: [S39565, S40648, S40888, S41001]
proofs: [attacks/round62-dicke-beyond-32-25/20-pauli-energy-and-elementary-tau-sharpening.md, attacks/round62-dicke-beyond-32-25/23-referee-20.md]
referees: [attacks/round62-dicke-beyond-32-25/23-referee-20.md]
superseded_by:
tags: [duality, sdp, minimax, fidelity, extent, barrier, qubit-reduction, NORM-BASED, round62]
lean:
statement_sha: 058c9e31ef7312bf
---

## Statement

For any finite set $\mathcal D\subset(\mathbb C^2)^{\otimes n}$ of unit vectors and any nonzero subspace $V\subseteq\mathrm{span}(\mathcal D)$, define $F_{\mathcal D}(V):=\min_{f\in V,\,\|f\|=1}\max_{\psi\in\mathcal D}|\langle\psi|f\rangle|^2$, $\xi_{\mathcal D}^{\mathrm{proj}}(V):=\max_{v\in V,\,\|v\|=1}\min\{(\sum_{\psi\in\mathcal D}|\beta_\psi|)^2:P_V(\sum_{\psi\in\mathcal D}\beta_\psi|\psi\rangle)=|v\rangle\}$, and $\tau_{\mathrm{sdp}}^{\mathcal D,\mathrm{proj}}(V):=\min\{\sum_{\psi\in\mathcal D}y_\psi:y_\psi\ge0,\ P_V(\sum_{\psi\in\mathcal D}y_\psi|\psi\rangle\langle\psi|)P_V\succeq P_V\}$. Then:

1. *(Exact Projected Fidelity--Extent--SDP Equivalence):*
   $$\frac1{F_{\mathcal D}(V)}\ \le\ \xi_{\mathcal D}^{\mathrm{proj}}(V)\ \le\ \tau_{\mathrm{sdp}}^{\mathcal D,\mathrm{proj}}(V)\ \le\ \frac{\dim V}{F_{\mathcal D}(V)},$$
   with dual $\tau_{\mathrm{sdp}}^{\mathcal D,\mathrm{proj}}(V)=\max\{\mathrm{Tr}(P_VY):Y\succeq0,\ P_VYP_V=Y,\ \langle\psi|Y|\psi\rangle\le1\ \forall\psi\in\mathcal D\}$. Whenever $\mathcal D\subseteq V$, $\xi_{\mathcal D}^{\mathrm{proj}}(V)=\xi_{\mathcal D}(V)$ and $\tau_{\mathrm{sdp}}^{\mathcal D,\mathrm{proj}}(V)=\tau_{\mathrm{sdp}}^{\mathcal D}(V)$.
2. *(Exponential separation between projected SDP / FID and full SDP / EXT at $\dim V=1$):* For every $n\ge1$, $V_n:=\mathbb C|v_n\rangle$ with $|v_n\rangle:=(|+^n\rangle+e^{-in\pi/8}|T\rangle^{\otimes n})/\||+^n\rangle+e^{-in\pi/8}|T\rangle^{\otimes n}\|$ satisfies
   $$F_{\mathrm{fs}}(V_n)=F_S(V_n)\ge\frac{1+\cos^n(\pi/8)}2>\frac12,\qquad \tau_{\mathrm{sdp}}^{\mathrm{fs},\mathrm{proj}}(V_n)=\tau_{\mathrm{sdp}}^{\mathrm{stab},\mathrm{proj}}(V_n)<2,$$
   whereas the full SDP ([[S40642]]) and stabilizer extent satisfy
   $$\tau_{\mathrm{sdp}}^{\mathrm{fs}}(V_n)\ \ge\ \tau_{\mathrm{sdp}}^{\mathrm{stab}}(V_n)\ =\ \xi(|v_n\rangle)\ \ge\ \frac{\big((4-2\sqrt2)^{n/2}-1\big)^2}4.$$
3. *(Qubit reductions for $\mathcal S_{\mathrm{opt}}$, $F_{\mathrm{fs}}^{\min}$, and $F_{\mathrm{lin}}^{\min}$):* With $m(s):=\lfloor 2(s-1)\log_2(2s)\rfloor$ and $m(s,\varepsilon):=\lfloor(s-1)\log_2(4s^2/\varepsilon)\rfloor$ ($s\ge2$, $\varepsilon\in(0,1]$), letting $\mathcal S_{\mathrm{opt}}(s,m)$, $F_{\mathrm{fs}}^{\min}(s,m)$, $F_{\mathrm{lin}}^{\min}(s,m)$ denote the $m$-qubit extrema over $s$-state/$s$-phase spans (and $\mathcal S_{\mathrm{opt}}(s)$, $F_{\mathrm{fs}}^{\min}(s)$, $F_{\mathrm{lin}}^{\min}(s)$ their $n$-free extrema):
   - (a) $\mathcal S_{\mathrm{opt}}(s)\le 2s\cdot\mathcal S_{\mathrm{opt}}(s,m(s))$;
   - (b) $F_{\mathrm{fs}}^{\min}(s,m(s,\varepsilon))\ge\varepsilon\implies F_{\mathrm{fs}}^{\min}(s)\ge\frac\varepsilon{4s^2}$, and $F_{\mathrm{lin}}^{\min}(s,m(s,\varepsilon))\ge\varepsilon\implies F_{\mathrm{lin}}^{\min}(s)\ge\frac\varepsilon{4s^2}$.

## Description

NORM-BASED. Clarifies the exact duality geometry separating fidelity conjectures ([[S40648]], [[S40888]]) from extent conjectures ([[S39565]]):
- Clause (1) proves via von Neumann minimax on density matrices supported on $V$ (each having an eigenvector of weight $\ge1/\dim V$) that worst-case subspace fidelity $F_{\mathcal D}(V)$ is equivalent within $\dim V$ to the projected SDP $\tau_{\mathrm{sdp}}^{\mathcal D,\mathrm{proj}}(V)$ (whose dual restricts $Y$ to $V$) and projected extent $\xi_{\mathcal D}^{\mathrm{proj}}(V)$.
- Clause (2) proves that dropping $P_VYP_V=Y$ (allowing off-diagonal $V$-vs-$V^\perp$ blocks in the full SDP [[S40642]] of true extent) creates an exponential gap already at $\dim V=1$ for $\mathcal D=\mathrm{Stab}_n$ and $\mathcal P_{\mathrm{fs}}$, explaining why black-box subspace minimax cannot upgrade [[S40648]] to [[S39565]].
- Clause (3) bypasses minimax entirely via [[S41160]](1) (for $\mathcal S_{\mathrm{opt}}$) and adaptive-threshold [[S2300]](2) code merging at $\eta=\sqrt\varepsilon/(2s)$ (for $F_{\mathrm{fs}}^{\min}$ and $F_{\mathrm{lin}}^{\min}$), reducing [[S39565]] to $O(s\log s)$ qubits and [[S40648]]/[[S40888]] (at $\varepsilon=2^{-Cs^\gamma}$) to $O(s^{1+\gamma})$ qubits.

## Evidence

- `attacks/round62-dicke-beyond-32-25/20-pauli-energy-and-elementary-tau-sharpening.md`, Section 1.3 (Theorem 3).

## History

- 2026-11-25 created in round 62 by line 20.
- 2026-12-02 `uses` repointed from S41001 to S42129 (agent C, PR 27). S42129 carries clauses 2-3 of S41001 word for word and is refereed; this card does not use the corrected last sentence of clause 1.
