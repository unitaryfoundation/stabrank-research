---
id: S40648
aliases: [S40648]
kind: conjecture
title: Conj FID_fs_gamma - every unit vector in the span of s full-support phases has full-support stabilizer fidelity at least 2^(-C s^gamma) for some gamma < 1/2
status: stated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2305, S4271]
assumes: []
concludes: []
related: [S0023, S39404, S39565, S4394, S4580, S40649, S40650, S39980]
proofs: []
referees: []
superseded_by:
tags: [conjecture, fidelity, full-support, rank-fidelity, exponent, NORM-BASED, open, round62]
lean:
statement_sha: 87092fe921c3902d
---

## Statement

There exist $\gamma\in(0,\frac12)$ and $C>0$ such that for every $n\ge1$ and every unit vector $|v\rangle\in(\mathbb C^2)^{\otimes n}$ expressible as a linear combination of $s\ge1$ full-support stabilizer states ($\mathbb Z_4$-quadratic phases),
$$F_{\mathrm{fs}}(|v\rangle)\ :=\ \max_{\psi\in\mathrm{Stab}_n^{\mathrm{fs}}}|\langle\psi|v\rangle|^2\ \ge\ 2^{-Cs^\gamma}.$$

## Description

NORM-BASED. Formalizes the full-support fidelity twin of [[S39565]] (EXT$_\gamma$) and [[S4580]] (highlighted in Round 60 `10-referee-05.md`). Unlike EXT$_\gamma$ or $\tau(V)$ (which require an $\ell_1$-bounded decomposition of $|v\rangle$ or a well-conditioned superspace basis, and are boxed in by the single- and multi-cluster code-valued barriers [[S39481]]–[[S40646]]), FID$^{\mathrm{fs}}_\gamma$ asks only for the existence of a **single** quadratic phase $\psi$ correlating with $|v\rangle$ at level $2^{-Cs^\gamma}$, yet still directly implies both the exact goal [[S0023]] and [[S39404]] (QUP$_\gamma$ / AND$_{2+\epsilon}$) via [[S40649]].

Restatement check:
- **Non-vacuous / true at $\gamma=\frac12$:** [[S4394]](A) gives $F_{\mathrm{fs}}(|v\rangle)\ge\Lambda_{\mathrm{fs}}(|v\rangle)^{-2}\ge2^{-4\sqrt{s\log_2(2s)}}$ unconditionally.
- **Implied by [[S4580]]** via [[S40650]] (and by full-support EXT$_\gamma$ via $F_{\mathrm{fs}}\ge1/\xi_{\mathrm{fs}}$); strictly weaker in form than both.
- **Goal strength:** implies both exact [[S0023]] ($\chi(T^{\otimes n})\ge\Omega(n^{1/\gamma})$) and [[S39404]] (QUP$_\gamma$/AND$_{2+\epsilon}$) via [[S40649]].
- **Not circular:** neither [[S0023]] (single target $T^{\otimes n}$) nor [[S39404]] (single target $|0^n\rangle$) is known to imply a uniform fidelity lower bound across all $s$-phase sums.
- **Calibrated against known constructions:** every known family has $\log_2(1/F_{\mathrm{fs}})=O(\log^2s)$ (gadget powers [[S4532]]: $\log_764\cdot\log_2s\approx2.137\log_2s$; two-arm and bent two-arm chains [[S4541]], [[S40640]]: $\le\log_2(s+1)$; block-product lists [[S4545]], [[S40643]]: $O(\log^2s)$).
- **Gowers $U^3$ / PFR calibration:** for $\|f\|_\infty\le1$, polynomial inverse $U^3$ (PFR) reduces $F_{\mathrm{fs}}(f)$ to $\|f\|_{U^3}$, with $\|T^{\otimes n}\|_{U^3}=(3/4)^{n/8}$, whereas $L^2$-normalized spikes have $\|2^{n/2}\delta_0\|_{U^3}=1$ despite $F_{\mathrm{fs}}=2^{-n}$.

## Evidence

`attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md`, Section 1.7 (Conjecture 9) and Section 2.

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md` **barrier**: proved $\mathcal{P}_{\mathrm{fs}}$ is an exact diagonal 3-design and $\mathcal{M}_{2t}^{\mathrm{fs}}(1) \le 4 t \, 2^{\binom{t-1}{2} - nt}$, ruling out uniform moments of order $t < 2n - 2 C s^\gamma$ (`S40885`); proved on `S4541` that inside-span overlaps are $< 2^{-s/2}$ while $F_{\mathrm{fs}} > \frac{1}{2}$, ruling out Gram-matrix-only proofs (`S41001`).
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md` **reduced**: reformulated `S40648` identically via Pauli energy $\max_B \mathbb{E}_a[E_f(a, Ba)]$ (`S41001`) and reduced `S40648` (jointly with `S39784`) to linear-shift fidelity `FID^{\mathrm{lin}}_\gamma` (`S40888`) via `S40889`.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/20-pauli-energy-and-elementary-tau-sharpening.md` **barrier**: proved adaptive-threshold qubit reduction to $O(s^{1+\gamma})$ qubits and equivalence to projected SDP $\tau_{\mathrm{sdp}}^{\mathrm{proj}}$ ([[S41162]]), while [[S41163]] seals support-LP self-duality ($E_{\mathrm{iso}}$ achieves $2/(2^n+1)$ whenever some $r_{jk}=n$), Kerdock span averaging ($2^{-(s-1)}+O(2^{-n})$), and `S4541` coefficient-weighted averaging ($< \frac{s}{2}2^{-s/2}$).

## History

- 2026-11-25 created in round 62 by line 07.
