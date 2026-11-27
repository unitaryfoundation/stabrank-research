---
id: S3506
title: Exact varpi-adic valuation formula for multilinear monomials of full-support quadratic phases
kind: proposition
status: refereed
referees: [attacks/round32-krypton/17-referee-coordinator-review.md, attacks/round36-referee/referee-N97.md]
priority: archived
tags: [2-adic, quadratic-phase, multilinear-polynomial, gauss-sum, full-support]
uses: [S3505]
related: [S2323, S3502, S0001, S0100]
proofs: [attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: d7dce2e94456642e
---

## Statement

Let $\hat{\tau}(z) = i^{\phi(z)}$ be an unnormalized full-support quadratic-phase state on $\mathbb{F}_2^n$ ($\phi(0) = 0$) with symmetric bilinear form $M \in \mathrm{Sym}_n(\mathbb{F}_2)$. For any subset $J \subseteq [n]$ of size $|J| = r$:
1. The multilinear coefficient $[z^J] \hat{\tau}(z) = (\Delta_J \hat{\tau})(0) = (-2)^r (\Pi_J^{(-)} \hat{\tau})(0) \in \mathbb{Z}[i]$ is non-zero if and only if $\mathbf{1}_J \oplus \nu_J \in \mathrm{col}(M_{J,J})$.
2. Whenever $[z^J] \hat{\tau}(z) \ne 0$, it has the exact $\varpi$-adic valuation ($\varpi = 1+i \in \mathbb{Z}[i]$):
   $$
   v_\varpi\big([z^J] \hat{\tau}(z)\big) = 2|J| - \mathrm{rk}_{\mathbb{F}_2}(M_{J,J}) \in \big[|J|,\, 2|J|\big].
   $$
3. In particular, $v_\varpi([z^J] \hat{\tau}) = 2|J|$ holds if and only if $M_{J,J} = 0$ and $\phi(u) \equiv 2|u| \pmod 4$ on $\mathbb{F}_2^J$, whereas $v_\varpi([z^J] \hat{\tau}) \le 2|J| - 1$ whenever $M_{J,J} \ne 0$.

## Proof

Evaluate `S3505` at $z = 0$: $|[z^J] \hat{\tau}(z)| = 2^r |(\Pi_J^{(-)} \hat{\tau})(0)| = 2^{r - \rho_J / 2}$ when $\mathbf{1}_J \oplus \nu_J \in \mathrm{col}(M_{J,J})$ and $0$ otherwise, where $\rho_J = \mathrm{rk}_{\mathbb{F}_2}(M_{J,J})$. Since $[z^J] \hat{\tau}(z) \in \mathbb{Z}[i]$ has norm $N([z^J] \hat{\tau}) = 2^{2r - \rho_J}$ and $N(\varpi) = 2$, $v_\varpi([z^J] \hat{\tau}) = 2r - \rho_J$. This sharpens the lower bound $v_\varpi \ge |J|$ of `S1481` to an exact matrix-rank identity.

## History

- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 13, Agent 13); every step checked. Remark: $N(\alpha)=2^{2r-\rho_J}$ forces the valuation; iff verified
- 2026-10-29 spurious `uses` entries removed: S1481 (referee review: not used by the proof).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N97.md`): Minor. Evaluation at $z=0$ and the norm argument are right. The second half of Claim 3 needs the scope $[z^J]\hat\tau\ne0$ inherited from Claim 2; the route states it, the card leaves it to "In particular". |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
