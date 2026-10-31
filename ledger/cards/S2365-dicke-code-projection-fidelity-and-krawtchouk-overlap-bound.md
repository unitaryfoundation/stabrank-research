---
id: S2365
slug: dicke-code-projection-fidelity-and-krawtchouk-overlap-bound
title: Dicke Code Projection Fidelity and Krawtchouk Overlap Bound
kind: proposition
status: refuted
priority: normal
tags:
  - dicke-states
  - stabilizer-fidelity
  - stabilizer-codes
  - krawtchouk-polynomials
  - extent-recurrence
uses: [S0001, S0303, S1640, S1641, S2360]
used_by: []
related:
  - S0047
  - S0314
  - S0543
  - S2362
  - S2363
sources:
  - path: attacks/round31-argon/04-telescoping-block-elimination-dicke.md
    anchor: "#prop-61"
created: 2026-04-19
updated: 2026-04-19
proofs: [attacks/round31-argon/04-telescoping-block-elimination-dicke.md]
round: attacks/round31-argon
date: 2026-10-22
superseded_by: S4232
statement_sha: 4a9f986f7cfc8898
---

## Statement

Let $|D^n_k\rangle = \binom{n}{k}^{-1/2} \mathbf{1}_{\Lambda_k(\mathbb{F}_2^n)}$ be the normalized $n$-qubit Dicke state of Hamming weight $k$ ($1 \le k \le n/2$), and let $\mathcal{C} \subseteq (\mathbb{C}^2)^{\otimes n}$ be any $[n, n-m]$ stabilizer code of dimension $d = 2^{n-m}$ with orthogonal projector $P_{\mathcal{C}}$. Then:

1. **(Universal Stabilizer-Fidelity Code Overlap Bound).** Since every stabilizer code $\mathcal{C}$ of dimension $d$ possesses an orthonormal basis of $d$ stabilizer states $|\sigma_1\rangle, \dots, |\sigma_d\rangle \in \mathcal{S}_n$, the code projection fidelity $\alpha(\mathcal{C}) := \|P_{\mathcal{C}}|D^n_k\rangle\|_2^2$ satisfies
   $$\alpha(\mathcal{C}) = \sum_{i=1}^d |\langle \sigma_i | D^n_k \rangle|^2 \le d \cdot F_{\mathcal{S}}(|D^n_k\rangle) \le d \cdot \binom{n}{k}^{-1} \max_{0 \le r \le k} 2^{-r} \binom{k}{r} \le d \cdot C_k \binom{n}{k}^{-1},$$
   where $F_{\mathcal{S}}(|D^n_k\rangle) = \sup_{\sigma \in \mathcal{S}_n} |\langle \sigma | D^n_k \rangle|^2$ is the stabilizer fidelity (`S0065`, `S1641`) and $C_k = \max_{0 \le r \le k} 2^{-r}\binom{k}{r} = \Theta(k^{-1/2} (3/2)^k) \le 1$ (in fact $C_k = 1$ for $1 \le k \le 2$ and $C_k < 1$ for $k=1$).

2. **(Sharpened Krawtchouk Overlap Bound for Diagonal Flat Codes).** If $H_{\mathcal{C}} \le \mathcal{Z}_n$ is a diagonal Pauli subgroup so that $P_{\mathcal{C}} = \mathbf{1}_{A_{\mathcal{C}}}$ is the indicator projector of an affine $(n-m)$-flat $A_{\mathcal{C}} = x_0 + V_{\mathcal{C}} \subseteq \mathbb{F}_2^n$ of minimum non-zero weight $d_{\mathcal{C}} = \min_{v \in V_{\mathcal{C}}\setminus\{0\}} \operatorname{wt}(v)$ and weight-2 count $\sigma(A_{\mathcal{C}}) = |\{v \in V_{\mathcal{C}} : \operatorname{wt}(v) = 2\}|$, then by `S1640(b)`,
   $$\alpha(\mathcal{C}) = \frac{|A_{\mathcal{C}} \cap \Lambda_k|}{\binom{n}{k}} \le \binom{n}{k}^{-1} \left(1 + \left(\frac{k}{2} + \frac{1}{k}\right)\sigma(A_{\mathcal{C}})\right) D_{k-1}(d_{\mathcal{C}}),$$
   where $D_{k-1}(d_{\mathcal{C}}) = \max_{s} |\mathcal{C}_{\mathrm{bin}}(s, d_{\mathcal{C}})|$ is the maximum size of a binary code of length $\le k-1$ and minimum distance $d_{\mathcal{C}}$. In particular, if $d_{\mathcal{C}} \ge 3$ ($\sigma(A_{\mathcal{C}}) = 0$), then $\alpha(\mathcal{C}) \le 2^{k-1}\binom{n}{k}^{-1}$ is completely independent of the code dimension $d = 2^{n-m}$.

3. **(Inserted into the Sharp Sinha--Lovitz and Telescoping Extent Recurrences).** Substituting $\alpha = \alpha(\mathcal{C}) \le \alpha_{\max} := \min\{1, d C_k \binom{n}{k}^{-1}\}$ into Theorem 1.1 (`S2360(2)`--`(3)`) yields:
   - For the non-identity uniform Pauli average (`S2360(2)`):
     $$\Lambda_S(|D^n_k\rangle) \le d\sqrt{\alpha_{\max}} + \sqrt{(2 - 2^{1-m})b(1 - \alpha_{\max})} \le d^{3/2} C_k^{1/2} \binom{n}{k}^{-1/2} + \sqrt{(2 - 2^{1-m})b}.$$
   - For the greedy $m$-branch telescoping decomposition (`S2360(3)`):
     $$\Lambda_S(|D^n_k\rangle) \le \sqrt{d\alpha_{\max}} + C_m \sqrt{b(1 - \alpha_{\max})} \le d C_k^{1/2}\binom{n}{k}^{-1/2} + C_m\sqrt{b}.$$
   Whenever $d = o\left(\binom{n}{k}^{1/3}\right)$ (in the uniform average) or $d = o\left(\binom{n}{k}^{1/2}\right)$ (in the orthogonal basis bound $\Lambda_S(P_{\mathcal{C}}v) \le \sqrt{d}\|P_{\mathcal{C}}v\|$), the code projection term $P_{\mathcal{C}}|D^n_k\rangle$ contributes $o(1)$ to the stabilizer extent of $|D^n_k\rangle$, proving that nearly $100\%$ of the Dicke state's norm and extent always resides in the complement $(I - P_{\mathcal{C}})|D^n_k\rangle$.

## Proof

1. Any $[n, n-m]$ stabilizer code $\mathcal{C}$ is isomorphic to $(\mathbb{C}^2)^{\otimes(n-m)}$ via a Clifford unitary $U_{\mathcal{C}}$, so the images $U_{\mathcal{C}}|x\rangle$ ($x \in \mathbb{F}_2^{n-m}$) form an orthonormal basis of $\mathcal{C}$ consisting of $d = 2^{n-m}$ pure stabilizer states $|\sigma_1\rangle, \dots, |\sigma_d\rangle \in \mathcal{S}_n$. Thus $\|P_{\mathcal{C}}|D^n_k\rangle\|_2^2 = \sum_{i=1}^d |\langle \sigma_i | D^n_k \rangle|^2 \le d \sup_{\sigma \in \mathcal{S}_n} |\langle \sigma | D^n_k \rangle|^2$. By the Bravyi--Smith--Smolin / quadratic phase bound (`S0065`, `S1641`), $|\langle \sigma | D^n_k \rangle|^2 \le \binom{n}{k}^{-1} \max_{0 \le r \le k} 2^{-r}\binom{k}{r} = C_k \binom{n}{k}^{-1}$.

2. When $H_{\mathcal{C}} \le \mathcal{Z}_n$, $P_{\mathcal{C}} = \mathbf{1}_{A_{\mathcal{C}}}$ is diagonal in the computational basis, so $\|P_{\mathcal{C}}|D^n_k\rangle\|_2^2 = \binom{n}{k}^{-1} |A_{\mathcal{C}} \cap \Lambda_k|$. Applying the Affine Flat Slice Bound of `S1640(b)` directly to $A_{\mathcal{C}}$ gives $|A_{\mathcal{C}} \cap \Lambda_k| \le (1 + (\frac{k}{2} + \frac{1}{k})\sigma(A_{\mathcal{C}})) D_{k-1}(d_{\mathcal{C}})$. When $d_{\mathcal{C}} \ge 3$, $\sigma(A_{\mathcal{C}}) = 0$ and $D_{k-1}(d_{\mathcal{C}}) \le 2^{k-1}$.

3. Direct substitution of $\alpha = \alpha(\mathcal{C}) \le \alpha_{\max}$ and $1 - \alpha \le 1$ into the bounds of `S2360(2)` and `S2360(3)`.

## Notes

- Proposition 6.1 explains why Sinha--Lovitz code-projection steps cannot absorb a non-negligible fraction of the Dicke state $|D^n_k\rangle$ unless the code dimension $d = 2^{n-m}$ is itself on the order of $\binom{n}{k}^{1/2}$ (or $\Omega(n^{k-1})$ for diagonal flats with weight-2 directions).

## Evidence

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N49.md`, under this card.

## History

- 2026-10-30 S0065 does not contain the fidelity bound cited in clause 1; attacks/round36-referee/Y1-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N49.md`): Wrong. Clause 1: $(|e_1\rangle+|e_2\rangle)/\sqrt2$ gives $\alpha=2/n>1/n$. Clause 2: three disjoint edges, $d_{\mathcal C}=4$, count $3>2$. Clause 3: $W_2$. Sealed text differs from route Prop 6.1, which holds. |
- 2026-10-31 Three clauses fail against explicit examples, attacks/round36-referee/referee-N49.md; the sealed text is not the route's Proposition 6.1, which stands in S4232; attacks/round36-referee/Y7-report.md.
