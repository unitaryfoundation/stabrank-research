# Referee N77 (round 36): S3682, S3684, S3685, S3688

Each verdict was written before reading the card's History or any other referee file. Proofs read: `attacks/round35-repair/succ-05a-note.md` sections 0-3 and 5, and `attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md` Thm 1.2, 1.3. All congruences below were redone by hand.

## Verdicts

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3682 | Correct | yes | Balance mod $\varpi^3$ redone directly for $\delta = 1, 2, \ge 3$; it agrees with S3680, S3681 at $(m_1, m_2) = (2,0), (0,2), (0,0)$ and $\ell_{13} \oplus \ell_{14} = \ell_{34}$. |
| S3684 | Correct | yes | $A_T \setminus \Omega_T^\circ = A_T \cap (U_{\le T_*} \cup \mathrm{Ov}_{m+1})$, so S3680 and S3683 force $\ell_{12}$ constant and $\rho = 0$; the isotropic dimension bound gives the codimension. |
| S3685 | Correct | yes | Balance mod $\varpi^4$ on both fibres of $\ell_{34}$ redone; constants, the factor $\varpi^2$ and $e_1 \ge e_{\mathrm{sh}} + 4$ all check. Numerical spot checks agree. |
| S3688 | Correct | yes | Explicit identity sums to $\mathbf{1}_{\Lambda_k}$ pointwise; blocks are high and shallow, singletons low, so $H_{\mathrm{deep}} = D$ and $U_{\le T_*} = \Lambda_k$. |

## Clauses that stand

All four cards are Correct, so every clause stands.

## `uses` corrections

- **S3682:** S4122 is not invoked by the note's proof, which goes through S3681. It serves only the route's alternative proof (route Thm 1.2 cites S2683(3a), (3b), succeeded by S4122), so it may stay. S2400 supplies notation only. Nothing is missing. The Description and Evidence still name S2683, not S4122: stale, harmless, not sealed.
- **S3684:** none. S3681 is reached through S3683, and the proof needs no separate edge.
- **S3685:** none. S2400 supplies notation only.
- **S3688:** none. S2240 supplies only the definitions and the setting.

## Notes

**Common checks.** $C_T^{\mathrm{deep}} = \{x : T_{\mathrm{deep}}(x) = T\}$ is confirmed by S3870, and the balance (0.1) follows from S2240(1). (F1)-(F3) checked: $i - 1 = i\varpi$, $-i - 1 = -\varpi$, $2 = -i\varpi^2$, $1 + i = \varpi$, $1 - i = -i\varpi$. The two uses of $\beta$ agree: $\beta_{ab} = \tilde q_a \oplus \tilde q_b \oplus \tilde\lambda_a \ell_{ab}$ gives $\omega_{ab} = i^{\ell_{ab}}(-1)^{\beta_{ab}}$. $\ell_{13} \oplus \ell_{14} = \ell_{34}$ follows from $\omega_{14} = \omega_{13}\omega_{34}$.

**S3682.** With $e_1 - e_{\mathrm{sh}} \ge 3$, the balance mod $\varpi^3$ reads $1 + \omega_{12} + \varpi^\delta \omega_{13}(1 + \omega_{34}) \equiv 0$, remainders gone.
- $\delta = 1$: the last term lies in $\varpi^2 R$, so $\ell_{12} = 0$. It is $\equiv \ell_{34}\varpi^2$ mod $\varpi^3$ (for $\ell_{34} = 0$ it is $0$ or $2\varpi\omega_{13} \in \varpi^3 R$). With $1 + \omega_{12} \equiv (1 \oplus \beta_{12})\varpi^2$ this gives $\beta_{12} \oplus \ell_{34} = 1$.
- $\delta \ge 2$: the last term lies in $\varpi^3 R$, so $\omega_{12} = -1$.
- Cross-check with S4122(3a): $\tilde q_{l_2} - \tilde q_{l_1} + 1 \equiv \ell_{34}$ at $\ell_{12} = 0$ is the same equation.

**S3684.** Every $x \in A_T$ has $T \subseteq T_{\mathrm{deep}}(x)$, so $x \notin \Omega_T^\circ$ iff $x \in U_{\le T_*}$ or $|T_{\mathrm{deep}}(x)| \ge m + 1$; the sets in the hypothesis and in S3683 are therefore equal, and "the proof of S3683" may be read as its statement. Steps:
1. Nonconstant $\ell_{12}|_{A_T}$ leaves half of $A_T$ off the S3680 fibre, so $\ell_{12}$ is constant and $U^0 = \operatorname{dir}(A_T)$.
2. $\rho \ge 1$ would give $|A_T \setminus \Omega_T^\circ| \ge \frac14|A_T|$, so $\rho = 0$.
3. An isotropic subspace of an alternating form of rank $2r_{12}$ on $W_{12}^0$ has dimension at most $\dim W_{12}^0 - r_{12}$, and subtracting from $\dim W_{12}$ gives the bound.
The card's hypothesis on $\Omega_T^\circ$ is the right one. The route's hypothesis on $C_T^{\mathrm{deep}}$ does not suffice, as the card says.

**S3685.** $e_1 - e_{\mathrm{sh}} \ge 4$. Mod $\varpi^4$ the remainders of $l_3, l_4$ vanish, and $\omega_{12} = \pm 1$ gives $\varpi^3(r_{l_1} + r_{l_2}\omega_{12}) \equiv \rho_{12}\varpi^3$; this is (2.1).
- $\ell_{34} = 0$: $\omega_{12} = -1$. $\beta_{34} = 1$ gives $\rho_{12} = 0$. $\beta_{34} = 0$ gives $2\varpi\omega_{13} \equiv \varpi^3$, so $\rho_{12} = 1$.
- $\ell_{34} = 1$: $\omega_{12} = 1$. Dividing by $\varpi^2$ gives $2 + \varpi(1 + \rho_{12} + \ell_{13} + \beta_{34}) \equiv 0$ mod $\varpi^2$.
- Spot checks: $r = 0$, $\omega_{12} = 1$, $\omega_{34} = i$: $\omega_{13} = i$ gives sum $0$ (allowed, $\ell_{13} = 1$); $\omega_{13} = 1$ gives $2\varpi$, valuation 3 (excluded). $r = (1, 0, 0, 0)$, $\omega_{12} = -1$, $\omega_{34} = \omega_{13} = 1$: the sum $\varpi^3 + 2\varpi = 2\varpi^2$ has valuation 4 (allowed, $\rho_{12} = 1$, $\beta_{34} = 0$).
- Swapping $l_3, l_4$ on $\ell_{34} = 1$ flips both $\beta_{34}$ and $\ell_{13}$, so the sealed form is order-independent. Swapping $l_1, l_2$ is harmless since $\ell_{12} = 0$ on $\Omega_T^\circ$.

**S3688.** Pointwise, each $x$ lies in exactly one block, so the sum is $f(x) - f(x) + \mathbf{1}_{\Lambda_k}(x)$. Block coefficients are nonzero with $v_\varpi \ge -e_{\mathrm{sh}}$ and dimension $> T_*$, so they lie in $H_{\mathrm{sh}}$. Singletons have dimension $0 \le T_*$ and are exactly $L$. Pieces of $D$ meet both conditions of $H_{\mathrm{deep}}$ by hypothesis. S2240 asks nothing else of a decomposition; minimality is not assumed. If $n \le T_*$ the hypothesis has no partition, so the case is vacuous. $D = \emptyset$ gives the trivial decomposition.

## Flags outside the batch

- S3682 cites S2683 in its Description and Evidence; S4122 is the live successor.
- S3684's Description says S2861(3) has the same $C_T^{\mathrm{deep}}$ versus $\Omega_T^\circ$ imprecision; users of that clause should check how they control $A_T \cap U_{\le T_*}$. Not chased.
