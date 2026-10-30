---
id: S3481
title: Layer-hull compression, parity confinement, and distance-4 even hull quotient code synthesis
kind: theorem
status: refuted
referees: []
priority: high
tags: [dicke-state, layer-hull-compression, parity-confinement, distance-4-code, outside-subflat, synthesis]
uses: [S0425, S2420, S2541, S2560, S2820, S2821, S2824, S2825, S3187]
related: [S0045, S2149, S3480, S3482, S0001, S0004, S0041]
proofs: [attacks/round32-krypton/12-writeup-dicke-hull-codes-and-sunflowers.md, writeup/dicke_hull_codes_and_sunflowers.tex]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S2821
statement_sha: 26c8932c0cd6e6f2
---

## Statement

Let $A \subseteq \mathbb{F}_2^n$ be an affine flat with $A \cap \Lambda_k \neq \emptyset$, and define its layer-$k$ affine hull $A^{(k)} := \operatorname{aff}_{\mathbb{F}_2}(A \cap \Lambda_k) = x_0 + W^{(k)}(A)$ of dimension $d^{(k)}(A) := \dim W^{(k)}(A) \le d(A)$, where $x_0 \in A \cap \Lambda_k$ and $W^{(k)}(A) := \operatorname{span}_{\mathbb{F}_2}\{x+y : x,y \in A \cap \Lambda_k\}$. Without loss of generality assume $\operatorname{supp}(A \cap \Lambda_k) = [n]$. Then:

1. **Exact Slice Preservation (`S2820`)**: $A^{(k)} \cap \Lambda_k = A \cap \Lambda_k$ and $M_k(A^{(k)}) = M_k(A)$.

2. **Parity Confinement, Odd-$k$ Origin Avoidance, and Pure 2-Part Hull Decomposition (`S2821`, `S2824`, `S3187`)**:
   - $W^{(k)}(A) \subseteq \operatorname{Even}(\mathbb{F}_2^n)$, so every $x \in A^{(k)}$ satisfies $|x| \equiv k \pmod 2$. In particular, $A^{(k)} \cap \Lambda_j = \emptyset$ whenever $j \not\equiv k \pmod 2$, and for every odd $k \ge 1$, $0 \notin A^{(k)}$ is strictly origin-avoiding ($A^{(k)} \cap \Lambda_0 = \emptyset$).
   - Every free coordinate disappears in the layer hull: $U_{\mathrm{free}}(A^{(k)}) = \emptyset$ and $r(A^{(k)}) = 0$. Consequently, $A^{(k)}$ admits the pure 2-part factorization
     $$
     A^{(k)} = \{1\}^{C_{\mathrm{fix}}^{(1)}(A^{(k)})} \times A_{\mathrm{rest}}^{(k)}, \qquad [n] = C_{\mathrm{fix}}^{(1)}(A^{(k)}) \sqcup \bigsqcup_{\alpha=1}^{q^{(k)}(A)} C_\alpha(A^{(k)}),
     $$
     where $C_{\mathrm{fix}}^{(1)}(A^{(k)}) = \{i \in [n] : x_i = 1 \;\forall x \in A \cap \Lambda_k\}$ and $C_\alpha(A^{(k)})$ ($1 \le \alpha \le q^{(k)}(A)$) are the non-constant hull swap classes of sizes $s_\alpha^{(k)} = |C_\alpha(A^{(k)})| \ge 1$. Moreover, if the ambient flat $A$ has a free cone $U_{\mathrm{free}}(A)$ of size $r \ge 2$ and $\max_{x \in A \cap \Lambda_k} |x|_{C_{\mathrm{rest}}(A)}| = k$, then $U_{\mathrm{free}}(A)$ compresses inside $A^{(k)}$ into an even-parity swap class of size $r$ (or splits into swap pairs when $k=2$).

3. **Distance-4 Even Hull Quotient Code (`S2825`)**: Let $\pi^{(k)}: A_{\mathrm{rest}}^{(k)} \xrightarrow{\sim} \bar{A}^{(k)} = \bar{x}_0 + \bar{W}^{(k)} \subseteq \mathbb{F}_2^{q^{(k)}(A)}$ be the hull swap-class quotient isomorphism, let $I_{\mathrm{odd}} := \{\alpha : s_\alpha^{(k)} \equiv 1 \pmod 2\}$ and $I_{\mathrm{even}} := \{\alpha : s_\alpha^{(k)} \equiv 0 \pmod 2\}$, and define the even-class restriction map $\rho_{\mathrm{even}}: \bar{W}^{(k)} \to \mathbb{F}_2^{I_{\mathrm{even}}}$. Its kernel $\bar{W}_0^{(k)} := \ker(\rho_{\mathrm{even}}) \subseteq \mathbb{F}_2^{I_{\mathrm{odd}}}$ is a linear binary even-weight code of minimum Hamming distance
   $$
   d_{\min}\!\left(\bar{W}_0^{(k)}\right) \ge 4.
   $$
   Specifically, when $s_\alpha^{(k)} = 1$ for all $\alpha$ (a simple hull), $\bar{A}^{(k)} = A_{\mathrm{rest}}^{(k)}$ is a translated binary code of minimum distance at least $4$ with $M_k(A) \le A(n, 4, k')$, where $k' = k - |C_{\mathrm{fix}}^{(1)}(A^{(k)})|$.

4. **Universal Codimension-$(k+1)$ Pivot-Pinned Outside-Layer Subflats (`S0425`, `S2420`, `S2541`, `S2824`)**: Suppose $d^{(k)}(A) \ge k+1$. Selecting any pivot set $I_+ = \{i_1,\dots,i_{k+1}\} \subseteq [n]$ of $k+1$ coordinates in distinct hull swap classes with linearly independent columns in $W^{(k)}(A)$, the subflat
   $$
   F_{I_+}(A^{(k)}) := \left\{ x \in A^{(k)} : x_{i_1} = x_{i_2} = \dots = x_{i_{k+1}} = 1 \right\} \subseteq A^{(k)}
   $$
   is nonempty, has relative codimension $\operatorname{codim}_{A^{(k)}}(F_{I_+}(A^{(k)})) = k+1$ (and dimension $d^{(k)}(A) - (k+1)$), and satisfies $F_{I_+}(A^{(k)}) \cap \Lambda_{\le k} = \emptyset$ and $F_{I_+}(A^{(k)}) \subseteq \Lambda_{\ge k+2} \cap \Lambda_{\equiv k \pmod 2}$.

## Proof

Full self-contained proofs of all four parts are given in Section 3.1 (Definition 3.1, Lemma 3.2, and Theorems 3.3, 3.4, 3.5, and 3.6) of [`writeup/dicke_hull_codes_and_sunflowers.tex`](../../../writeup/dicke_hull_codes_and_sunflowers.tex), synthesizing `S0425`, `S2420`, `S2541`, `S2820`, `S2821`, `S2824`, `S2825`, and `S3187`.

## Notes

- Compiled in Round 32 (`krypton`) by Agent 12 as Pillar 2 (Section 3.1) of `writeup/dicke_hull_codes_and_sunflowers.tex`.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 11 and 12, Agents 11 and 12): mixes S2560's identical-column quotient with S2821's even-swap classes; $d_{\min}\ge4$ fails under its reading

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-10-12-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-10-12-report.md: no successor; true clauses are S2820, S2821, S2824; the 'Moreover' is dropped.
