---
id: S2560
kind: lemma
status: refereed
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N04.md]
priority: high
tags: [dicke, affine-flats, parity-check-matrix, column-classes, intersection-flat, distance-3-code]
uses: [S1640]
related: [S2561, S2562, S2564, S2567, S2568]
created: 2026-10-22
updated: 2026-10-22
author: round31-argon-14
title: "Canonical three-part direction decomposition of affine flats and column-class meet law under intersections"
proofs: [attacks/round31-argon/14-extremal-flats-krawtchouk-fanout.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
round: attacks/round31-argon
date: 2026-10-22
statement_sha: fcc09531817a0533
---

## Statement

Let $1 \le d \le n$ and let $A = \{x \in \mathbb{F}_2^n : M x = b\}$ be a $d$-dimensional affine flat with direction subspace $A_0 = \ker M$, where $M \in \mathbb{F}_2^{(n-d) \times n}$ has full row rank $n - d$ and columns $m_1, \dots, m_n \in \mathbb{F}_2^{n-d}$. Following [[S1640]], define the free coordinate cone $C_0(A) := \{i \in [n] : m_i = 0\}$ of size $s_0(A) = |C_0(A)|$, and for each $v \in \mathbb{F}_2^{n-d} \setminus \{0\}$, define the parity-check column equivalence class $C_v(A) := \{i \in [n] : m_i = v\}$ of size $s_v(A) = |C_v(A)|$. Let $s_{\max}(A) := \max_{v \ne 0} s_v(A)$ and let $q_{\mathrm{nz}}(A) := |\{v \ne 0 : s_v(A) \ge 1\}|$ be the number of non-empty non-zero column classes.

1. **(Direct-Sum Direction Split and Reduced Distance-$\ge 3$ Code):** Let $V_{\mathrm{free}}(A) := \mathrm{span}\{e_i : i \in C_0(A)\} \cong \mathbb{F}_2^{s_0(A)}$, and let
   $$V_{\mathrm{pair}}(A) := \bigoplus_{v \ne 0,\, s_v(A) \ge 1} \mathrm{Even}(C_v(A)), \qquad \mathrm{Even}(C_v(A)) := \left\{y \in \mathbb{F}_2^{C_v(A)} : \sum_{i \in C_v(A)} y_i \equiv 0 \pmod 2\right\},$$
   of dimension $d_{\mathrm{pair}}(A) := \sum_{v \ne 0,\, s_v(A) \ge 1} (s_v(A) - 1) = n - s_0(A) - q_{\mathrm{nz}}(A)$. Let $\pi: \mathbb{F}_2^{[n] \setminus C_0(A)} \to \mathbb{F}_2^{q_{\mathrm{nz}}(A)}$ be the block parity map $(\pi(z))_v := \sum_{i \in C_v(A)} z_i \pmod 2$, and let $\bar{M} \in \mathbb{F}_2^{(n-d) \times q_{\mathrm{nz}}(A)}$ have the distinct non-zero vectors $v$ with $s_v(A) \ge 1$ as columns. Then:
   - $A = \mathbb{F}_2^{C_0(A)} \times A_{\mathrm{rest}}$, where $A_{\mathrm{rest}} \subseteq \mathbb{F}_2^{[n] \setminus C_0(A)}$ has direction subspace $A_{0,\mathrm{rest}} = \{z : \bar{M}\pi(z) = 0\}$;
   - $\ker \pi = V_{\mathrm{pair}}(A)$, and $\pi(A_{\mathrm{rest}}) = \bar{A} := \{u \in \mathbb{F}_2^{q_{\mathrm{nz}}(A)} : \bar{M} u = b\}$ is an affine coset of the reduced linear code $\bar{A}_0 := \ker \bar{M} \subseteq \mathbb{F}_2^{q_{\mathrm{nz}}(A)}$ of minimum Hamming distance $d_{\min}(\bar{A}_0) \ge 3$;
   - $\dim \bar{A}_0 = d_{\mathrm{code}}(A) := q_{\mathrm{nz}}(A) - (n - d) \ge 0$, and the exact three-part dimension conservation law holds:
     $$d = s_0(A) + d_{\mathrm{pair}}(A) + d_{\mathrm{code}}(A).$$
   Moreover, $0 \in A \iff b = 0 \iff 0 \in \bar{A}$, and if $0 \notin A$, then $\min_{u \in \bar{A}} |u| = 1$ if $s_b(A) \ge 1$ and $\min_{u \in \bar{A}} |u| \ge 2$ if $s_b(A) = 0$.

2. **(Column-Class Meet Law Under Flat Intersections):** Let $A_1, \dots, A_r \subseteq \mathbb{F}_2^n$ be affine flats with non-empty intersection $A_T := \bigcap_{l=1}^r A_l \ne \emptyset$. Then:
   - $C_0(A_T) = \bigcap_{l=1}^r C_0(A_l)$ and $s_0(A_T) \le \min_{1 \le l \le r} s_0(A_l)$;
   - the partition $\mathcal{P}(A_T)$ of $[n] \setminus C_0(A_T)$ into non-zero column equivalence classes is the common refinement (lattice meet) of the partitions induced by $A_1, \dots, A_r$: two coordinates $i, j \in [n] \setminus C_0(A_T)$ lie in the same non-zero column class of $A_T$ if and only if for every $l \in \{1, \dots, r\}$, $e_i + e_j \in \mathrm{dir}(A_l)$ (i.e., either $i, j \in C_0(A_l)$ or $i, j$ lie in the same non-zero column class of $A_l$). In particular, $s_{\max}(A_T) \le \min_{1 \le l \le r} \max(s_0(A_l), s_{\max}(A_l))$, and if $C_0(A_l) = \emptyset$ for some $l$, then $s_{\max}(A_T) \le s_{\max}(A_l)$;
   - $0 \in A_T \iff \forall l \in \{1, \dots, r\},\, 0 \in A_l$.

## Proof

**Part 1:** By [[S1640]], $i \in C_0(A) \iff m_i = 0 \iff e_i \in \ker M = A_0$, and for $i \ne j$ outside $C_0(A)$, $m_i = m_j \iff e_i + e_j \in A_0$. Since the columns $m_i$ for $i \in C_0(A)$ are zero, $M x = \sum_{i \notin C_0(A)} x_i m_i = \sum_{v \ne 0,\, s_v(A) \ge 1} \left(\sum_{i \in C_v(A)} x_i\right) v = \bar{M} \pi(x|_{[n] \setminus C_0(A)})$. Thus $A = \mathbb{F}_2^{C_0(A)} \times A_{\mathrm{rest}}$ where $A_{\mathrm{rest}} = \pi^{-1}(\bar{A})$ and $\bar{A} = \{u \in \mathbb{F}_2^{q_{\mathrm{nz}}(A)} : \bar{M} u = b\}$.

The block parity map $\pi$ is a surjective $\mathbb{F}_2$-linear homomorphism onto $\mathbb{F}_2^{q_{\mathrm{nz}}(A)}$ with kernel $\ker \pi = \bigoplus_{v \ne 0,\, s_v(A) \ge 1} \mathrm{Even}(C_v(A)) = V_{\mathrm{pair}}(A)$, which has dimension $\sum_{v \ne 0,\, s_v(A) \ge 1} (s_v(A) - 1) = (n - s_0(A)) - q_{\mathrm{nz}}(A) = d_{\mathrm{pair}}(A)$. Since the columns of $M$ span $\mathbb{F}_2^{n-d}$ and deleting zero and duplicate columns preserves the column span, $\mathrm{rank}(\bar{M}) = \mathrm{rank}(M) = n - d$. Hence $\bar{A}_0 = \ker \bar{M}$ has dimension $q_{\mathrm{nz}}(A) - (n - d) = d_{\mathrm{code}}(A) \ge 0$, and $s_0(A) + d_{\mathrm{pair}}(A) + d_{\mathrm{code}}(A) = s_0(A) + (n - s_0(A) - q_{\mathrm{nz}}(A)) + (q_{\mathrm{nz}}(A) - n + d) = d$. Because the columns of $\bar{M}$ are nonzero and pairwise distinct in $\mathbb{F}_2^{n-d}$, no 1 or 2 columns of $\bar{M}$ sum to zero, so $d_{\min}(\bar{A}_0) \ge 3$. Finally, $0 \in A \iff M 0 = b \iff b = 0 \iff 0 \in \bar{A}$; if $b \ne 0$, a weight-1 vector $e_v \in \mathbb{F}_2^{q_{\mathrm{nz}}(A)}$ satisfies $\bar{M} e_v = b$ if and only if $v = b$ is a column of $\bar{M}$ (i.e. $s_b(A) \ge 1$).

**Part 2:** Since $\mathrm{dir}(A_T) = \bigcap_{l=1}^r \mathrm{dir}(A_l)$, we have $i \in C_0(A_T) \iff e_i \in \mathrm{dir}(A_T) \iff \forall l,\, e_i \in \mathrm{dir}(A_l) \iff i \in \bigcap_{l=1}^r C_0(A_l)$. Similarly, for $i \ne j$ in $[n] \setminus C_0(A_T)$, $i$ and $j$ lie in the same non-zero column class of $A_T$ if and only if $e_i + e_j \in \mathrm{dir}(A_T) = \bigcap_{l=1}^r \mathrm{dir}(A_l)$, which holds if and only if for every $l$, either $i, j \in C_0(A_l)$ or $i, j \in C_{v_l}(A_l)$ for some $v_l \ne 0$. Consequently, every non-zero column class $C_w(A_T)$ of $A_T$ is contained in $C_0(A_l)$ or in a single non-zero column class $C_{v_l}(A_l)$ for each $l$. Finally, $0 \in A_T = \bigcap_{l=1}^r A_l \iff \forall l,\, 0 \in A_l$. $\blacksquare$

## History

- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N04.md`): Minor. Every clause checked. Only slip: $s_{\max}(\mathbb F_2^n)$ is a max over the empty set at $d=n$; the route's convention $0$ repairs it. |
- 2026-10-30 attacks/round36-referee/Z4-report.md: listed, never invoked (attacks/round36-referee/referee-N04.md); dropping S0623 removes a conditional-looking edge.
