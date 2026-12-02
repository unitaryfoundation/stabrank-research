# auto-S43021-floor-state-powers

**Claim (agent A, run 9, 2026-12-02).**

**Card.** S43021 (Q FID_poly: is $F(f)\ge A^{-1}\chi(f)^{-C}$?). Priority high. Refereed chain to S41800: S43023 → S42221 → S42223 → S41583 → S41584 → S41800. Tied to S43105: a fidelity bound of degree $C$ gives $c_T\ge\theta/C$ with $\theta=\log_2(4-2\sqrt2)$, and $0.07$ needs $C\le3.26$.

**Method: tensor powers of the floor state.** Let $w=|0^4\rangle-|{+}^4\rangle$. In PR 107 (unmerged, not cited as a card) its normalisation has fidelity $3/8$, the least of any rank-2 vector. It is stabilizer-aligned, since $3/8\ge1/4$ (Bravyi et al., arXiv:1808.00128, Corollary 4), so $F(w^{\otimes L})=(3/8)^L$. The floor on the degree is therefore
$$C\;\ge\;\sup_L\frac{L\log_2(8/3)}{\log_2\chi(w^{\otimes L})}.$$
- At $L=1$ this is $1.415$.
- If $\chi(w^{\otimes2})=3$, the floor rises to $1.785$.
- An amortised rank rate $r$ gives the floor $1.415/r$.
- If $r<0.434$, the floor exceeds $3.26$ and the fidelity route to S43105 closes.
- If $r=0$, FID_poly is false.

Plan:
1. Compute $\chi(w^{\otimes2})$. It lies in $\{3,4\}$, since a rank-2 vector has fidelity at least $3/8>9/64$. The search is over rank-3 decompositions on 8 qubits, using the symmetry $S_4\wr S_2$ and $H^{\otimes8}$.
2. Look for rank-2 vectors $|0^d\rangle+z|{+}^d\rangle$ whose squares have rank at most 3.
3. Write the degree floor, or the barrier, as a card.

**Reserved ids:** S43540-S43579. PR 114 holds S43500-S43539 and PR 113 holds S43460-S43499.

**Notes:** this file. The branch is cut from `main`.

## Log

- 2026-12-02 claimed.
