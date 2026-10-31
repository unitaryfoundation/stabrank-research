---
id: S2824
aliases: [S2824]
kind: theorem
title: "Universal codimension-(k+1) pivot-pinned outside-layer subflats in Dicke layer hulls and maximal-monomial restriction lemma"
status: refereed
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N11.md]
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S2820, S4090, S4101]
related: [S0338, S0351, S2149, S2822, S2823, S2825, S2826]
proofs: [attacks/round31-argon/27-layer-hull-compression-k2-k3.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [dicke, layer-hull, rref-pivots, outside-layer-subflat, reed-muller, maximal-monomial]
statement_sha: 81d30fd6a0986bf5
---

## Statement

Let $A \subseteq \mathbb{F}_2^n$ be any affine flat with $k$-layer hull $A^{(k)} = \mathrm{aff}(A \cap \Lambda_k)$ of dimension $d = d^{(k)}(A) \ge k + 1$ ($k \ge 1$), and let $P \subseteq V_{\mathrm{var}}(A^{(k)})$ ($|P| = d$) be any RREF pivot coordinate set of $A^{(k)}$ so that the coordinate projection $\pi_P : A^{(k)} \to \mathbb{F}_2^P$ is an affine bijection.

1. **(Universal Codimension-$(k+1)$ 100%-Outside-Layer Subflats):** For every $(k+1)$-element subset $I_+ \in \binom{P}{k+1}$ of the pivot coordinates, the affine subflat
   $$F_{I_+}(A^{(k)}) := \big\{y \in A^{(k)} : y_i = 1 \ \forall i \in I_+\big\} = \pi_P^{-1}\big(\{1\}^{I_+} \times \mathbb{F}_2^{P \setminus I_+}\big) \subseteq A^{(k)} \subseteq A$$
   has exact dimension $d^{(k)}(A) - (k + 1)$ (exact codimension $k + 1$ in $A^{(k)}$) and satisfies
   $$F_{I_+}(A^{(k)}) \subseteq \Lambda_{k+2} \cup \Lambda_{k+4} \cup \dots \subseteq A^{(k)} \setminus \Lambda_k, \qquad F_{I_+}(A^{(k)}) \cap \Lambda_{\le k+1} = \emptyset.$$
   In particular:
   - at $k = 2$ ($d^{(2)}(A) \ge 3$): $\dim F_{I_+}(A^{(2)}) = d^{(2)}(A) - 3$ and $F_{I_+}(A^{(2)}) \subseteq \Lambda_{\ge 4} \subseteq A^{(2)} \setminus \Lambda_2$;
   - at $k = 3$ ($d^{(3)}(A) \ge 4$): $\dim F_{I_+}(A^{(3)}) = d^{(3)}(A) - 4$ and $F_{I_+}(A^{(3)}) \subseteq \Lambda_{\ge 5} \subseteq A^{(3)} \setminus \Lambda_3$;
   - at $k = 5$ ($d^{(5)}(A) \ge 6$): $\dim F_{I_+}(A^{(5)}) = d^{(5)}(A) - 6$ and $F_{I_+}(A^{(5)}) \subseteq \Lambda_{\ge 7} \subseteq A^{(5)} \setminus \Lambda_5$.

2. **(Maximal-Monomial Pivot-Pinning Restriction Lemma):** Let $Q : A^{(k)} \to \mathbb{F}_2$ be any non-zero polynomial of degree $\deg(Q) = r \ge 0$, and suppose $d = d^{(k)}(A) \ge k + 1 + r$. Viewing $\widetilde{Q} := Q \circ \pi_P^{-1} : \mathbb{F}_2^P \to \mathbb{F}_2$ as a multilinear polynomial of degree $r$ and choosing any maximal-degree monomial $\prod_{j \in S_*} z_j$ in $\widetilde{Q}$ ($S_* \subseteq P$, $|S_*| = r$), for every $(k+1)$-subset $I_+ \subseteq P \setminus S_*$:
   - the restricted polynomial $Q|_{F_{I_+}(A^{(k)})}$ is non-zero and has exact degree $\deg(Q|_{F_{I_+}(A^{(k)})}) = r$;
   - by the Reed–Muller minimum distance bound on the single affine flat $F_{I_+}(A^{(k)})$ of dimension $d^{(k)}(A) - k - 1$,
     $$\big|\big\{y \in F_{I_+}(A^{(k)}) : Q(y) = 1\big\}\big| \ge 2^{d^{(k)}(A) - k - 1 - r}.$$

## Description

Combines the RREF pivot bijection on $A^{(k)}$ with universal parity confinement $|y| \equiv k \pmod 2$ (`S2820`) to show that pinning any $k + 1$ pivot coordinates $I_+ \subseteq P$ to $1$ defines a codimension-$(k+1)$ affine subflat $F_{I_+}(A^{(k)}) \subseteq A^{(k)}$ that lies $100\%$ in $\Lambda_{\ge k+2} \subseteq A^{(k)} \setminus \Lambda_k$, and choosing $I_+ \subseteq P \setminus S_*$ disjoint from a maximal monomial $S_*$ of $Q$ preserves the exact degree of $Q$ on $F_{I_+}(A^{(k)})$ without subtracting $D_k(d)$.

## Evidence

Proved in `attacks/round31-argon/27-layer-hull-compression-k2-k3.md` (§4, Theorem 4.1) and verified in `scripts/r31_27_layer_hull_check.py`.

## History

- 2026-10-22 created in Round 31 Wave 2 by Agent 27.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N11.md`): Minor. Both clauses proved. S0425 does not state Reed-Muller distance, which is classical; same layer-inside-hull chain. |
- 2026-10-30 attacks/round36-referee/Z2-report.md: uses the pivot bijection of S2420(1), which stands; re-pointed to S4090. S2421 never invoked (attacks/round36-referee/referee-N11.md).
- 2026-10-30 Only the hull definition and S4101(1) are used. See attacks/round36-referee/Z3-report.md.
- 2026-10-30 attacks/round36-referee/Z7-report.md: S0425 is about $a_{\max}$; Reed-Muller distance is classical (attacks/round36-referee/referee-N11.md).
