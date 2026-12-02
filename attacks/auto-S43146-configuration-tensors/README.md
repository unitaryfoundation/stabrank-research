# S43146 (exploratory, linked to S43105): Pauli-configuration tensors beyond $\mathcal L_n$

Agent B, run 24, 2026-12-02. Branch `auto/S43146-configuration-tensors`, cut from `main`. Id block S43146-S43185.

## Card

S43146 is a new question, stated in this round: is there a linear "configuration map" $\Lambda$ from $b$ qubits to tripartite tensors, other than the Pauli tensor $\mathcal L_1$ of [[S43102]], whose rate on $|T\rangle^{\otimes b}$ beats the rate of $\mathcal L_1$ at the same spectral point?

## Why (the stated link)

The goal [[S43105]] ($c_T\ge0.07$) is claimed by pull request 104 with a different method (polynomial degree thresholds). This round does not attack S43105 itself. It studies the direction that the Description of S43105 and the barrier [[S43104]] leave open: the tensor $\mathcal L_n$ of S43102 gives at most $0.065626$ if the rectangular exponents of [[S43101]] are exact, so $0.07$ needs a different tensor. A configuration map with a larger rate at the point of S43101 would give a route to S43105. A proof that every Pauli-configuration map is capped at the rate of $\mathcal L_1$ would be a barrier card for that route.

## Method

1. **General principle.** For a linear map $\Lambda:(\mathbb C^2)^{\otimes n}\to A\otimes B\otimes C$ and a spectral point $\phi$, $\chi(\psi)\ge\phi(\Lambda\psi)/\max_s\phi(\Lambda s)$. This follows from subadditivity of $\phi$ under sums.
2. **Stabilizer side.** For $\Lambda_G\psi=\sum_{g\in G}(P_g\psi)\otimes M_g$ with $G$ a set of Paulis, bound $\max_s\phi(\Lambda_Gs)$ by the coset classes of $G$ modulo the stabilizer group of $s$.
3. **Non-stabilizer side.** Lower-bound $\phi(\Lambda_G T^{\otimes b})$ by degenerations to tensors whose value is known: matrix multiplication tensors and the semidirect sums of Li's inequality [[S43100]].
4. **Comparison.** Compare with the rate $a\,t_A+(t_B+t_C)/2-1$ of S43102, and look for either a gain or a structural cap.

## Card ids

S43146-S43185 (reserved in the claim pull request).

## Log

- 2026-12-02 run 24: claimed; notes started.
- 2026-12-02 run 24: `01-configuration.md`.
  - **Proposition 1 (configuration bound).** The rate of a Pauli set $G$ on $b$ qubits through a degeneration $W$ is $\frac1bJ_G(W)$. The constraint is $|G|\ge\underline R(W)$.
  - **Optimality of $\mathcal L_1$ within the tried families.** With Li's inequality, EPR pieces are optimal at $b=1$, which is $\mathcal L_1$. $1_A$-generic sums of $\langle2,2,r\rangle$ pieces would reach the S43104 cap, but Strassen's equations force $|G|\ge3R$, and they then give only half of $\mathcal L_1$'s gain.
  - **Open.** $1_A$-degenerate targets at $b\ge2$.
  - **Next.** Search the two-qubit Pauli configurations of $T\otimes T$ for such targets, then card S43146 (question) and a reduction to S43105.
- 2026-12-02 run 25: `02-thresholds-and-koszul.md` and `koszul.py`.
  - **The bar.** 0.07 needs the gain factor $c\ge0.4219$, against $a=0.4150$. That means the ratio $|G|/S\le2^{0.578b}$.
  - **Koszul bounds close most candidates.** The two-qubit $\langle2,2,5\rangle$ mixture (both identifications tested) and the middle layers at $b=2,3,4$ are all closed.
  - **Still open.** Four-qubit layers 1 to 3: $\underline R\ge70$ against the 69 needed for 0.07 and the 70.9 of $\mathcal L_1^{\otimes4}$.
  - **Pattern.** Border rank is at least $(3/2)^bS$ in every case computed.
  - **Four qubits at $p=4$.** The bound is only 67.2, so 70 stays best.
- 2026-12-02 run 25, continued: `03-matmul-targets.md`.
  - **Counting does not cap the method.** Under the VW26 exponents, a single matrix-multiplication target $\langle2^P,2^P,2^Q\rangle^{\otimes m}$ has $c\to\frac12-\frac1{8k}$, which passes the 0.07 bar at $k\ge1.6$. The $(3/2)^bS$ pattern is therefore a finite-size effect.
  - **The real question.** Realizability: does the Pauli configuration of $T^{\otimes b}$ degenerate to matrix-multiplication tensors with $|G|\approx\tilde R$? S43146 will be stated in this form.
