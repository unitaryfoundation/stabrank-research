# 03 Border-rank accounting does not cap the method: matrix-multiplication targets

## 1. A single matrix-multiplication piece

Take a block of $2P$ qubits, $A=\mathbb C^{4^P}$, and the target
$$W=\langle2^P,2^P,2^Q\rangle=(E_{AB}\otimes E_{AC})^{\otimes P}\otimes E_{BC}^{\otimes Q},$$
with $k=Q/P$. Then:
- **Value.** No Li step is needed: $\phi(W)=2^{P(t_B+t_C)+Qt_A}$ exactly.
- **Size of $G$.** If $W$ is a degeneration of $\Lambda_G\psi$, then $|G|\ge\underline R(W)\ge\tilde R(W)$. For a non-product $G$ on $m$ blocks with target $W^{\otimes m}$, $|G|$ can approach $\tilde R(W)^m=2^{mP\omega(1,k,1)}$.
- **Rate.** Proposition 1 of `01` gives
$$\text{rate}=\tfrac{t_B+t_C}2-1+c\,t_A,\qquad c=1-\tfrac{\omega(1,k,1)-k}{2}.$$
- **Under VW26.** With $\omega(1,k,1)=1+k+\frac1{4k}$ for $k>\frac12$ (S43101 with its matching upper bound), $c=\frac12-\frac1{8k}$.
- **Best spectral point.** Re-optimising the point as in `02` §1, with $2c=1-\frac1{4k}\in(\frac12,1]$, the rate is $c-\frac12+\frac1{16c}$:

| $k$ | $c$ | rate |
|---|---|---|
| 1 | 0.375 | 0.0417 |
| 1.6 | 0.4219 | 0.0700 |
| 2 | 0.4375 | 0.0804 |
| 3 | 0.4583 | 0.0947 |

- **The Pauli budget.** $|G|\le4^{2P}$ per block requires $\omega(1,k,1)\le4$, that is $k\le2.92$.

So border rank and asymptotic rank alone do not forbid $0.07$. The obstruction in `02` (Strassen, Koszul) is a finite-size effect:
- At $P=1$, $\underline R\langle2,2,R\rangle\ge3R$ for every $R$, so $\rho\ge3$.
- The asymptotic ratio $\rho\to2^{1+1/(4k)}$ is reached only through powers $W^{\otimes m}$, with $G$ not a product over blocks.

## 2. What is actually needed (the real question for S43146)

**Realizability.** Is $\langle2^P,2^P,2^Q\rangle^{\otimes m}$, or any family with the same exponents, a degeneration of the Pauli-configuration tensor $\Lambda_G(T^{\otimes2Pm})$ for a set $G$ of size $2^{mP\omega(1,k,1)+o(m)}$?

The data are:
- $\Lambda_G\psi=(M\otimes1\otimes1)\langle|G|\rangle$, with $M$ the configuration of the points $P_g\psi$, $g\in G$.
- Its orbit closure is smaller than the set of tensors of border rank $\le|G|$, because the configuration $M$ is fixed.
- For $\mathcal L_1$ the configuration is three points of $\mathbb P^1$, which has no moduli, so nothing is lost.
- For $|G|>2^b+1$ the configurations have moduli, and the special configuration of $T$ (its Clifford symmetry) matters.

**Remarks.**
1. If $|G|\le2^b$ and the vectors $P_g\psi$ are independent, then $\Lambda_G\psi\cong\langle|G|\rangle$, which degenerates to everything of border rank $\le|G|$. But then $\phi\le|G|$ and the rate is at most $0$. A gain needs $|G|>2^b$.
2. The stabilizer side is untouched by the choice of $W$: its Hölder bound $2^{n(1-t_A)}|G|^{t_A}$ holds for every $G$.
3. The run-24 upper bound $\phi(\Lambda_GT^{\otimes b})\le2^{b\min(t_B,t_C)}|G|^{t_A}$ caps $c\le1$ only. It does not exclude $c=\frac12-\frac1{8k}$.

## 3. Consequence for the method barrier of `02` §3

The conjectured bound $\underline R(W)\ge(\frac32)^bS$ is false asymptotically under VW26 (its upper-bound half, Uznański and Amanov–van den Berg–Zuiddam, also unchecked) for the pieces $\langle2^P,2^P,2^Q\rangle^{\otimes m}$ with $k>1.47$. There the ratio per unit of weight tends to $2^{P(1+1/(4k))}$, which is below $(\frac32)^{2P}=2^{1.17P}$. It held in all the small cases of `02` only because they are far from the asymptotic regime. A barrier for S43146 therefore cannot come from rank counting. It would have to use the configuration of $T$.
