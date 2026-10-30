---
id: S2801
slug: affine-hull-codim2-multiplicity-kraft-deep-3cells
title: Affine-hull codimension-2 puncture law and multiplicity-Kraft budget on deep 3-cells
kind: theorem
status: refuted
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
priority: high
tags: [k-general, carry, 2-adic, affine-hull, kraft-inequality, ov3, punctures]
uses: [S0425, S2401, S2420, S2480, S2486, S3800]
related: [S2108, S3801, S3802, S3803, S3804]
proofs: [attacks/round31-argon/26-point-anchored-hyperplane-ov3.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
created: 2026-10-22
date: 2026-10-22
superseded_by: S3800
statement_sha: 6d461f481aa6af74
---

## Statement

Let $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ be a realized deep 3-cell ($\Omega_T^\circ := C_T^{\mathrm{deep}} \cap (\Lambda_k \setminus \{0^n\}) \ne \emptyset$) with ordered depths $e_1 = e_2 > e_3$, and let
$$F_*(T) := \mathrm{aff}_{\mathbb{F}_2}(\Omega_T^\circ) \subseteq A_T, \qquad d_*(T) := \dim F_*(T)$$
be the affine hull of the realized layer points of $T$. For each $l \in H_{\mathrm{deep}} \setminus T$ with $B_l \cap F_*(T) \ne \emptyset$, let $P^*_l(T) := B_l \cap F_*(T)$ and $c^*_l(T) := \mathrm{codim}_{F_*(T)}(P^*_l(T))$.

1. (**Universal codimension-2 puncture law and leader-pair phase lock on $F_*(T)$**) Every active deep puncture inside $F_*(T)$ has codimension
   $$c^*_l(T) = \mathrm{codim}_{F_*(T)}(B_l \cap F_*(T)) \ge 2 \qquad \forall\, l \in H_{\mathrm{deep}} \setminus T \text{ with } B_l \cap F_*(T) \ne \emptyset.$$
   Moreover, the leader-pair phase-locking hyperplane $H_{12}^{\mathrm{par}} := \{x \in A_T : \lambda_{l_1}(x) - \lambda_{l_2}(x) \equiv b_{12} \pmod 2\}$ contains $\Omega_T^\circ$, and therefore contains its affine hull $F_*(T)$ identically: $(\lambda_{l_1} - \lambda_{l_2})|_{F_*(T)} \equiv b_{12} \pmod 2$.

2. (**Multiplicity-Kraft identity on subflats**) For any affine subflat $F \subseteq A_T$ and any point $x \in F$, let $m_{\mathrm{ext}}(x) := |\{l \in H_{\mathrm{deep}} \setminus T : x \in B_l\}| = |T_{\mathrm{deep}}(x)| - 3$. Then the active punctures on $F$ satisfy the exact Multiplicity-Kraft identity
   $$\sum_{l \in H_{\mathrm{deep}} \setminus T : B_l \cap F \ne \emptyset} 2^{-\mathrm{codim}_F(B_l \cap F)} = \frac{1}{|F|} \sum_{x \in F \cap \mathrm{Ov}_4(H_{\mathrm{deep}})} \bigl(|T_{\mathrm{deep}}(x)| - 3\bigr).$$

3. (**Bounded-overlap Kraft budget and unpunctured subflat existence**) Suppose $\max_{x \in F_*(T)} |T_{\mathrm{deep}}(x)| \le r$ (so $F_*(T) \cap \mathrm{Ov}_{r+1}(H_{\mathrm{deep}}) = \emptyset$). Then on every affine subflat $F \subseteq F_*(T)$,
   $$\sum_{l \in H_{\mathrm{deep}} \setminus T : B_l \cap F \ne \emptyset} 2^{-\mathrm{codim}_F(B_l \cap F)} \le (r - 3) \frac{|F \cap \mathrm{Ov}_4(H_{\mathrm{deep}})|}{|F|} \le r - 3.$$
   In particular, in the Overlap-4-Clean regime ($r = 4$, i.e., $F_*(T) \cap \mathrm{Ov}_5(H_{\mathrm{deep}}) = \emptyset$), all active punctures $P^*_l(T)$ ($l \in H_{\mathrm{deep}} \setminus T$) are pairwise disjoint inside $F_*(T)$, their Kraft sum is at most $\frac{|F_*(T) \cap \mathrm{Ov}_4(H_{\mathrm{deep}})|}{|F_*(T)|} < 1$, the number of codimension-2 punctures in $F_*(T)$ is at most $3$, and if $\frac{|F_*(T) \cap \mathrm{Ov}_4(H_{\mathrm{deep}})|}{|F_*(T)|} \le 2^{-s}$ ($s \ge 1$) then every active puncture has $c^*_l(T) \ge s$ and $F_*(T)$ contains an unpunctured affine subflat $W \subseteq F_*(T) \setminus \bigcup_{l \notin T} B_l$ of codimension at most $1$ in $F_*(T)$.

## Proof Sketch

(1) If $c^*_l(T) = 0$, then $F_*(T) \subseteq B_l$, so $\Omega_T^\circ \subseteq B_l$, contradicting $\Omega_T^\circ \subseteq C_T^{\mathrm{deep}}$. If $c^*_l(T) = 1$, `S2484(1)` shows $\Omega_T^\circ \subseteq F_*(T) \setminus P^*_l(T)$, which is a single complement affine hyperplane of $F_*(T)$, contradicting $F_*(T) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_T^\circ)$. Since $\Omega_T^\circ \subseteq H_{12}^{\mathrm{par}}$ (`S2401`) and $H_{12}^{\mathrm{par}}$ is an affine flat over $\mathbb{F}_2$, $F_*(T) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_T^\circ) \subseteq H_{12}^{\mathrm{par}}$.
(2) By `S2486(1)`, $\sum_{l \notin T} \mathbf{1}_{B_l \cap F}(x) = |T_{\mathrm{deep}}(x)| - 3$ on $F$; summing over $x \in F$ and dividing by $|F|$ gives the identity since $|B_l \cap F|/|F| = 2^{-\mathrm{codim}_F(B_l \cap F)}$.
(3) When $r=4$, at most one $l \notin T$ can contain any $x \in F_*(T)$, so the punctures $P^*_l(T)$ are pairwise disjoint and at most $3$ can have size $2^{d_*(T)-2}$ since $\Omega_T^\circ \ne \emptyset$. Full details in `attacks/round31-argon/26-point-anchored-hyperplane-ov3.md`, Section 2.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-X1.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-X1.md`): Wrong. Last clause of (3) is false: two disjoint codimension-2 punctures lie in no common hyperplane (E3). The lock in (1) needs $\Omega_T^\circ$ off $U_{\le T_*}$. Hull law, identity and budget hold. |
- 2026-10-30 attacks/round35-repair/W2-B-report.md: clause 1 on in-layer $\Omega_T^\circ$; F1: last clause of (3), the unpunctured subflat of codimension at most 1, is in no proof: a gap, not a refutation.
- 2026-10-30 attacks/round35-repair/W3-C-report.md: refuted per attacks/round35-repair/referee-X1.md; hull law is S3800, S3801, identity S3802, budget S3803, S3804; last clause of (3) false, no user; lock is S2401 off $U_{\le T_*}$.
