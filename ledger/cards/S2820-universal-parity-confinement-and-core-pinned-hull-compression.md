---
id: S2820
aliases: [S2820]
kind: lemma
title: "Universal parity-hyperplane confinement, free-cone vanishing, and core-pinned active-coordinate compression of Dicke layer hulls"
status: refereed
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N11.md]
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S2560, S4090, S4101]
related: [S0338, S0351, S1125, S2821, S2822, S2824]
proofs: [attacks/round31-argon/27-layer-hull-compression-k2-k3.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [Dicke, layer-hull, parity-hyperplane, free-cone-vanishing, active-support, core-pinning]
statement_sha: 8f23db57b1fe0ebb
---

## Statement

Let $A \subseteq \mathbb{F}_2^n$ be an affine flat with $A \cap \Lambda_k \ne \emptyset$ ($k \ge 1$), and let $A^{(k)} := \mathrm{aff}(A \cap \Lambda_k) \subseteq A$ be its $k$-layer hull of dimension $d := d^{(k)}(A) = \dim A^{(k)} \le \dim A$.

1. **(Low-Even-Weight Basis of $\mathrm{dir}(A^{(k)})$):** Choose $d + 1$ affinely independent vectors $x_0, x_1, \dots, x_d \in A \cap \Lambda_k$ spanning $A^{(k)}$. Then $A^{(k)} = x_0 + W^{(k)}$, where $W^{(k)} := \mathrm{dir}(A^{(k)})$ has basis $v_1, \dots, v_d$ given by $v_r := x_r + x_0$, and every basis vector $v_r$ has even Hamming weight in $\{2, 4, \dots, 2k\}$:
   $$|v_r| = |x_r + x_0| = 2\big(k - |\mathrm{supp}(x_r) \cap \mathrm{supp}(x_0)|\big) \in \{2, 4, \dots, 2k\} \qquad \forall r \in \{1, \dots, d\}.$$

2. **(Universal Parity-Hyperplane Confinement, Free-Cone Vanishing, and Odd-$k$ Origin Avoidance):** Every direction vector $w \in W^{(k)}$ has even Hamming weight ($|w| \equiv 0 \pmod 2$), and every point $y \in A^{(k)}$ satisfies
   $$|y| \equiv k \pmod 2 \qquad \big(A^{(k)} \subseteq H_{\mathrm{par}}^{(k)} := \{y \in \mathbb{F}_2^n : |y| \equiv k \pmod 2\}\big).$$
   Consequently, the free coordinate class $C_0(A^{(k)}) = \{i \in [n] : e_i \in W^{(k)}\}$ (`S2560`) is empty for every flat $A$ and every $k \ge 1$:
   $$C_0(A^{(k)}) = \emptyset \quad \text{and} \quad s_0(A^{(k)}) = 0,$$
   and whenever $k$ is odd ($k \in \{1, 3, 5, \dots\}$), the origin never lies in $A^{(k)}$ ($0 \notin A^{(k)}$).

3. **(Core-Pinned Active-Coordinate Compression and Layer-Index Drop):** Partition $[n] = F_0(A^{(k)}) \sqcup F_1(A^{(k)}) \sqcup V_{\mathrm{var}}(A^{(k)})$ into zero-fixed coordinates $F_0(A^{(k)}) := \{i \in [n] : \forall y \in A^{(k)},\ y_i = 0\} = [n] \setminus V_k(A)$, one-fixed core coordinates $F_1(A^{(k)}) := \{i \in [n] : \forall y \in A^{(k)},\ y_i = 1\} = \bigcap_{x \in A \cap \Lambda_k} \mathrm{supp}(x)$ of size $r_1 := |F_1(A^{(k)})| \in \{0, 1, \dots, k\}$, and variable coordinates $V_{\mathrm{var}}(A^{(k)}) := \bigcup_{w \in W^{(k)}} \mathrm{supp}(w) = V_k(A) \setminus F_1(A^{(k)})$. Then
   $$|V_{\mathrm{var}}(A^{(k)})| \le (k - r_1)\big(d^{(k)}(A) + 1\big), \qquad |V_k(A)| = r_1 + |V_{\mathrm{var}}(A^{(k)})| \le (k - r_1) d^{(k)}(A) + k,$$
   and projecting onto $V_{\mathrm{var}}(A^{(k)})$ identifies $A \cap \Lambda_k$ with a $(k - r_1)$-layer section of a $d^{(k)}(A)$-dimensional flat in $\mathbb{F}_2^{V_{\mathrm{var}}(A^{(k)})}$, yielding
   $$|A \cap \Lambda_k| \le \min\!\left(D_{k - r_1}\big(d^{(k)}(A)\big),\; \binom{|V_{\mathrm{var}}(A^{(k)})|}{k - r_1}\right) \le \min\!\left(D_{k - r_1}\big(d^{(k)}(A)\big),\; \binom{(k - r_1)(d^{(k)}(A) + 1)}{k - r_1}\right).$$
   In particular, whenever $r_1 \ge 1$, $|A \cap \Lambda_k| \le D_{k-1}(d^{(k)}(A))$.

## Description

Establishes that passing from any affine flat $A$ to its $k$-layer hull $A^{(k)} = \mathrm{aff}(A \cap \Lambda_k)$ automatically confines $A^{(k)}$ to the parity hyperplane $\{y : |y| \equiv k \pmod 2\}$, forces $C_0(A^{(k)}) = \emptyset$ for all $k \ge 1$ and $0 \notin A^{(k)}$ for all odd $k$, and drops the effective layer index from $k$ to $k - r_1$ whenever $r_1 = |F_1(A^{(k)})| \ge 1$ coordinates are fixed to $1$ on $A^{(k)}$.

## Evidence

Proved in `attacks/round31-argon/27-layer-hull-compression-k2-k3.md` (§1, Lemma 1.1) and verified computationally in `scripts/r31_27_layer_hull_check.py`.

## History

- 2026-10-22 created in Round 31 Wave 2 by Agent 27.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N11.md`): Correct. Parity of $x_r+x_0$, constancy of coordinates on the hull, and S2420(1) on the projected flat give all three clauses; checked at $d=0$, $r_1=k$. |
- 2026-10-30 attacks/round36-referee/Z2-report.md: clause 3 uses S2420(1) on the projected flat (attacks/round36-referee/referee-N11.md), which stands; re-pointed to S4090.
- 2026-10-30 S2540 never invoked (N11); hull definition and $A\cap\Lambda_k=A^{(k)}\cap\Lambda_k$ are S4101(1). See attacks/round36-referee/Z3-report.md.
- 2026-10-30 attacks/round36-referee/Z7-report.md: S2140 never invoked and S0047 not needed, the pivot bound does the work (attacks/round36-referee/referee-N11.md).
