---
id: S4506
aliases: [S4506]
kind: proposition
title: Frame barrier - a Lagrangian family of average cost kappa on all stabilizer groups has average peak at most kappa C(n,k) on the layer
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S4504, S0004, S4260, S2322]
assumes: []
concludes: []
related: [S4505, S4260, S2322]
proofs: [attacks/round39-fullsupport/L06-note.md]
referees: [attacks/round39-fullsupport/referee-T12.md]
superseded_by:
tags: [barrier, frames, uncertainty-principle, round39]
lean:
statement_sha: f9d207c67ab01f27
---

## Statement

For a Lagrangian $\mathcal L\le\overline{\mathcal P}_n$ let $g_{\mathcal L}=C\mathbf 1_{\Lambda_k}$ for a Clifford $C$ with $C\mathcal LC^\dagger=\mathcal Z_n$, and $2^{t(\mathcal L)}=|\mathcal L\cap\mathcal Z_n|$. Then $\mathrm{pk}(g_{\mathcal L})\le2^{t(\mathcal L)}\binom nk$. If $\mu$ is a probability distribution on Lagrangians with $\mathbb E_\mu|S\cap\mathcal L|\le\kappa$ for every Lagrangian $S$, then $\mathbb E_\mu\mathrm{pk}(g_{\mathcal L})\le\kappa\binom nk$, and for every decomposition of $D^n_k$ into $M$ stabilizer states a set of measure at least $\frac14$ of frames has both $\chi_{\mathrm{fs}}(g_{\mathcal L})\le2\kappa M$ and $\mathrm{pk}(g_{\mathcal L})\le4\kappa\binom nk$.

## Description

Brief Fact 7 for all frames, not only $\mathcal L_B$. Each eigenstate has modulus $2^{(t-n)/2}$ on one coset of the $X$-projection of $\mathcal L$, so $|g|^2\le2^{t-n}\binom nk^2$, against $\mathbb E|g|^2=2^{-n}\binom nk$. The term $|0^n\rangle$ has $S=\mathcal Z_n$, so $\mathbb E_\mu2^{t(\mathcal L)}\le\kappa$. Markov finishes. With S4504, a peak argument at these frames proves at most $M\ge\frac1{2\kappa}\lceil4\sqrt{\kappa\binom nk}\rceil$ for any valid uncertainty function. So a family that works for all decompositions has at most $\log_2\kappa+\log_2\binom nk$ bits. More bits need frames adapted to the decomposition, as in S4505, and those frames are expensive on low-dimensional terms.

## Evidence

`attacks/round39-fullsupport/L06-note.md`, Section 5 (Lemma 5.1, Proposition 5.4).

## History

- 2026-10-31 created in round 39 by agent L06.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T12.md`): Minor. Every bound and Markov step holds. "An eigenbasis" must mean $\{C^\dagger\vert w\rangle\}$, $C$ Clifford, as in the note: free phases or labels would void the $\chi_{\mathrm{fs}}$ clause, not the pk clauses. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
