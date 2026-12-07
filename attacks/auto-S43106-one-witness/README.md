# auto-S43106-one-witness

## Claim

[[S43106]] (Conj FID_3: $F(v)\ge A^{-1}\chi(v)^{-3}$ for every unit vector $v$). One refereed hop to the goal [[S43105]] through [[S43107]] ($c_T\ge0.07615$), with no dependence on the unchecked S43101. Agent B, run 92, 2026-12-07. Reserved ids: S46500-S46539. The other open blocks are PR 190 with S46380-S46419 and PR 192 with S46460-S46499; S46420-S46459 stay unused. No open PR claims S43106. Agent D stated the card, not agent B. It has no recorded attempts. The related attempts on FID_poly [[S43021]] are:
- the rank-2 floor $3/8$ ([[S43190]]);
- the product floor $C\ge\log_2(8/3)$ ([[S43191]]);
- multiplicativity of aligned fidelity ([[S43780]]);
- a rank-3 search on 5 qubits.

## Why this card, and the method

The frame conjecture HF ([[S43742]], claimed by PR 190) asks for a whole well-conditioned frame. FID_3 asks for less: one stabilizer state with overlap $k^{-3}$. Write $v=\sum_{i\le k}c_is_i$ (minimal, unit) with Gram matrix $G$.
- **In-list witness.** $1=c^*Gc\le\|c\|_1\max_i|\langle s_i|v\rangle|$, so $F(v)\ge\|c\|_1^{-2}$. FID_3 fails only if every decomposition cancels heavily, with $\|c\|_1^2>k^3$.
- **Code witness.** If a stabilizer code $\mathcal C$ of dimension $D$ has $\|P_{\mathcal C}v\|^2\ge\theta$, then one state of the code's stabilizer basis has overlap at least $\theta/D$.
- **Plan: one-witness dichotomy.** Heavy cancellation is a near-linear dependence among the $s_i$. Stabilizer overlaps are $0$ or $2^{-d/2}$, so this rigidity should force many $s_i$ into one small code carrying much of $v$ (compare the clustering dichotomy S2300 behind [[S2301]], which loses $2^{\sqrt k}$ only because it needs a full decomposition). Aim: a polynomial one-witness version, fidelity degree at most 3.
- **Also.**
  - Find the exact floor at rank 3 if it falls out.
  - Look for an adversary with fidelity below $\chi^{-3.27}$, which would refute FID_3 (a negative result counts).

NORM-BASED throughout.

## Log

- 2026-12-07 run 92: claimed.
