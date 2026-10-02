# R1 — the magic state: Problem 8.1, the missing lemma

> **ERRATUM (12 Sept 2026, R20).** **Theorem I (§11, "sharp limitation of the device") is FALSE and is
> retracted.** It claimed that for $\ket\phi=\ket0+c\ket1$ with $c$ transcendental, no $k$-qubit
> stabilizer state $\ket\lambda$ has $\langle\lambda\lvert\phi^{\otimes k}\rangle=0$. The proof groups
> the sum as $\sum_x\overline{\lambda_x}c^{\lvert x\rvert}=\sum_{j\le k}\big(\sum_{\lvert x\rvert=j}\overline{\lambda_x}\big)c^j$
> and then asserts the polynomial is not identically zero; but the *grouped* coefficients can all
> vanish. Counterexample at $k=2$: the singlet $\ket\lambda=\ket{01}-\ket{10}$ is a stabilizer state
> with $\langle\lambda\lvert\phi\otimes\phi\rangle=c-c=0$ for **every** $\ket\phi$, transcendental or
> not. There is therefore **no arithmetic obstruction** to a cost-free separating functional.
> The correct statement of the limitation is **Proposition 7.15 of `writeup/wstate/main.tex`**
> (`prop:uniformfail`): for a uniform Pauli $Q$ with $P\in N_G(H_\phi)$, every two-qubit stabilizer
> state annihilating $\ket\phi^{\otimes n}$ also annihilates $\bigotimes_pP\ket\phi$ — **the
> obstruction is Clifford symmetry, not transcendence.** Nothing else in this file, and nothing in
> either paper, depends on Theorem I (checked by R20; `writeup/wstate/main.tex` §7.3 already states
> the correct singlet fact and now says so explicitly). Everything else in §11, in particular
> Theorem H and Cor. 11.3(i), stands.

*(one-paragraph summary for the coordinator; the resolution is in SECTION 9 -- sections 5--6 are the earlier, now superseded, pessimistic analysis and are kept only for the record)*

## Summary

**Problem 8.1 is RESOLVED, affirmatively, with $c=2$ (Proved), and it yields a new self-contained coefficient-aware proof that $\chi(\ket T^{\otimes n})\ge\lfloor n/2\rfloor+1$.** W4 was first re-derived by hand and is correct exactly as stated (Proved; phase $\mu=\epsilon(-i)^{a\cdot b}\omega^{\lvert a\rvert}$ needs no correction; re-verified numerically for all $(a,b,\epsilon)$, $n\le4$). The key is a two-qubit device. **Lemma 9.1:** for any state $\ket\lambda$ on $k$ qubits, $\chi\big((\bra\lambda\otimes I)\psi\big)\le\chi(\ket\lambda)\chi(\psi)$; so a *stabilizer* $\ket\lambda$ gives a cost-free separating functional. **Lemma 9.2:** $\ket\lambda=\ket{00}-i\ket{11}=S_1^\dagger(\ket{00}+\ket{11})$ is a stabilizer state with $\langle\lambda\lvert T\otimes T\rangle=0$ and $\langle\lambda\rvert(C_1\ket T)(C_2\ket T)\rangle=1-d_1d_2$. **Theorem E:** hence $\chi\big((1+\mu C)\ket T^{\otimes n}\big)\ge\chi(\ket T^{\otimes(n-2)})$ as soon as some pair has $d_pd_q\ne1$, and **Lemma 9.3** shows such a pair exists for every Pauli with $a\ne0$ and $n\ge3$ — exactly the Paulis that projection--separation with $L_0=L_Z$ requires. **Corollary 9.4** is Problem 8.1 with $c=2$; **Theorem F** feeds it into projection--separation to give $\chi(\ket T^{\otimes n})\ge\lfloor n/2\rfloor+1$ (consistent with the known values $2,2,3$ at $n=1,2,3$, but tight only at $n=2$: the bound reads $1,2,2$ there), a fourth and coefficient-aware proof of linear magic-state rank. Why this was not seen earlier in the route: the one-qubit version of the device costs a factor $\chi(\ket T)=2$ (Theorem A, §3) because no one-qubit stabilizer state is orthogonal to $\ket T$, and affine restrictions provably cannot do it at all (Theorem C', §5) — but $\bra\lambda\otimes I$ is neither, it is a stabilizer *overlap*, i.e. a linear combination of two subcube restrictions, and $k=2$ is exactly where orthogonality to $\ket T^{\otimes k}$ first becomes possible (so $c=2$ is optimal for this device). **Generalisation (§11, Proved).** Lemma 9.1 is not about $\ket T$: for any non-stabilizer $\ket\phi$, $\Pi_{\epsilon Q}\ket\phi^{\otimes n}$ is $\ket\phi^{\otimes n}$ plus a Clifford image of itself, a two-qubit stabilizer state orthogonal to $\ket u\otimes\ket v$ exists iff $u\sim_{\mathrm{Cliff}}v$ (or one is stabilizer), and the step works iff $P_pH_\phi\ne H_\phi P_q$ for some pair, where $H_\phi$ is the Clifford symmetry group of $\ket\phi$. Consequences: **Theorem H** — $\chi(\ket\phi^{\otimes n})\ge\lfloor n/2\rfloor+1$ for every non-stabilizer $\ket\phi$ with non-trivial Clifford symmetry, i.e. Clifford-equivalent to $\ket T$ (edge, $12$ states) or to the $+1$ eigenvector of $(X+Y+Z)/\sqrt3$ (vertex, $8$ states); **Cor. 11.3(i)** — for *every* non-stabilizer $\ket\phi$ the step holds for every non-uniform $Q$, the only obstruction being $Q=\pm X^{\otimes n},\pm Y^{\otimes n}$; ~~**Theorem I** — for transcendental amplitude ratio no stabilizer state on any $k$ qubits is orthogonal to $\ket\phi^{\otimes k}$, so the device is confined to algebraic $\ket\phi$.~~ **[REFUTED — see the erratum at the top; the singlet is orthogonal to $\ket\phi^{\otimes2}$ for every $\ket\phi$. The correct limitation is Prop. 7.15 of the W paper: Clifford symmetry, not transcendence.]** **The rate $1/2$ is optimal for the method (§12)**: $k=2$ is forced, and more kills per step would force exponential rank by R2's Efficiency Principle. Write-up delivered in `writeup/wstate/tsection.tex` (§13). Also proved along the wayAlso proved along the way and of independent interest: the block calculus (§4) describing exactly which affine restrictions preserve the class $(1+\mu C)\ket T^{\otimes m}$ and which produce free $\ket T$ factors (a block must contain an odd number $\ge1$ of $Z$-type and an even number $\ge2$ of $S^\dagger/ZS^\dagger$-type qubits); its loss is always $\ge\lvert a\rvert+1$, so it alone never gives an absolute constant (§10.1, stated explicitly so the writeup does not overstate it).

## 1. W4 re-derived by hand (Proved)

Conventions. $\omega=e^{i\pi/4}$; states are functions $\mathbb F_2^n\to\mathbb C$, $\ket T^{\otimes n}(x)=\omega^{\lvert x\rvert}$ (unnormalised). $Z^b$ acts by $(Z^b\psi)(x)=(-1)^{b\cdot x}\psi(x)$, $X^a$ by $(X^a\psi)(x)=\psi(x+a)$, so $(X^aZ^b\psi)(x)=(-1)^{b\cdot(x+a)}\psi(x+a)$. Since $X^aZ^bX^aZ^b=(-1)^{a\cdot b}$, the Hermitian Weyl operator is $Q=W_{(a,b)}=i^{a\cdot b}X^aZ^b$, $Q^2=I$, and $\Pi_{\epsilon Q}=\tfrac12(1+\epsilon Q)$.

**Step 1.** $\lvert x+a\rvert=\lvert x\rvert+\lvert a\rvert-2\lvert x\wedge a\rvert$, hence (using $\omega^{2}=i$)
$$\omega^{\lvert x+a\rvert}=\omega^{\lvert a\rvert}\,\omega^{\lvert x\rvert}\,i^{-\lvert x\wedge a\rvert}.$$

**Step 2.** $(Q\ket T^{\otimes n})(x)=i^{a\cdot b}(-1)^{b\cdot(x+a)}\omega^{\lvert x+a\rvert}
= i^{a\cdot b}(-1)^{a\cdot b}\,\omega^{\lvert a\rvert}\cdot(-1)^{b\cdot x}\omega^{\lvert x\rvert}i^{-\lvert x\wedge a\rvert}$, and $i^{a\cdot b}(-1)^{a\cdot b}=(-i)^{a\cdot b}$.

**Step 3.** $b\cdot x=\sum_p b_px_p$, $\lvert x\rvert=\sum_p x_p$, $\lvert x\wedge a\rvert=\sum_p a_px_p$, and $i^{-a_p}=\omega^{-2a_p}$, so
$$(-1)^{b\cdot x}\omega^{\lvert x\rvert}i^{-\lvert x\wedge a\rvert}=\prod_p\big[(-1)^{b_p}\omega^{1-2a_p}\big]^{x_p}.$$
Therefore $Q\ket T^{\otimes n}=\mu_0\bigotimes_p\ket{v_p}$ with $\ket{v_p}=\ket0+(-1)^{b_p}\omega^{1-2a_p}\ket1$ and $\mu_0=(-i)^{a\cdot b}\omega^{\lvert a\rvert}$, and
$$\Pi_{\epsilon Q}\ket T^{\otimes n}=\tfrac12\Big(\ket T^{\otimes n}+\mu\bigotimes_p\ket{v_p}\Big),\qquad \mu=\epsilon(-i)^{a\cdot b}\omega^{\lvert a\rvert}.$$
This is exactly W4; **no phase correction is needed** (label: Proved).

**Step 4 (types).** Write $\ket{v_p}=\ket0+\omega d_p\ket1$, $d_p=(-1)^{b_p}\omega^{-2a_p}=(-1)^{b_p}(-i)^{a_p}$:

| $(a_p,b_p)$ | $d_p$ | $C_p$ | name |
|---|---|---|---|
| $(0,0)$ | $1$ | $I$ | free |
| $(0,1)$ | $-1$ | $Z$ | $Z$-type |
| $(1,0)$ | $-i$ | $S^\dagger$ | $U$-type |
| $(1,1)$ | $i$ | $ZS^\dagger$ | $V$-type |

($S^\dagger=\mathrm{diag}(1,-i)$ gives $S^\dagger\ket T=\ket0+\bar\omega\ket1$, and $\bar\omega=\omega\cdot(-i)$.) So with $C=\bigotimes_p\mathrm{diag}(1,d_p)$ (a diagonal product Clifford),
$$\Pi_{\epsilon Q}\ket T^{\otimes n}=\tfrac12(1+\mu C)\ket T^{\otimes n},\qquad
\big[(1+\mu C)\ket T^{\otimes n}\big](x)=\omega^{\lvert x\rvert}\big(1+\mu D(x)\big),\quad D(x)=\prod_p d_p^{x_p}.$$
Writing $d_p=i^{c_p}$ with $c_p\in\{0,2,3,1\}$ for $I,Z,S^\dagger,ZS^\dagger$, $D(x)=i^{\ell(x)}$ with $\ell(x)=\sum_pc_px_p\in\mathbb Z_4$ a $\mathbb Z_4$-linear form in the lifted bits. Note $U$-type $\Leftrightarrow a_p=1,b_p=0$, $V$-type $\Leftrightarrow a_p=b_p=1$, so the number of non-$Z$ types is $w=\lvert a\rvert$ and the number of $Z$-types is $z=\lvert\mathrm{supp}(b)\setminus\mathrm{supp}(a)\rvert$.

## 2. Toolkit

Throughout $\phi_{\mu,d}(x)=\omega^{\lvert x\rvert}\big(1+\mu\prod_pd_p^{x_p}\big)$ on $\mathbb F_2^m$, $d\in\{1,-1,i,-i\}^m$, $\lvert\mu\rvert=1$.

**Lemma 2.1 (restriction; Proved, standard).** Let $H=\{x_0+My:y\in\mathbb F_2^k\}$ with $M$ injective, and $\psi^H(y):=\psi(x_0+My)$. Then $\chi(\psi^H)\le\chi(\psi)$.
*Proof.* A stabilizer state, as a function, is $s(x)=\mathbf 1_A(x)\,i^{\ell(x)}(-1)^{Q(x)}$ with $A$ affine, $\ell$ $\mathbb F_2$-affine (lifted to $\{0,1\}$) and $Q$ an $\mathbb F_2$-quadratic. Precomposition with an injective affine map sends affine sets to affine sets, affine forms to affine forms and quadratics to quadratics, so $s^H$ is $0$ or a stabilizer state on $k$ qubits (times a phase). Apply this termwise to an optimal decomposition of $\psi$. $\square$

**Lemma 2.2 (tensor monotonicity; Proved).** If $\beta\ne0$ then $\chi(\alpha\otimes\beta)\ge\chi(\alpha)$ (restrict to a subcube fixing $\beta$'s coordinates at a point where $\beta\ne0$).

**Lemma 2.3 (branch structure of stabilizer states; Proved, standard).** Write $s=\ket0\otimes s_0+\ket1\otimes s_1$. For a stabilizer state $s$, either $s_0=0$, or $s_1=0$, or $s_1=\gamma Ps_0$ for a Pauli $P$ and a phase $\gamma$ (take $g\in\mathrm{Stab}(s)$ with $X$ or $Y$ on qubit $1$; $g=\pm X_1\otimes P$ or $\pm Y_1\otimes P$ forces $s_1=\gamma Ps_0$). In all cases, for any $\lambda\in\mathbb C$, $\chi\big(s_0-\lambda s_1\big)\le 2$.

## 3. The derivative lemma: Problem 8.1 up to a factor $2$, in full generality (Proved)

**Theorem A (Proved).** Let $C=\bigotimes_p\mathrm{diag}(1,d_p)$ be a diagonal product Clifford with $d_1\ne1$, and let $\mu\in\mathbb C$, $\mu\neq 0$. Then
$$\chi\big((1+\mu C)\ket T^{\otimes m}\big)\ \ge\ \tfrac12\,\chi\big(\ket T^{\otimes(m-1)}\big).$$

*Proof.* Define $\Lambda:\mathbb C^{2^m}\to\mathbb C^{2^{m-1}}$ by $(\Lambda\psi)(x')=\psi(0,x')-\bar\omega\,\psi(1,x')$. By Lemma 2.3, $\chi(\Lambda s)\le2$ for every stabilizer state $s$, hence $\chi(\Lambda\psi)\le2\chi(\psi)$ for every $\psi$. Now with $\phi=(1+\mu C)\ket T^{\otimes m}$, i.e. $\phi(x)=\omega^{\lvert x\rvert}+\mu\prod_p(\omega d_p)^{x_p}$,
$$(\Lambda\phi)(x')=\omega^{\lvert x'\rvert}\big(1-\bar\omega\,\omega\big)+\mu\prod_{p\ge2}(\omega d_p)^{x_p}\big(1-\bar\omega\,\omega d_1\big)
=\mu(1-d_1)\prod_{p\ge2}(\omega d_p)^{x_p}.$$
The first term dies identically, and $1-d_1\ne0$ because $d_1\ne1$. The surviving state is $\bigotimes_{p\ge2}(\ket0+\omega d_p\ket1)$, a *product Clifford image* of $\ket T^{\otimes(m-1)}$ (each $\omega d_p$ is $\omega$ times a fourth root of unity, and $\mathrm{diag}(1,i^s)$ is Clifford). Hence $\chi(\ket T^{\otimes(m-1)})=\chi(\Lambda\phi)\le2\chi(\phi)$. $\square$

Remarks. (i) The lemma is completely insensitive to the types: it only needs one non-identity factor. Applied to W4 it gives, for every Pauli $Q=W_{(a,b)}\ne\pm I$ and every sign,
$$\chi\big(\Pi_{\epsilon Q}\ket T^{\otimes n}\big)\ \ge\ \tfrac12\chi\big(\ket T^{\otimes(n-1)}\big).$$
(ii) Combined with the known $\chi(\ket T^{\otimes n})=\Omega(n)$ this shows every Pauli projection of the magic state still has linear rank — but the factor $2$ makes the projection--separation recursion $f(n)\ge1+\tfrac12f(n-1)$ collapse, so Theorem A alone does **not** give a new proof of $\chi(\ket T^{\otimes n})=\Omega(n)$. Removing the $2$ is exactly the residual difficulty (§6).
(iii) What Theorem A really proves is the *additive* statement for the "Pauli-perturbed" rank $\chi_1$ (minimal $r$ with $\psi=\sum_{j\le r}(\alpha_j+\beta_jP_j)s_j$, $s_j$ stabilizer, $P_j$ Pauli): the proof gives $\chi_1(\ket T^{\otimes(m-1)})\le\chi\big((1+\mu C)\ket T^{\otimes m}\big)$, with **no** factor $2$. See Open Lemma 6.2.

## 4. The block-restriction calculus: exact additive loss (Proved)

**Definition (odd block restriction).** Choose disjoint blocks $J_1,\dots,J_{k'}\subseteq[m]$, a sign $\epsilon_q\in\{\pm1\}$ for each $q$ in a block, and a constant $\epsilon^0_q\in\{0,1\}$ for each leftover $q$. Let $H\subseteq\mathbb F_2^m$ be the affine image of $y\in\mathbb F_2^{k'}$ given by $x_q=y_j$ ($q\in J_j,\epsilon_q=+1$), $x_q=y_j+1$ ($q\in J_j,\epsilon_q=-1$), $x_q=\epsilon^0_q$ (leftover). Put
$$\delta_j=\lvert J_j^+\rvert-\lvert J_j^-\rvert,\qquad D_j=\prod_{q\in J_j^+}d_q\Big/\prod_{q\in J_j^-}d_q,\qquad D_0=\prod_j\prod_{q\in J_j^-}d_q\cdot\prod_{\text{leftover}}d_q^{\epsilon^0_q},\qquad c_0=\sum_j\lvert J_j^-\rvert+\sum_{\text{leftover}}\epsilon^0_q .$$

**Lemma 4.1 (closure; Proved).** $\lvert x\rvert=c_0+\sum_j\delta_jy_j$ and $D(x)=D_0\prod_jD_j^{y_j}$ on $H$, hence
$$\phi_{\mu,d}^H(y)=\omega^{c_0}\prod_j\omega^{\delta_jy_j}\Big(1+\mu D_0\prod_jD_j^{y_j}\Big).$$
If every $\delta_j$ is **odd** then $\omega^{\delta_j}=\omega\, i^{(\delta_j-1)/2}$ and $\bigotimes_j(\ket0+\omega^{\delta_j}\ket1)=C_1\ket T^{\otimes k'}$ with $C_1=\bigotimes_j\mathrm{diag}(1,i^{(\delta_j-1)/2})$ Clifford; all operators in sight are diagonal, so
$$\phi^H_{\mu,d}=\omega^{c_0}\,C_1\,\phi_{\mu D_0,\,D}\qquad\text{with } D=(D_1,\dots,D_{k'}).$$
Combined with Lemma 2.1: $\chi(\phi_{\mu,d})\ge\chi(\phi_{\mu D_0,D})$. **The class is closed under odd-block restriction, and the type vector transforms by $d\mapsto D$.** (Label: Proved.)

**Lemma 4.2 (type calculus; Proved).** Write $d_q=i^{c_q}$, $c_q\in\{0,2,3,1\}$ for types $I,Z,U(=S^\dagger),V(=ZS^\dagger)$. For a block $J$ with $z$ coordinates of type $Z$ and $w$ of type $U$ or $V$ (and none of type $I$):
$$D_J=1\ \text{ for some admissible sign choice}\iff z\ \text{odd},\ w\ \text{even},\ w\ge2 .$$
*Proof.* Put $\alpha=\sum_{Z}\epsilon_q$, $\gamma=\sum_{\text{non-}Z}\epsilon_q$, $\beta=\sum_{\text{non-}Z}\epsilon_q\eta_q$ with $\eta_q=+1$ for $V$ ($c=1$), $\eta_q=-1$ for $U$ ($c\equiv-1$). Then $\sum_{q\in J}\epsilon_qc_q=2\alpha+\beta$ and $\delta_J=\alpha+\gamma$. $D_J=1$ means $2\alpha+\beta\equiv0\ (4)$, so $\beta$ is even; $\beta\equiv\gamma\equiv w\ (2)$, so $w$ is even and $\gamma$ is even; $\delta_J$ odd then forces $\alpha$ odd, so $z$ is odd (in particular $z\ge1$). If $w=0$ then $\beta=0$ and $2\alpha\equiv0\ (4)$ forces $\alpha$ even, contradiction; so $w\ge2$. Conversely the three blocks of size $3$ realise it: $\{Z,U,U\}$ with $\epsilon=(+,-,-)$ gives $2\alpha+\beta=2+2=4$, $\delta=-1$; $\{Z,V,V\}$ with $\epsilon=(+,+,+)$ gives $2+2=4$, $\delta=3$; $\{Z,U,V\}$ with $\epsilon=(+,-,+)$ gives $2+(1+1)=4$, $\delta=1$. $\square$

**Corollary 4.3 (Proved).** A block can output a *free* ($I$-type, i.e. a clean $\ket T$) coordinate only if it contains at least one $Z$-type and at least two non-$Z$-type coordinates. Hence, if $C$ has $z$ factors of type $Z$ and $w$ of type $U/V$, the maximum number of free outputs of any odd-block restriction is
$$k=\min\big(z,\ \lfloor w/2\rfloor\big),$$
attained by $k$ disjoint blocks of size $3$.

**Theorem B (Proved).** With $k=\min(z,\lfloor w/2\rfloor)$ as above, $\chi\big((1+\mu C)\ket T^{\otimes m}\big)\ \ge\ \chi\big(\ket T^{\otimes(k-1)}\big)$; and $\ge\chi(\ket T^{\otimes k})$ whenever $m>3k$ (i.e. whenever some coordinate is left over).
*Proof.* Use $k$ size-$3$ free blocks and set all other coordinates to constants. By Lemma 4.1 the restricted state is $\omega^{c_0}C_1(1+\mu D_0)\ket T^{\otimes k}$, which is a nonzero Clifford image of $\ket T^{\otimes k}$ provided $1+\mu D_0\ne0$. Toggling one leftover $\epsilon^0_q$ multiplies $D_0$ by $d_q\ne1$, so at most one of the two choices is bad; if there is no leftover coordinate, demote one block to leftovers, costing one $\ket T$. $\square$

**Corollary 4.4 (Problem 8.1 for bounded $X$-weight; Proved).** For $Q=W_{(a,b)}$ let $S=\mathrm{supp}(a)\cup\mathrm{supp}(b)$, $w=\lvert a\rvert$, $z=\lvert\mathrm{supp}(b)\setminus\mathrm{supp}(a)\rvert$, so $\lvert S\rvert=z+w$. Restricting only inside $S$ and leaving $S^c$ untouched,
$$\chi\big(\Pi_{\epsilon Q}\ket T^{\otimes n}\big)\ \ge\ \chi\big(\ket T^{\otimes(n-\lvert S\rvert+k-1)}\big),\qquad k=\min(z,\lfloor w/2\rfloor).$$
In particular if $z\le\lfloor w/2\rfloor$ the loss is exactly $\lvert a\rvert+1$: **Problem 8.1 holds with $c=\lvert a\rvert+1$.** So the answer to Problem 8.1 is YES for every Pauli of bounded $X$-weight, and the only obstruction is $\lvert a\rvert\to\infty$.

## 5. The residual case, and a matching impossibility theorem (Proved)

> **Superseded by §9** for the purposes of Problem 8.1: Theorem C' below rules out *affine restrictions*, and §9's functional is not one. The theorems in §§5--6 remain true as stated and delimit exactly what the restriction toolkit can do.

Call the type vector **residual** if it has no $I$ and no $Z$ entry, i.e. $\mathrm{supp}(b)\subseteq\mathrm{supp}(a)$ and $S=\mathrm{supp}(a)$; equivalently every $c_p$ is odd. The canonical example is $Q=X^{\otimes n}$, $C=(S^\dagger)^{\otimes n}$, where
$$\Pi_{\epsilon X^{\otimes n}}\ket T^{\otimes n}=\tfrac12\big(\ket T^{\otimes n}+\mu\ket{\bar T}^{\otimes n}\big),\qquad \ket{\bar T}=\ket0+\bar\omega\ket1,\ \ \mu=\epsilon\omega^{n}.$$

**Theorem C (Proved).** In the residual case every odd-block restriction again has all types in $\{U,V\}$; no free $\ket T$ coordinate is ever produced.
*Proof.* In Lemma 4.2's notation $\alpha=0$ and $\beta\equiv w=\delta_J$ is odd, so $D_J=i^{\beta}=\pm i$. $\square$

**Theorem C' (Proved). The restriction method cannot extract even one clean magic qubit in the residual case.** Let $\phi=\phi_{\mu,d}$ be residual, $\lvert\mu\rvert=1$. Then for no affine subspace $H$ of dimension $k\ge1$ (with any affine parametrization) is $\phi^H$ proportional to a product $\bigotimes_{j\le k}(\ket0+\omega^{o_j}\ket1)$ with all $o_j$ odd — i.e. to any product-Clifford image of $\ket T^{\otimes k}$.

*Proof.* On $H$ write $x_q=\ell_q(y)\in\{0,1\}$ (affine forms), $L(y)=\sum_q\ell_q(y)\in\mathbb Z$, and $\ell(y)=\sum_qc_q\ell_q(y)\in\mathbb Z_4$. Since every $c_q$ is odd, $\ell(y)\equiv L(y)\pmod 2$. Then $\phi^H(y)=\omega^{L(y)}\theta(y)$ with $\theta(y)=1+\mu i^{\ell(y)}$.
Suppose $\phi^H(y)=\kappa\,\omega^{\sum_jo_jy_j}$ with all $o_j$ odd. Then $\lvert\theta\rvert$ is constant and nonzero. Now $\lvert 1+\mu i^{j}\rvert^2=2+2\mathrm{Re}(\mu i^j)$ and the four numbers $\mathrm{Re}(\mu i^j)$ are $\mathrm{Re}\mu,-\mathrm{Im}\mu,-\mathrm{Re}\mu,\mathrm{Im}\mu$; any three of them being equal forces $\mu=0$. So $\ell$ attains at most two values $j_1,j_2$ mod $4$, and:
* $\ell$ constant: then $L$ is constant mod $2$, and $\arg\phi^H(y)-\arg\phi^H(0)=\tfrac\pi4(L(y)-L(0))$ with $L(y)-L(0)$ always **even**.
* $j_2-j_1=2$: equal moduli forces $\mathrm{Re}(\mu i^{j_1})=0$, i.e. $\mu i^{j_1}=\pm i$, so $\{\theta_1,\theta_2\}=\{1+i,1-i\}=\{\sqrt2\omega,\sqrt2\omega^{-1}\}$; the ratio is $\omega^{\mp2}$ (even) while $L$ is again constant mod $2$ (as $\ell\equiv L$ mod $2$ is constant). Total exponent change even.
* $j_2-j_1$ odd: equal moduli forces $\mu i^{j_1}=\omega^{o}$ with $o$ odd, and a direct computation ($1+e^{i\alpha}=2\cos(\alpha/2)e^{i\alpha/2}$) gives $\theta_2/\theta_1=\omega^{r}$ with $r$ odd in each admissible case ($o=\pm1$ with $j_2-j_1=\mp1$ gives $r=\mp1$; $o=\pm3$ with $j_2-j_1=\pm1$ gives $r=\pm5$). Here $[\ell(y)\ne\ell(0)]\equiv L(y)-L(0)\pmod 2$, so the exponent change is $(L(y)-L(0))+r[\ell(y)\ne\ell(0)]\equiv(1+r)(L(y)-L(0))\equiv0\pmod2$.

In every case $\arg\phi^H(y)-\arg\phi^H(0)\in\tfrac\pi4\cdot2\mathbb Z$, i.e. the $\omega$-exponent of $\phi^H$ is constant mod $2$. But the assumed form has exponent $\sum_jo_jy_j\equiv\lvert y\rvert\pmod2$, which is non-constant as soon as $k\ge1$. Contradiction. $\square$

*Sanity check ($m=1$).* $\phi=(1+\mu,\ \omega(1-i\mu))$ has constant modulus only for $\mu=\pm\omega$, and then the ratio is $\omega^{0}=1$: $\phi\propto\ket+$, a stabilizer state — an even exponent, exactly as Theorem C' predicts, and consistent with W4's remark that $m=1$ has rank $1$.

**Consequence.** Theorems B, C, C' together say: the restriction/projection toolkit of the $W$-paper answers Problem 8.1 *exactly* when the Pauli has a $Z$-only qubit to spend against every two $X$-qubits, and provably not at all otherwise. The residual family is a genuine obstruction to the method, not an artefact of the bookkeeping.

## 6. Where it breaks, and what is exactly left

> **Superseded by §9.** Open Lemmas 6.2 and 6.3 are now theorems (Corollary 9.4); Proposition D is moot (the conclusion is unconditional); the $\chi_1$ programme of §6.4 is no longer needed. Kept for the record and because §6.0/§6.4 explain why the one-qubit device is stuck at a factor $2$.

**6.0 Why the factor $2$ in Theorem A is intrinsic (Proved).** $\Lambda=(\bra v\otimes I)$ with $\ket v=\ket0-\omega\ket1=Z\ket T$, the unique (up to phase) state orthogonal to $\ket T$ on qubit $1$. For any *stabilizer* $\ket{v}$ the map $(\bra v\otimes I)$ is $\chi$-nonincreasing; here $\chi(\ket{ZT})=\chi(\ket T)=2$, which is exactly the factor lost. Since no stabilizer state is orthogonal to $\ket T$, no such map has factor $1$. Likewise **no stabilizer-code projection can kill the $\ket T^{\otimes m}$ term**: $\Pi_{\epsilon Q}\ket T^{\otimes m}=\tfrac12(1+\mu C)\ket T^{\otimes m}=0$ would need $D(x)\equiv-1/\mu$, i.e. all $d_p=1$, i.e. $Q=\pm I$. So the two product terms of W4 cannot be separated by any stabilizer-preserving operation with unit cost; the only separators are non-stabilizer functionals, and they cost the factor $\chi(\ket T)=2$.

**6.1 Proposition D (Proved; Problem 8.1 is self-improving).** Suppose $\chi(\ket T^{\otimes n})\ge2\,\chi(\ket T^{\otimes(n-c_0)})$ for all large $n$ and some constant $c_0$ (equivalently: $\chi(\ket T^{\otimes n})$ grows at least exponentially, $2^{\Omega(n)}$, in a mildly regular way — e.g. $\lambda2^{\beta n}\le\chi(\ket T^{\otimes n})\le\Lambda2^{\beta n}$ with $c_0=\lceil\beta^{-1}\log_2(2\Lambda/\lambda)\rceil$). Then Theorem A gives Problem 8.1 with $c=1+c_0$:
$$\chi\big(\Pi_{\epsilon Q}\ket T^{\otimes n}\big)\ \ge\ \tfrac12\chi(\ket T^{\otimes(n-1)})\ \ge\ \chi(\ket T^{\otimes(n-1-c_0)}).$$
So **Problem 8.1 is unconditionally true if the magic state has exponential stabilizer rank**, and its only interesting regime is the one in which $\chi(\ket T^{\otimes n})$ grows sub-exponentially — precisely the regime where the linear bound it produces would be near-optimal. This is a real structural remark about the problem: the missing lemma is not "hard because of large Paulis", it is hard exactly in proportion to how slowly $\chi(\ket T^{\otimes n})$ grows. (Note $\chi(\ket T^{\otimes n})\le2\chi(\ket T^{\otimes(n-1)})$ always, by submultiplicativity and $\chi(\ket T)=2$; the hypothesis is the reverse inequality.)

**6.2 Open Lemma (the residual magic lemma).** *Is there an absolute constant $c$ such that for all $m$, all phases $\mu$ and all partitions $[m]=U\sqcup V$,*
$$\chi\Big(\ket T^{\otimes m}+\mu\bigotimes_{p\in U}\ket{\bar T}\otimes\bigotimes_{p\in V}Z\ket{\bar T}\Big)\ \ge\ \chi\big(\ket T^{\otimes(m-c)}\big)\ ?$$
Canonical case $V=\emptyset$ ($Q=X^{\otimes m}$): $\chi\big(\ket T^{\otimes m}+\mu\ket{\bar T}^{\otimes m}\big)\ge\chi(\ket T^{\otimes(m-c)})$.
Status: Theorem A gives $\ge\tfrac12\chi(\ket T^{\otimes(m-1)})$; Theorem C' shows **no** restriction-based argument can prove it; Proposition D shows it follows from exponential growth of $\chi(\ket T^{\otimes n})$.

**6.3 Open Lemma (the general residual case).** The same question for an arbitrary type vector with no $I$ entry, $z$ entries of type $Z$ and $w$ of type $U/V$. Theorem B settles it whenever $\min(z,\lfloor w/2\rfloor)\ge m-c$, i.e. (since $m=z+w$) whenever $w\le c-1$; fixing the $Z$-coordinates reduces the case $z=O(1)$ to Open Lemma 6.2; the genuinely open regime is $z,w$ both $\to\infty$, where the present tools give only $\chi\ge\chi(\ket T^{\otimes(\min(z,\lfloor w/2\rfloor)-1)})$ — a *constant-fraction*, not constant-additive, loss. NB the loss cannot be repaired by tensoring the pieces, because super-multiplicativity of $\chi$ is open.

**6.4 A concrete route for a later round (Sketch).** Define $\chi_1(\psi)$ = least $r$ with $\psi=\sum_{j\le r}(\alpha_j+\beta_jP_j)s_j$, $s_j$ stabilizer, $P_j$ Pauli. Then $\chi/2\le\chi_1\le\chi$, and:
* (Proved) Theorem A's proof gives $\chi_1(\ket T^{\otimes(m-1)})\le\chi\big((1+\mu C)\ket T^{\otimes m}\big)$ — **no factor $2$**.
* (Proved) The class is closed under Pauli projections: if $P$ commutes with $W_q$, $\Pi_{\epsilon W_q}(\alpha+\beta P)s=(\alpha+\beta P)\Pi_{\epsilon W_q}s$; if $P$ anticommutes, pick $r\in L_s$ with $\langle r,q\rangle=1$ (it exists when $q\notin L_s$), then $\Pi_{-\epsilon}s=\pm W_r\Pi_{\epsilon}s$ and $\Pi_\epsilon(\alpha+\beta P)s=(\alpha\pm\beta PW_r)\Pi_\epsilon s$.
* (Where it breaks) In the separation step one needs $q\in L_{s_j}\setminus L_0$ *commuting with* $P_j$; this can fail exactly when $L_{s_j}\cap P_j^{\perp}=L_{s_j}\cap L_0$, and then the term is only degraded (perturbed $\to$ plain), not killed. The natural potential $r+\#\{j:\beta_j\ne0\}\le2\chi_1$ reintroduces the factor $2$. **Open:** a projection--separation lemma for $\chi_1$ with unit cost. That single lemma, plus Theorem A, would close Problem 8.1 and give the self-contained coefficient-aware proof of $\chi(\ket T^{\otimes n})=\Omega(n)$.

## 7. Verdict (as of §§1--6; superseded by §9)

*At this point in the route* Problem 8.1 was reduced to one sharp residual lemma with everything around it proved: W4 correct; YES with $c=\lvert a\rvert+1$ for bounded $X$-weight (Cor. 4.4); YES unconditionally for all Paulis if $\chi(\ket T^{\otimes n})=2^{\Omega(n)}$ (Prop. D); a general factor-$2$ version for every Pauli (Thm A); and a proof that the restriction toolkit cannot settle the residual case (Thm C'). **Section 9 then settles it outright with $c=2$.**

## 8. Sanity checks (numerical, small)

* W4 in the form of §1 (including the phase $\mu$ and the type table) was verified exactly against $\tfrac12(1+\epsilon Q)\ket T^{\otimes n}$ for **all** $(a,b,\epsilon)$ with $n=2,3,4$: zero mismatches.
* Theorem A's identity $(\Lambda\phi)(x')=\mu(1-d_1)\prod_{p\ge2}(\omega d_p)^{x_p}$ was verified for random type vectors at $m=4$ (error $\sim10^{-16}$).
* Lemma 4.1/4.2: for the three size-$3$ free blocks $\{Z,U,U\},\{Z,V,V\},\{Z,U,V\}$ with the stated signs, the restricted state has constant modulus and ratio $\omega^{\delta}$ with $\delta=-1,3,1$ respectively (all odd), i.e. $D_J=1$ and the output is a Clifford image of $\ket T$ — for every $\mu\in\omega^{\mathbb Z}$ except the single $\mu$ per block with $1+\mu D_0=0$, exactly as Theorem B's proof anticipates.

(Scratch scripts only; nothing added to `scripts/`.)

---

# 9. PROBLEM 8.1 IS SOLVED, with $c=2$ (Proved)

Everything in §§5--6 above was written under the assumption that the separating functional must be built from *one-qubit* data (whence the factor $\chi(\ket T)=2$) or from affine restrictions (whence Theorem C'). Both obstructions are bypassed by moving to **two** qubits.

**Lemma 9.1 (stabilizer functionals are free; Proved).** Let $\ket\lambda$ be a state on $k$ qubits and $\Lambda_\lambda:=\bra\lambda\otimes I_{n-k}$. Then $\chi(\Lambda_\lambda\psi)\le\chi(\ket\lambda)\cdot\chi(\psi)$ for every $\psi$. In particular, if $\ket\lambda$ is a **stabilizer state** then $\chi(\Lambda_\lambda\psi)\le\chi(\psi)$.
*Proof.* Linearity in $\ket\lambda$ reduces to $\ket\lambda$ stabilizer. For a stabilizer state $s$ on $n$ qubits, $(\ket\lambda\bra\lambda\otimes I)s$ is the image of $s$ under a stabilizer projector (a normalised product of commuting Pauli projectors), hence $0$ or a multiple of a stabilizer state $\sigma$; and $\sigma=\ket\lambda\otimes\varphi$ with $\ket\lambda$ a state forces the tensor factor $\varphi$ to be a stabilizer state. So $\Lambda_\lambda s=\varphi$ is $0$ or a stabilizer state. Apply termwise. $\square$

**Lemma 9.2 (a stabilizer state orthogonal to $\ket T^{\otimes2}$; Proved).** Let
$$\ket\lambda:=\ket{00}-i\ket{11}=S_1^{\dagger}\big(\ket{00}+\ket{11}\big),$$
a two-qubit **stabilizer** state. For any $c_1,c_2\in\mathbb C$ and $\ket{u_p}=\ket0+c_p\ket1$, $\ \langle\lambda\lvert u_1\rangle\lvert u_2\rangle=1+i\,c_1c_2$. Hence
$$\langle\lambda\lvert T\otimes T\rangle=1+i\,\omega^2=1+i\cdot i=0,\qquad
\langle\lambda\rvert (C_1\ket T)(C_2\ket T)\rangle=1+i\,\omega^2d_1d_2=1-d_1d_2 .$$
(No one-qubit stabilizer state is orthogonal to $\ket T$, which is why $k=2$ is needed — and $k=2$ is therefore optimal for this device.)

**Theorem E (Proved).** Let $C=\bigotimes_p\mathrm{diag}(1,d_p)$ be a diagonal product Clifford on $n$ qubits and $\mu\ne0$. If some pair $p\ne q$ has $d_pd_q\ne1$, then
$$\chi\big((1+\mu C)\ket T^{\otimes n}\big)\ \ge\ \chi\big(\ket T^{\otimes(n-2)}\big).$$
*Proof.* WLOG $(p,q)=(1,2)$. Apply $\Lambda_\lambda$ of Lemma 9.2 to $\phi=(1+\mu C)\ket T^{\otimes n}$. By Lemma 9.2 the $\ket T^{\otimes n}$ term dies identically, and
$$\Lambda_\lambda\phi=\mu\,(1-d_1d_2)\bigotimes_{p\ge3}\big(\ket0+\omega d_p\ket1\big)=\mu(1-d_1d_2)\,C'\ket T^{\otimes(n-2)},$$
with $C'=\bigotimes_{p\ge3}\mathrm{diag}(1,d_p)$ a product Clifford. Since $1-d_1d_2\ne0$, Lemma 9.1 gives $\chi(\ket T^{\otimes(n-2)})=\chi(\Lambda_\lambda\phi)\le\chi(\phi)$. $\square$

**Lemma 9.3 (the pair always exists; Proved).** Let $Q=W_{(a,b)}$ with $a\ne0$ and $n\ge3$, and let $d_p=(-1)^{b_p}(-i)^{a_p}$ as in §1. Then some pair $p\ne q$ has $d_pd_q\ne1$.
*Proof.* Suppose $d_pd_q=1$ for all $p\ne q$. With $n\ge3$ pick $p,q,r$ distinct: $d_pd_q=d_pd_r=1$ gives $d_q=d_r$, and $d_qd_r=1$ then gives $d_q^2=1$, so $d_q\in\{1,-1\}$; by symmetry every $d_p\in\{1,-1\}$, and $d_pd_q=1$ forces all $d_p$ equal. Both $d\equiv1$ and $d\equiv-1$ mean $a_p=0$ for all $p$, i.e. $a=0$. $\square$

**Corollary 9.4 (Problem 8.1, answered: YES with $c=2$; Proved).** For every $n\ge3$, every Pauli $Q=W_{(a,b)}$ with $a\ne0$ and every sign $\epsilon$,
$$\chi\big(\Pi_{\epsilon Q}\ket T^{\otimes n}\big)\ \ge\ \chi\big(\ket T^{\otimes(n-2)}\big).$$
*Proof.* W4 (§1) writes $\Pi_{\epsilon Q}\ket T^{\otimes n}=\tfrac12(1+\mu C)\ket T^{\otimes n}$ with $\mu$ a root of unity; Lemma 9.3 supplies the pair; apply Theorem E. $\square$

**Theorem F (new, self-contained, coefficient-aware proof that the magic state has linear rank; Proved).**
$$\chi\big(\ket T^{\otimes n}\big)\ \ge\ \lfloor n/2\rfloor+1 .$$
*Proof.* Apply the projection--separation lemma (Lemma~2.3 of the $W$-paper) to $\psi=\ket T^{\otimes n}$ with $L_0=L_Z$: $\lvert\mathrm{supp}_{L_Z}\ket T^{\otimes n}\rvert=2^n$, and every $q\notin L_Z$ has $a\ne0$, so by Corollary 9.4
$$\chi(\ket T^{\otimes n})\ \ge\ \min\big(2^n,\ 1+\chi(\ket T^{\otimes(n-2)})\big)=1+\chi(\ket T^{\otimes(n-2)})\qquad(n\ge3).$$
Base: $\chi(\ket T)=2$ and $\chi(\ket T^{\otimes2})\ge2$ (neither is a stabilizer state). Induction gives $\chi(\ket T^{\otimes n})\ge\lfloor n/2\rfloor+1$ (indeed $\ge\lfloor n/2\rfloor+2$ for odd $n$). $\square$

*Consistency.* Against the known small values $\chi(\ket T^{\otimes n})=2,2,3,4,6,7$ for $n=1,\dots,6$ the bound gives $2,2,3,3,4,4$: consistent and tight at $n=1,2,3$.

*Why this does not contradict §§5--6.* $\Lambda_\lambda\psi=\psi(00,\cdot)+i\,\psi(11,\cdot)$ is a **linear combination of two subcube restrictions**, not an affine restriction, so Theorem C' does not apply; and it is not a stabilizer *projection* of $\phi$ (§6.0), it is a stabilizer *overlap*, which is why it can annihilate the $\ket T^{\otimes n}$ branch. The factor $2$ of Theorem A was an artefact of insisting on $k=1$: no one-qubit stabilizer state is orthogonal to $\ket T$, but a two-qubit one is orthogonal to $\ket T^{\otimes2}$. Proposition D is now moot (unconditional). Open Lemmas 6.2, 6.3 and the $\chi_1$ programme of §6.4 are **closed/superseded**.

*Numerical check.* The identity $\Lambda_\lambda\big[(1+\mu C)\ket T^{\otimes n}\big]=\mu(1-d_1d_2)C'\ket T^{\otimes(n-2)}$ was verified at $n=5$ for random type vectors $d\in\{1,-1,\pm i\}^5$ and random $\mu\in\omega^{\mathbb Z}$ (error $\sim10^{-16}$), including the degenerate cases $d_1d_2=1$ where both sides vanish.

## 10. Bookkeeping on the earlier partial results (asked for explicitly)

**10.1 Theorem B's constant is NOT $O(1)$ (Proved; do not overstate it in the writeup).** In Corollary 4.4 the number of qubits lost is $\lvert S\rvert-k+1$ with $\lvert S\rvert=z+w$ and $k=\min(z,\lfloor w/2\rfloor)$. If $z<\lfloor w/2\rfloor$ this equals $w+1$; if $z\ge\lfloor w/2\rfloor$ it equals $z+w-\lfloor w/2\rfloor+1\ge w+1$. So **the loss is always at least $\lvert a\rvert+1$**: the honest statement is "Problem 8.1 holds with $c=\lvert a\rvert+1$", i.e. with an absolute constant only for Paulis of bounded $X$-weight, *not* "with $c=O(1)$ whenever $z\ge1,w\ge2$". Theorem B is now superseded by Theorem E ($c=2$, all $Q$), and should be kept in the writeup only as the block calculus (Lemmas 4.1--4.2), which is of independent interest as the exact description of which affine restrictions preserve the class.

**10.2 The "both signs at once" idea does not work on its own (Proved negative).** $\Pi_{+Q}\psi+\Pi_{-Q}\psi=\psi$ gives $\chi(\Pi_{+Q}\psi)+\chi(\Pi_{-Q}\psi)\ge\chi(\psi)$, hence only $\max_\epsilon\chi(\Pi_{\epsilon Q}\psi)\ge\tfrac12\chi(\psi)$. Projection--separation needs a bound on $\min_{\epsilon}$: in its proof the killed term is $s_j$ with $W_qs_j=\eta s_j$ and the useful sign is $\epsilon=-\eta$, which is a property of the adversary's decomposition, not a choice of the prover. Moreover the reverse inequality $\chi(\Pi_{+Q}\psi)+\chi(\Pi_{-Q}\psi)\le2\chi(\psi)-\#\{j:q\in L_{s_j}\}$ is exactly what projection--separation already uses, so no new information is extracted. The pair idea is therefore a dead end; Theorem E does not need it.

**10.3 What is now the whole proof of $\chi(\ket T^{\otimes n})=\Omega(n)$.** Only four ingredients, all short: (i) W4 (§1); (ii) Lemma 9.1 (stabilizer overlaps are $\chi$-nonincreasing); (iii) Lemma 9.2 ($\ket{00}-i\ket{11}\perp\ket T^{\otimes2}$) plus Lemma 9.3; (iv) the projection--separation lemma of the $W$-paper. It is coefficient-aware (it uses the actual amplitudes of $\ket T$, not just its support), and it is genuinely different from the three existing proofs. The same argument applies verbatim to any product state $\ket{u}^{\otimes n}$, $\ket u=\ket0+c\ket1$, for which some two-qubit stabilizer state $\ket\lambda$ has $\langle\lambda\lvert u\otimes u\rangle=\bar\lambda_{00}+(\bar\lambda_{01}+\bar\lambda_{10})c+\bar\lambda_{11}c^2=0$ while the corresponding Clifford-twisted overlap is nonzero: a clean follow-up is to determine exactly which $c$ on the unit circle admit such a $\ket\lambda$ (and what the optimal $k$ is for the others), which would give a uniform linear lower bound for a whole family of magic states.

**10.4 Second, independent check of Lemma 9.1 (the surprising step).** Enumerated the $60$ two-qubit stabilizer states by BFS from $\ket{00}$ under $H,S,\mathrm{CNOT}$ (count $60$ is correct), then took $300$ random $4$-qubit stabilizer states $s$ (random Clifford circuits) and computed $(\bra\lambda\otimes I)s$ with $\ket\lambda=(\ket{00}-i\ket{11})/\sqrt2$: every nonzero output was, up to phase and normalisation, one of the $60$ stabilizer states. Zero exceptions. Together with the algebraic proof (stabilizer projector $\to$ stabilizer state $\to$ its tensor factor), Lemma 9.1 is solid.

---

# 11. The device in general: which $\ket\phi$ have $\chi(\ket\phi^{\otimes n})\ge\lfloor n/2\rfloor+1$? (Proved)

Throughout $G$ = single-qubit Clifford group modulo phases ($\lvert G\rvert=24$, the rotation group of the octahedron acting on the Bloch sphere); $H_\phi=\{g\in G: g\ket\phi\propto\ket\phi\}$ is the **Clifford symmetry group** of $\ket\phi$; $\ket\phi$ is a stabilizer state iff $\lvert H_\phi\rvert=4$.

**Lemma 11.1 (when a two-qubit stabilizer state is orthogonal to a product; Proved).** For single-qubit states $u,v$ there is a two-qubit stabilizer state $\ket\lambda$ with $\langle\lambda\lvert u\otimes v\rangle=0$ iff $u$ or $v$ is a stabilizer state, or $u$ and $v$ are Clifford-equivalent. Moreover every *entangled* two-qubit stabilizer state is $(U_1\otimes U_2)\ket{\Phi^+}$ with $U_i$ Clifford, and then $\langle\lambda\lvert u\otimes v\rangle=(U_1^\dagger u)^{\!\top}(U_2^\dagger v)$, so the condition reads $u^{\!\top}Mv=0$ for some Clifford $M$; since $u^{\!\top}Mv=0\iff Mv\propto Yu$, such $M$ exists iff $v\sim_{\mathrm{Cliff}}Yu\sim_{\mathrm{Cliff}}u$.
*Special case:* $M=Y$, i.e. $\ket\lambda=$ the **singlet** $\ket{01}-\ket{10}$, gives $\langle\lambda\lvert u\otimes v\rangle=\det[u,v]$, which vanishes for $u=v$ — the singlet is orthogonal to every symmetric product $\ket u^{\otimes2}$, for **every** $\ket u$.

**Lemma 11.2 (the projected magic-type state; Proved).** For any $\ket\phi$ and $Q=W_{(a,b)}$, writing $P_p=X^{a_p}Z^{b_p}$,
$$\Pi_{\epsilon Q}\ket\phi^{\otimes n}=\tfrac12\Big(\ket\phi^{\otimes n}+\mu\bigotimes_p P_p\ket\phi\Big),\qquad \mu=\epsilon\,i^{a\cdot b}(\text{phase}),$$
because $Q=i^{a\cdot b}\bigotimes_pX^{a_p}Z^{b_p}$ acts factorwise. Since each $P_p$ is Clifford, $\bigotimes_pP_p\ket\phi=\big(\bigotimes_pP_p\big)\ket\phi^{\otimes n}$ is a **Clifford image of $\ket\phi^{\otimes n}$**; this is why the induction closes on $\ket\phi^{\otimes n}$ alone, with no mixed class. (For $\ket\phi=\ket T$ this is W4.)

**Theorem G (Proved).** Let $\ket\phi$ be a non-stabilizer single-qubit state, $n\ge2$, $Q=W_{(a,b)}$ with $a\ne0$, $\epsilon=\pm1$. Suppose there are $p\ne q$ with
$$P_p\,H_\phi\ \ne\ H_\phi\,P_q \qquad(\ast)$$
as subsets of $G$. Then $\chi\big(\Pi_{\epsilon Q}\ket\phi^{\otimes n}\big)\ \ge\ \chi\big(\ket\phi^{\otimes(n-2)}\big)$.
*Proof.* Take $\ket\lambda=(I\otimes M)\ket{\Phi^+}$ up to normalisation, so $\langle\lambda\lvert u\otimes v\rangle=u^{\!\top}Mv$; by Lemma 11.1 the $M$ with $\langle\lambda\lvert\phi\otimes\phi\rangle=0$ are exactly $M\in Y H_\phi$ (all send $\phi\mapsto Y\phi$ up to phase). Applying $\Lambda_\lambda=\bra\lambda\otimes I$ to Lemma 11.2 annihilates the first term, and the second becomes $\mu\,(\phi^{\!\top}P_p^{\!\top}MP_q\phi)\bigotimes_{r\ne p,q}P_r\ket\phi$. Using $P^{\!\top}=\pm P$ and $YP=\pm PY$, the coefficient vanishes for **all** $M\in YH_\phi$ iff $P_pH_\phi=H_\phi P_q$; so $(\ast)$ gives a choice of $M$ with nonzero coefficient. By Lemmas 9.1 and 11.2 the surviving state is a Clifford image of $\ket\phi^{\otimes(n-2)}$ and $\chi(\ket\phi^{\otimes(n-2)})\le\chi(\Pi_{\epsilon Q}\ket\phi^{\otimes n})$. $\square$

**Corollary 11.3 (Proved).** $P_pH_\phi=H_\phi P_q$ forces $P_p=hP_q$ for some $h\in H_\phi$; as $P_p,P_q$ are Paulis and $H_\phi\cap(\text{Paulis})=\{1\}$ for non-stabilizer $\phi$, this forces $P_p=P_q$ and $P_p\in N_G(H_\phi)$. Hence:
* **(i) Any non-stabilizer $\ket\phi$, any non-uniform $Q$.** If the $P_p$ are not all equal, $(\ast)$ holds, so $\chi(\Pi_{\epsilon Q}\ket\phi^{\otimes n})\ge\chi(\ket\phi^{\otimes(n-2)})$. *The only obstruction is the uniform Paulis $Q=\pm X^{\otimes n},\pm Y^{\otimes n}$.*
* **(ii) Uniform $Q$.** $(\ast)$ holds iff $P\notin N_G(H_\phi)$. For $H_\phi=\{1\}$ (a **generic** $\ket\phi$) this always fails, so the device is useless there.

**Theorem H (Proved).** Let $\ket\phi$ be non-stabilizer with $H_\phi\ne\{1\}$ — equivalently its Bloch vector lies on a $2$-fold or $3$-fold axis of the octahedral group, equivalently $\ket\phi$ is Clifford-equivalent to $\ket T=\ket0+e^{i\pi/4}\ket1$ (edge/"$H$-type", $H_\phi\cong C_2$, $12$ states) or to the $+1$ eigenvector of $(X+Y+Z)/\sqrt3$ (vertex/"$T$-type", $H_\phi\cong C_3$, $8$ states). Then for all $n$,
$$\chi\big(\ket\phi^{\otimes n}\big)\ \ge\ \lfloor n/2\rfloor+1 .$$
*Proof.* $\chi$ is Clifford-invariant, so assume $\ket\phi=\ket T$ or $\ket{T_3}$. Apply projection--separation with $L_0=L_Z$ ($\mathrm{supp}_{L_Z}\ket\phi^{\otimes n}=2^n$ since both amplitudes of $\ket\phi$ are nonzero); every $q\notin L_Z$ has $a\ne0$, so some $p_0$ has $a_{p_0}=1$ and $P_{p_0}\in\{X,Y\}$ up to phase. If some $P_q\ne P_{p_0}$, use Corollary 11.3(i). Otherwise $Q$ is uniform with $P=P_{p_0}\in\{X,Y\}$, and we check $P\notin N_G(H_\phi)$: conjugation by a Pauli acts on the Bloch sphere as the $\pi$-rotation about its own axis, so it preserves the axis of $H_\phi$ only if the two axes are equal or orthogonal. For $\ket T$ (axis $(1,1,0)/\sqrt2$) the only Paulis preserving it are $I,Z$, and $X,Y$ are excluded; for $\ket{T_3}$ (axis $(1,1,1)/\sqrt3$) no non-identity Pauli preserves it. Either way $(\ast)$ holds. Then induct as in Theorem F, with $\chi(\ket\phi)=\chi(\ket\phi^{\otimes2})=2$. $\square$

**Theorem I (sharp limitation of the device; ~~Proved~~ **REFUTED**, see the erratum at the top of this file: the grouped coefficients $\sum_{\lvert x\rvert=j}\overline{\lambda_x}$ can all vanish, e.g. for the singlet).** Let $\ket\phi=\ket0+c\ket1$ with $c$ transcendental. Then for every $k$ and every $k$-qubit stabilizer state $\ket\lambda$, $\langle\lambda\lvert\phi^{\otimes k}\rangle\ne0$: no cost-free separating functional exists at any $k$, for any of the terms. *Proof.* $\langle\lambda\lvert\phi^{\otimes k}\rangle=\sum_x\overline{\lambda_x}c^{\lvert x\rvert}$ is a polynomial of degree $\le k$ in $c$ with algebraic coefficients (stabilizer amplitudes lie in $\mathbb Z[i,\tfrac1{\sqrt2}]$), not identically zero since $\ket\lambda\ne0$ and the $c^{j}$ are independent; a transcendental $c$ is not a root. $\square$
So the whole method is confined to $\ket\phi$ with algebraic amplitude ratios, and Corollary 11.3(ii) confines the *uniform-Pauli* step to the $20$ states of Theorem H. **Conjecture:** $\chi(\ket\phi^{\otimes n})=\Omega(n)$ for every non-stabilizer $\ket\phi$; by Corollary 11.3(i) the only missing input is a lower bound on $\chi\big(\ket\phi^{\otimes n}+\mu\ket{X\phi}^{\otimes n}\big)$.

## 12. The constant $c=2$ and the rate $1/2$ cannot be improved by this route (Proved; short, per instructions)

Three independent caps, all short:
1. **$k=2$ is forced.** A cost-free functional is $\bra\lambda\otimes I$ with $\ket\lambda$ a *stabilizer* state (Lemma 9.1). No one-qubit stabilizer state is orthogonal to $\ket T$ (all six have nonzero overlap), so $k\ge2$; $k=2$ works (Lemma 9.2 / the singlet). Hence the qubit cost per step is exactly $2$.
2. **One term per step is forced by R2's Efficiency Principle** (`02-many-terms.md`, Thm 1): for *any* map sending stabilizer states to stabilizer states or $0$ — and $\Lambda_\lambda$ is one, by Lemma 9.1 — an optimal decomposition loses at most $\chi(\psi)-\chi(\Lambda_\lambda\psi)$ terms. Here $\chi(\ket T^{\otimes n})-\chi(\ket T^{\otimes(n-2)})$ is the entire budget, so killing $\eta r$ terms per $2$ qubits would force $\chi(\ket T^{\otimes(n-2)})\le(1-\eta)\chi(\ket T^{\otimes n})$, i.e. **exponential rank** (R2, Cor. 2). So a better rate from more kills per step is equivalent to the conjecture it is trying to prove.
3. **The Pauli projection itself kills only one term**, by construction of projection--separation. Choosing the pair $(p,q)$ "cleverly" cannot help: by Lemma 11.2 the survivor is always a *Clifford image* of $\ket T^{\otimes(n-2)}$, i.e. it carries exactly the same information whichever pair is used — there is no residual structure left to exploit.

**Verdict on (2): the rate $1/2$ is the natural barrier of the method; $\chi(\ket T^{\otimes n})\ge\lfloor n/2\rfloor+1$ is what it gives, and improving it is exactly Problem 8.2, which R2 shows is impossible below exponential rank. Stopping here, as instructed.**

## 13. Write-up delivered

`writeup/wstate/tsection.tex` — a self-contained drop-in section (`\section{The magic state}`, label `sec:T`) using only `main.tex`'s macros and referring to `\ref{lem:sep}`, `\ref{P1}`, `\ref{P2}`, `\ref{lem:xsparse}`. It contains: Lemma `lem:Tproj` (= W4, two-line proof), Lemma `lem:overlap` (= Lemma 9.1), Lemma `lem:singlet` (= Lemma 9.2), Theorem `thm:Tproj-lower` (= Theorem E), Lemma `lem:pair` (= Lemma 9.3), Corollary `cor:Tcheap` (= Problem 8.1 with $c=2$), Theorem `thm:T` ($\chi(\ket T^{\otimes n})\ge\lfloor n/2\rfloor+1$), Proposition `prop:norestriction` (= Theorem C', why restrictions cannot do it), Theorem `thm:otherphi` (= Theorem H, other magic states), and a closing remark with the three caps (two-qubit cost, R2's Efficiency Principle, transcendental amplitudes). At the end, commented out, is the **replacement text for the discussion paragraph and for Problem 8.1**, which becomes: *is $\chi(\ket\phi^{\otimes n})=\Omega(n)$ for every non-stabilizer single-qubit $\ket\phi$?*, with the note that by Theorem H the only missing case is $\chi(\ket\phi^{\otimes n}+\mu(X\ket\phi)^{\otimes n})$. `main.tex` was **not** edited. Test-compiled against `main.tex`'s preamble with stub labels: 0 errors.
