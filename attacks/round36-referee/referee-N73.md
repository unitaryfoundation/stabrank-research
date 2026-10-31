# Referee batch N73

Cards: S3663, S3666, S3668, S3669, S3670, S3671, S3672. Main proof file: `attacks/round35-repair/succ-04-note.md`, sections 0-6. Route file `attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md` read at Prop 2.2, Theorems 1.2, 3.1-3.3, 4.1, 4.5. Verdicts were reached before any History or referee file was opened.

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3663 | Correct | yes | $\tilde{c}_{123}$ is common; S3660 gives $e_{l_4} = -v_\varpi(\tilde{c}_{123})$, the same $\zeta_{34}$, and two elements $\tilde{c}_{1234}$ of $M$ whose difference is $c_{l_4} - c_{l'_4}$. |
| S3666 | Correct | yes | The case split in note section 3 covers every realized $b'$ including shallow ones: each case has $b'$ share $c_{12}$, so $e_{\mathrm{eff}}(b') = e_{\mathrm{eff}}(b)$ and S3665 applies. Both counts recheck. |
| S3668 | Correct | yes | Substitution from S3664 and S3665; $L(c) = \tilde{c}_T$; coefficients in $\mu_4$; final clause is S3664(2) with $e_1 \ge e_{\mathrm{sh}}+3$ so $\equiv_{\mathrm{sh}}$ is defined. |
| S3669 | Correct | yes | $D_{12} = c_{12} - ((c_{l_1}-d_{l_1}) + \zeta_1(c_{l_2}-d_{l_2}))$ with $c_{12} \in \varpi^{-e_{\mathrm{eff}}}R$; same for $D_{34}$; the 2-term formula is the slice definition. |
| S3670 | Correct | yes | Triangular induction: unit coefficient gives existence and uniqueness; $L_h(c) \in M$ holds for all three kinds; $S_h \subseteq H_{\ge e_{\mathrm{sh}}+3}$ is automatic since $e_3 > e_{\mathrm{eff}}$ in kind 3. |
| S3671 | Correct | yes | Off $U_{\le T_*}$ the gap is $-\sum_{l \in H} d_l s_l(x)$. All four items reduce to deep active set exact, then S2342(2), span annihilation, S3663, S3667. |
| S3672 | Minor | yes | Clauses 1, 2, 4 immediate. Clause 3 needs S3321(3) for S3660 branches, but sealed S3321 indexes branches by refuted S3320. Note section 2 proves it for S3660 branches; I rechecked that proof. |

## Clauses that stand

Not applicable: every card is Correct or Minor, and every clause of every card stands.

## `uses` corrections

- S3663: none.
- S3666: none.
- S3668: none.
- S3669: none. S3664 supplies only the setting and the slice.
- S3670: none. S2940 supplies only $\Omega_{S_h}^\circ$.
- S3671: add S3660 and S3664. Sealed items 3 and 4 name them; they are reached now only through S3663 and S3667. S2240 supplies only notation here; keep it.
- S3672: add S3660 and S3665. The sealed text names them; they are reached now only through S3662 and S3668. S2940 supplies only notation; keep it.

## Notes

**S3663.** Valuation: (1) of the note, $\tilde{c}_{123}\tau_{l_3} + c_{l_4}\tau_{l_4} \in M$, gives $v_\varpi(\tilde{c}_{123}) = -e_4$, so $e_{l_4} = e_{l'_4}$. Then $\zeta_{34}$ is read off the same residue. Both $\tilde{c}_{1234}$ lie in $M$ and the $\overline{\zeta_{34}}\tilde{c}_{123}$ terms cancel. $\equiv_{\mathrm{sh}}$ is defined because both pieces have depth $\ge e_{\mathrm{sh}}+3$.

**S3666.** Checked (F2), (F3), (F4) by hand; (F3) at $\rho = 1$: $1 + 2i + 1 = 2\varpi$, $v_\varpi = 3$. Case $\delta \ge 2$: S3664(3) gives $\zeta_1 = \zeta'_1 = -1$, so $c_{12}$ is common with depth $\ge e_{\mathrm{sh}}+3$, so $b'$ is deep too and depths force $\zeta'_2 = \zeta_2$ or $\{\pm i\}$; then $\eta(-1,-i) = i\,\eta(-1,+i)$ contradicts the second parity coordinate. Case $\delta = 1$, $\zeta_1 = +1$: $\zeta'_1 = -1$ fails the depth match. Case $\delta = 1$, $\zeta_1 = -1$: $\zeta'_1 = +1$ fails parity of $\zeta_2$. The inclusion $\Omega_{T,b}^\circ \subseteq A_{T,a(b)}$ is left implicit in the note; it is S3665 plus the parity lock of S2680. Sanity: $c_{l_3} = c_{l_4} = \varpi^{-4}$ gives $\omega_{34}(+i) = 1$, $\omega_{34}(-i) = -i$. Second equality: $A_T$ gives at least 4 deep active pieces and off $\mathrm{Ov}_5$ at most 4.

**S3668.** $\tau_{l_1} = \overline{\eta}\tau_{l_3}$, $\tau_{l_2} = \zeta_1\overline{\eta}\tau_{l_3}$, $\tau_{l_4} = \zeta_2\tau_{l_3}$ gives $L(d)\tau_{l_3}$. Both consequences use only $\mu_4$ coefficients and $\tilde{c}_T \in M$. In Type $(4)$ nothing changes.

**S3669.** The statement never uses that $b$ is realized beyond the setting. If $c_{12} = 0$ the depth bound is trivial.

**S3670.** Kind 1: at $x \in \Omega_h^\circ$ the deep active set is $S_h$, so $L_h(c)\tau_{l_3}(x) = t_{\mathrm{deep}}(x) \in M$ by S2240(1). Kind 3: $-v_\varpi(c_{34}) \le e_3 - 1$ gives $e_3 \ge e_{\mathrm{sh}}+4$ on Type $(2+2)$. The hypothesis "exactly one piece" keeps the coefficient of $d_{\mathcal{C}_m}$ a single element of $\mu_4$; earlier classes are the only other variables. Case $r = 0$ is fine. The route's extra option (both pieces of a non-cancelling pair) is not in the sealed text.

**S3671.** Item 1: if some depth is $\ge e_{\mathrm{sh}}+3$, S2342(2) gives equal depth, $\tau_{l'} = -\tau_l$, $l \equiv_{\mathrm{sh}} l'$. Otherwise $d$ vanishes on both. Item 2: linear in $d$ on class-constant vectors, and $d$ is class-constant. Item 3: an empty slice is vacuous; $l'_4 = l_4$ is item 2; else S3663 gives $L_{h'}(d) = L_{h_m}(d)$ because $d_{l'_4} = d_{l_4}$ and $\zeta_{34}$ agree. Item 4: S3667 hypotheses hold verbatim for the extended $d$. Shallow pieces of $H$ have $d_l = 0$, so only the deep active set matters.

**S3672.** Rechecked note section 2. (G1): (F4) gives $\eta^*(-i) = -i\,\eta^*(+i)$. (G2): $\varpi^{e_4}\tilde{c}_{123}$ on $\pm i\eta^*$ are $1 + \varpi^2(r_{l_3} - is)$ and $-i + \varpi^2(r_{l_3} + is)$, so $\zeta_{34}(\zeta, -i\eta^*) = -i\,\zeta_{34}(\zeta, i\eta^*)$. With S3661 this gives injectivity over all $(\zeta, \eta)$, hence $A_{T,a(b)} \setminus (U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})) = \Omega_{T,b}^\circ$. The Minor: S3672 cites S3321(3) as if S3321 spoke of S3660 branches; repair by reading $a(b)$ as the parities of $(\zeta, \eta, \zeta_{34})$ of S3660, which is what note section 2 proves. Nonemptiness of $A_{T,a(b)}$ in clause 1 comes from the realized slice.

## Flags outside the batch

- S3321: the sealed Statement still indexes branches by refuted S3320 (labels $(b_1, b_2)$, slices restricted through its lock). Only the reading with S3660 branches is proved, in note section 2. It needs a successor card or an explicit reading note.
- S3321 is `proved` with no referee, so S3672 stays at `proved` effectively until S3321 is settled, even though S3672 passes here.
