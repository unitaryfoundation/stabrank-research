---
id: S34070
aliases: [S34070]
kind: proposition
title: corrected S33922 - Gamma(a,b) frame; every hyperplane of the tau-pencil costs tau(l-1); if tau(l) = tau(l-1)+1 no zero hyperplane is a coordinate one; for l >= 3 the coordinate hyperplanes are the only ones symmetric under a Pauli that is not scalar on the pencil
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0373, S33342, S33623, S33920, S33921]
related: [S33922, S33342, S33460, S33624, S33923, S0317]
proofs: [attacks/round52-first-rungs/43-pencil-tau.md, attacks/round52-first-rungs/48-referee-43.md]
referees: [attacks/auto-S34071-referee-pencil-tau/referees.md#01-referee-s34070-s34071]
superseded_by:
tags: [W-state, pencil, genericity, structure]
lean:
statement_sha: 4af1dc6089901301
---

## Statement

Let $\Gamma(a,b)=\chi_{\rm sub}(W_a\otimes\mathrm{span}\{|e_1\rangle,\dots,|e_b\rangle\})$ and $\mathbb C^\ell_{(1)}=\mathrm{span}\{|e_1\rangle,\dots,|e_\ell\rangle\}$. (a) $\tau_3(\ell)=\Gamma(3,\ell)$, $\sigma(b)=\Gamma(b,2)$, $\Gamma(a,b)\ge\gamma(a,b)$, $\Gamma(1,b)=\Gamma(2,b)=b$, and $\Gamma(a,b)=\chi(W_a\otimes\sum_it_i|e_i\rangle)$ for $t$ linearly independent over $\mathbb Q(i)$. (b) For every hyperplane $H\subset\mathbb C^\ell_{(1)}$, $\chi_{\rm sub}(W_3\otimes H)\ge\tau_3(\ell-1)$. (c) If $\tau_3(\ell)=\tau_3(\ell-1)+1$, then in every minimal family of $W_3\otimes\mathbb C^\ell_{(1)}$ every zero hyperplane ([[S33921]]) is a $\mathbb Q(i)$-rational non-coordinate hyperplane $H$ with $\chi_{\rm sub}(W_3\otimes H)=\tau_3(\ell-1)$. (d) Let $\ell\ge3$ and let $P$ be a Hermitian Pauli operator that is not a scalar on $W_3\otimes\mathbb C^\ell_{(1)}$. If $W_3\otimes H$ lies in one eigenspace of $P$ for a hyperplane $H\subset\mathbb C^\ell_{(1)}$, then $H$ is a coordinate hyperplane.

## Description

Successor of [[S33922]], whose part (d) omitted the condition "not a scalar on the pencil". Without it (d) is false: the identity, $Z_1Z_2Z_3$ on the $W_3$ register and $\prod_iZ_i$ on the pencil register put $W_3\otimes H$ in one eigenspace for every $H$. In those cases [[S33921]](c) says nothing ($\Pi^{-\varepsilon}_P$ kills the pencil), so the corrected form is the one that matters. The proof is that of line 43 plus two gaps closed by referee line 48. If the $X$-part $a$ on the pencil register has odd weight, $P$ changes parity, so $H=0$. If $|a|=2$, $H$ must lie in an eigenspace of $X_kX_{k'}Z^z$ inside $\mathrm{span}(e_k,e_{k'})$, which is a line, so there is no hyperplane for $\ell\ge3$. At $\ell=2$ the Pauli-symmetric lines are the six stabilizer points (not four): (c) removes the two coordinate ones, [[S33921]](c) the other four, and this reproves $\tau_3(2)=4$. The $+2$ step $\tau_3(\ell)\ge\tau_3(\ell-1)+2$ is equivalent to: no cheap non-coordinate rational hyperplane completes to the pencil by one stabilizer state.

## Evidence

`attacks/round52-first-rungs/43-pencil-tau.md`, Sections 43.1, 43.3 (Corollary 43.4); `attacks/round52-first-rungs/48-referee-43.md`, Section 1.3.

## History

- 2026-11-22 created by referee line 48 of round 52 as the corrected successor of S33922 (Statement (d) fixed). S33922 should get `superseded_by: S34070`.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
- 2026-12-02 refereed Correct by a fresh-context referee (`attacks/auto-S34071-referee-pencil-tau/referees.md#01-referee-s34070-s34071`), which wrote out a complete case analysis for (d) (odd $X$-weight, weight $\ge4$, weight $2$, weight $0$) and the $\mathbb Q(i)$-independence argument for (a). Added [[S33342]] to `uses` for the definition of $\sigma$; $\gamma$ is defined in [[S0301]] (stated, not added).
