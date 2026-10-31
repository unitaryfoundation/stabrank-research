# Referee N34 (round 36, second pass, new cards)

Date 2026-10-30. Cards: S4120, S4122, S4130, S4131, S4150, S4156, S4160, S4163. All verdicts below were written from the sealed Statement, the route file, Z5-note and the cards in `uses`, before I opened any referee file or a History. Notation: $E := E_{\max}$, $U := U_{\le T_*}$.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S4120 | Correct | yes | Corrected Branch C is route 19's mod-$\varpi^3$ line divided by $\varpi$; I re-derived it with signs. Clauses 1, 3 and Branches A, B follow from S2660, S2661. |
| S4122 | Correct | yes | Each clause recomputed from S2240(1), S2680(1) and the expansion of $\mu_4$ mod $\varpi^3$. Clause (3b) on the deep cell is proved in Z5-note and I recheck it. |
| S4130 | Correct | yes | $r \le 3$ by OR-ing two linear equations; clause 2 from S2741(2),(3); side condition $k \equiv 0, 3$ is exactly when S2741(3) is unavailable; last bound is S2562(1). |
| S4131 | Correct | yes | Column test from S2560 gives clause 1. Covering via S2400(1) at $T(x)$, then the $\dim + 1$ count on $L$, Kraft and averaging over $N_T$ all check. |
| S4150 | Correct | yes | Second difference of $q_l$ is $2\widetilde{B}_l$, constant in $x$. Confinement is S2242(2), S2403(1); codimension is S3801; the exact density dichotomy on the radical is re-proved in Notes. |
| S4156 | Correct | yes | Affine-functional parity, and a flat disjoint from $E$ has codimension $\ge 2$ in $\operatorname{aff}(E)$; clause 3 adds S2841(1). Corrected inclusion $F_E \subseteq F_* \cap A_T^{(k)}$ is immediate. |
| S4160 | Correct | yes | Partition and restriction are elementary; clause 4 is the pointwise equation at the witness $x$ divided by the unit $\tau_{l_1}(x)$, with $e \ge 0$ absorbing $\mathbf{1}_{\Lambda_k}(x)$. |
| S4163 | Minor | yes | Route proves the saturation inclusion over $\mathbb{Z}_{(2)}$, sealed text is over $R$: tensor with $R = \mathbb{Z}_{(2)} \oplus i\mathbb{Z}_{(2)}$. Exponent ceilings re-derived from $0/1$ determinants. Clause 2 restricted form holds. |

## 2. Clauses that stand

Every card is Correct or Minor, so all clauses stand.

## 3. `uses` corrections

- S4120: none.
- S4122: none.
- S4130: S2740 is listed but never invoked directly. The reconstruction clause that needed it was dropped; only S2741 uses it. Suggest removing it.
- S4131: none.
- S4150: none.
- S4156: none.
- S4160: none.
- S4163: none.

## 4. Notes

**S4120.** Mod $\varpi^3$, S2661(2) gives $\Sigma_E \equiv -\varpi\Sigma_{E-1} - \varpi^2\Sigma_{E-2}$. If $|T_{=E-1}(x)|$ is even then $\Sigma_{E-1} \in \varpi R$, so $-\varpi\Sigma_{E-1} \equiv \varpi\Sigma_{E-1}$; also $\varpi^2\Sigma_{E-2} \equiv \varpi^2|T_{=E-2}(x)|$ and $-\varpi^2 \equiv \varpi^2$. So $v_\varpi(\Sigma_E) = 2$ iff $\Sigma_E \equiv \varpi^2$ iff $\varpi\Sigma_{E-1} + \varpi^2|T_{=E-2}| \equiv \varpi^2 \pmod{\varpi^3}$, which is the sealed condition times $\varpi$. Sanity: $|T_{=E-1}| = 2$ with $\tau_a + \tau_b$ of valuation 1 requires $|T_{=E-2}|$ even, and (1.1) confirms it. The "forces" part: if $T_{=E-1}(x) = \emptyset$ the congruence reads $|T_{=E-2}|$ odd.

**S4122.** Clause 1: $\tau = (1 + i\varpi\lambda)(1 - 2q)$, $2i\varpi = \varpi^3$, $-2 \equiv \varpi^2$, $4 \equiv 0$. (The route writes $-2 = -i\varpi^2$; the true value is $i\varpi^2$. Harmless mod $\varpi^3$, and the card does not repeat it.) Clause 2: on $C_T^{\ge e-2}$ every other active piece has depth $\le e-3$. (3a): if $\ell_{34} = 1$ then $\varpi(\tau_3 + \tau_4)$ has valuation 2, so $\tau_2 = +\tau_1$, $\tilde{q}_2 - \tilde{q}_1 = 0$; if $\ell_{34} = 0$ it lies in $\varpi^3R$, so $\tau_2 = -\tau_1$. Both match the sealed lock. (3b): at $\delta \ge 3$, $C_T^{\ge e_1-2}$ is empty; the deep cell is the real content. The last sentence: $(c_1 - c_2)\tau_1 \in \varpi^{-e_{\mathrm{sh}}}R$ leaves $c_3\tau_3 + c_4\tau_4 \in \varpi^{-e_{\mathrm{sh}}}R$, and $e_3 \ge e_{\mathrm{sh}} + 3$ gives $\tau_4 = -\tau_3$. It needs $T_{\mathrm{deep}}(x) = T$, which the sealed text has. $\ell_{34}$, $Q_{34}$, $T_{\ge m}$ are read by analogy with S2680 and route section 1.1.

**S4130.** $|T| = 3$, $|\mathcal{Z}| = 1$: four equations; $\ell_1 = \ell_2 = 0$ is the one equation $\ell_1 + \ell_2 + \ell_1\ell_2 = 0$ of degree 2, so $r = 3$. $|\mathcal{Z}| = 2$: with $\ell = q_{13} \bmod 2$, $Z_T$ is $q_{12} - s_0 - 2\ell \equiv 0$ and $q_{13} - s_0\ell \equiv 0$; the second has zero low bit, giving 3 polynomials. On $A_T$ the same case list is pointwise and needs no origin. Clause 2: $g_T^H(\mathbf{1}_S) = 1$, so some $y$ of weight 1 or 2 (or 0 at $k = 3$, excluded by $W_0^{\mathrm{ext}} = 0$) has $g_T^H(y) \ne 0$ while $\mathbf{1}_{\Lambda_k}(y) = 0$, so $y$ is externally covered. Counts $\binom{s_0-1}{4}, \binom{s_0-2}{3}, \binom{s_0-1}{2}, s_0 - 2$ are correct. Clause 3: S2741(3) for $k \equiv 1, 2$, S2741(2) otherwise; then S2562(1) minus $\binom{s_0}{k}$, which needs $0 \in A_T$, as sealed.

**S4131.** $|A_j \cap \Lambda_1| \le \dim A_j + 1$ because weight-1 vectors are affinely independent. Covering: if no piece of $N_T$ meets $x$, every piece of $T(x) \setminus T$ has depth $< e_T$, so $T_{\max}(T(x)) = T_{\max}(T)$ is odd, contradicting S2400(1). Forcing: right side $\ge \frac{1}{2}$, so some $2^{-c_0} \ge 1/(2|N_T|)$. If $N_T = \emptyset$ the hypothesis on $s_0$ fails, so the display is not vacuous-false.

**S4150.** Plane law: $\Delta_u\Delta_v q_l(x) = 2\widetilde{B}_l(u, v)$, independent of $x$, from the one-coordinate check $(x \oplus u \oplus v) - (x \oplus u) - (x \oplus v) + x \equiv 2uv$. Cube law: third difference of a constant; even vertices $x_4, y_1, y_2, y_3$, odd vertices $x_1, x_2, x_3, y_4$. Clause 2: $q_{12}$ has constant second differences $B_{12}$ on $D := \operatorname{dir}(F_*)$, so it is quadratic and $B_{12}|_D$ is alternating. For $r$ in the radical, $x \mapsto q_{12}(x + r) + q_{12}(x)$ is constant in $x$, so $q_{12}$ is either constant on all radical cosets or non-constant on all of them. Constant: a non-degenerate form of rank $2s$ plus affine terms, density $\frac{1}{2} \mp 2^{-s-1}$. Non-constant: translation by $r$ swaps zeros and ones, density $\frac{1}{2}$. Both are $\ge \frac{1}{4}$. The set $\mathcal{E}$ is right: $\Omega_T = A_T \setminus \bigcup_{l' \in \mathcal{E}} A_{l'}$, and shallow high pieces are excluded. S3801 applies to the subfamily $T \cup \mathcal{E}$, which has the same $\Omega_T$.

**S4156.** Clause 2: if $B_{l'} \cap F_E$ had codimension 0 or 1 in $F_E$, then $E$ would lie in a proper subflat of $F_E$ or $E$ would be empty. Clause 3 is clause 2 with $E$ the sunflower, $\dim F_p = p - 1$ and $A_{l'} \cap F_p = B_{l'} \cap F_p$ since $F_p \subseteq A_T$; S2841(1) removes the layer points. Numbers: $2^{p-1} - p = 1, 4, 11$ outside-layer points; $y_i + y_j = x_i + x_j$.

**S4160.** $m = \dim F - \dim A_*$ forces the $u_j$ to be independent on $\operatorname{dir}(F)$, so $\dim F_j = \dim F - j$. S2360(1) is stated on $\mathbb{F}_2^n$; multiply by $\mathbf{1}_F$. Clause 4 needs no relation between $x$ and $A_*$, which is the point of the repair. The hypothesis is only that the phase ratio at $x$ equals $\zeta_{12}$.

**S4163.** Inclusion: put $\Lambda^{\mathbb{Z}}$ and $\overline{\Lambda}^{\mathbb{Z}}$ for the $\mathbb{Z}_{(2)}$-rowspace of $N_{F_a}^{\mathbb{R}}$ and its saturation in $\mathbb{Z}_{(2)}^M$. The route proves $2^{\epsilon_a}\overline{\Lambda}^{\mathbb{Z}} \subseteq \Lambda^{\mathbb{Z}}$ by injectivity of $\pi_{I_a}$. The sealed $\Lambda_a^{\mathbb{R}}$, $\overline{\Lambda}_a^{\mathbb{R}}$ must be read as the $R$-versions $\Lambda^{\mathbb{Z}} \oplus i\Lambda^{\mathbb{Z}}$, $\overline{\Lambda}^{\mathbb{Z}} \oplus i\overline{\Lambda}^{\mathbb{Z}}$: this is the three-line repair, and right multiplication by $D_a$ finishes. The route's summary defines $\overline{\Lambda}_a^{\mathbb{R}}$ over $\mathbb{Z}_{(2)}$, where the sealed equalities fail on rank grounds. Ceilings: normalise to $[1] \oplus 2N'$ with $N'$ a $0/1$ matrix of rank $\rho - 1$, so $d_\rho(N) = 2d_{\rho-1}(N')$, and a non-zero maximal minor of $N'$ has $|D| \le 1, 2, 3, 5$ at $\rho = 3, 4, 5, 6$. This gives $v_2(d_\rho) \le 1, 2, 2, 3$; extra rows only help. Clause 2: S0425 applies to a basis of $V|_{A_z}$ among the $\tau_l|_{A_z}$. If $\dim V|_{A_z} = |A_z|$, atoms are singletons, the family is coherent with $\rho = 1$, and S0500(a),(c) give $L_{V|_{A_z}} = L_S$. The fact $\epsilon_{\mathrm{char}}(P_z) = 4$ for the 8 sets is in S2162's Description and route 25 Theorem 1.9(1), whose script `scripts/r30_25_real_M7_char.py` exists and whose logic I read; I did not re-run it (Bash forbidden). $\epsilon_{\mathrm{char}}$ and $P_z$ are defined there, not on the card.

**Order of work and comparison.** Sections 1 to 3 and the notes above were on disk before I opened N06, N07, N08, N12, N14, R13 or any History. These files are proof pointers of the successor cards, so I then read the relevant notes and the Histories. No verdict changed. I also ran each referee example against the sealed successor text, as a test of the new statements:

- N06 web: $\Sigma_2(0) = i\varpi$, $T_{=1}(0) = \emptyset$, and $i\varpi \equiv \varpi \pmod{\varpi^2}$, so S4120 Branch C holds there.
- N07 E3: the fifth piece of depth 2 is deep, so $x_0 \notin C_T^{\mathrm{deep}}$, and S4122(3b) makes no claim at $x_0$.
- N08 $k = 4$ example: $W_0^{\mathrm{ext}} = 1$, so it is outside S4130(3).
- N08 Counterexample A: S4131 reads $4 \le 0 + 0 + 1 \cdot 4$, true. Counterexample B: $|N_T| = 3$, S4131 reads $\min c_0 = 2 \le 3$, true.
- N12 example, $q = x_1x_2 + x_3$: $q_{12}$ is non-constant on the radical, S4150 gives density $\frac{1}{2}$, correct. Its four singleton punctures have codimension 3, Kraft sum $\frac{1}{2} \ge \frac{1}{4}$.
- N14 example: S4160(4) at a point of $\{x_1 = 0\}$ has the third piece active with valuation $-1$, so $e \ge 1$ is required, and $c_{l_1} + c_{l_2} = 2\varpi^{-3} \in \varpi^{-1}R$ holds.

On S4163: N14's note has the same complexification line ("$R$ is free over $\mathbb{Z}_{(2)}$"), so with N14 counted as part of the pointer the step is proved there, and the one point left is the sealed text's undefined $\Lambda_a^{\mathbb{R}}$. Minor against Correct makes no difference to the coordinator's action. My ceilings and clause 2 agree with N14.

N08 records that S2741's $Q_S$ must be read as downward subcubes; in S4130 they are, since $S \subseteq C_0(A_T)$ and $0 \in A_T$.

## 5. Flags outside the batch

- S3080 sealed text sets $D_k(d) := \sum_{j=0}^{k-1}\binom{d}{j}$, which clashes with S0041's $\sum_{j \le k}$.
- S2661 and S2680 normalize every $l \in H$ "via S2342(1)", which is sealed for $H_{\mathrm{deep}}$ only. The same unit argument covers any $c_l \ne 0$, and shells of depth $\le E - 3$ need no normalization, so this is harmless.
