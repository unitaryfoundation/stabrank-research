---
id: S39565
aliases: [S39565]
kind: conjecture
title: Conj EXT_gamma - the optimal rank-extent function satisfies log2 S_opt(k) <= C k^gamma for some gamma < 1/2
status: stated
priority: high
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S2301]
assumes: []
concludes: []
related: [S2302, S2306, S2320, S2303, S39564, S39566, S4552, S39264]
proofs: []
referees: []
superseded_by:
tags: [extent, rank-extent, sinha-lovitz, open, round60]
lean:
statement_sha: 74837e39f8bc1aa6
---

## Statement

Let $\mathcal S_{\rm opt}(k)=\sup\{\xi(|v\rangle)/\||v\rangle\|^2:\ n\ge1,\ |v\rangle\in(\mathbb C^2)^{\otimes n}\setminus0,\ \chi(|v\rangle)\le k\}$, with $\xi$ the stabilizer extent of [[S2301]]. There are $\gamma<\frac12$ and $C$ such that $\log_2\mathcal S_{\rm opt}(k)\le Ck^\gamma$ for all $k\ge1$.

## Description

[[S2301]] gives $\log_2\mathcal S_{\rm opt}(k)\le12\sqrt{k\log_2(2k)}$; the conjecture asks to beat the square root.

Known lower bounds are polynomial, so the conjecture is not refuted:
- $\mathcal S_{\rm opt}(k)\ge k^{0.576}/O(1)$ from $\xi(T^{\otimes n})=\xi(T)^n$ and [[S0006]];
- round 51 reports $\frac38k^{1.415}$ (not in the ledger).

Position (round 60, line 05).
- By [[S2306]](1) it is equivalent, up to $k\mapsto2k-1$, to the same bound for vectors $|g\rangle$ with $g$ a combination of full-support phases.
- A diagonal Clifford rank–norm bound $\Lambda_C(\mathrm{diag}\,g)^2\le2^{Cr^\gamma}\mathbb E|g|^2$ for $g$ a combination of $r$ phases would imply both this conjecture (through the proof of [[S2306]](2)) and the peak form of [[S39564]] (through [[S2303]](2)).
- This conjecture is the *extent* half of that bound; [[S39564]] is the *peak* half. The point $\delta_0$ has extent 1, and $T^{\otimes n}$ has peak ratio 1, so point-specific tools say nothing here.
- No implication with [[S39564]] in either direction is known.

Restatement check.
- Base-uniform, hence stronger than [[S0023]], in line with [[S39264]].
- Not a restatement of [[S0067]], [[S39564]] or the tower conjectures.

## Evidence

`attacks/round60-skeleton-uncertainty/05-and-exponent.md`, sections 1.9 and 2(B).

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md` **partial**: broke the single-step factor-2 barrier (`S39481`/`S39690`/`S39692`) at the 3-cluster level via exact symplectic-quadratic elimination (`S40644`, `S40760`), achieving factor $4^{1/3} \approx 1.587 < 2$ per state on general-position triples, but code-dimension amplification $D^3$ keeps large-$D$ clustering at $\gamma = 1/2$.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md` **barrier**: multi-cluster code-valued elimination is sharply floored at $2^{\lceil m/2 \rceil} \ge (\sqrt{2})^m$ on generic $m$-tuples (`S40761`), capping all multi-cluster code-valued extent recurrences at $\gamma = 1/2$.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md` **partial**: generalized `S40644` to arbitrary products of $t$ abelian Pauli homomorphisms (`S40882`) and proved the exact $(2d-1)$-cluster symplectic-Choi elimination hierarchy reaching branching factor $2^{d/(2d-1)} \searrow \sqrt{2}$ per state (`S40883`, breaking `S40760`'s $4^{1/3}$ to $8^{1/5} \approx 1.516$ on an explicit 4-qubit graph-state family), while proving the $D^{2d-1}$ amplification bottleneck blocks constant gains in `S4391`/`S4552` (`S40884`).
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md` **barrier**: classified all rank-$\ge 2$ stabilizer-preserving linear maps as $c W \Pi_{\mathcal{K}}$ (`S40880`) and proved that every identity $I - A = \sum \lambda_\alpha M_\alpha$ with arbitrary bounded-extent $A$ (including non-code Clifford operators $2^{-r}U\Pi_{\mathcal{M}}$) and stabilizer-preserving (or rank-$\le 2^{n-d_*}$) $M_\alpha$ still pays at least $(1 - o(1)) 2^{\lceil m/2 \rceil} \ge (1 - o(1))(\sqrt{2})^m$ (`S41000`).
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/20-pauli-energy-and-elementary-tau-sharpening.md` **partial**: proved exact qubit reduction $\mathcal S_{\mathrm{opt}}(s) \le 2s \cdot \mathcal S_{\mathrm{opt}}(s, \lfloor 2(s-1)\log_2(2s)\rfloor)$ and exponential separation between projected SDP (`FID`) and full SDP (`EXT`) at $\dim V = 1$ ([[S41162]]), and showed [[S39565]] implies the strictly weaker degree-4 Bell-projector target [[S41166]] ([[S41168]]); code-merging + branching superspace healing stops at $\gamma = 1/2$ ([[S41160]], [[S41161]]).
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/26-attacking-SRE-bell-projector.md` **barrier**: tested sharpening `S41168` from $\Psi_2\ge\xi^{-4}$ to $\Psi_2\ge\xi^{-3}$ and multi-coset splitting via `S41280(1)`; $|f_8^-\rangle^{\otimes k}$ refutes $\Psi_2\ge\xi^{-3}$ ([[S41480]](2b)), and vector-blind coset-splitting recursions stall at $\gamma=\frac12$ ([[S41402]]).
- 2026-12-02 `attacks/auto-S39565-dual-witness/README.md` **stalled**: single-Pauli split with a qubit count, $S(t,n)\le S(t-a_-,n-1)+S(t-a_+,n-1)$, which gives $\gamma<\frac12$ if every node has a Pauli fixing $t^{1-\gamma}$ of the states; the leaves without a heavy Pauli (such as the compressed chain [[S40641]]) need their own extent bound, a statement as hard as [[S4580]]. Side finding: the compressed chain's span has the stabilizer basis $\psi_k=\prod_{j\le k}i^{\ell_j}$ with a Toeplitz Gram bounded below, so its extent is $O(s)$ and its small $\lambda_{\min}$ is a basis artefact.
## History

- 2026-11-23 created in round 60 by line 05.
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`).
