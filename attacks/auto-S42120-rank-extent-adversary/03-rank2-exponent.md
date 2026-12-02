# 03. A rank-2 three-qubit state with extent 12/5, and $\mathcal S_{\rm opt}(k)\ge\frac5{12}k^{\log_2(12/5)}$

Agent E, 2026-12-02. Scripts: `rank2_extent.py` (grid over the rank-2 family), `rank2_refine.py`
(local refinement, dual witness, CCZ check). Run through `scripts/run_capped.py --gib 2`.

## The state

$$v_*=|000\rangle+e^{3\pi i/4}|{+}{+}{+}\rangle .$$

**Lemma 1.** $\|v_*\|^2=\frac32$ and $|\langle000|v_*\rangle|^2/\|v_*\|^2=\frac5{12}$.

*Proof.* $\langle000|{+}{+}{+}\rangle=2^{-3/2}$, so $\|v_*\|^2=2+2\,\mathrm{Re}(e^{3\pi i/4})2^{-3/2}=2-\frac12$.
$\langle000|v_*\rangle=1+e^{3\pi i/4}2^{-3/2}=1+\frac{-1+i}{4}$, of modulus squared $\frac9{16}+\frac1{16}=\frac58$;
divide by $\frac32$. $\square$

**Proposition 2 (computational).** $F(v_*)=\max_\phi|\langle\phi|v_*\rangle|^2/\|v_*\|^2=\frac5{12}$, the
maximum over the 1080 three-qubit stabilizer states, and $\xi(v_*)/\|v_*\|^2=\frac{12}5$. Clearly $\chi(v_*)=2$.

*Proof.* The exact proof is `02-calibration.md`, Prop. B8 (fidelity case analysis and a
$GL(3,2)$-symmetric certificate). Numerical cross-check only: `rank2_refine.py` enumerates the 1080
states (BFS over $H$, $S$, CNOT); at the Nelder-Mead optimum of the family, which agrees with
$r=1$, $\theta=\frac34\pi$ to $5\cdot10^{-7}$, it prints $F=0.41666685$ and SOCP values $2.4000000$ (primal)
and $2.3999999$ (dual), consistent with $F(v_*)=\frac5{12}$ (Lemma 1 at $|000\rangle$) and $\xi=\frac{12}5$.
These printed values are at the refined point, not at $v_*$ itself. $\square$

Only the lower bound $\xi(v_*)\ge\frac{12}5\|v_*\|^2$ is used below.

## The exponent

**Proposition 3.** For every $k\ge1$
$$\mathcal S_{\rm opt}(k)\ \ge\ \tfrac5{12}\,k^{\beta},\qquad\beta=\log_2\tfrac{12}5=1.2630\ldots$$

*Proof.* Stabilizer extent is multiplicative on products of states of at most three qubits
(Bravyi, Browne, Calpin, Campbell, Gosset, Howard, arXiv:1808.00128, Quantum 3, 181 (2019),
Prop. 1; citation checked in `02-calibration.md`, A). So $u_m=v_*^{\otimes m}$ has
$\xi(u_m)/\|u_m\|^2=(12/5)^m$, and $\chi(u_m)\le2^m$ (expand the product). For $2^m\le k<2^{m+1}$,
$\mathcal S_{\rm opt}(k)\ge\mathcal S_{\rm opt}(2^m)\ge(12/5)^m=(2^m)^\beta\ge(k/2)^\beta\ge\frac5{12}k^\beta$. $\square$

This replaces the recorded $k^{0.576}$ (from $T^{\otimes m}$) and the $k^{0.830}$ of CCZ
(`01-constructions.md`, Prop 4.1). Any yes-answer to S42120 has exponent $C\ge1.263$; S42122 ($C=16$)
is untouched.

## Rank-2 states on at most three qubits (numerical, for calibration)

Every pair of stabilizer states is Clifford-equivalent, up to phases, to $(|0^n\rangle,|{+}^j0^{n-j}\rangle)$
($|\langle\phi_1|\phi_2\rangle|=2^{-j/2}$) or to an orthogonal pair; an orthogonal pair gives
$\xi\le2$, and the $j$-pair is the $j$-qubit family tensored with $|0^{n-j}\rangle$, which does not change
$\xi$. Maximum of $\xi$ over $|0^d\rangle+re^{i\theta}|{+}^d\rangle$ (grid $60\times25$, then Nelder-Mead):

| $d$ | max $\xi$ | at | value |
|---|---|---|---|
| 1 | 1.267949 | $r=1,\theta=0.417\pi$ (grid) | $3-\sqrt3$, the face state |
| 2 | 1.607695 | $r=1,\theta=\frac23\pi$ (grid) | $(3-\sqrt3)^2$ |
| 3 | 2.400000 | $r=1,\theta=\frac34\pi$ (refined) | $\frac{12}5$ |

So $\frac{12}5$ is the largest extent of a rank-2 state on at most three qubits (numerically), and
$\beta=\log_2\frac{12}5$ is the best exponent from tensor powers of rank-2 states of at most three
qubits. Rank 3 would need $\xi>3^\beta\approx4.0$ on three qubits to do better.
