# Referee N21

Round 36, second pass, batch N21: S3660, S3661, S3662, S3664, S3665, S3667. Proofs read: `attacks/round35-repair/succ-04-note.md` sections 0, 1, 3, 4, and route 04 (`attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md`) sections 1.1-1.2, Theorems 1.1, 2.3, 3.1, 3.2. Each step was redone by hand; nothing was run. Each card's History came with the Read of the card: it is one creation line, no verdict. The Description comparisons with S3320, S3324, S3327, S3328 and S3089 are outside the sealed text and were not checked.

Write $M := \varpi^{-e_{\mathrm{sh}}}R$, $v := v_\varpi$, $c_{12} := c_{l_1} + \zeta c_{l_2}$ (or $\zeta_1$), $e_j := e_{l_j}$.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3660 | Correct | yes | S2240(1) and the ultrametric inequality give both valuations; reduction mod $\varpi^3$ gives $\tau_{l_4}\overline{\tau_{l_3}} \equiv -\varpi^{e_4}\tilde{c}_{123}$, the sealed congruence with no conjugate. |
| S3661 | Correct | yes | Depths $e_1 - 1$, $e_1 - 2$, at most $e_1 - 3$ fix $\zeta$; $\varpi^{e_3}\tilde{c}_{123} \equiv 1 - \overline{\eta}\eta^*$ with valuation $\delta_{34}$ fixes $\eta$; the cap is the product. |
| S3662 | Correct | yes | Three phase relations of S3660 give the identity; $L$ is linear with $L(c) = \tilde{c}_{1234} \in M$ and coefficients in $\mu_4$, which gives both consequences. |
| S3664 | Correct | yes | All four clauses re-derived from S2240(1), pair depths $e - 1$, $e - 2$, at most $e - 3$, and matching; every case split is exhaustive and the ranges are the sealed ones. |
| S3665 | Correct | yes | S3664(2) makes both residues units; since $e_{\mathrm{eff}} - e_{\mathrm{sh}} \ge 3$, reduction of S3664(1) mod $\varpi^3$ locks $\tau_{l_3}\overline{\tau_{l_1}} = \eta$; substitution gives $\tilde{c}_T \in M$. |
| S3667 | Correct | yes | S3664(2) gives $\zeta_1 = -1$, $l_1 \equiv_{\mathrm{sh}} l_2$; lower pair cancels the same way if $e_3 \ge e_{\mathrm{sh}} + 3$, and has $d = 0$ otherwise. |

## 2. Clauses that stand

All six cards are Correct, so every clause stands.

## 3. `uses` corrections

None: no invoked card is missing, and each listed card is invoked. For the coordinator: in S3660, S3661 and S3664 the cards S2680 and S2940 supply only the setting and $\Omega_T^\circ$. In S3664 and S3667 the card S2952 supplies only the definition of $\equiv_{\mathrm{sh}}$ and $H_{\ge e_{\mathrm{sh}}+3}$ in its preamble; no numbered clause of S2952 is used. A later failure of such a clause would not touch these cards.

## 4. Notes

**S3660.** $E_{\max} \ge 3$ of S2680 is automatic. A point of $\Omega_T^\circ$ has deep active set exactly $T$ and lies off $U_{\le T_*}$, so $\sum_{l \in T} c_l\tau_l(x) = t_{\mathrm{deep}}(x) \in M$. Substituting $\tau_{l_1} = \overline{\eta}\tau_{l_3}$, $\tau_{l_2} = \zeta\overline{\eta}\tau_{l_3}$ gives $\tilde{c}_{123}\tau_{l_3} + c_{l_4}\tau_{l_4} \in M$. Then $v(c_{l_4}) = -e_4 < -e_{\mathrm{sh}}$ forces $v(\tilde{c}_{123}) = -e_4$, and $v(c_{l_3}) = -e_3 < -e_4$ forces $v(c_{12}) = -e_3$. So $\varpi^{e_4}\tilde{c}_{123}$ is a unit and $\zeta_{34}$ exists uniquely by S2342(1). Multiplying by $\varpi^{e_4}\overline{\tau_{l_3}}$, with $e_4 - e_{\mathrm{sh}} \ge 3$, gives $\varpi^{e_4}\tilde{c}_{123} + \tau_{l_4}\overline{\tau_{l_3}} \equiv 0$, hence the lock. The route's (1.10) has a false conjugate; the card follows the note, which is right.

**S3661.** $c_{12} = \varpi^{-e_1}(1 + \zeta + \varpi^3(r_{l_1} + \zeta r_{l_2}))$ and $v(1 + \zeta) = 1, 2, \infty$ at $\zeta = \pm i, +1, -1$; with $v(c_{12}) = -e_3$ this is clause 1. $\eta^*(\zeta)$ is defined for each $\zeta$ occurring in $\mathcal{B}(T)$, since $\varpi^{e_3}c_{12}$ is then a unit. Put $\rho := \overline{\eta}\eta^*$. Then $\varpi^{e_3}\tilde{c}_{123} \equiv 1 - \rho \pmod{\varpi^3 R}$ has valuation $\delta_{34}$, and $v(1 - \rho) = \infty, 2, 1$ at $\rho = 1, -1, \pm i$, which gives $\eta = \eta^*$, $-\eta^*$, $\mp i\eta^*$. Sign check, independent of that: at $\delta_{34} \ge 3$, $\varpi^{e_3}(c_{12}\tau_{l_1} + c_{l_3}\tau_{l_3}) \equiv 0$ gives $\tau_{l_3}\overline{\tau_{l_1}} \equiv \eta^*$, as sealed. The proof uses (F1), (F2) of the note's section 0, same file as the pointer.

**S3662.** $\tau_{l_3} = \overline{\zeta_{34}}\tau_{l_4}$, $\tau_{l_1} = \overline{\eta}\,\overline{\zeta_{34}}\tau_{l_4}$, $\tau_{l_2} = \zeta\overline{\eta}\,\overline{\zeta_{34}}\tau_{l_4}$ give the identity. $L(c) = c_{l_4} + \overline{\zeta_{34}}\tilde{c}_{123} = \tilde{c}_{1234}$, and linearity gives the difference formula. If all $c_{l_j} - d_{l_j} \in M$ then $L(c - d) \in M$ and $L(d) \in M$. If $L(d) = 0$ then $L(c - d) = \tilde{c}_{1234} \in M$, and the fourth term has a unit coefficient. $K$ is $\mathbb{Q}(i)$ by route section 1.1, the setting the note adopts; no reading of $K$ changes the argument.

**S3664.** Clause 1: substitution and S2240(1). Clause 2: if $e_{\mathrm{eff}} \ge e_{\mathrm{sh}} + 1$, the two terms of a sum in $M$ must share the valuation $-e_{\mathrm{eff}}$. If $e_{\mathrm{eff}} \le e_{\mathrm{sh}}$ then $c_{12} \in M$, and $e_1 \ge e_{\mathrm{sh}} + 3$ excludes $\zeta_1 = \pm i, +1$; the case $c_{12} = 0$ needs no change. Lower pair likewise under $e_3 \ge e_{\mathrm{sh}} + 3$. All of $H$ is normalized in S2680, so the depths also hold for $e_3 \in \{e_{\mathrm{sh}} + 1, e_{\mathrm{sh}} + 2\}$. Clause 3: always $-v(c_{34}) \le e_3 - 1$. $\delta \ge 2$ with $\zeta_1 \ne -1$ gives $-v(c_{12}) \ge e_1 - 2 \ge \max(e_3, e_{\mathrm{sh}} + 1)$, a mismatch. $\delta = 1$: $\zeta_1 = \pm i$ gives depth $e_3$, a mismatch; $\zeta_1 = +1$ gives depth $e_3 - 1 \ge e_{\mathrm{sh}} + 1$, so $\zeta_2 = \pm i$; $\zeta_1 = -1$ gives depth at most $e_3 - 2$, so $\zeta_2 \ne \pm i$ once matching applies. Clause 4: depths $e - 1$, $e - 2$ both exceed $e_{\mathrm{sh}}$, so matching holds in both directions. This is stronger than the route's parity statement and is proved.

**S3665.** $e_{\mathrm{eff}} \ge e_{\mathrm{sh}} + 3$, so S3664(2) gives $v(c_{12}) = v(c_{34}) = -e_{\mathrm{eff}}$ and $\omega_{12}, \omega_{34}$ exist. $\varpi^{e_{\mathrm{eff}}}\overline{\tau_{l_1}}$ times S3664(1) lies in $\varpi^3 R$, so $\omega_{12} + \omega_{34}\tau_{l_3}\overline{\tau_{l_1}} \equiv 0$ and $\tau_{l_3}\overline{\tau_{l_1}} \equiv -\omega_{12}\overline{\omega_{34}} = \eta$; equality by S2342(1). Then $c_{12}\tau_{l_1} + c_{34}\tau_{l_3} = (c_{34} + \overline{\eta}c_{12})\tau_{l_3}$, and $\tau_{l_3}$ is a unit, so $\tilde{c}_T \in M$.

**S3667.** $l_1, l_2 \in H_{\ge e_{\mathrm{sh}}+3}$ since $e_1 \ge e_{\mathrm{sh}} + 3$, so $d_{l_1} = d_{l_2}$, and $\tau_{l_2} = -\tau_{l_1}$ cancels the top pair. Lower pair: if $e_3 \ge e_{\mathrm{sh}} + 3$, S3664(2) gives $\zeta_2 = -1$ and $l_3 \equiv_{\mathrm{sh}} l_4$. If $e_3 \le e_{\mathrm{sh}} + 2$, which is Type $(2+2)$ only, then $l_3, l_4 \notin H_{\ge e_{\mathrm{sh}}+3}$ and $d_{l_3} = d_{l_4} = 0$, with $\zeta_2$ free. No other case exists.

## 5. Flags outside the batch

- Route 04 (1.4) and (1.10) do carry the false conjugates listed in note section 7; I confirmed both by direct reduction. S3660's second pointer, `#thm-11`, reaches a file holding the wrong (1.10): cite the note for the congruence.
- S2940's sealed text uses $C_T^{\mathrm{deep}}$ without defining it. The definition is in route 04 section 1.1, and the 1-cell case in S2240(2). The meaning is not in doubt.
