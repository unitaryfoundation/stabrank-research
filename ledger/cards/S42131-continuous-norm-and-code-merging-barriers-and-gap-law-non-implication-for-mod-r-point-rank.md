---
id: S42131
aliases: [S42131]
kind: proposition
title: continuous-norm barrier, small-dim orthogonality and R^3 code-merging obstruction for mod-r point-rank, and non-implication of the consecutive-gap law of S40689 for SC (corrects the last sentence of S41081)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41321-referee-mvpr-barriers
uses: [S0001, S0004, S0030, S0040, S2300, S40689, S40800]
assumes: []
concludes: []
related: [S41081, S40925, S40926, S40927, S40803, S41207]
proofs: [attacks/auto-S41321-referee-mvpr-barriers/README.md#04-successor-s42131, attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md, attacks/round62-dicke-beyond-32-25/18-referee-14.md]
referees: [attacks/auto-S41321-referee-mvpr-barriers/referees.md#06-referee-s42131]
superseded_by:
tags: [barrier, point-rank, approximate-rank, code-merging, support-dimension]
lean:
statement_sha: cb11dada8333721a
---

## Statement

- (a) (Continuous-norm / approximate-rank barrier.) For every pair of integers $w\ge 1, r\ge 1$ and every $\varepsilon>0$, letting $W_{4r+2}:=\sum_{|x|=1}|x\rangle$ be the unnormalized weight-$1$ indicator on $4r+2$ qubits, the state $\Psi_\varepsilon:=|0^{4r+2}\rangle+\varepsilon W_{4r+2}$ satisfies $\chi(\Psi_\varepsilon)\ge 2r$, yet
  $$\mathrm{dist}_2\Big(\delta_{0^w}\otimes\Psi_\varepsilon,\ \mathrm{span}\big\{\delta_{0^w}\otimes|0^{4r+2}\rangle\big\}\Big)\ =\ \varepsilon\sqrt{4r+2}\ \xrightarrow{\varepsilon\to 0}\ 0$$
  (and the normalized state $\hat\Psi_\varepsilon:=\Psi_\varepsilon/\|\Psi_\varepsilon\|_2$ has $\chi_{\varepsilon'}(\hat\Psi_\varepsilon)=1\le r$ for every $\varepsilon'>0$ once $\varepsilon$ is small enough), approximated arbitrarily closely using $1\le r$ middle term and $|S_F|=0$ fat terms. Consequently, no proof mechanism whose contradiction depends solely on showing $\chi_{\varepsilon'}(\hat\Psi)\le r$ at some $\varepsilon'>0$ (without target-specific approximate-rank lower bounds on $\Psi$) can prove any nontrivial lower bound on $|S_F|$ from the exact-rank hypothesis $\chi(\Psi)\ge 2r$.
- (b) (Small-dim/fat-cluster orthogonality and $\mathbb R^3$ code-merging cancellation obstruction.) Let $\mathcal C_a\subseteq\mathbb C^{\mathbb F_2^w}\otimes\mathbb C^{\mathbb F_2^{n_R}}$ be any stabilizer code with orthogonal projector $P_{\mathcal C_a}$ and $\dim X_F(H_{\mathcal C_a})\ge d_{\mathrm{eff}}$, and let $S_{\mathrm{small}}$ be any family of $r$ stabilizer states on $F\cup R$ each satisfying $\dim\pi_F(\mathrm{supp}\,s)\le B$. Setting $\mathcal S_{\mathrm{small}}:=\mathrm{span}(S_{\mathrm{small}})$,
  $$\big\|\Pi_{\mathcal S_{\mathrm{small}}}\,P_{\mathcal C_a}\big\|_{\mathrm{op}}\ \le\ \sqrt r\,2^{\frac{B-d_{\mathrm{eff}}}{2}}.$$
  Nevertheless, bounding $\|\Pi_{\mathcal S_{\mathrm{small}}}P_{\mathcal A_{\mathrm{fat}}}\|_{\mathrm{op}}\le\epsilon$ and $\|P_{\mathcal A_{\mathrm{mid}}}P_{\mathcal A_{\mathrm{fat}}}\|_{\mathrm{op}}\le\frac15$ (in a [[S2300]] code-merging decomposition $|0^w\rangle\otimes|\Phi\rangle=|w_{\mathrm{small}}\rangle+\sum_{b\in\mathcal A_{\mathrm{mid}}}|v_b\rangle+\sum_{a\in\mathcal A_{\mathrm{fat}}}|v_a\rangle$ that sets aside $T_{\mathrm{small}}$) does NOT bound $\|v_{\mathrm{fat}}\|_2$ in terms of $\|\Phi\|_2$: for every $\theta\in(0,\frac\pi 2)$ with $\sin\theta\le\frac15$, the unit vectors $u_1=(1,0,0),u_2=(\cos\theta,0,-\sin\theta),u_3=(0,0,1)\in\mathbb R^3$ satisfy $\langle u_1|u_3\rangle=0$, $|\langle u_2|u_3\rangle|=\sin\theta\le\frac15$, and $\cot\theta\,u_1-\csc\theta\,u_2-u_3=0$.
- (c) (Non-implication of the consecutive-gap law of [[S40689]] for average coordinate support.) For every integer $a\ge 4$, every $K\ge a$, and every integer $0\le D^*\le a-2$, putting $s:=\lfloor\sqrt{32K\log_2(2a)}\rfloor$ and $q:=\lceil(D^*+1)/s\rceil$, one has $q+1\le K$ and the nondecreasing dimension profile $0\le d_{(1)}\le\cdots\le d_{(K)}\le a-1$ defined by $d_{(j)}:=(j-1)s$ ($1\le j\le q$), $d_{(q+1)}:=D^*+1$, and $d_{(j)}:=a-1$ ($q+2\le j\le K$) satisfies every inequality of the consecutive-gap law of [[S40689]] ($d_{(1)}\le\sqrt{32K\log_2(2a)}+\log_2 K+2$, and $d_{(r+1)}-d_{(r)}\le\sqrt{32(K-r)\log_2(2a)}+2\log_2(2K)+2$ for every $r$ with $d_{(r)}\le D^*$) while placing all $K-q-1$ remaining terms at dimension $a-1$. Moreover, even a $1$-dimensional subspace $V\le\mathbb F_2^a$ can have coordinate support $|C(V)|:=|\{i\in[a]:\exists v\in V,\,v_i=1\}|\ge a-1$. Thus the consecutive-gap law of [[S40689]] alone does not bound average coordinate support in [[S40800]] / [[S40803]].

## Description

Corrected replacement for [[S41081]]. Word for word except the last sentence of (c): S41081 said "[[S40689]] alone does not bound average coordinate support", but the profile is checked only against S40689's consecutive-gap law, not its main inequality $|\mathrm{fat}|\ge E'(w,w-d)$ (fresh referee `attacks/auto-S41321-referee-mvpr-barriers/referees.md#02-referee-s41081`). Whether S40689 in full bounds average coordinate support is not settled here.

## Evidence

- `attacks/auto-S41321-referee-mvpr-barriers/README.md#04-successor-s42131`.
- `attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md`, Section 1.4 (Proposition 1.6).
- `attacks/round62-dicke-beyond-32-25/18-referee-14.md`, Section 2.6.

## History

- 2026-12-02 created by agent C (PR 47) as the corrected replacement for S41081, after the fresh referee `attacks/auto-S41321-referee-mvpr-barriers/referees.md#02-referee-s41081` found a gap in the last sentence of its clause (c).
- 2026-12-02 fresh referee (agent C, PR 47; `attacks/auto-S41321-referee-mvpr-barriers/referees.md#06-referee-s42131`): Correct, every clause. The valid proof of (c) is `18-referee-14.md` Section 2.6 (Proposition 1.6(c) of file 14 proves only the older defective profile); (b) is an abstract $\mathbb R^3$ non-implication, not a counterexample built from stabilizer codes. Status set to refereed.
