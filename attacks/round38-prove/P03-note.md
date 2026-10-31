# Round 38, P03 note: zero-crosstalk and 4-cell extinction

Agent P03, 2026-10-31. Nothing was run. This note holds the proofs of the new cards S4340-S4347 and the reasons for the outcomes on S3325, S3331, S3322, S3323, S3332, S3333.

## 0. Setting and residue facts {#sec-0}

Setting of S3920 with $e_{\mathrm{sh}} := e_{\mathrm{cut}}$. Write $M := \varpi^{-e_{\mathrm{sh}}}R$, $U := U_{\le T_*}$, $v := v_\varpi$, $e_l := -v(c_l)$. Every piece of $H_{\mathrm{deep}}$ is normalized, $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$. For $x \notin U$, S2240(1) gives
$$\sum_{l \in J(x)} c_l\tau_l(x) = t_{\mathrm{deep}}(x) \in M. \tag{0}$$
For $x \notin U$, the sum of all active pieces of $H$ at $x$ is $\mathbf{1}_{\Lambda_k}(x)$.

**(R1)** $\mu_4 \to (R/\varpi^3 R)^\times$ is a bijection (S2342(1)).

**(R2)** For $\omega \in \mu_4$: $v(1 - \omega) = \infty, 2, 1$ for $\omega = 1, -1, \pm i$. So if $u \in R$ and $u \equiv 1 - \omega \pmod{\varpi^3}$, then $v(u) \ge 3$, $v(u) = 2$, $v(u) = 1$ according as $\omega = 1$, $\omega = -1$, $\omega = \pm i$.

**(R3)** Modulo $\varpi^2 = 2i$ the group $\mu_4$ has two classes, $\{\pm 1\}$ (parity $0$) and $\{\pm i\}$ (parity $1$), and $1 \not\equiv i \pmod{\varpi^2}$ since $v(1 - i) = 1$.

**(R4) Pair depths.** If $e_a = e_b = e$ then $c_a + \zeta c_b = \varpi^{-e}(1 + \zeta + \varpi^3(r_a + \zeta r_b))$, so by (R2) its depth is $e - 1$, $e - 2$, at most $e - 3$ for $\zeta = \pm i$, $+1$, $-1$.

**(R5) Atoms.** For $Q \subseteq H_{\mathrm{deep}}$, $|Q| \ge 2$, $a \in W_Q$, take $A_{Q,a}$ from S2940, and $\Omega_{Q,a}^\circ := \{x \in A_{Q,a} \setminus U : J(x) = Q\}$ as in S3622. The pair $(Q,a)$ is an *active atom* if $\Omega_{Q,a}^\circ \ne \emptyset$. By S2940(4), for $l, l' \in Q$ the ratio $\tau_l\overline{\tau_{l'}}$ takes values in one coset of $\{\pm 1\}$ on $A_{Q,a}$. So two points of one atom have ratios of equal parity, that is, ratios that agree modulo $\varpi^2$. Distinct flats $A_{Q,a}$ of one $Q$ are disjoint. The relative parity of $\tau_l, \tau_{l'}$ on $A_Q$ differs from $\lambda_l - \lambda_{l'}$ of S2940 by a constant, and equals $\tilde{\lambda}_l - \tilde{\lambda}_{l'}$ of S2680. So the flats $A_{T,a(b)}$ of S3321 and S3666 are flats $A_{T,a}$ of S2940.

**(R6)** A point of $A_{Q,a}$ off $U \cup \mathrm{Ov}_{|Q|+1}(H_{\mathrm{deep}})$ has $J(x) = Q$, so
$$A_{Q,a} \setminus (U \cup \mathrm{Ov}_{|Q|+1}(H_{\mathrm{deep}})) = \Omega_{Q,a}^\circ.$$

## S4341: leader ratios on atoms, and where Hadamard atoms live {#s4341}

**Statement.** Let $(Q,a)$ be an active atom, $Q = \{l_1, l_2, l_3, l_4\}$.

1. If $e_{l_1} = e_{l_2} =: e_1 \ge e_{\mathrm{sh}} + 3$ and $e_1 > e_{l_3} \ge e_{l_4}$, then $\tau_{l_2}\overline{\tau_{l_1}}$ is constant on $\Omega_{Q,a}^\circ$. So $(Q,a)$ is not a Hadamard atom of S3622, and $\epsilon(Q,a) \le 2$.
2. If $(Q,a)$ is a Hadamard atom and $\max_{l \in Q} e_l \ge e_{\mathrm{sh}} + 3$, then all four depths equal one $e \in \{e_{\mathrm{sh}} + 3, e_{\mathrm{sh}} + 4\}$, and the unique solution of the system of S3622 is $f = c$.

**Proof of 1.** Write $e_3 := e_{l_3}$, $e_4 := e_{l_4}$, $\delta := e_1 - e_3$, and $\zeta(z) := \tau_{l_2}(z)\overline{\tau_{l_1}(z)}$ for $z \in \Omega_{Q,a}^\circ$.

*Case $e_3 > e_4$.* S3928 gives $\zeta = -1$ if $\delta \ge 3$ and $\zeta = +1$ if $\delta = 2$, on all of $\Omega_{Q,a}^\circ$. Let $\delta = 1$. Then $\zeta(z) \in \{\pm i\}$. Suppose $\zeta(x) = i$, $\zeta(y) = -i$ with $x, y \in \Omega_{Q,a}^\circ$. Put $w_\pm := \varpi^{e_3}(c_{l_1} \pm ic_{l_2})$. Since $e_3 = e_1 - 1$, $1 + i = \varpi$ and $1 - i = -i\varpi$,
$$w_+ = 1 + \varpi^2(r_{l_1} + ir_{l_2}), \qquad w_- = -i + \varpi^2(r_{l_1} - ir_{l_2}),$$
so $w_+ - w_- \equiv 1 + i = \varpi \pmod{\varpi^2}$. Put $\eta(z) := \tau_{l_3}(z)\overline{\tau_{l_1}(z)}$ and $\theta(z) := \tau_{l_4}(z)\overline{\tau_{l_1}(z)}$. Multiply (0) at $z$ by $\varpi^{e_3}\overline{\tau_{l_1}(z)}$. Since $e_3 > e_4 \ge e_{\mathrm{sh}} + 1$, $\varpi^{e_3}M \subseteq \varpi^2 R$. So with $w = w_+$ at $z = x$ and $w = w_-$ at $z = y$,
$$w + \eta(z) + \varpi^{e_3 - e_4}\theta(z) \equiv 0 \pmod{\varpi^2}.$$
Every element of $\mu_4$ is $\equiv 1 \pmod\varpi$, so the last term is the same modulo $\varpi^2$ at $x$ and at $y$: it is $\varpi$ if $e_3 - e_4 = 1$ and $0$ otherwise. Subtracting, $\eta(x) - \eta(y) \equiv w_- - w_+ \equiv \varpi \not\equiv 0 \pmod{\varpi^2}$. But $\eta(x), \eta(y)$ have equal parity by (R5), a contradiction.

*Case $e_3 = e_4$.* Then $Q$ is of Type $(2+2)$ in S3664. Let $x, y \in \Omega_{Q,a}^\circ$ lie on slices $(\zeta_1, \zeta_2)$, $(\zeta_1', \zeta_2')$ of S3664. If $\delta \ge 2$, S3664(3) gives $\zeta_1 = \zeta_1' = -1$. Let $\delta = 1$; then $\zeta_1, \zeta_1' \in \{\pm 1\}$. Suppose $\zeta_1 = +1$, $\zeta_1' = -1$. S3664(3) at $x$ gives $\zeta_2 \in \{\pm i\}$, so $\zeta_2' \in \{\pm i\}$ by (R5). By (R4), $c_{l_3} + \zeta_2' c_{l_4}$ has depth $e_3 - 1 = e_1 - 2 \ge e_{\mathrm{sh}} + 1$, so $e_{\mathrm{eff}}(\zeta_1', \zeta_2') \ge e_{\mathrm{sh}} + 1$, and S3664(3) at $y$ with $\zeta_1' = -1$ gives $\zeta_2' \in \{\pm 1\}$, a contradiction.

*Non-Hadamard.* Take $l_1$ as the reference column of the matrix $N$ of S3622. The column of $l_2$ is then constant, so it is proportional to the column of $l_1$. A Hadamard matrix has orthogonal columns. So $(Q,a)$ is not Hadamard, and S3622 gives $\epsilon(Q,a) \le 2$. $\square$

**Proof of 2.** Since $\Omega_{Q,a}^\circ \ne \emptyset$, the number of deepest pieces of $Q$ is even (S2400(1)), so it is $2$ or $4$. If it is $2$, order $Q$ with $e_{l_1} = e_{l_2} > e_{l_3} \ge e_{l_4}$, and part 1 excludes a Hadamard atom. So all four depths equal one $e \ge e_{\mathrm{sh}} + 3$. The matrix of the system $\sum_{l \in Q} f_l\tau_l(x) = t_{\mathrm{deep}}(x)$ on $\Omega_{Q,a}^\circ$ is $N$ up to diagonal units, and $N$ has rank $4$. By (0), $f = c$ is a solution, so it is the only one. S3622 gives $f_l \in \varpi^{-(e_{\mathrm{sh}}+4)}R$, so $e \le e_{\mathrm{sh}} + 4$. $\square$

**Tests.** $e_{\mathrm{sh}} = 0$, $c = \varpi^{-e}(1,1,1,1)$, rows of a Hadamard matrix: the sums are $4\varpi^{-e}$ and $0$. They lie in $R$ for $e \le 4$, and not for $e = 5$, as part 2 says. Depths $(4,4,3,2)$ with $r = 0$: $\zeta = i$ needs $\eta \in \{\pm i\}$ and $\zeta = -i$ needs $\eta \in \{\pm 1\}$, as the proof of part 1 says.

## S4340: one term and one ambient flat on every atom of a Type 2+1+1 cell {#s4340}

**Statement.** Let $d : H \to \mathbb{Q}(i)$ satisfy (a), (b) of S3920. Let $Q = \{l_1, \dots, l_4\} \subseteq H_{\mathrm{deep}}$ with $e_1 := e_{l_1} = e_{l_2} > e_3 := e_{l_3} > e_4 := e_{l_4}$, $e_1 \ge e_{\mathrm{sh}} + 3$, and let $(Q,a)$ be an active atom. Then $\zeta := \tau_{l_2}\overline{\tau_{l_1}}$ is constant on $\Omega_{Q,a}^\circ$. Define $l_\sharp \in Q$ and $\gamma \in \mathbb{Q}(i)$ by:

- (i) if $e_3 \le e_{\mathrm{sh}} + 2$: $l_\sharp := l_1$, $\gamma := d_{l_1} + \zeta d_{l_2}$;
- (ii) if $e_4 \le e_{\mathrm{sh}} + 2 < e_3$: $\eta := \tau_{l_3}\overline{\tau_{l_1}}$ is constant on $\Omega_{Q,a}^\circ$, and $l_\sharp := l_3$, $\gamma := d_{l_3} + \overline{\eta}(d_{l_1} + \zeta d_{l_2})$;
- (iii) if $e_4 \ge e_{\mathrm{sh}} + 3$: $\Omega_{Q,a}^\circ$ is one realized branch of S3660, and $l_\sharp := l_4$, $\gamma := L(d)$ of S3662.

Then $\gamma \in \varpi^{-(e_{\mathrm{sh}}+2)}R$ (and $\gamma \in M$ in case (iii)), $\Delta_d = \gamma\tau_{l_\sharp}$ on $\Omega_{Q,a}^\circ$, and $g := \gamma\tau_{l_\sharp}\mathbf{1}_{A_{Q,a}}$ satisfies $\dim A_{Q,a} \ge \dim A_Q - 3$, and $g$ vanishes off $\Omega_{Q,a}^\circ \cup U \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$.

**Proof.** Constancy of $\zeta$ is S4341(1). On $\Omega_{Q,a}^\circ$, $J(x) = Q$, so $\Delta_d = \sum_{j \le 4} d_{l_j}\tau_{l_j}$ there. The flat $A_{Q,a}$ is a non-empty fibre of an affine map $A_Q \to \mathbb{F}_2^3$, which gives the dimension. The vanishing is (R6). Put $c_{12} := c_{l_1} + \zeta c_{l_2}$; S3928 gives $v(c_{12}) = -e_3$.

Case (iii). By S3321(1), read with the branches of S3660, $\Omega_{Q,a}^\circ$ is one realized branch $b$, and $A_{Q,a} = A_{T,a(b)}$ by (R5). Clauses 2 and 4 of S3672 give the rest; all four pieces lie in $H_{\mathrm{top}}$.

Case (i). Then $e_3 = e_{\mathrm{sh}} + 2$, $e_4 = e_{\mathrm{sh}} + 1$, since $e_3 > e_4 \ge e_{\mathrm{sh}} + 1$. So $d_{l_3} = d_{l_4} = 0$ and $\Delta_d = \gamma\tau_{l_1}$. With $\tilde{c}_l = c_l - d_l \in M$ on $l_1, l_2$: $\gamma = c_{12} - (\tilde{c}_{l_1} + \zeta\tilde{c}_{l_2})$ has depth at most $\max(e_3, e_{\mathrm{sh}}) = e_{\mathrm{sh}} + 2$.

Case (ii). Let $w := \varpi^{e_3}c_{12} \in R^\times$, and let $\eta^* \in \mu_4$ with $w \equiv -\eta^*$ modulo $\varpi^3$ (R1). For $z \in \Omega_{Q,a}^\circ$ put $\eta(z) := \tau_{l_3}(z)\overline{\tau_{l_1}(z)}$ and $\tilde{c}(z) := c_{l_3} + \overline{\eta(z)}c_{12}$. Equation (0) reads
$$\tilde{c}(z)\tau_{l_3}(z) + c_{l_4}\tau_{l_4}(z) \in M. \tag{1}$$
Since $v(c_{l_4}) = -e_4 < -e_{\mathrm{sh}}$, $v(\tilde{c}(z)) = -e_4$. Next $\varpi^{e_3}\tilde{c}(z) \equiv 1 - \overline{\eta(z)}\eta^* \pmod{\varpi^3}$ has valuation $\delta_{34} := e_3 - e_4 \ge 1$. By (R2): $\eta(z) = \eta^*$ if $\delta_{34} \ge 3$, $\eta(z) = -\eta^*$ if $\delta_{34} = 2$, $\eta(z) \in \{\pm i\eta^*\}$ if $\delta_{34} = 1$. So $\eta$ is constant unless $\delta_{34} = 1$.

Let $\delta_{34} = 1$. Then $e_3 \ge e_{\mathrm{sh}} + 3$ and $e_4 \le e_{\mathrm{sh}} + 2$ give $e_4 = e_{\mathrm{sh}} + 2$. Suppose $\eta(x) = i\eta^*$, $\eta(y) = -i\eta^*$. Write $\overline{\eta^*}w = -1 + \varpi^3 s$, $s \in R$, $r := r_{l_3}$. Then
$$\varpi^{e_3}\tilde{c}(x) = 1 + \varpi^3 r - i(-1 + \varpi^3 s) = \varpi\bigl(1 + \varpi^2(r - is)\bigr),$$
$$\varpi^{e_3}\tilde{c}(y) = 1 + \varpi^3 r + i(-1 + \varpi^3 s) = \varpi\bigl(-i + \varpi^2(r + is)\bigr),$$
so $\varpi^{e_4}\tilde{c}(x) \equiv 1$ and $\varpi^{e_4}\tilde{c}(y) \equiv -i \pmod{\varpi^2}$. Multiply (1) at $z$ by $\varpi^{e_4}\overline{\tau_{l_3}(z)}$; here $\varpi^{e_4}M = \varpi^2 R$. So $\tau_{l_4}\overline{\tau_{l_3}}(z) \equiv -\varpi^{e_4}\tilde{c}(z) \pmod{\varpi^2}$, which has parity $0$ at $x$ and parity $1$ at $y$, against (R5). So $\eta$ is constant.

Now $d_{l_4} = 0$, and substituting $\tau_{l_1} = \overline{\eta}\tau_{l_3}$, $\tau_{l_2} = \zeta\overline{\eta}\tau_{l_3}$ gives $\Delta_d = \gamma\tau_{l_3}$. With $\tilde{c} := c_{l_3} + \overline{\eta}c_{12}$, of depth $e_4 \le e_{\mathrm{sh}} + 2$, and $\tilde{c}_l \in M$ on $l_1, l_2, l_3$: $\gamma = \tilde{c} - (\tilde{c}_{l_3} + \overline{\eta}(\tilde{c}_{l_1} + \zeta\tilde{c}_{l_2})) \in \varpi^{-(e_{\mathrm{sh}}+2)}R$. $\square$

## S3325: outcome B, successor S4340 {#s3325}

The sealed formula $\Delta_{T,b} = D_{T,b}\tau_{l_4}$ needs $\zeta_{34}$. At $e_4 \le e_{\mathrm{sh}} + 2$ there is no lock of $\tau_{l_4}$ to $\tau_{l_3}$, and the formula fails, not merely lacks a proof. Example at $e_{\mathrm{sh}} = 0$, $n > T_* + 1$, $T_* \ge k$: four pieces on $\mathbb{F}_2^n$ with $c = (\varpi^{-4}, \varpi^{-4}, \varpi^{-3}, \varpi^{-2})$ and $\tau_1 = 1$, $\tau_2 = i$, $\tau_3 = -i$, $\tau_4 = -i(-1)^{x_1}$. The sum is $-i\varpi^{-2}(1 + (-1)^{x_1})$, which is $-1$ on $x_1 = 0$ and $0$ on $x_1 = 1$. By S3688 this extends to a decomposition with $H_{\mathrm{deep}}$ these four pieces and $U = \Lambda_k$. All points off $\Lambda_k$ lie on the one slice $(\zeta, \eta) = (i, -i)$, and $\tau_4\overline{\tau_3} = (-1)^{x_1}$ takes both signs there. With $d_{l_3} = 1$ and $d_{l_1} = d_{l_2} = d_{l_4} = 0$ one has $\Delta_d = \tau_3$, a non-zero constant on the slice, and no constant multiple of $\tau_4$ equals it. (The admissible shift $d_l = c_l$ for $l = l_1, l_2, l_3$, $d_{l_4} = 0$, gives $\gamma = \varpi^{-2}$ and the same failure.)

The sealed text also rests on objects outside the ledger ($\dim W_T$, "high-hull"), on refuted S3330, and on the hypothesis $d_u \in M$, which S3670 replaces by $c_u - d_u \in M$. S3672 is the deep regime. S4340 is the corrected statement on all shells, with $\tau_{l_\sharp}$ in place of $\tau_{l_4}$. Its clause (ii) at $\delta_{34} = 1$ also answers the review's "zero crosstalk at $\delta_{34} = 1$ unproved" for $e_4 = e_{\mathrm{sh}} + 2$. Sealed clause 4: if $\gamma = 0$, then $g \equiv 0$.

## S4342: the shifted telescoped web on atoms {#s4342}

Setting: S3920 with $T_* \ge T^\flat(k, e_{\mathrm{cut}})$, $e_{\mathrm{sh}} = e_{\mathrm{cut}}$, $d$ an admissible shift, $\tilde{c}_l := c_l - d_l$ on $H$, and $T_\#(e) := a_\# - 1 + \lceil\frac{k}{2}(e + 3)\rceil$, so $T^\flat = T_\#(e_{\mathrm{sh}} + 2)$. Note $\tilde{c}_l \in \varpi^{-(e_{\mathrm{sh}}+2)}R$ for all $l \in H$: on $H_{\mathrm{top}}$ by (b), elsewhere since $\tilde{c}_l = c_l$ has depth at most $e_{\mathrm{sh}} + 2$. For each active $m$-atom, $m \in \{3, 4\}$, fix a solution $f_{\cdot,Q,a}$ of S3622, at cutoff $T_*$. Write $e(Q,a) := \max_{l \in Q}\max(0, -v(g_{l,Q,a}))$ for $g$ as below.

*Level 3.* An active 3-atom $(S,b)$ is *clean* if $\Delta_d = 0$ on $\Omega_{S,b}^\circ$. For a non-clean one put $g_{l,S,b} := f_{l,S,b} - \tilde{c}_l$. Let $\mathcal{H}_3$ be the set of non-clean 3-atoms with $\dim A_{S,b} > T_\#(e(S,b))$, and $\mathcal{R}_3$ the set of other non-clean 3-atoms.

*Level 4.* An active 4-atom $(Q,a)$ is *clean* if $\Delta_d = 0$ on $\Omega_{Q,a}^\circ$ and $(S, a|_S) \notin \mathcal{H}_3$ for every $S \in \binom{Q}{3}$. For a non-clean one put
$$g_{l,Q,a} := f_{l,Q,a} - \tilde{c}_l - \sum_{S \in \binom{Q}{3},\ l \in S,\ (S, a|_S) \in \mathcal{H}_3} g_{l,S,a|_S}.$$
Let $\mathcal{H}_4$ be the set of non-clean 4-atoms with $\dim A_{Q,a} > T_\#(e(Q,a))$, and $\mathcal{R}_4$ the other non-clean ones.

*Web and residual.* Put
$$G := \sum_{l \in H} \tilde{c}_l\tau_l\mathbf{1}_{A_l} + \sum_{m=3}^4 \sum_{(Q,a) \in \mathcal{H}_m} \sum_{l \in Q} g_{l,Q,a}\tau_l\mathbf{1}_{A_{Q,a}},$$
$\mathcal{E}_m := \bigcup_{(Q,a) \in \mathcal{R}_m} \Omega_{Q,a}^\circ$, $\mathcal{O} := \{x \in \mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus U : \Delta_d(x) \ne 0$ or $x \in \bigcup_{(Q,a) \in \mathcal{H}_3 \cup \mathcal{H}_4} A_{Q,a}\}$, and $E := U \cup \mathcal{E}_3 \cup \mathcal{E}_4 \cup \mathcal{O}$.

**Statement.**
1. $G(x) = \mathbf{1}_{\Lambda_k}(x)$ for every $x \in \mathbb{F}_2^n \setminus E$.
2. $e(S,b) \le e_{\mathrm{sh}} + 2$ on non-clean 3-atoms. A non-clean 4-atom $(Q,a)$ meets $H_{\mathrm{top}}$, and $e(Q,a) \le e_{\mathrm{sh}} + 2$ unless it is a Hadamard atom; in that case all pieces of $Q$ have one depth $e \in \{e_{\mathrm{sh}} + 3, e_{\mathrm{sh}} + 4\}$ and $e(Q,a) = e$.

**Proof of 1.** Let $x \notin E$, $J := J(x)$. Off $U$, the active pieces of $H$ sum to $\mathbf{1}_{\Lambda_k}(x)$, and $d = 0$ off $H_{\mathrm{top}} \subseteq H_{\mathrm{deep}}$. So
$$\sum_{l \in H}\tilde{c}_l\tau_l\mathbf{1}_{A_l}(x) = \mathbf{1}_{\Lambda_k}(x) - \Delta_d(x), \qquad \Delta_d(x) = \sum_{l \in J} d_l\tau_l(x). \tag{2}$$
A correction flat $A_{Q,a}$ contains $x$ only if $Q \subseteq J$.

If $|J| \le 2$: no correction flat contains $x$, and $\Delta_d(x) = 0$ by S3921(2). So $G(x) = \mathbf{1}_{\Lambda_k}(x)$.

If $|J| \ge 5$: $x \in \mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus U$ and $x \notin \mathcal{O}$, so $\Delta_d(x) = 0$ and no correction flat contains $x$. Again $G(x) = \mathbf{1}_{\Lambda_k}(x)$.

If $|J| \in \{3, 4\}$: let $a_0 \in W_J$ be the atom of $x$. By S2940(3), for $S \subseteq J$ and $b \in W_S$, $x \in A_{S,b}$ if and only if $b = a_0|_S$. If $(J, a_0)$ is clean, then $\Delta_d(x) = 0$ and no selected flat contains $x$: a selected flat through $x$ would be $A_{J,a_0}$ or some $A_{S,a_0|_S}$ with $S \subset J$, $|S| = 3$, and neither is selected by the definition of clean. So $G(x) = \mathbf{1}_{\Lambda_k}(x)$. If $(J, a_0)$ is not clean, it lies in $\mathcal{H}_{|J|}$, since $x \notin \mathcal{E}_{|J|}$. For $l \in J$ the coefficient of $\tau_l(x)$ in $G(x)$ is
$$\tilde{c}_l + g_{l,J,a_0} + \sum_{S \in \binom{J}{3},\ S \ne J,\ l \in S,\ (S, a_0|_S) \in \mathcal{H}_3} g_{l,S,a_0|_S} = f_{l,J,a_0}.$$
So $G(x) = t^H_{\mathrm{sh}}(x) + \sum_{l \in J} f_{l,J,a_0}\tau_l(x) = t^H_{\mathrm{sh}}(x) + t_{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x)$, where $t^H_{\mathrm{sh}}$ is the sum of the active pieces of $H \setminus H_{\mathrm{deep}}$, on which $\tilde{c}_l = c_l$. $\square$

**Proof of 2.** Level 3: S3622 gives $f \in \varpi^{-(e_{\mathrm{sh}}+2)}R$. With $\tilde{c}_l \in \varpi^{-(e_{\mathrm{sh}}+2)}R$ this bounds $g$.

Level 4. If $Q \cap H_{\mathrm{top}} = \emptyset$ then $d = 0$ on $Q$, so $\Delta_d = 0$ on $\Omega_{Q,a}^\circ$ and on $\Omega_{S,b}^\circ$ for $S \subset Q$, by (2); every such 3-atom is clean, hence unselected, and $(Q,a)$ is clean. So a non-clean $(Q,a)$ meets $H_{\mathrm{top}}$, and $\max_{l \in Q} e_l \ge e_{\mathrm{sh}} + 3$. If it is not Hadamard, S3622 gives $f \in \varpi^{-(e_{\mathrm{sh}}+2)}R$, and the ultrametric inequality with level 3 bounds $g$. If it is Hadamard, S4341(2) gives the depth $e$ and $f = c$. Then $g_{l,Q,a} = c_l - \tilde{c}_l - \sum g_{l,S,\cdot}$ with $c_l$ of depth $e > e_{\mathrm{sh}} + 2$ and the other terms of depth at most $e_{\mathrm{sh}} + 2$, so $e(Q,a) = e$. $\square$

**Remarks.** (1) $\mathcal{H}_m$ and $\mathcal{R}_m$ are defined by induction on $m$: $e(Q,a)$ depends only on $f$, $\tilde{c}$ and on $\mathcal{H}_3$. (2) The shift of S3670, extended by $0$, is admissible: (a), (b) are S3670, and (c) holds because S2342(2) puts a 2-cell of $H_{\mathrm{top}}$ in one $\equiv_{\mathrm{sh}}$-class. (3) If every active atom is clean, then $G = \sum_{l \in H}\tilde{c}_l\tau_l\mathbf{1}_{A_l}$ and no pieces are added. This is the true form of the sealed last sentence of S3331. (4) The accounting left open in S3693 is the second condition in the definition of a clean 4-atom: a 4-atom with $\Delta_d = 0$ that lies under a selected 3-atom is not clean, and pays.

**Test.** Take the four pieces of section S3325 below, with the shallow block pieces of S3688, and $d_l = c_l$ on $l_1, l_2, l_3$, $d_{l_4} = 0$. Then $\tilde{c} = (0, 0, 0, \varpi^{-2})$, the one active atom has flat $\mathbb{F}_2^n$, and it is not clean. The system reads $(f_1 + if_2 - if_3) - i(-1)^{x_1}f_4 = t_{\mathrm{deep}}(x)$ with $t_{\mathrm{deep}} = -1, 0$ on $x_1 = 0, 1$. Take $f_1 = -\frac{1}{2}$, $f_2 = f_3 = 0$, $f_4 = \varpi^{-2}$, of depth $2$. Then $g_{l_1} = -\frac{1}{2}$, the other $g$ vanish, and off $\Lambda_k$ the deep part of $G$ is $-\frac{1}{2}(1 + (-1)^{x_1}) = t_{\mathrm{deep}}$, which with the shallow block gives $0$, as clause 1 says. A 3-atom contained in a branch with $\gamma_{T,\zeta}(d) = 0$ (S3929) is clean, and adds no piece.

## S4343: the slicing inequality for the shifted web {#s4343}

**Statement.** In the setting of S4342,
$$\binom{n}{k} \le |L|\,D_k(T_*) + h_{\mathcal{E}_3}(k) + h_{\mathcal{E}_4}(k) + h_{\mathcal{O}}(k),$$
with $h_{\mathcal{E}_3}(k) \le |\mathcal{R}_3|\,D_k(T^\flat)$ and $h_{\mathcal{E}_4}(k) \le |\mathcal{R}_4'|\,D_k(T^\flat) + |\mathcal{R}_4''|\,D_k(T_\#(e_{\mathrm{sh}}+4))$, where $\mathcal{R}_4''$ is the set of Hadamard atoms in $\mathcal{R}_4$ and $\mathcal{R}_4' := \mathcal{R}_4 \setminus \mathcal{R}_4''$.

**Proof.** If $\Lambda_k \subseteq E$, then $\binom{n}{k} = |E \cap \Lambda_k| \le h_E(k)$, because the monomials $x^S$, $|S| = k$, separate the points of $\Lambda_k$. Otherwise apply S3621(1) with $a = a_\#$ to $G$, written as a sum of pieces $b_\alpha\tau_\alpha\mathbf{1}_{F_\alpha}$ with $b_\alpha \ne 0$. Here $a_\# \ge \min(k, \lceil\log_2|\Lambda_k \setminus E|\rceil)$. A piece $\tilde{c}_l\tau_l\mathbf{1}_{A_l}$ has $e_\alpha \le e_{\mathrm{sh}} + 2$ and $\dim A_l > T_* \ge T_\#(e_{\mathrm{sh}} + 2) \ge T_\#(e_\alpha)$. A piece $g_{l,Q,a}\tau_l\mathbf{1}_{A_{Q,a}}$ has $e_\alpha \le e(Q,a)$ and $\dim A_{Q,a} > T_\#(e(Q,a)) \ge T_\#(e_\alpha)$. So every piece has $\dim F_\alpha \ge a_\# + \lceil\frac{k}{2}(e_\alpha + 3)\rceil$. The congruence hypothesis of S3621 is S4342(1). So $\binom{n}{k} \le h_E(k)$.

Subadditivity of $h$ on unions, and $h_A(k) = D_k(\dim A)$ on a flat, give the first bound with $h_U(k) \le |L|\,D_k(T_*)$. Each $\Omega_{Q,a}^\circ$ with $(Q,a) \in \mathcal{R}_m$ lies in the flat $A_{Q,a}$ of dimension at most $T_\#(e(Q,a))$; apply S4342(2), and monotonicity of $D_k$ and $T_\#$. $\square$

## S3331: outcome B, successors S4342, S4343 {#s3331}

The sealed conclusion contains the undefined term $c_0(x)$. Two natural readings differ. With $c_0(x) := -\mathbf{1}_{\Lambda_k}(x)$ the left side is $G(x) - \mathbf{1}_{\Lambda_k}(x)$. With $c_0(x)$ a free shallow term the claim is empty. The sealed text speaks of $x \in \Lambda_k \setminus U_{\le T_*}$ only, while S3621 needs the web on all of $\mathbb{F}_2^n \setminus E$, off-layer points included, and the route's own claim is an exact equality. The families $\mathcal{R}_2^{\mathrm{hi}}, \mathcal{R}_3^{\mathrm{hi}}, \mathcal{R}_4^{\mathrm{hi}}$ are defined through $\dim W_\bullet$, which is not a ledger object, and low branches are left out, so the identity cannot hold at their points. The pieces $g_\bullet$ on hulls and on ambient flats are never telescoped in the sealed text. Finally the sealed depth $\le e_{\mathrm{sh}} + 2$ fails for phase-coefficient corrections on the flat of a Hadamard atom: by S4341(2) the only solution there is $f = c$, of depth $e \ge e_{\mathrm{sh}} + 3$.

What survives is S4342, S4343. Compared with S3624 the base web is shifted, and clean atoms leave the residual. Compared with S3931 the corrections reach level 4 and sit on ambient flats. Compared with S3640 the depth at non-Hadamard 4-atoms is $e_{\mathrm{sh}} + 2$. By S4341, among cells meeting $H_{\mathrm{top}}$, Hadamard atoms occur only in Type $(4)$ at depths $e_{\mathrm{sh}} + 3$, $e_{\mathrm{sh}} + 4$. So every Type $(2+1+1)$ and Type $(2+2)$ atom needs no increase of $T_*$, which is the honest form of the route's claim. Correction pieces are counted per coefficient here. By S4340 a selected Type $(2+1+1)$ atom with no selected sub-atom could carry the single piece $\gamma\tau_{l_\sharp}\mathbf{1}_{A_{Q,a}}$ instead, but the closure of S3621 charges no high piece, so no count is carded.

## S3322: outcome B, target S3673 {#s3322}

The sealed congruence $\tilde{c}_{1234}^{(b)} \equiv c_0(x) \pmod{\varpi^3}$ has no defined right side. Readings differ in truth value. With $c_0(x) := \mathbf{1}_{\Lambda_k}(x)\overline{\tau_{l_4}(x)}$ it is a tautology. With $c_0(x) := \mathbf{1}_{\Lambda_k}(x)$ it is false: at $e_{\mathrm{sh}} = 0$, $n > T_* \ge k$, take on $\mathbb{F}_2^n$ the four pieces with constant phases $\tau = (1, -1, 1, -i)$ and $c_{l_1} = \varpi^{-7}$, $c_{l_3} = \varpi^{-4}$, $c_{l_4} = \varpi^{-3}$, $c_{l_2} := c_{l_1} - A$, $A := 1 - \varpi^{-4} + i\varpi^{-3}$, plus a singleton of coefficient $-1$ at each point off $\Lambda_k$. Here $A$ has depth $4$, so $c_{l_2}$ is normalized of depth $7$, and the sum of the four pieces is $A + c_{l_3} - ic_{l_4} = 1$. So this is an exact decomposition, with $U = \mathbb{F}_2^n \setminus \Lambda_k$. One slice $\Omega_{T,b}^H$ is all of $\Lambda_k$, and on it $\tilde{c}\,\tau_{l_4} = 1$, so $\tilde{c} = i \not\equiv 1 \pmod{\varpi^3}$. The cited periodicity of S2953 does not exist (History of S3322), and sealed $R = \mathbb{Z}[i]$ is not the ledger's $R = \mathbb{Z}_{(2)}[i]$. The constancy of the indicator on $\Omega_{T,b}^H$ is exactly S3673, refereed. One line more than S3673: on a non-empty slice $\tilde{c} \in \{0\} \cup \mu_4$, since $\tilde{c}\,\tau_{l_4}(x) \in \{0, 1\}$; so the "non-unit" row of the sealed table is the single value $0$.

## S4344: shell lock of fourth pieces, and exclusion with 3-cells {#s4344}

**Statement.** Let $l_1 \ne l_2$, $l_3 \in H_{\mathrm{deep}}$ with $e_{l_1} = e_{l_2} = e_1 > e_3 := e_{l_3} \ge e_{\mathrm{sh}} + 3$, and let $\zeta \in \mu_4$ with $v(c_{12}) = -e_3$, $c_{12} := c_{l_1} + \zeta c_{l_2}$. Let $\eta^* \in \mu_4$ with $\varpi^{e_3}c_{12} \equiv -\eta^* \pmod{\varpi^3}$. For $\eta \in \mu_4$ put $\tilde{c}(\eta) := c_{l_3} + \overline{\eta}c_{12}$. For $l_4 \in H_{\mathrm{deep}}$ with $e_{l_4} < e_3$ let
$$\Omega(l_4, \eta) := \{x \notin U : J(x) = \{l_1, l_2, l_3, l_4\},\ \tau_{l_2}(x) = \zeta\tau_{l_1}(x),\ \tau_{l_3}(x) = \eta\tau_{l_1}(x)\}.$$

1. $v(\tilde{c}(\eta^*)) \ge 3 - e_3$, $v(\tilde{c}(-\eta^*)) = 2 - e_3$, $v(\tilde{c}(\pm i\eta^*)) = 1 - e_3$.
2. If $\Omega(l_4, \eta) \ne \emptyset$ then $e_{l_4} = -v(\tilde{c}(\eta))$. So $e_{l_4} = e_3 - 2$ on $\eta = -\eta^*$, $e_{l_4} = e_3 - 1$ on $\eta = \pm i\eta^*$, and $e_{l_4} = -v(\tilde{c}(\eta^*)) \le e_3 - 3$ on $\eta = \eta^*$.
3. If $\Omega_{\{l_1,l_2,l_3\},\zeta} \ne \emptyset$ (S3750), then $\tilde{c}(\eta^*) \in M$ and $\Omega(l_4, \eta^*) = \emptyset$ for every $l_4$ as above. Equivalently, if $\tilde{c}(\eta^*) \notin M$ then $\Omega_{\{l_1,l_2,l_3\},\zeta} = \emptyset$.

**Proof.** 1: $\varpi^{e_3}\tilde{c}(\eta) \equiv 1 - \overline{\eta}\eta^* \pmod{\varpi^3}$, and (R2). 2: at $x \in \Omega(l_4, \eta)$ equation (0) reads $\tilde{c}(\eta)\tau_{l_3}(x) + c_{l_4}\tau_{l_4}(x) \in M$, and $v(c_{l_4}) = -e_{l_4} < -e_{\mathrm{sh}}$; then use 1. 3: S3750 says that on a non-empty $\Omega_{\{l_1,l_2,l_3\},\zeta}$ the root $\eta \equiv -\varpi^{e_3}c_{12}$ has $\tilde{c} = \tilde{c}(\eta^*) \in M$, and here this $\eta$ is $\eta^*$. If also $\Omega(l_4, \eta^*) \ne \emptyset$ then 2 gives $v(\tilde{c}(\eta^*)) = -e_{l_4} < -e_{\mathrm{sh}}$, a contradiction. The equivalent form is the contrapositive of the first assertion. $\square$

**Test.** $e_{\mathrm{sh}} = 0$, $(e_1, e_3) = (4, 3)$, $r = 0$, $\zeta = i$: $c_{12} = \varpi^{-3}$, $\eta^* = -1$. Then $\tilde{c}(-1) = \varpi^{-3}(1 - 1) = 0$, $\tilde{c}(1) = \varpi^{-3} \cdot 2$ of valuation $-1 = 2 - e_3$, and $\tilde{c}(\pm i)$ has valuation $-2 = 1 - e_3$.

## S3323: outcome B, successor S4344 {#s3323}

Clause 1 defines $\eta_{(b_1,1)}$ by $\eta u_{l_3} \equiv iv_{b_1} \pmod 2$. The true relation is $\eta^* u_{l_3} \equiv -v_{b_1} \pmod{\varpi^3}$, so modulo $2$ the sealed congruence picks the class $\{\pm i\eta^*\}$. On that class S4344(1) gives $e_* = e_3 - 1$, against the intended $e_* \le e_3 - 2$; the literal inequality $-e_* \le e_3 - 2$ carries no content, and the congruence leaves a sign undetermined. Read literally, clause 1b is false. Example at $e_{\mathrm{sh}} = 0$, $n > T_* \ge k$: three pieces on $\mathbb{F}_2^n$ with constant phases $(1, i, -1)$ and $c = (\varpi^{-4}, \varpi^{-4}, \varpi^{-3} - 1)$, plus a singleton of coefficient $-1$ at each point off $\Lambda_k$. The sum of the three pieces is $\varpi^{-3} - \varpi^{-3} + 1 = 1$, so this is an exact decomposition with $U = \mathbb{F}_2^n \setminus \Lambda_k$, and all of $\Lambda_k$ lies on the branch $\zeta = i$. But $v_{b_1} = 1$, $u_{l_3} = 1 - \varpi^3$, the literal $\eta$ lies in $\{\pm i\}$, $e_* = 2 \ge e_{\mathrm{sh}} + 1$, and 1b says this branch has no layer point. Clause 1a turns a necessary condition into "realized": its hypothesis concerns coefficients, and the flats may be disjoint. Clause 2 is S4344(1)-(2), with $\pm i\eta^*$ for the secondary pair. Clause 3 is S3663 at $e_4 \ge e_{\mathrm{sh}} + 3$, with $\xi_{4,4'} = 1$; at lower depth $\zeta_{34}$ is undefined and $\equiv_{\mathrm{sh}}$ of S2952 is defined only on $H_{\ge e_{\mathrm{sh}}+3}$.

## S4345: the chain cascade {#s4345}

**Statement.** Let $p \ge 3$ and $T = \{l_1, \dots, l_p\} \subseteq H_{\mathrm{deep}}$, $e_j := e_{l_j}$, with $e_1 = e_2 > e_3 > \dots > e_p \ge e_{\mathrm{sh}} + 3$. Let $\Omega_T := \{x \notin U : J(x) = T\}$. For $\xi = (\xi_2, \dots, \xi_{p-1}) \in \mu_4^{p-2}$ let
$$\Omega_{T,\xi} := \{x \in \Omega_T : \tau_{l_j}(x) = \xi_j\tau_{l_{j-1}}(x),\ 2 \le j \le p - 1\},$$
and put $C_1 := c_{l_1}$, $C_j := c_{l_j} + \overline{\xi_j}C_{j-1}$ for $2 \le j \le p - 1$. These slices partition $\Omega_T$. Call $\xi$ *realized* if $\Omega_{T,\xi} \ne \emptyset$. For realized $\xi$:

1. $v(C_j) = -e_{j+1}$ for $2 \le j \le p - 1$.
2. Let $\xi_p \in \mu_4$ with $\varpi^{e_p}C_{p-1} \equiv -\xi_p \pmod{\varpi^3}$, and $C_p := c_{l_p} + \overline{\xi_p}C_{p-1}$. At every $x \in \Omega_{T,\xi}$: $\tau_{l_p}(x) = \xi_p\tau_{l_{p-1}}(x)$, and $\sum_{j=1}^p c_{l_j}\tau_{l_j}(x) = C_p\tau_{l_p}(x)$, with $C_p \in M$.
3. For $d \in \mathbb{Q}(i)^p$ put $D_1 := d_{l_1}$, $D_j := d_{l_j} + \overline{\xi_j}D_{j-1}$ for $2 \le j \le p$. Then $D_p$ is a linear form in $d$ with all coefficients in $\mu_4$, $\sum_{j=1}^p d_{l_j}\tau_{l_j}(x) = D_p\tau_{l_p}(x)$ on $\Omega_{T,\xi}$, and $D_p = C_p$ at $d = c$.
4. Let $a(\xi) \in \mathbb{F}_2^{p-1}$ be the parities of $(\xi_2, \dots, \xi_p)$. The map $\xi \mapsto a(\xi)$ is injective on realized $\xi$, and there are at most $2^s$ realized $\xi$, with $s := \#\{2 \le j \le p - 1 : e_j - e_{j+1} = 1\}$. If $A_{T,a} \subseteq A_T$ is the flat where the parities of $\tau_{l_j}\overline{\tau_{l_{j-1}}}$, $2 \le j \le p$, equal $a$, then $\dim A_{T,a(\xi)} \ge \dim A_T - (p - 1)$ and $A_{T,a(\xi)} \setminus (U \cup \mathrm{Ov}_{p+1}(H_{\mathrm{deep}})) = \Omega_{T,\xi}$.

**Proof.** For $x \in \Omega_{T,\xi}$, induction on $j$ gives
$$\sum_{i \le j} c_{l_i}\tau_{l_i}(x) = C_j\tau_{l_j}(x) \qquad (1 \le j \le p - 1), \tag{3}$$
using $\tau_{l_{j-1}} = \overline{\xi_j}\tau_{l_j}$. So (0) reads $C_{p-1}\tau_{l_{p-1}}(x) + c_{l_p}\tau_{l_p}(x) \in M$.

1. Since $v(c_{l_p}) = -e_p < -e_{\mathrm{sh}}$, $v(C_{p-1}) = -e_p$. Going down, $C_{j-1}\tau_{l_{j-1}}(x) = (C_j - c_{l_j})\tau_{l_j}(x)$ for $3 \le j \le p - 1$; as $v(C_j) = -e_{j+1} > -e_j = v(c_{l_j})$, $v(C_{j-1}) = -e_j$.

2. Multiply the two-term relation by $\varpi^{e_p}\overline{\tau_{l_{p-1}}(x)}$. Since $\varpi^{e_p}c_{l_p} \equiv 1$ and $\varpi^{e_p}M \subseteq \varpi^3 R$, $\tau_{l_p}(x)\overline{\tau_{l_{p-1}}(x)} \equiv -\varpi^{e_p}C_{p-1} \equiv \xi_p$, and (R1) gives equality. Substituting $\tau_{l_{p-1}} = \overline{\xi_p}\tau_{l_p}$ gives the formula; $C_p \in M$ since $\tau_{l_p}(x)$ is a unit.

3. Induction on $j$, as in (3), with $d$ in place of $c$ and with 2 for $j = p$. The coefficient of $d_{l_i}$ in $D_p$ is $\overline{\xi_{i+1}}\cdots\overline{\xi_p} \in \mu_4$.

4. For $2 \le j \le p$ let $\xi_j^* \in \mu_4$ with $\varpi^{e_j}C_{j-1} \equiv -\xi_j^* \pmod{\varpi^3}$; this element is a unit by 1, and for $j = 2$ because $C_1 = c_{l_1}$ and $e_1 = e_2$. Then $\xi_p = \xi_p^*$. For $2 \le j \le p - 1$,
$$\varpi^{e_j}C_j = (1 + \varpi^3 r_{l_j}) + \overline{\xi_j}\varpi^{e_j}C_{j-1} \equiv 1 - \overline{\xi_j}\xi_j^* \pmod{\varpi^3}$$
has valuation $\delta_j := e_j - e_{j+1} \ge 1$ by 1. By (R2):
$$\xi_j = \xi_j^* \text{ if } \delta_j \ge 3, \quad \xi_j = -\xi_j^* \text{ if } \delta_j = 2, \quad \xi_j \in \{\pm i\xi_j^*\} \text{ if } \delta_j = 1. \tag{4}$$
As $\xi_j^*$ is a function of $\xi_2, \dots, \xi_{j-1}$, (4) gives the count $2^s$.

Let $\xi \ne \xi'$ be realized and let $j$ be least with $\xi_j \ne \xi_j'$. Then $C_{j-1} = C_{j-1}'$, so $\xi_j^* = (\xi_j')^*$, and (4) forces $\delta_j = 1$, $\{\xi_j, \xi_j'\} = \{\pm i\xi_j^*\}$. Say $\xi_j = i\xi_j^*$. Write $\overline{\xi_j^*}\varpi^{e_j}C_{j-1} = -1 + \varpi^3 s_0$, $s_0 \in R$, and $r := r_{l_j}$. As in the proof of S4340, case (ii),
$$\varpi^{e_{j+1}}C_j = 1 + \varpi^2(r - is_0), \qquad \varpi^{e_{j+1}}C_j' = -i + \varpi^2(r + is_0).$$
So modulo $\varpi^2$ these are $1$ and $-i$, and $\xi_{j+1}^*$, $(\xi_{j+1}')^*$ have opposite parity by (R3). If $j + 1 = p$ this is the parity of $\xi_p, \xi_p'$. If $j + 1 \le p - 1$, then (4) at $j + 1$ applies to both with the same $\delta_{j+1}$, so $\xi_{j+1}/\xi_{j+1}^*$ and $\xi_{j+1}'/(\xi_{j+1}')^*$ have equal parity, and $\xi_{j+1}, \xi_{j+1}'$ have opposite parity. So $a(\xi) \ne a(\xi')$.

The parities are affine on $A_T$ (S2680), which gives the dimension. By 2, $\Omega_{T,\xi} \subseteq A_{T,a(\xi)}$. If $x \in A_{T,a(\xi)}$ is off $U \cup \mathrm{Ov}_{p+1}(H_{\mathrm{deep}})$, then $J(x) = T$, so $x \in \Omega_{T,\xi'}$ for a realized $\xi'$, and 2 gives $a(\xi') = a(\xi)$, so $\xi' = \xi$. $\square$

**Tests.** $p = 4$ is S3660 and S3321: $C_3 = \tilde{c}_{123}$, $\xi_4 = \zeta_{34}$, $\eta = \xi_2\xi_3$. Depths $(6,6,5,4,3)$, $r = 0$, $e_{\mathrm{sh}} = 0$: $\xi_2^* = -1$; $\xi_2 = -i$ gives $\xi_3^* = -1$, and $\xi_2 = i$ gives $\xi_3^* = i$; then $\xi_3$ is odd on the first and even on the second, as the proof says.

## S4346: pair collapse on tiered $(2+2+\dots+2)$ cells {#s4346}

**Statement.** Let $m \ge 2$ and $T = \{l_1, \dots, l_{2m}\} \subseteq H_{\mathrm{deep}}$ with $e_{l_{2r-1}} = e_{l_{2r}} =: e^{(r)}$ and $e^{(1)} > \dots > e^{(m)} \ge e_{\mathrm{sh}} + 3$. For $\zeta \in \mu_4^m$ let $\Omega_{T,\zeta} := \{x \notin U : J(x) = T,\ \tau_{l_{2r}}(x) = \zeta_r\tau_{l_{2r-1}}(x)\ \forall r\}$. These $4^m$ slices partition $\{x \notin U : J(x) = T\}$. Put $c^{(r)} := c_{l_{2r-1}} + \zeta_r c_{l_{2r}}$, and let $f_r := -v(c^{(r)})$ (with $f_r = -\infty$ if $c^{(r)} = 0$). If $\Omega_{T,\zeta} \ne \emptyset$:

1. For every $x \in \Omega_{T,\zeta}$ and $d \in \mathbb{Q}(i)^{2m}$, $\sum_{j=1}^{2m} d_{l_j}\tau_{l_j}(x) = \sum_{r=1}^m (d_{l_{2r-1}} + \zeta_r d_{l_{2r}})\tau_{l_{2r-1}}(x)$, and $\sum_{r=1}^m c^{(r)}\tau_{l_{2r-1}}(x) \in M$.
2. $f_r = e^{(r)} - 1$ if $\zeta_r = \pm i$, $f_r = e^{(r)} - 2$ if $\zeta_r = +1$, $f_r \le e^{(r)} - 3$ if $\zeta_r = -1$.
3. If $f := \max_r f_r > e_{\mathrm{sh}}$, then $\#\{r : f_r = f\}$ is even.
4. $\zeta_1 \in \{\pm 1\}$, and if $\zeta_1 = +1$ then $e^{(2)} = e^{(1)} - 1$ and $\zeta_2 \in \{\pm i\}$.

**Proof.** 1 is the definition of the slice, and (0) at $d = c$. 2 is (R4). 3: multiply the congruence of 1 by $\varpi^f$. Since $\varpi^f M \subseteq \varpi R$ and all units are $\equiv 1 \pmod\varpi$, the number of $r$ with $f_r = f$ is even.

4. We have $f_r \le e^{(r)} - 1$ for all $r$. If $\zeta_1 = \pm i$ then $f_1 = e^{(1)} - 1 \ge e^{(2)} > f_r$ for $r \ge 2$, and $f_1 > e_{\mathrm{sh}}$, so $f_1$ is the maximum, attained once, against 3. If $\zeta_1 = +1$ then $f_1 = e^{(1)} - 2 > e_{\mathrm{sh}}$. By 3 there is $r \ge 2$ with $f_r \ge f_1$. Then $e^{(1)} - 2 \le f_r \le e^{(r)} - 1 \le e^{(2)} - 1 \le e^{(1)} - 2$, so all are equal: $e^{(r)} = e^{(2)} = e^{(1)} - 1$, whence $r = 2$, and $f_2 = e^{(2)} - 1$, so $\zeta_2 = \pm i$ by 2. $\square$

**Test.** $m = 2$ agrees with S3664(2)-(3).

## S3332: outcome B, successors S4345, S4346 {#s3332}

Clause 1 (Type A) is S4345 at $p = 2m$, reading "via S3320" as the scheme of S3660: every assertion of the clause is there, with branches $\xi \in \mu_4^{2m-2}$. Clause 2 (Type B) cannot be proved as sealed, for two reasons. Its index set $\{1,2\}^m$, which in the route's labels means $\zeta_r \in \{-1, +1\}$, does not cover the slices: at $m = 2$, depths $(4,4,3,3)$, $e_{\mathrm{sh}} = 0$, all $r_l = 0$, the constant phases $(1, 1, i, -1)$ on $\mathbb{F}_2^n$ have sum $0$, so S3688 applies, and the slice is $(\zeta_1, \zeta_2) = (+1, +i)$. And its "reducing to an $m$-component congruence of lower-tier Type $(2+1+\dots+1)$ or $(2+2+\dots)$" is false. Example at $e_{\mathrm{sh}} = 0$, $m = 4$, $n > T_* \ge k$: eight pieces on $\mathbb{F}_2^n$ with depths $e^{(r)} = 12, 10, 8, 6$, coefficients $c_{l_{2r-1}} = \varpi^{-e^{(r)}}$, $c_{l_{2r}} = \varpi^{-e^{(r)}} - \varpi^{-3}$, which are normalized since $e^{(r)} - 3 \ge 3$, and constant phases $\tau_{l_{2r-1}} = 1$, $\tau_{l_{2r}} = -1$. The sum is $4\varpi^{-3} = -\varpi \in R$, constant on the block $\mathbb{F}_2^n$, so S3688 gives a decomposition with $H_{\mathrm{deep}}$ these pieces and $U = \Lambda_k$. Every point off $\Lambda_k$ lies on the slice $\zeta = (-1, -1, -1, -1)$, where all four effective pieces have depth $3$. That profile is neither Type A nor Type B: it has four equal top depths. S4346 keeps what holds: all $4^m$ slices, the $\mu_4$ shift identity, and the evenness of the top multiplicity.

## S4347: constant modulus on a full-web slice with fixed relative phases {#s4347}

**Statement.** In the setting of S2240, let $\emptyset \ne Q \subseteq H$, $l_0 \in Q$, and $\xi \in \mu_4^Q$ with $\xi_{l_0} = 1$. Put $\Omega := \{x \notin U_{\le T_*} : \{l \in H : x \in A_l\} = Q,\ \tau_l(x) = \xi_l\tau_{l_0}(x)\ \forall l \in Q\}$ and $C := \sum_{l \in Q} c_l\xi_l$. If $\Omega \ne \emptyset$, then $\mathbf{1}_{\Lambda_k} = C\tau_{l_0}$ on $\Omega$, and either $C = 0$ and $\Omega \cap \Lambda_k = \emptyset$, or $C \in \mu_4$, $\Omega \subseteq \Lambda_k$ and every $\tau_l$, $l \in Q$, is constant on $\Omega$. In particular, let $e_{\mathrm{sh}} = 0$ and let $l, l' \in H_{\mathrm{deep}}$ be normalized with $\max(e_l, e_{l'}) \ge 3$. Then on $\{x \notin U_{\le T_*} : \{m \in H : x \in A_m\} = \{l, l'\}\}$ one has $\mathbf{1}_{\Lambda_k} = (c_l - c_{l'})\tau_l$, and $\mathbf{1}_{\Lambda_k}$ is constant there.

**Proof.** At $x \in \Omega$ no piece of $L$ or of $H \setminus Q$ is active, so $\mathbf{1}_{\Lambda_k}(x) = \sum_{l \in Q} c_l\tau_l(x) = C\tau_{l_0}(x)$. If $C = 0$ the indicator vanishes on $\Omega$. If $C \ne 0$, every value is non-zero, hence $1$, so $\tau_{l_0} = C^{-1}$ is constant, $C^{-1} \in \mu_4$, and the $\tau_l = \xi_l\tau_{l_0}$ are constant. For the last clause, the set in question lies in $C_{\{l,l'\}}^{\mathrm{deep}} \setminus U_{\le T_*}$, where S2342(2) gives $\tau_{l'} = -\tau_l$; so it is one slice with $\xi_{l'} = -1$, or empty. $\square$

**Test.** $e_{\mathrm{sh}} = 0$, $c_l = \varpi^{-3}$, $c_{l'} = \varpi^{-3} - 1$, $\tau_{l'} = -\tau_l = -1$: the sum is $1$.

## S3333: outcome B, successor S4347 {#s3333}

Item 1 is true for every cell in the list. For 2-cells it is the last clause of S4347. For 3-cells it is S3925. For 4-cells it is S3673, which is S4347 once the locks of S3660, S3665 make a branch a slice of fixed relative phases. The text "$\deg_{\mathrm{RM}} = 3(e - 2)$ barrier" names no ledger object and is not a claim I can test; no card defines it. Item 2 is not provable as sealed: it takes $d_u \in R$, where S3670 has $c_u - d_u \in R$; it asserts $e_{\max} = k - 1$, which is not a property of a decomposition; it cites S3331, whose web has depth $e_{\mathrm{sh}} + 2$ only off selected Hadamard atoms; and it claims a collapse on all of $\Lambda_k \setminus U_{\le T_*}$, with no residual. Its true form at $e_{\mathrm{sh}} = 0$ is S4342: $G$ has depth at most $2$, except on selected Hadamard atoms, and equals $\mathbf{1}_{\Lambda_k}$ off $E$.
