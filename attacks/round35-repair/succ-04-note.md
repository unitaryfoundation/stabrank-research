# Round 35, succ-04 note: corrected proofs for route 04 (Type 2+1+1, 2+2, 4 deep cells)

Holds the proofs of S3660-S3674. Route file: `attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md`.

## 0. Setting and residue facts {#sec-0}

Setting of route section 1.1: the $\varpi^3$-normalized setting of S2680 at cutoff $e_{\mathrm{sh}} \ge 0$ (S2240 for $L, H, U_{\le T_*}, H_{\mathrm{sh}}, H_{\mathrm{deep}}$; S2342(1) for the normalization $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$). $\Omega_T^\circ := C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ as in S2940. Write $M := \varpi^{-e_{\mathrm{sh}}} R$.

**(F0) Congruence.** If $x \in \Omega_T^\circ$ then $\sum_{l \in T} c_l \tau_l(x) = t_{\mathrm{deep}}(x) \in M$: this is S2240(1), since the deep active set at $x$ is exactly $T$.

**(F1) Residues.** $\mu_4 \to (R/\varpi^3 R)^\times$ is a bijection (S2342(1)). For a unit $u \in R^\times$ write $[u] \in \mu_4$ for its residue. Note $\overline{\omega} = \omega^{-1}$ for $\omega \in \mu_4$.

**(F2) Pair depths.** If $e_a = e_b = e$ and both are normalized,
$$c_a + \zeta c_b = \varpi^{-e}\bigl(1 + \zeta + \varpi^3(r_a + \zeta r_b)\bigr),$$
so $-v_\varpi(c_a + \zeta c_b)$ equals $e - 1$ for $\zeta = \pm i$, equals $e - 2$ for $\zeta = +1$, and is at most $e - 3$ for $\zeta = -1$.

**(F3) Gap-one residues.** Let $r, r' \in R$ and let $\rho \in \{0,1\}$ be the class of $r + r'$ in $R/\varpi R$, $\epsilon := (-1)^\rho$. Then
$$1 + \varpi^2(r + ir') \equiv \epsilon, \qquad -i + \varpi^2(r - ir') \equiv -i\epsilon \pmod{\varpi^3 R}.$$
Proof: $r \pm ir' \equiv r + r' \pmod{\varpi}$, so both left sides depend only on $\rho$. For $\rho = 1$ use $\varpi^2 = 2i$: $1 + 2i + 1 = 2\varpi$ and $-i + 2i - i = 0$, both in $\varpi^3 R$.

**(F4) Consequence for a gap-one pair.** With $e_a = e_b = e$: $\varpi^{e-1}(c_a + ic_b) = 1 + \varpi^2(r_a + ir_b)$ and $\varpi^{e-1}(c_a - ic_b) = -i + \varpi^2(r_a - ir_b)$, using $1 - i = -i\varpi$. By (F3),
$$[\varpi^{e-1}(c_a - ic_b)] = -i\,[\varpi^{e-1}(c_a + ic_b)].$$

## 1. Type 2+1+1: lock, enumeration, shift identity, star {#sec-1}

$T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ with $e_1 = e_2 > e_3 > e_4 \ge e_{\mathrm{sh}} + 3$, $\delta_{13} := e_1 - e_3$, $\delta_{34} := e_3 - e_4$. For $(\zeta, \eta) \in \mu_4^2$:
$$\Omega_{T,(\zeta,\eta)}^\circ := \{x \in \Omega_T^\circ : \tau_{l_2}(x) = \zeta\tau_{l_1}(x),\ \tau_{l_3}(x) = \eta\tau_{l_1}(x)\},$$
$$c_{12} := c_{l_1} + \zeta c_{l_2}, \qquad \tilde{c}_{123} := c_{l_3} + \overline{\eta}c_{12}.$$
These slices partition $\Omega_T^\circ$ because $\tau_l \in \mu_4$.

**Proof of S3660.** Let $x$ lie in the slice. Substituting the two phase relations, $\sum_{j \le 3} c_{l_j}\tau_{l_j}(x) = \tilde{c}_{123}\tau_{l_3}(x)$, so (F0) reads
$$\tilde{c}_{123}\tau_{l_3}(x) + c_{l_4}\tau_{l_4}(x) = t_{\mathrm{deep}}(x) \in M. \tag{1}$$
Since $v_\varpi(c_{l_4}) = -e_4 < -e_{\mathrm{sh}}$, (1) gives $v_\varpi(\tilde{c}_{123}) = -e_4$. Since $v_\varpi(c_{l_3}) = -e_3 < -e_4$, the definition of $\tilde{c}_{123}$ gives $v_\varpi(c_{12}) = -e_3$. Multiply (1) by $\varpi^{e_4}\overline{\tau_{l_3}(x)}$. As $\varpi^{e_4}c_{l_4} \equiv 1$ and $\varpi^{e_4}M \subseteq \varpi^3 R$,
$$\tau_{l_4}(x)\overline{\tau_{l_3}(x)} \equiv -\varpi^{e_4}\tilde{c}_{123} \pmod{\varpi^3 R}.$$
By (F1) the left side, an element of $\mu_4$, is the constant $\zeta_{34} := -[\varpi^{e_4}\tilde{c}_{123}]$, which depends on $(l_1, l_2, l_3, \zeta, \eta)$ only. Substituting $\tau_{l_3} = \overline{\zeta_{34}}\tau_{l_4}$ in (1) gives $t_{\mathrm{deep}}(x) = \tilde{c}_{1234}\tau_{l_4}(x)$ with $\tilde{c}_{1234} := c_{l_4} + \overline{\zeta_{34}}\tilde{c}_{123}$, and $\tilde{c}_{1234} \in M$ because $\tau_{l_4}(x)$ is a unit. $\square$

The route's (1.10) writes $\varpi^{e_4}\tilde{c}_{123} \equiv -\overline{\zeta_{34}}$; the conjugate is a slip, see section 7.

**Proof of S3661.** On a realized branch, $v_\varpi(c_{12}) = -e_3$, so (F2) gives: $\zeta = \pm i$ if $\delta_{13} = 1$, $\zeta = +1$ if $\delta_{13} = 2$, $\zeta = -1$ if $\delta_{13} \ge 3$. Fix $\zeta$, put $w := \varpi^{e_3}c_{12} \in R^\times$ and $\eta^* := -[w]$. Then
$$\varpi^{e_3}\tilde{c}_{123} = (1 + \varpi^3 r_{l_3}) + \overline{\eta}w \equiv 1 - \overline{\eta}\eta^* \pmod{\varpi^3 R}.$$
For $\overline{\eta}\eta^* = 1, -1, \pm i$ the right side has valuation $\ge 3$, exactly $2$, exactly $1$. Since $v_\varpi(\varpi^{e_3}\tilde{c}_{123}) = \delta_{34}$ on a realized branch: $\eta = \eta^*$ if $\delta_{34} \ge 3$, $\eta = -\eta^*$ if $\delta_{34} = 2$, $\eta = \pm i\eta^*$ if $\delta_{34} = 1$. $\square$

**Proof of S3662.** By S3660, on the slice $\tau_{l_3} = \overline{\zeta_{34}}\tau_{l_4}$, $\tau_{l_1} = \overline{\eta}\,\overline{\zeta_{34}}\tau_{l_4}$, $\tau_{l_2} = \zeta\overline{\eta}\,\overline{\zeta_{34}}\tau_{l_4}$; substitute. The form $L(d) := d_{l_4} + \overline{\zeta_{34}}(d_{l_3} + \overline{\eta}(d_{l_1} + \zeta d_{l_2}))$ is $K$-linear with $L(c) = \tilde{c}_{1234} \in M$ and all four coefficients in $\mu_4$. So $L(d) = \tilde{c}_{1234} - L(c - d)$. If all four $c_{l_j} - d_{l_j}$ lie in $M$ then $L(d) \in M$. If $L(d) = 0$ and three of them lie in $M$, then the fourth times a unit lies in $M$. $\square$

**Proof of S3663.** Let $T = \{l_1, l_2, l_3, l_4\}$, $T' = \{l_1, l_2, l_3, l'_4\}$ be as above, both realized on $(\zeta, \eta)$. The scalar $\tilde{c}_{123}$ is the same for both. S3660 gives $e_4 = -v_\varpi(\tilde{c}_{123}) = e'_4$ and the same $\zeta_{34}$, whence $c_{l_4} - c_{l'_4} = \tilde{c}_{1234}(l_4) - \tilde{c}_{1234}(l'_4) \in M$. $\square$

## 2. Parity separation for S3321, cross-branch remainder lock {#sec-2}

**(G1) Upper branches at $\delta_{13} = 1$.** By (F4) with $e = e_1$, $e - 1 = e_3$: $\eta^*(-i) = -i\,\eta^*(+i)$. So $\eta^*(+i)$ and $\eta^*(-i)$ have opposite parity (a root in $\{\pm 1\}$ has parity $0$, in $\{\pm i\}$ parity $1$).

**(G2) Lower branches at $\delta_{34} = 1$.** Fix $\zeta$, put $\overline{\eta^*}w = -1 + \varpi^3 s$, $s \in R$. Then
$$\varpi^{e_4}\tilde{c}_{123}(\zeta, i\eta^*) = \varpi^{-1}\bigl(1 + i + \varpi^3(r_{l_3} - is)\bigr) = 1 + \varpi^2(r_{l_3} - is),$$
$$\varpi^{e_4}\tilde{c}_{123}(\zeta, -i\eta^*) = \varpi^{-1}\bigl(1 - i + \varpi^3(r_{l_3} + is)\bigr) = -i + \varpi^2(r_{l_3} + is).$$
By (F3) with $(r, r') = (r_{l_3}, -s)$ the residues are $\epsilon$ and $-i\epsilon$. Hence, with S3660,
$$\zeta_{34}(\zeta, -i\eta^*) = -i\,\zeta_{34}(\zeta, i\eta^*).$$

**Proof of the injectivity in S3321.** Let $b = (\zeta, \eta) \ne b' = (\zeta', \eta')$ be realized branches of $T$.
- If $\zeta = \zeta'$, then S3661 forces $\delta_{34} = 1$ and $\{\eta, \eta'\} = \{\pm i\eta^*\}$, and (G2) gives opposite parities of $\zeta_{34}$.
- If $\zeta \ne \zeta'$, then S3661 forces $\delta_{13} = 1$ and $\{\zeta, \zeta'\} = \{\pm i\}$. The quotient $\eta/\eta^*(\zeta)$ lies in $\{\pm 1\}$ if $\delta_{34} \ge 2$ and in $\{\pm i\}$ if $\delta_{34} = 1$, the same parity for both branches, so (G1) gives opposite parities of $\eta$ and $\eta'$.

The parity lock is $\tau_l = i^{\tilde{\lambda}_l}(-1)^{\tilde{q}_l}$ (S2680). The three clauses of S3321 then follow as in route Theorem 1.2(2): the slices partition $\Omega_T^\circ$ and each lies in its $A_{T,a(b)}$, these are pairwise disjoint, and a point of $A_{T,a(b)} \setminus (U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}}))$ has deep active set exactly $T$. $\square$

**Proof of S3674.** Let $\delta_{34} = 1$ and suppose $T$ is realized on both $(\zeta, i\eta^*)$ and $(\zeta, -i\eta^*)$. Write $\tilde{c}^\pm := \tilde{c}_{123}(\zeta, \pm i\eta^*) = c_{l_3} \mp i\overline{\eta^*}c_{12}$ and $\xi_\pm$ for the two values of $\zeta_{34}$. By (G2), $\overline{\xi_-} = i\overline{\xi_+}$, so
$$\tilde{c}_{1234}^+ - \tilde{c}_{1234}^- = \overline{\xi_+}\bigl(\tilde{c}^+ - i\tilde{c}^-\bigr) = \overline{\xi_+}(1 - i)\bigl(c_{l_3} + \overline{\eta^*}c_{12}\bigr).$$
Both $\tilde{c}_{1234}^\pm$ lie in $M$ and $1 - i = -i\varpi$, so $c_{l_3} + \overline{\eta^*}c_{12} \in \varpi^{-(e_{\mathrm{sh}}+1)}R$. The same computation applies to $l_4, l'_4$ on the two branches when $c_{l_4} - c_{l'_4} \in M$. $\square$

This is route Lemma 1.3 with the sign fixed. The route's $c_{l_3} - \overline{\eta^*}c_{12}$ has exact depth $e_3 - 2 \ge e_{\mathrm{sh}} + 2$, so its version could never hold.

## 3. Type 2+2 and Type 4: pair reduction, lock, parity separation {#sec-3}

$T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ of Type $(2+2)$ ($e_1 = e_2 > e_3 = e_4 \ge e_{\mathrm{sh}} + 1$, $e_1 \ge e_{\mathrm{sh}} + 3$, $\delta := e_1 - e_3$) or Type $(4)$ ($e_1 = \dots = e_4 =: e \ge e_{\mathrm{sh}} + 3$). For $b = (\zeta_1, \zeta_2) \in \mu_4^2$:
$$\Omega_{T,b}^\circ := \{x \in \Omega_T^\circ : \tau_{l_2}(x) = \zeta_1\tau_{l_1}(x),\ \tau_{l_4}(x) = \zeta_2\tau_{l_3}(x)\},$$
$$c_{12} := c_{l_1} + \zeta_1 c_{l_2}, \quad c_{34} := c_{l_3} + \zeta_2 c_{l_4}, \quad e_{\mathrm{eff}}(b) := \max\bigl(-v_\varpi(c_{12}), -v_\varpi(c_{34})\bigr).$$
All 16 pairs $b$ are allowed: the slices partition $\Omega_T^\circ$.

**Proof of S3664.** On a realized slice (F0) reads
$$c_{12}\tau_{l_1}(x) + c_{34}\tau_{l_3}(x) = t_{\mathrm{deep}}(x) \in M. \tag{2}$$
Ultrametrically, either both coefficients lie in $M$, or both have the same valuation $-e_{\mathrm{eff}} < -e_{\mathrm{sh}}$. If $c_{12} \in M$ then, as $e_1 \ge e_{\mathrm{sh}} + 3$, (F2) excludes $\zeta_1 \in \{+1, \pm i\}$, so $\zeta_1 = -1$ and $l_1 \equiv_{\mathrm{sh}} l_2$. Likewise for the lower pair if $e_3 \ge e_{\mathrm{sh}} + 3$.

Type $(2+2)$, using $-v_\varpi(c_{34}) \le e_3 - 1$ always. If $\delta \ge 2$: $\zeta_1 = \pm i$ or $+1$ would give $-v_\varpi(c_{12}) \ge e_1 - 2 \ge e_3$ and $\ge e_{\mathrm{sh}} + 1$, a mismatch. So $\zeta_1 = -1$. If $\delta = 1$: $\zeta_1 = \pm i$ gives $-v_\varpi(c_{12}) = e_3 \ge e_{\mathrm{sh}} + 2$, a mismatch. If $\zeta_1 = +1$ then $-v_\varpi(c_{12}) = e_3 - 1 = e_1 - 2 \ge e_{\mathrm{sh}} + 1$, so matching forces $\zeta_2 = \pm i$ and $e_{\mathrm{eff}} = e_3 - 1$. If $\zeta_1 = -1$ and $e_{\mathrm{eff}} \ge e_{\mathrm{sh}} + 1$ then $-v_\varpi(c_{34}) = -v_\varpi(c_{12}) \le e_3 - 2$, so $\zeta_2 \in \{\pm 1\}$.

Type $(4)$: if $\zeta_1 = \pm i$ then $-v_\varpi(c_{12}) = e - 1 \ge e_{\mathrm{sh}} + 2$ and matching forces $\zeta_2 = \pm i$; if $\zeta_1 = +1$ then $-v_\varpi(c_{12}) = e - 2 \ge e_{\mathrm{sh}} + 1$ and matching forces $\zeta_2 = +1$; and symmetrically in $(\zeta_1, \zeta_2)$. $\square$

**Proof of S3665.** Let $e_{\mathrm{eff}} \ge e_{\mathrm{sh}} + 3$, $\omega_{12} := [\varpi^{e_{\mathrm{eff}}}c_{12}]$, $\omega_{34} := [\varpi^{e_{\mathrm{eff}}}c_{34}]$, $\eta := -\omega_{12}\overline{\omega_{34}}$. Multiply (2) by $\varpi^{e_{\mathrm{eff}}}\overline{\tau_{l_1}(x)}$ and reduce mod $\varpi^3 R$: $\omega_{12} + \omega_{34}\tau_{l_3}(x)\overline{\tau_{l_1}(x)} \equiv 0$. By (F1), $\tau_{l_3} = \eta\tau_{l_1}$ on the slice. Substituting $\tau_{l_1} = \overline{\eta}\tau_{l_3}$ in (2): $t_{\mathrm{deep}}(x) = \tilde{c}_T\tau_{l_3}(x)$ with $\tilde{c}_T := c_{34} + \overline{\eta}c_{12} \in M$. $\square$

**Proof of S3666.** Type $(2+2)$, $b = (\zeta_1, \zeta_2)$ realized with $e_{\mathrm{eff}}(b) \ge e_{\mathrm{sh}} + 3$, so $e_3 \ge e_{\mathrm{sh}} + 4$. Let $x \in \Omega_T^\circ \cap A_{T,a(b)}$ lie in $\Omega_{T,b'}^\circ$, $b' = (\zeta'_1, \zeta'_2)$. Then $\zeta'_j$ and $\zeta_j$ have equal parity, and $\tau_{l_3}(x)\overline{\tau_{l_1}(x)}$ has the parity of $\eta(b)$. Show $b' = b$. By S3664, $\zeta_1, \zeta'_1 \in \{\pm 1\}$.

Case $\delta \ge 2$: $\zeta_1 = \zeta'_1 = -1$, so $c_{12}$ is common, and $e_{\mathrm{eff}}(b') = e_{\mathrm{eff}}(b)$ with $v_\varpi(c_{34}(\zeta'_2)) = v_\varpi(c_{34}(\zeta_2))$. By (F2), $\zeta'_2 = \zeta_2$ unless $\{\zeta_2, \zeta'_2\} = \{\pm i\}$. In that case $e_{\mathrm{eff}} = e_3 - 1$ and (F4) gives $\omega_{34}(-i) = -i\,\omega_{34}(+i)$, so $\eta(\zeta_1, -i) = i\,\eta(\zeta_1, +i)$ have opposite parity, a contradiction.

Case $\delta = 1$, $\zeta_1 = +1$: $\zeta_2 = \pm i$, $e_{\mathrm{eff}}(b) = e_3 - 1$, and $\zeta'_2 = \pm i$. If $\zeta'_1 = -1$ then $-v_\varpi(c_{34}') = e_3 - 1 > e_{\mathrm{sh}}$ while $-v_\varpi(c_{12}') \le e_3 - 2$, a mismatch. So $\zeta'_1 = +1$, $c_{12}$ is common, and the parity argument above gives $\zeta'_2 = \zeta_2$.

Case $\delta = 1$, $\zeta_1 = -1$: $e_{\mathrm{eff}}(b) = -v_\varpi(c_{12}) \le e_3 - 2$ and $\zeta_2 \in \{\pm 1\}$, so $\zeta'_2 \in \{\pm 1\}$. S3664 excludes $\zeta'_1 = +1$ (it would force $\zeta'_2 = \pm i$). So $\zeta'_1 = -1$, $c_{12}$ is common, and $v_\varpi(c_{34}(\zeta'_2)) = v_\varpi(c_{34}(\zeta_2))$ gives $\zeta'_2 = \zeta_2$ by (F2).

So $\Omega_T^\circ \cap A_{T,a(b)} = \Omega_{T,b}^\circ$. The second equality follows since a point of $A_{T,a(b)}$ off $U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$ has deep active set exactly $T$. Count: $\delta \ge 2$ gives at most $2$ branches ($\zeta_2$ unique or $\pm i$); $\delta = 1$ gives at most $2$ with $\zeta_1 = +1$ and at most $1$ with $\zeta_1 = -1$. $\square$

The route proves injectivity only among branches with $e_{\mathrm{eff}} \ge e_{\mathrm{sh}} + 3$ and then asserts the set equality. The case analysis above also rules out shallow or boundary branches $b'$ sharing the parity vector. Type $(4)$ is excluded: by (F4), $(+i, +i)$ and $(-i, -i)$ have equal $\zeta$-parities and $\eta(-i, -i) = \eta(+i, +i)$, so the parity vector does not separate them.

## 4. Type 2+2 and Type 4: shift discrepancy {#sec-4}

On any slice of section 3 and for every $d \in K^4$,
$$\sum_{j=1}^4 d_{l_j}\tau_{l_j}(x) = (d_{l_1} + \zeta_1 d_{l_2})\tau_{l_1}(x) + (d_{l_3} + \zeta_2 d_{l_4})\tau_{l_3}(x). \tag{3}$$

**Proof of S3667.** Let $e_{\mathrm{eff}}(b) \le e_{\mathrm{sh}}$ and let $d$ be constant on $\equiv_{\mathrm{sh}}$-classes of $H_{\ge e_{\mathrm{sh}}+3}$ and zero on $H_{\le e_{\mathrm{sh}}+2}$. By S3664, $\zeta_1 = -1$ and $l_1 \equiv_{\mathrm{sh}} l_2$, so the first bracket in (3) is $d_{l_1} - d_{l_2} = 0$. If $e_3 \ge e_{\mathrm{sh}} + 3$, likewise $\zeta_2 = -1$, $l_3 \equiv_{\mathrm{sh}} l_4$. If $e_3 \le e_{\mathrm{sh}} + 2$, then $d_{l_3} = d_{l_4} = 0$. $\square$

**Proof of S3668.** Let $e_{\mathrm{eff}}(b) \ge e_{\mathrm{sh}} + 3$, $\eta$ and $\tilde{c}_T$ from S3665. Substituting $\tau_{l_1} = \overline{\eta}\tau_{l_3}$ in (3) gives $\sum_j d_{l_j}\tau_{l_j}(x) = L(d)\tau_{l_3}(x)$, with $L(d) := d_{l_3} + \zeta_2 d_{l_4} + \overline{\eta}(d_{l_1} + \zeta_1 d_{l_2})$, a $K$-linear form with coefficients in $\mu_4$ and $L(c) = \tilde{c}_T$. As in S3662, $L(d) = \tilde{c}_T - L(c - d)$. If $\zeta_1 = -1$ then $-v_\varpi(c_{l_1} - c_{l_2}) = e_{\mathrm{eff}} > e_{\mathrm{sh}}$, so $l_1 \not\equiv_{\mathrm{sh}} l_2$. $\square$

Why the restriction to $\zeta_1 = -1$ cannot be dropped (S3328 clause 2b). At $\zeta_1 = +1$, $c_{12} = (c_{l_1} - c_{l_2}) + 2c_{l_2}$ has depth $e_1 - 2$ regardless of $c_{l_1} - c_{l_2}$, so $l_1 \equiv_{\mathrm{sh}} l_2$ is compatible with $e_{\mathrm{eff}} \ge e_{\mathrm{sh}} + 3$. For class-uniform $d$ with $l_1 \equiv_{\mathrm{sh}} l_2$ and $l_3 \equiv_{\mathrm{sh}} l_4$, the form becomes $(1 + \zeta_2)d_{\mathcal{C}_3} + 2\overline{\eta}d_{\mathcal{C}_1}$ with no unit coefficient, so no zero-loss pivot exists on such a branch.

**Proof of S3669.** Let $e_{\mathrm{eff}}(b) \le e_{\mathrm{sh}} + 2$ and $c_l - d_l \in \varpi^{-(e_{\mathrm{sh}}+2)}R$ for $l \in T$. Then $D_{12} := d_{l_1} + \zeta_1 d_{l_2} = c_{12} - \bigl((c_{l_1} - d_{l_1}) + \zeta_1(c_{l_2} - d_{l_2})\bigr) \in \varpi^{-(e_{\mathrm{sh}}+2)}R$, and the same for $D_{34}$. If $d_{l_3} = d_{l_4} = 0$ then $D_{34} = 0$. Equation (3) is the 2-term formula. $\square$

The hypothesis on $c_l - d_l$ holds for the shifts of S3670 ($c_l - d_l \in M$ on $H_{\ge e_{\mathrm{sh}}+3}$, and $d_l = 0$ with $c_l \in \varpi^{-(e_{\mathrm{sh}}+2)}R$ on $H_{\le e_{\mathrm{sh}}+2}$). No statement about support or crosstalk is made: at $e_{\mathrm{eff}} \le e_{\mathrm{sh}} + 2$ there is no $\tau_{l_3}/\tau_{l_1}$ lock, and the two equations $a_{12}, a_{34}$ do not separate $\zeta = +i$ from $\zeta = -i$ or $\zeta = +1$ from $\zeta = -1$.

## 5. Triangular class pivots {#sec-5}

Let $\mathcal{V}$ be the set of $\equiv_{\mathrm{sh}}$-classes of $H_{\ge e_{\mathrm{sh}}+3}$ (S2952). A *pivot edge* $h$ is a triple (cell $S_h$, branch label, form $L_h$), one of:
- kind 3: $S_h = \{l_1, l_2, l_3\}$, $e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 3$, $(\zeta, \eta) \in \mu_4^2$ with $\Omega_h^\circ := \{x \in \Omega_{S_h}^\circ : \tau_{l_2} = \zeta\tau_{l_1}, \tau_{l_3} = \eta\tau_{l_1}\} \ne \emptyset$, and $L_h(d) := d_{l_3} + \overline{\eta}(d_{l_1} + \zeta d_{l_2})$;
- kind 2+1+1: a realized branch of S3660, with $L_h$ the form of S3662;
- kind 2+2 or 4: a realized branch of S3665 with $e_{\mathrm{eff}} \ge e_{\mathrm{sh}} + 3$, with $L_h$ the form of S3668.

In each kind $S_h \subseteq H_{\ge e_{\mathrm{sh}}+3}$ (for the third, $e_3 > e_{\mathrm{eff}}$), the coefficients of $L_h$ lie in $\mu_4$, $L_h(c) \in M$, and $\sum_{l \in S_h} d_l\tau_l(x) = L_h(d)\tau_{l_*}(x)$ on $\Omega_h^\circ$. For kind 3, $L_h(c)\tau_{l_3}(x) = t_{\mathrm{deep}}(x) \in M$ by (F0) on the slice; no appeal to S3081 is needed.

**Proof of S3670.** Induct on $m$. Root classes: $c_u - d_u = c_u - c_{l_0(\mathcal{C})} \in M$ by definition of $\equiv_{\mathrm{sh}}$. Step $m$: all pieces of $S_{h_m}$ other than the unique $l_* \in S_{h_m} \cap \mathcal{C}_m$ lie in classes already treated, so $L_{h_m}(d) = 0$ determines $d_{l_*}$ uniquely (unit coefficient). Set $d_u := d_{l_*}$ on $\mathcal{C}_m$. Then $L_{h_m}(c - d) = L_{h_m}(c) \in M$ and $c_l - d_l \in M$ for $l \in S_{h_m} \setminus \{l_*\}$, so $c_{l_*} - d_{l_*} \in M$, and for $u \in \mathcal{C}_m$, $c_u - d_u = (c_u - c_{l_*}) + (c_{l_*} - d_{l_*}) \in M$. Later steps do not change the earlier equations, since these involve only earlier classes. $\square$

**Proof of S3671.** Off $U_{\le T_*}$, $\mathbf{1}_{\Lambda_k} = \sum_{l \in H} c_l s_l$, so $\widetilde{G}(x) - \mathbf{1}_{\Lambda_k}(x) = -\sum_{l \in H} d_l s_l(x)$, and only active pieces of $H_{\ge e_{\mathrm{sh}}+3}$ contribute.
- Deep 2-cell $\{l, l'\}$: if $\max(e_l, e_{l'}) \le e_{\mathrm{sh}} + 2$ then $d_l = d_{l'} = 0$. Otherwise S2342(2) gives $e_l = e_{l'}$, $\tau_{l'} = -\tau_l$, and $c_l - c_{l'} \in M$, so $l \equiv_{\mathrm{sh}} l'$, $d_l = d_{l'}$, and the sum vanishes.
- Pivot edge $h$ with $L_h$ in the span: at $x \in \Omega_h^\circ$ the deep active set is $S_h$, the sum is $L_h(d)\tau_{l_*}(x)$, and $L_h(d) = 0$ because $d$ is class-uniform and annihilates the spanning forms.
- Star companion: if $h$ has cell $\{l_1, l_2, l_3, l_4\}$ and $h'$ has cell $\{l_1, l_2, l_3, l'_4\}$ on the same $(\zeta, \eta)$, S3663 gives the same $\zeta_{34}$ and $l_4 \equiv_{\mathrm{sh}} l'_4$, so $L_{h'}(d) = L_h(d)$ for class-uniform $d$.
- Doubly coherent slices: S3667. $\square$

The route's parenthesis in Theorem 4.1(2c), that a Type $(2+1+1)$ branch with $e_4 \in \{e_{\mathrm{cut}}+1, e_{\mathrm{cut}}+2\}$ inherits the pivot of its top triple on the same branch, is vacuous. A pivoted kind-3 edge has $\tilde{c}_{123} = L_h(c) \in M$, whereas such a 4-cell branch forces $v_\varpi(\tilde{c}_{123}) = -e_4 < -e_{\mathrm{sh}}$ by the first step of the S3660 proof, which needs only $e_4 \ge e_{\mathrm{sh}} + 1$.

Route clause (2a), identity on all of $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{E}_{e_{\mathrm{cut}}+2})$, is not carried over: it rests on S3080's defect locus, whose relation to class-uniform shifts is not proved in the route.

## 6. Ambient piece and mixed-layer constancy {#sec-6}

**Proof of S3672.** Let $(T, b)$ be a realized branch of S3660 (take $l_* = l_4$, $L$ from S3662, $A_{T,a(b)}$ from S3321) or a realized Type $(2+2)$ branch with $e_{\mathrm{eff}} \ge e_{\mathrm{sh}} + 3$ (take $l_* = l_3$, $L$ from S3668, $A_{T,a(b)}$ from S3666). Set $g := L(d)\tau_{l_*}\mathbf{1}_{A_{T,a(b)}}$. The three parity conditions are affine-linear on $A_T$, and $A_{T,a(b)}$ contains the slice, so it is a non-empty affine subflat with $\dim A_{T,a(b)} \ge \dim A_T - 3$; and $\tau_{l_*}$ is defined on it since $A_{T,a(b)} \subseteq A_{l_*}$. On the slice, $g = \sum_j d_{l_j}\tau_{l_j}$ by S3662 or S3668. Off the slice, $g$ vanishes outside $U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$ because $A_{T,a(b)} \setminus (U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})) = \Omega_{T,b}^\circ$ by S3321(3) or S3666. Membership $L(d) \in M$ is S3662 or S3668. $\square$

No statement on sums of such pieces is made here. A cell-by-cell correction telescopes against 3-cell corrections only via S3331, which remains `stated`.

**Proof of S3673.** Let $e_{\mathrm{sh}} = 0$, $(T, b)$ as in S3672 or a Type $(4)$ branch with $e_{\mathrm{eff}} \ge 3$, $\tilde{c} := \tilde{c}_{1234}$ or $\tilde{c}_T$, and $\Omega_{T,b}^H := \Omega_{T,b}^\circ \setminus \bigcup_{l \in H \setminus T} A_l$. At $x \in \Omega_{T,b}^H$ no piece of $L$ or $H \setminus T$ is active, so $\mathbf{1}_{\Lambda_k}(x) = \sum_j c_{l_j}\tau_{l_j}(x) = \tilde{c}\,\tau_{l_*}(x)$. Taking absolute values, $\mathbf{1}_{\Lambda_k}(x) = |\tilde{c}|$, independent of $x$. If this is $1$ then $\tau_{l_*}(x) = \tilde{c}^{-1}$ is constant, so all four phases are constant on $\Omega_{T,b}^H$. $\square$

## 7. Errors found in the route file {#sec-7}

These go beyond the review's table, which calls route Theorem 1.1 "mostly correct".

| route place | error | fix |
|---|---|---|
| (1.4) | $\varpi^{e_3}c_{12} \equiv -\overline{\eta_{b_1}}$ | $\equiv -\eta_{b_1}$. With the conjugate, the bullet "forces $\eta_b = \eta_{b_1}$" is false unless $\eta_{b_1} = \pm 1$. Here $\eta_{b_1}$ is $\eta^*$ of S3661 |
| (1.10) | $\varpi^{e_4}\tilde{c}_{123} \equiv -\overline{\zeta_{34}}$ | $\equiv -\zeta_{34}$ |
| section 1.2, $\delta_{34} = 2$ bullet | "under $\varpi^3$-unit alignment", $b_2 \in \{1, 2\}$ alternative | no alternative: $\eta = -\eta^*$ always (S3661) |
| Theorem 1.2 proof | cites S3081(1) for $\eta_4 = -i\eta_3$ in the $\varpi^3$ normalization | direct: (G1); S3082(1) is the card under $\varpi^2$ normalization |
| Lemma 1.3 | $c_{l_3} - \overline{\eta}(\dots)$ | $c_{l_3} + \overline{\eta^*}(\dots)$, see S3674 |
| Theorem 3.1(3) proof | $\eta_{2,4} = -i\eta_{2,3}$ | $\eta_{2,4} = +i\eta_{2,3}$; parity unaffected |
| Theorem 3.1(3) | set equality asserted from injectivity on deep branches only | needs the separation from non-deep branches, S3666 proof |
| Theorem 4.1(2c) | boundary parenthesis | vacuous, section 5 |

None of these changes the coefficient formula $\tilde{c}_{1234}$, the identity (2.1) or $\tilde{c}_T$.

Sealed S3320 has one more slip the review does not list: its congruences carry a spurious $i$. The relation $\zeta_{34}u_{l_4} \equiv iw_b \pmod 2$ should read $\zeta_{34}u_{l_4} \equiv -w_b \pmod{\varpi^3}$; since $i \not\equiv \pm 1 \pmod 2$ the sealed form picks the wrong parity class, not merely a non-unique root. S3323 clause 1 and S3327 clause 3 inherit it.
