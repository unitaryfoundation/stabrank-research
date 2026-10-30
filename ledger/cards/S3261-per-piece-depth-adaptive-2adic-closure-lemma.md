---
id: S3261
title: Per-Piece Depth-Adaptive 2-Adic Flat Closure Lemma for Multi-Depth Webs
kind: lemma
status: refuted
referees: []
priority: high
date: 2026-10-26
round: attacks/round32-krypton
tags: [dicke, general-k, 2-adic, flat-closure, per-piece-threshold, multi-depth-web]
uses: [S0052, S0425, S2464, S2683, S2944]
related: [S0622, S2107, S3101, S3105]
proofs: [attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md]
superseded_by: S3621
statement_sha: eb1561fe3c11a1f6
---

## Statement

Let $k \ge 3$ be odd, let $a_N = v_2(\chi_{\mathrm{odd}}(\mathcal{D}_n^k))$ (or $r_t = v_2(|S_t|)$ in the per-component formulation on a Dicke subset $S_t \subseteq \Lambda_k \setminus \{0^n\}$), and for every integer $e \ge 0$ define the depth-$e$ dimension threshold
$$T_*(e) := a_N - 1 + \left\lceil \frac{k}{2}(e + 3) \right\rceil.$$
Let $\widetilde{G} = \sum_{\alpha \in \mathcal{I}} b_\alpha \tau_\alpha \mathbf{1}_{F_\alpha}$ be a finite linear combination of signed indicator functions of affine flats $F_\alpha \subseteq \mathbb{F}_2^n$ ($\tau_\alpha : F_\alpha \to \{\pm 1\}$ of degree $\le 1$) with coefficients $b_\alpha \in \mathbb{Z}_{(2)}[\varpi]$ ($\varpi = 1+i$). For each piece $\alpha \in \mathcal{I}$, define its individual $\varpi$-adic depth $e_\alpha := \max(0, -v_\varpi(b_\alpha)) \in \mathbb{Z}_{\ge 0}$, and partition $\mathcal{I} = \mathcal{I}_{\mathrm{hi}} \sqcup \mathcal{I}_{\mathrm{lo}}$ by placing $\alpha \in \mathcal{I}_{\mathrm{hi}}$ whenever
$$\dim F_\alpha > T_*(e_\alpha),$$
and $\alpha \in \mathcal{I}_{\mathrm{lo}}$ otherwise, with $U_{\mathrm{lo}} := \bigcup_{\alpha \in \mathcal{I}_{\mathrm{lo}}} F_\alpha$.

1. **(Per-piece depth cancellation):** For $e_{\max} := \max_{\alpha \in \mathcal{I}_{\mathrm{hi}}} e_\alpha$ and any integer-cleared degree-$\le k$ witness polynomial $\tilde{P} = 2^{a_N} P$ over $\mathbb{Z}_{(2)}[\varpi]$, every high piece $\alpha \in \mathcal{I}_{\mathrm{hi}}$ satisfies
   $$v_\varpi\Bigl(\bigl(\varpi^{e_{\max}} b_\alpha\bigr) \cdot 2^{-a_N} \langle \tau_\alpha \mathbf{1}_{F_\alpha}, \tilde{P} \rangle\Bigr) \ge (e_{\max} - e_\alpha) + (e_\alpha + 1) = e_{\max} + 1.$$
   Consequently, if $\widetilde{G}(x) = 0$ on $(S_t \setminus \{x_*\}) \setminus U_{\mathrm{lo}}$ for $x_* \in S_t \setminus U_{\mathrm{lo}}$, then $\widetilde{G}(x_*) \not\equiv 1 \pmod{\varpi}$.
2. **(Low-depth immunity for 1-flats, 3-cells, and non-$H_4$ 4-cells):** In any ambient telescoping web $\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}$, all 1-flats $A_l$ in $\widetilde{G}_H^{(2)}$, all 3-cell corrections $\tilde{h}_{S,b}^{\mathrm{amb}}$, and all non-$H_4$ 4-cell corrections (92 of the 93 active rank-$\le 4$ subsets of $\mathbb{P}^2(\mathbb{F}_2)$) have coefficient depth $e_\alpha \le e_{\mathrm{sh}} + 2$, and therefore only require dimension $> T_*^{(3)} := T_*(e_{\mathrm{sh}}+2)$ ($= a_N + 17$ at $k=7, e_{\mathrm{sh}}=0$, and $a_N + 22$ at $k=9, e_{\mathrm{sh}}=0$) rather than $T_*^{(4)} := T_*(e_{\mathrm{sh}}+3)$.

## Proof Summary

In the $\varpi^{e_{\max}}$-scaled pairing $\varpi^{e_{\max}} \widetilde{G}_{\mathrm{hi}}(x_*) u = \sum_{\alpha \in \mathcal{I}_{\mathrm{hi}}} (\varpi^{e_{\max}} b_\alpha) 2^{-a_N} \langle \tau_\alpha \mathbf{1}_{F_\alpha}, \tilde{P} \rangle$, the coefficient factor $\varpi^{e_{\max}} b_\alpha$ has $\varpi$-adic valuation $\ge e_{\max} - e_\alpha$, while by `S0052` the flat pairing $2^{-a_N}\langle \tau_\alpha \mathbf{1}_{F_\alpha}, \tilde{P}\rangle$ has $\varpi$-adic valuation $\ge e_\alpha + 1$ as soon as $\dim F_\alpha > T_*(e_\alpha)$. The sum of the two valuations is $\ge (e_{\max} - e_\alpha) + (e_\alpha + 1) = e_{\max} + 1$, independent of $e_\alpha$. Part (2) follows from `S2944(1)`, since only the 7 projective 4-ovals $H_4 \subset \mathbb{P}^2(\mathbb{F}_2)$ have depth $e_{\mathrm{sh}} + 3$. See Lemma 3.1 and Remark 3.2 of `attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md`.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 01, Agent 01): $a_N:=v_2(\chi_{\mathrm{odd}})$ where S0052/S0620 need $\lceil\log_2|\Lambda\setminus U|\rceil$; "Consequently" clause refuted by $\tilde G=\mathbf 1_{x\supseteq x_*}$, $U_{\mathrm{lo}}=\emptyset$ (pairing needs $\tilde G=0$ off $S_t$, violated by every correction flat); (2) cites S2944(1), a puncture law

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-01-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-01-report.md: exactness, threshold and clause (2) all fail; per-piece closure is now S3620, S3621 and the per-atom depth law S3622.
- 2026-10-30 round 35: a second counterexample, on the threshold, at $k=3$, $n=7$, is in attacks/round35-repair/succ-01-note.md section 2.
