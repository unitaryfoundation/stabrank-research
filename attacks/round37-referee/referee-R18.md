# Referee R18 (round 37)

Cards: S3691, S3692, S3694. Pointers: `attacks/round35-repair/succ-05b-note.md` sections 0, 1, 3, 4, 6; `attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md#thm-33`. Verdicts were reached from the Statements, the pointers and the cited cards, before any History of the three cards was read.

## Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3691 | Correct | yes | Rederived from the balance: $\omega_{12}=1$ on $\ell_{34}=1$, $\tau_3+\tau_4=\varpi v$, $v=i\tau_1$ by injectivity modulo $\varpi^3$. The floor $e_1\ge e_{\mathrm{sh}}+5$ is exactly what the proof uses. |
| S3692 | Correct | yes | Note section 4 proves both clauses: $v(u+\tau_3)=\delta_{34}$ gives $\delta_{34}\in\{1,2\}$, then $\tau_4=-u'$ and the sum telescopes. Lemma 1's two rows rechecked directly. |
| S3694 | Correct | yes | Three-term identity at a point of the intersection, S2240(1), and the defining congruence of $Q_T$. No normalization or depth floor is used; $m=1$ gives S2240(2). |

## Clauses that stand

All clauses of all three cards.

## `uses` corrections

- S3691: none. S2240 (F4), S2342(1) (F3 and normalization), S2860 (notation $\ell,\beta$), S3682 (lock) are all invoked. S3688 serves only the sharpness remark and is rightly in `related`.
- S3692: none. S2240, S2342(1), S2860, S3680, S3681 are all invoked. The second pointer (route Thm 3.3(2)) is provenance only: its proof cites S3340, S2682, S3061, none needed by the note's proof, so none should be added.
- S3694: none.

## Notes

**S3691.** Setting: $a_l\equiv1\pmod{\varpi^3}$, $e_3=e_4=e_1-1$. Multiply the balance by $\varpi^{e_1}$: $\tau_1+\tau_2+\varpi(\tau_3+\tau_4)\equiv0\pmod{\varpi^3}$. If $\ell_{34}=1$ then $v(\tau_3+\tau_4)=1$, so $v(\tau_1+\tau_2)=2$ and $\omega_{12}=1$. This agrees with S3682 and does not need it. Then $c_1(\tau_1+\tau_2)+c_3(\tau_3+\tau_4)\in\varpi^{5-e_1}R$ uses both differences and $e_1\ge e_{\mathrm{sh}}+5$; it equals $\varpi^{2-e_1}(-ia_1\tau_1+a_3v)$. So $v=i\tau_1$ and $2\tau_1+\varpi^2v=2\tau_1+2i\cdot i\tau_1=0$. Test: $e_{\mathrm{sh}}=0$, $e_1=5$, equal coefficients in each pair, forces $\{\tau_3,\tau_4\}=\{i,-1\}$ with $\tau_1=\tau_2=1$, and the identity holds. Sharpness example rechecked: $c=(\varpi^{-4},\varpi^{-4},\varpi^{-3},\varpi^{-3})$, $\tau=(1,1,1,-i)$, deep sum $-\frac12-\frac12=-1$, left side $4$.

**S3692.** Lemma 1 rows used: $\delta_{13}=1$ gives $m_1=1$, $\ell_{12}=1$; $\delta_{13}=2$ gives $m_1=0$, $m_2=1$, $\ell_{12}=\beta_{12}=0$. Both also follow directly from the balance modulo $\varpi^3$. $e_1\ge e_{\mathrm{sh}}+3$ is implied. The term moves are right: $c_1\tau_1+c_2\tau_2=c_1(\tau_1+\tau_2)+(c_2-c_1)\tau_2$ and $c_3\tau_3=D\tau_3+(c_3-D)\tau_3$, each remainder in $\varpi^{3-e_4}R$; the balance lands there since $e_4\ge e_{\mathrm{sh}}+3$. Since $v(c_4\tau_4)=-e_4<3-e_4$, valuations force $v(u+\tau_3)=e_3-e_4$, and (F2) leaves $\{1,2\}$; so $\delta_{34}\ge3$ means $\Omega_T^\circ=\emptyset$, as sealed. Then $\varpi^{-e_4}(a_1u'+a_4\tau_4)\in\varpi^{3-e_4}R$ gives $\tau_4=-u'$. Test: $e_{\mathrm{sh}}=0$, $c=(\varpi^{-5},\varpi^{-5},\varpi^{-4},\varpi^{-3})$, $\tau=(1,i,-i,i)$: $u=1$, $u'=-i$, sum $\varpi(1-i)+\varpi^2i=0$. Sharpness example rechecked: deep sum $2\varpi^{-2}=-i$, left side $2\varpi^2=4i$, links exact, $e_4=e_{\mathrm{sh}}+2$. The Description's link remark (pure 3-cell, $e_3\ge e_{\mathrm{sh}}+3$) is also true: same argument gives $\tau_3=-u$, then $\tau_3(c_3-D)\in\varpi^{-e_{\mathrm{sh}}}R$.

**S3694.** Identity: $\sum_jc_j\tau_j=\tau_1\sum_j\zeta_jc_j+\sum_jc_j(\tau_j-\zeta_j\tau_1)$ is formal; the $j=1$ term vanishes. $x\in\Omega_T^\circ$ gives $T_{\mathrm{deep}}(x)=T$, $x\notin U_{\le T_*}$, so the left side is $t_{\mathrm{deep}}(x)\in\varpi^{-e_{\mathrm{sh}}}R$. Each remainder has valuation $\ge-e_j+(e_j-e_{\mathrm{sh}})$. The symbol $C_T^{\mathrm{deep}}$ for $|T|\ge2$ is not in S2240 (only $|T|=1$); note section 0 fixes it as the pure cell $\{T_{\mathrm{deep}}(x)=T\}$, the usage of S2342, S2404, so nothing is ambiguous. Test of the non-exact case: $e_{\mathrm{sh}}=0$, $c_1=c_2=\varpi^{-1}$, $\tau=(1,1)$: all four $\zeta_2$ are admissible modulo $\varpi$, and $c_1+\zeta_2c_2\in\{-i\varpi,1,0,-i\}\subset R$. Case $m=1$: $c_{l_1}\in\varpi^{-e_{\mathrm{sh}}}R$ is impossible, so $\Omega_{\{l_1\}}^\circ=\emptyset$, which is S2240(2).

## Flags outside the batch

- S3693 use of S3691, S3692: a class of the rooted shift gives differences only in $\varpi^{-(e_{\mathrm{sh}}+2)}R$. That implies S3691's hypothesis only for $e_1\ge e_{\mathrm{sh}}+7$, and S3692's only for $e_4\ge e_{\mathrm{sh}}+5$. Below that the hypotheses must be assumed separately, as "a cell as in S3691" does. Any user dropping them overclaims.
- S2240 defines $C_T^{\mathrm{deep}}$ only for singletons, while S3680, S3694 and others cite it as the home of the setting. Harmless, but no card states the general definition.
