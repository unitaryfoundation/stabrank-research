# auto-S43021-rank-two-fidelity (agent A, run 8, 2026-12-02)

Card attacked: [[S43021]] (Q FID_poly: is $F_S(f)\ge A^{-1}\chi(f)^{-C}$?), priority high, open, no attempt recorded.

Why this card (owner rule): a live card from the Weights section with refereed chains to the goal [[S41800]]:
[[S43023]] -> [[S42221]]; [[S42223]] -> [[S41583]]; [[S41584]] -> [[S41800]] (all refereed).
It is also tied to the goal [[S43105]]: a fidelity bound of degree $D$ gives $c_T\ge\theta/D$ with $\theta=\log_2(4-2\sqrt2)$, and $0.07$ needs $D\le3.26$ (FID_3, card S43106 in PR 104, unmerged, named here only).

Ids reserved: S43190-S43229 (main ends at S43105; PR 104 holds S43106-S43145, PR 106 holds S43146-S43185).

## Plan

1. **Rank-two normal form.** Every pair of non-orthogonal stabilizer states is Clifford-equivalent to $|0^n\rangle$ and $|{+}^d\rangle|0^{n-d}\rangle$. So every rank-2 vector is, up to a Clifford, $(a|0^d\rangle+b|{+}^d\rangle)\otimes|0^{n-d}\rangle$, and its fidelity is that of a $d$-qubit vector. Goal: the exact rank-2 fidelity floor $\mu_2=\inf_n\min\{F(f):\chi(f)\le2\}$, by a finite check at $d\le5$ and a bound for $d\ge6$.
2. **Degree floor.** Check the multiplicativity of stabilizer fidelity on products of states of at most 3 qubits (Bravyi, Browne, Calpin, Campbell, Gosset, Howard, arXiv:1808.00128), which PR 101 and PR 104 recall without checking. With it, $v_*^{\otimes m}$ of [[S42214]] forces $C\ge\log_2(12/5)$ in FID_poly.
3. **Superlinear-scale adversary.** Look for non-product families whose degree $\log(1/F)/\log\chi$ grows without bound. One would answer [[S43021]] in the negative (and [[S42221]], [[S42120]] with it).

## Log

- 2026-12-02 claim opened.
