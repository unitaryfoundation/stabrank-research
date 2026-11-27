---
id: S4342
aliases: [S4342]
kind: theorem
title: Shifted telescoped web on 3-atoms and 4-atoms, exact off the unclean low atoms and the unclean part of Ov5
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S2240, S2940, S3622, S3920, S3921, S4341]
assumes: []
concludes: []
related: [S3331, S3623, S3624, S3640, S3693, S3931, S3670, S3671]
proofs: [attacks/round38-prove/P03-note.md#s4342]
referees: [attacks/round38-prove/referee-Q05.md]
superseded_by:
tags: [round38, telescoping, zero-crosstalk, shifted-cutoff, ambient-subflat]
lean:
statement_sha: ad432005aeabeaf5
---

## Statement

In the setting of S3920 with $T_* \ge T^\flat(k, e_{\mathrm{cut}})$, put $e_{\mathrm{sh}} := e_{\mathrm{cut}}$, $U := U_{\le T_*}$, let $d$ be an admissible shift, $\tilde{c}_l := c_l - d_l$ $(l \in H)$, and $T_\#(e) := a_\# - 1 + \lceil\frac{k}{2}(e + 3)\rceil$. For $m \in \{3, 4\}$, an active $m$-atom is $(Q,a)$ with $Q \in \binom{H_{\mathrm{deep}}}{m}$, $a \in W_Q$, $\Omega_{Q,a}^\circ \ne \emptyset$ (S3622 at cutoff $T_*$); for each, fix a solution $f_{\cdot,Q,a}$ of S3622. Put $e(Q,a) := \max_{l \in Q}\max(0, -v_\varpi(g_{l,Q,a}))$ for $g$ below.

A 3-atom $(S,b)$ is clean if $\Delta_d = 0$ on $\Omega_{S,b}^\circ$. If it is not clean, $g_{l,S,b} := f_{l,S,b} - \tilde{c}_l$. Let $\mathcal{H}_3$ be the set of non-clean 3-atoms with $\dim A_{S,b} > T_\#(e(S,b))$, and $\mathcal{R}_3$ the other non-clean ones.

A 4-atom $(Q,a)$ is clean if $\Delta_d = 0$ on $\Omega_{Q,a}^\circ$ and $(S, a|_S) \notin \mathcal{H}_3$ for all $S \in \binom{Q}{3}$. If it is not clean, $g_{l,Q,a} := f_{l,Q,a} - \tilde{c}_l - \sum g_{l,S,a|_S}$, the sum over $S \in \binom{Q}{3}$ with $l \in S$, $(S, a|_S) \in \mathcal{H}_3$. Let $\mathcal{H}_4$ be the set of non-clean 4-atoms with $\dim A_{Q,a} > T_\#(e(Q,a))$, and $\mathcal{R}_4$ the other non-clean ones.

Put $G := \sum_{l \in H}\tilde{c}_l\tau_l\mathbf{1}_{A_l} + \sum_{m=3}^4\sum_{(Q,a) \in \mathcal{H}_m}\sum_{l \in Q} g_{l,Q,a}\tau_l\mathbf{1}_{A_{Q,a}}$, $\mathcal{E}_m := \bigcup_{(Q,a) \in \mathcal{R}_m}\Omega_{Q,a}^\circ$, $\mathcal{O} := \{x \in \mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus U : \Delta_d(x) \ne 0$ or $x \in A_{Q,a}$ for some $(Q,a) \in \mathcal{H}_3 \cup \mathcal{H}_4\}$, and $E := U \cup \mathcal{E}_3 \cup \mathcal{E}_4 \cup \mathcal{O}$. Then:

1. $G(x) = \mathbf{1}_{\Lambda_k}(x)$ for every $x \in \mathbb{F}_2^n \setminus E$.
2. $e(S,b) \le e_{\mathrm{sh}} + 2$ for every non-clean 3-atom. Every non-clean 4-atom $(Q,a)$ has $Q \cap H_{\mathrm{top}} \ne \emptyset$, and $e(Q,a) \le e_{\mathrm{sh}} + 2$ unless it is a Hadamard atom; in that case all pieces of $Q$ have one depth $e \in \{e_{\mathrm{sh}} + 3, e_{\mathrm{sh}} + 4\}$ and $e(Q,a) = e$.

## Description

True core of S3331, and the web behind S4343. It merges S3623 (telescoping of phase coefficients on ambient flats) with S3931 (an admissible shift, whose zero-discrepancy cells leave the residual), and carries it to level 4. S3693 records this combination as open: a 4-atom with zero discrepancy may lie under a selected 3-atom, which changes the web there. The definition of clean does this accounting.

What was wrong with S3331: $c_0(x)$ undefined, statement on $\Lambda_k$ only, hull objects outside the ledger, low branches omitted, telescoping not supplied, and depth $e_{\mathrm{sh}} + 2$ claimed also at Hadamard atoms, where S4341(2) forces $f = c$.

Proof: at $x \notin E$ let $J = J(x)$. For $|J| \le 2$, S3921(2). For $|J| \ge 5$, the definition of $\mathcal{O}$. For $|J| \in \{3, 4\}$, S2940(3) says which correction flats contain $x$; on a clean atom there are none and $\Delta_d(x) = 0$; on a non-clean atom, which is selected, the coefficient of $\tau_l(x)$ telescopes to $f_{l,J,a_0}$. Clause 2: ultrametric inequality, S3622, S4341. A 4-atom with $Q \cap H_{\mathrm{top}} = \emptyset$ has $d = 0$ on $Q$ and all its 3-atoms clean.

The shift of S3670, extended by $0$, is admissible. If every active atom is clean, no piece is added. Pieces are not counted: S3621 charges no high piece.

## Evidence

`attacks/round38-prove/P03-note.md`, sections S4342 and S3331.

## History

- 2026-10-31 created in round 38 by agent P03, successor of S3331.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q05.md`): Correct. The split on $\lvert J\rvert$ is exhaustive; S2940(3) places the flats; coefficients telescope to $f$; the definition of clean closes $\lvert J\rvert=4$. Clause 2 is ultrametric, S3622, S4341(2). |
- 2026-10-31 attacks/round38-prove/P03-report.md: successor of S3331, the shifted telescoped web.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
