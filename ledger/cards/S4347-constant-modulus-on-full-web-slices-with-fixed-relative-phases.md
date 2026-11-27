---
id: S4347
aliases: [S4347]
kind: lemma
title: Layer indicator is constant on any full-web slice with fixed relative phases, and on full-web deep 2-cells at e_sh = 0
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S2240, S2342]
assumes: []
concludes: []
related: [S3333, S3322, S3673, S3925]
proofs: [attacks/round38-prove/P03-note.md#s4347]
referees: [attacks/round38-prove/referee-Q06.md]
superseded_by:
tags: [round38, mixed-layer-extinction, degree-zero]
lean:
statement_sha: c83c2d606bda8684
---

## Statement

In the setting of S2240, let $\emptyset \ne Q \subseteq H$, $l_0 \in Q$, $\xi \in \mu_4^Q$ with $\xi_{l_0} = 1$, let
$$\Omega := \{x \notin U_{\le T_*} : \{l \in H : x \in A_l\} = Q,\ \tau_l(x) = \xi_l\tau_{l_0}(x)\ \forall l \in Q\},$$
and $C := \sum_{l \in Q} c_l\xi_l$. If $\Omega \ne \emptyset$, then $\mathbf{1}_{\Lambda_k} = C\tau_{l_0}$ on $\Omega$, and either $C = 0$ and $\Omega \cap \Lambda_k = \emptyset$, or $C \in \mu_4$, $\Omega \subseteq \Lambda_k$ and every $\tau_l$ $(l \in Q)$ is constant on $\Omega$. In particular, if $e_{\mathrm{sh}} = 0$ and $l, l' \in H_{\mathrm{deep}}$ are normalized as in S2342(1) with $\max(e_l, e_{l'}) \ge 3$, then $\mathbf{1}_{\Lambda_k} = (c_l - c_{l'})\tau_l$ on $\{x \notin U_{\le T_*} : \{m \in H : x \in A_m\} = \{l, l'\}\}$, and $\mathbf{1}_{\Lambda_k}$ is constant there.

## Description

True core of S3333 item 1, together with S3925 (3-cells) and S3673 (4-cells). The statement is elementary: fixing all relative phases on a full-web cell makes the sum a single phase times a constant. What the locks of S2342, S3750, S3660, S3665 add is that a whole cell or branch is such a slice. For a deep 2-cell the slice is the whole full-web cell, since $\tau_{l'} = -\tau_l$.

The "polynomial-method degree barrier $3(e - 2)$" of S3333 names no ledger object and is not claimed here.

Proof: on $\Omega$ no piece of $L$ or $H \setminus Q$ is active, so the indicator is $\sum_{l \in Q} c_l\tau_l = C\tau_{l_0}$. If $C \ne 0$ all values are non-zero, hence $1$. The last clause is S2342(2).

## Evidence

`attacks/round38-prove/P03-note.md`, sections S4347 and S3333.

## History

- 2026-10-31 created in round 38 by agent P03, true core of S3333 item 1.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q06.md`): Correct. Off $U$ only pieces of $Q$ are active, so the indicator is $C\tau_{l_0}$; non-zero means value $1$ everywhere. The 2-cell clause is S2342(2), and $l = l'$ is vacuous by S2240(2). |
- 2026-10-31 attacks/round38-prove/P03-report.md: true core of S3333 item 1.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
