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
