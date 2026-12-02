# Referee report on S41560, parts (a) and (d)

## Scope

Card S41560, Statement parts (a) and (d) as currently written. Proof checked: `attacks/round62-dicke-beyond-32-25/27-code-capture-MVPR-and-FSQP.md`, Section 1.1, proofs of (a) and (d), every step redone by hand. Cards consulted (Statement only): S0040 (definition of $\mathrm{cap}_M$), S0062 (refereed), S39060 (refereed), S41160 (refereed), S41321 (proved, not refereed; not relied on). Parts (b), (c) are out of scope. `30-referee-27.md` Section 2.1 was read only after this report's checks were written.

## Checks

### (a1) Definition of $\kappa$

$\kappa(k_0,\hat\Psi)$ is the max of $\|P_{\mathcal C}\hat\Psi\|^2$ over stabilizer codes of dimension $\le 2^{k_0}$; it is nondecreasing in $k_0$, equals $F_S$ at $k_0=0$ (a code of dimension 1 is a stabilizer state) and $1$ for $k_0\ge n$. For $n_R=0$ the convention $\kappa(k,1)=1$ is consistent (the only code on zero qubits is $\mathbb C$). Also $\|P_{\mathcal C}\psi\|^2=\max_{v\in\mathcal C,\|v\|=1}|\langle v|\psi\rangle|^2$, which is how the proof uses it. Correct.

### (a2) Single-block contraction inequality

Setting: code $\mathcal C$ on $C\cup R$ of dimension $2^k$, $k\le k_0$, group $H$ with $|H|=2^{m+n_R-k}$, unit $v\in\mathcal C$.

*Step 1.* $Z_0=H\cap(\pm\mathcal Z_C\otimes I_R)$ is exactly the set of elements of the $Z$-type subgroup $Z_{\mathrm{all}}$ with trivial $R$-part, i.e. the combinations $\lambda$ with $\lambda^TM_R=0$. The projection of the solution set of $M_Cx+M_Ry=b$ to $x$ is $\{x: M_Cx+b\in\mathrm{col}(M_R)\}=\{x:\lambda^T(M_Cx+b)=0\ \forall\lambda\in\ker M_R^T\}$ (Fredholm alternative over $\mathbb F_2$), which is $A_C$. Since $-I\notin Z_0$, $Z_0$ is isomorphic to its set of $z$-vectors, so $|Z_0|=2^{m-d_C}$. And $v(x,\cdot)=0$ for $x\notin A_C$. Correct.

*Step 2.* $g\in H$ commutes with $\pm Z_C^z\otimes I_R\in Z_0$ iff $X_C(g)\cdot z=0$; the $z$'s of $Z_0$ span the annihilator of $V(A_C)$, so $U_C\le V(A_C)$ and $\Delta_C=d_C-u_C\ge0$. $X_C:H\to\mathbb F_2^m$ is a homomorphism, so $|H^{(0)}|=2^{m+n_R-k-u_C}$. For $g\in H^{(0)}$ write $g=Z_C^{z_g}\otimes Q_g$ (sign absorbed into $Q_g$). $\rho_x(gh)=(-1)^{(z_g+z_h)\cdot x}Q_gQ_h=\rho_x(g)\rho_x(h)$, and the image is abelian because the $C$-parts of elements of $H^{(0)}$ commute. If $\rho_x(g)=\pm I$ then $g\in Z_0$ and, as $x\in A_C$ is in the $+1$ set of every element of $Z_0$, $\rho_x(g)=+I$. So $-I\notin H_0^{(x)}$, $\ker\rho_x=Z_0$ (note $Z_0\subseteq H^{(0)}$), and $|H_0^{(x)}|=2^{(m+n_R-k-u_C)-(m-d_C)}=2^{n_R-(k-\Delta_C)}$. Since an abelian signed Pauli group without $-I$ on $n_R$ qubits has order $\le2^{n_R}$, $k_R=k-\Delta_C\ge0$. From $gv=v$: $(gv)(x,\cdot)=(-1)^{z_g\cdot x}Q_gv(x,\cdot)$, so $v(x,\cdot)\in\mathcal C_R^{(x)}$, a code of dimension $2^{k_R}$. Correct.

*Step 3.* For $a\in U_C$ and $g_a\in H$ with $X_C(g_a)=a$, $(g_av)(x\oplus a,\cdot)$ equals a unimodular phase times $Q_a^Rv(x,\cdot)$, so slice norms are constant on cosets of $U_C$; $A_C$ splits into $2^{\Delta_C}$ such cosets and $\sum_\ell 2^{u_C}w_\ell^2=1$. Then $|\langle v|\hat W_m\otimes\hat\Phi\rangle|^2=\frac1m|\sum_{x\in\Lambda_1\cap A_C}\langle v(x,\cdot)|\hat\Phi\rangle|^2\le\frac{\kappa(k_R,\hat\Phi)}m(\sum_\ell N_\ell w_\ell)^2\le\frac{\kappa(k_R,\hat\Phi)}m2^{-u_C}\sum_\ell N_\ell^2$ by Cauchy--Schwarz. Correct.

*Step 4.* Unit vectors are affinely independent, so a flat of dimension $d_C$ contains at most $d_C+1$ of them: $s+T\le u_C+\Delta_C+1$. The $T$ difference vectors $e_j+e_{i_\ell}$ lie in $U_C$; each non-representative coordinate $j$ occurs in exactly one of them (the sets $E_\ell\cap\Lambda_1$ are disjoint and $j$ is never a representative), so they are independent and $T\le u_C$. Then $\sum N_\ell^2=s+2T+\sum t_\ell^2\le(u_C+\Delta_C+1-T)+2T+T^2=\Delta_C+u_C+1+T+T^2\le\Delta_C+(u_C+1)^2$. The values of $(u+1)^2/2^u$ are $1,2,9/4,2,25/16$ for $u=0,\dots,4$, and the ratio of consecutive values $\frac{(u+2)^2}{2(u+1)^2}\le\frac{8}{9}$ for $u\ge2$, so the maximum is $9/4$. With $\Delta_C2^{-u_C}\le\Delta_C$ and $\kappa(k_R,\cdot)\le\kappa(k_0-\Delta_C,\cdot)$ the single-block law follows, with $0\le\Delta_C\le k\le k_0$. Correct.

Small cases by hand: $m=3$, $k_0=0$, $n_R=0$: bound $3/4$, attained by the uniform state on the flat $x_1+x_2+x_3=1$ (overlap $\frac12\cdot\frac3{\sqrt3}$, squared $3/4$). $m=2$, $k_0=0$: bound $9/8$, vacuous, consistent with $F_S(W_2)=1$. $m=3$, $k_0=1$: bound $13/12$, vacuous. $m=4$, $k_0=1$, $n_R=0$: bound $13/16$; the computational flat $\{e_1,e_2\}$ gives $1/2$ and the $u=2$ flat state gives $9/16$, both below.

### (a3) Induction to products

Apply the single-block law with $C$ the first block and $\hat\Phi=\hat W_{m_2}\otimes\cdots\otimes\hat W_{m_J}$ (the normalized product equals the product of normalized factors), then the induction hypothesis at $k_0-\Delta_1$, and multiply by the nonnegative factor $\frac{\Delta_1+9/4}{m_1}$. The base case $J=1$ is the single-block law with $n_R=0$ and $\kappa(\cdot,1)=1$. This gives the maximum over $\Delta_1+\dots+\Delta_J\le k_0$, $\Delta_r\ge0$ integers; allowing real $\Delta_r$ only enlarges the right side. Correct.

### (a4) Uniform bound

AM--GM: $\prod_r(\Delta_r+\frac94)\le(\frac1J\sum_r\Delta_r+\frac94)^J\le(\frac{k_0}J+\frac94)^J$, valid for real $\Delta_r\ge0$. Correct.

### (a5) Exactness at $k_0 = 0$, recovery of S41321(a)

At $k_0=0$ the bound is $(\frac9{4m})^J$. For $m\ge3$ it is attained by the product over blocks of the stabilizer state $\frac12(|100\rangle+|010\rangle+|001\rangle+|111\rangle)\otimes|0^{m-3}\rangle$, whose overlap squared with $\hat W_m$ is $\frac{9}{4m}$; this agrees with the refereed S39060(ii), $F(W_m^{\otimes j})=(\frac9{4m})^j$. At $J=1$ the bound reads $\frac{k_0+9/4}m$, which is S41321(a) (for codes of dimension at most $2^{k_0}$, hence also exactly $2^{k_0}$). Correct; the recovery is a re-proof, so nothing rests on the unrefereed S41321.

### (a6) Sharpness via computational-flat codes

For $\Delta\le m-1$ the flat $A=e_1+\mathrm{span}(e_1+e_2,\dots,e_1+e_{\Delta+1})$ contains $\Delta+1$ unit vectors, and the code $\mathrm{span}\{|x\rangle:x\in A\}$ (a $Z$-type stabilizer code of dimension $2^\Delta$) captures $\frac{\Delta+1}m$ of $\hat W_m$. Taking $\Delta=\lfloor k_0/J\rfloor$ in every block gives a code of dimension $2^{J\lfloor k_0/J\rfloor}\le2^{k_0}$ capturing exactly $(\frac{\lfloor k_0/J\rfloor+1}m)^J$; it needs $\lfloor k_0/J\rfloor\le m-1$, i.e. $k_0\le Jm-1$, so the stated range $0\le k_0\le J(m-1)$ is valid (conservative). At $k_0=J(m-1)$ the witness is the odd-weight flat and captures $1$. The witness is below the bound since $\lfloor k_0/J\rfloor+1\le\frac{k_0}J+\frac94$.

The phrase "sharp up to $+\frac54$ per block" is exact only when $J\mid k_0$: the per-block numerator gap between the bound and the stated witness is $\frac{k_0}J-\lfloor\frac{k_0}J\rfloor+\frac54$, which tends to $\frac94$ (e.g. $J=2$, $k_0=1$: bound numerator $\frac{11}4$, witness numerator $1$, gap $\frac74$). See Issue 1.

### (d1) Code merging input S41160(1)

S41160 is refereed. Its Statement (1), with $s:=r=|S|$ and $n:=m$, gives the partition $S=C_1\sqcup\dots\sqcup C_p$, $p\le r$, $r_a=|C_a|\ge1$, $\sum_ar_a=r$, codes $\mathcal C_a\supseteq C_a$ of dimension $2^{m_a}$ with $m_a\le\lfloor2(r_a-1)\log_2(2r)\rfloor$ and $\|P_{\mathcal C_a}P_{\mathcal C_b}\|_{\mathrm{op}}<(2r)^{-1}$ for $a\ne b$. This is exactly the input used. Hence $V=\mathrm{span}(S)\subseteq U$ and $\|P_V\hat W_m\|^2\le\|P_U\hat W_m\|^2$. Correct.

### (d2) Bound $4(r-1)\log_2(2r) + 9/2$ over $m$

Write $P_U\hat W_m=\sum_av_a$, $v_a\in\mathcal C_a$ (exists since $U=\sum_a\mathcal C_a$). With $\varepsilon:=\max_{a\ne b}\|P_{\mathcal C_a}P_{\mathcal C_b}\|<\frac1{2r}$: $|\langle v_a|v_b\rangle|=|\langle v_a|P_{\mathcal C_a}P_{\mathcal C_b}|v_b\rangle|\le\varepsilon\|v_a\|\|v_b\|$, and $\sum_{a\ne b}\|v_a\|\|v_b\|\le(p-1)\sum_a\|v_a\|^2$, so $X:=\|P_U\hat W_m\|^2\ge(1-\frac{p-1}{2r})\sum\|v_a\|^2\ge\frac12\sum\|v_a\|^2$. Also $X=\langle\hat W_m|P_U\hat W_m\rangle=\sum_a\langle P_{\mathcal C_a}\hat W_m|v_a\rangle\le\Sigma^{1/2}(2X)^{1/2}$ with $\Sigma=\sum_a\|P_{\mathcal C_a}\hat W_m\|^2$, so $X\le2\Sigma$. By (a) with $n_R=0$, $\|P_{\mathcal C_a}\hat W_m\|^2\le\frac{m_a+9/4}m$. Summing with $\sum_ar_a=r$: $X\le\frac2m(2(r-p)\log_2(2r)+\frac94p)$, which decreases in $p$ because $2\log_2(2r)\ge4>\frac94$, so its maximum is at $p=1$: $\frac{4(r-1)\log_2(2r)+9/2}m$. The strict inequality $<\frac{4r\log_2(2r)}m$ is $\frac92<4\log_2(2r)$, true for $r\ge2$. Correct.

Check $m=3$, $r=2$, $S=\{|0^3\rangle,|1^3\rangle\}$: $P_V\hat W_3=0$, bound $\frac{4\cdot2+4.5}{3}$, vacuous but true.

### (d3) Passage to $\mathrm{cap}_r$

By S0040, $\mathrm{cap}_r(\hat W_m)=\max_S\|P_V\hat W_m\|^2$ over sets $S$ of $r$ stabilizer states; the bound in (d2) holds for every such $S$, so it holds for the maximum. Correct. (The earlier quantifier bug, $\mathrm{cap}_r\le\|P_U\hat W_m\|^2$ for every $S$, is absent from the current Statement.)

The comparison "strictly sharpening S0062 ... whenever $r\ll m$" is not correct as quantified. S0062 (refereed) says $\chi_\delta(W_m)\ge\frac{3(1-\delta^2)}8\frac m{\log_2m+3}$, which is equivalent to $\mathrm{cap}_r(\hat W_m)\le\frac{8r(\log_2m+3)}{3m}$. The new bound is smaller iff about $4\log_2(2r)<\frac83(\log_2m+3)$, i.e. for $r\le2m^{2/3}$ (there $4(r-1)\log_2(2r)+\frac92<4r\log_2(2r)\le\frac83r(\log_2m+3)$). For $r=m/\log_2m$ (which is $\ll m$) the new bound is about $\frac{4r\log_2m}m$, larger than the old $\frac{8r\log_2m}{3m}$; e.g. $m=2^{30}$, $r=2^{25}$: new $\approx\frac{104r}m$, old $=\frac{88r}m$. See Issue 2.

### (d4) Residual fidelity bounds

$\eta_S\perp V\ni s$. For a stabilizer state $\phi\notin V$, $u'=P_{V^\perp}\phi/\|P_{V^\perp}\phi\|$, $V'=V\oplus\mathbb Cu'=\mathrm{span}(S\cup\{\phi\})$, so $|\langle\phi|P_{V^\perp}\hat W_m\rangle|^2=\|P_{V^\perp}\phi\|^2|\langle u'|\hat W_m\rangle|^2\le\|P_{V'}\hat W_m\|^2-\|P_V\hat W_m\|^2\le\mathrm{cap}_{r+1}(\hat W_m)-\|P_V\hat W_m\|^2$, because $S\cup\{\phi\}$ is a set of $r+1$ stabilizer states ($\phi\notin V$ implies $\phi\notin S$). For $\phi\in V$ the overlap is $0$, below the same quantity (as $\mathrm{cap}_{r+1}\ge\|P_V\hat W_m\|^2$ by adding any further state, which exists since otherwise every stabilizer state lies in $S$, $V$ is the whole space and the hypothesis $\|P_V\hat W_m\|^2<1$ fails). Dividing by $\|P_{V^\perp}\hat W_m\|^2=1-\|P_V\hat W_m\|^2$ gives the first bound; the second drops $-\|P_V\hat W_m\|^2$ in the numerator; the parenthetical uses $\|P_V\hat W_m\|^2\le\mathrm{cap}_r$. Note the proof text in file 27 still states only the older form; the derivation above (one line from the displayed inequality in the proof) gives the corrected form. Correct.

$\eta_U$: $|\langle\phi|P_{U^\perp}\hat W_m\rangle|\le|\langle\phi|\hat W_m\rangle|+\|P_U\hat W_m\|\le\sqrt{9/(4m)}+\|P_U\hat W_m\|$ by (a) at $k_0=0$, $n_R=0$; divide by $1-\|P_U\hat W_m\|^2$. Correct.

## Issues

1. **(minor, (a) Statement, sharpness remark).** "Sharp up to $+\frac54$ per block ... achieving $(\frac{\lfloor k_0/J\rfloor+1}m)^J$" holds as written only when $J\mid k_0$. Otherwise the per-block numerator gap between $\frac{k_0}J+\frac94$ and $\lfloor\frac{k_0}J\rfloor+1$ is $\{\frac{k_0}J\}+\frac54\in[\frac54,\frac94)$; e.g. $J=2$, $k_0=1$ gives gap $\frac74$. Both the bound and the witness are correct; only the "$+\frac54$" phrase is inexact. Fix in a successor: say "sharp up to $+\frac54$ per block when $J\mid k_0$ (up to $+\frac94$ in general)", or compare the heterogeneous bound $\prod_r\frac{\Delta_r+9/4}{m}$ with the witness $\prod_r\frac{\Delta_r+1}m$, which is exactly $+\frac54$ per block for every split with $\Delta_r\le m-1$.
2. **(minor, (d) Statement, comparison remark).** "Strictly sharpening S0062 by replacing $\log_2m$ with $\log_2(2r)$ whenever $r\ll m$" is false as quantified. S0062 is equivalent to $\mathrm{cap}_r(\hat W_m)\le\frac{8r(\log_2m+3)}{3m}$, and the new bound is smaller exactly when (up to the lower-order terms) $r\le2m^{2/3}$; counterexample to the remark: $m=2^{30}$, $r=2^{25}$ (new $\approx104r/m$, old $88r/m$), or $r=m/\log_2m$ for large $m$. Proven range: for $2\le r\le2m^{2/3}$ the new bound is strictly smaller. The theorem's inequalities are unaffected.
3. **(minor, Description of the card, not Statement).** Description item 3 says that for $k_0>J(m-1)$ the witness expression exceeds $1$. It does not for $J(m-1)<k_0\le Jm-1$ (there $\lfloor k_0/J\rfloor=m-1$ and the witness is exactly $1$, attained). The Statement's range $0\le k_0\le J(m-1)$ is still correct, just conservative; the true range of the witness is $0\le k_0\le Jm-1$.
4. **(minor, proof file).** The proof of (d) in file 27 ends with the superseded bound $\frac{\mathrm{cap}_{r+1}}{1-\mathrm{cap}_r}$; the corrected Statement form $\frac{\mathrm{cap}_{r+1}-\|P_V\hat W_m\|^2}{1-\|P_V\hat W_m\|^2}$ follows in one line from the displayed inequality in that proof (dividing by $1-\|P_V\hat W_m\|^2$ instead of bounding it below), as recorded in (d4) and in referee 30. No gap in mathematics; the proof pointer should mention it, which `30-referee-27.md` Section 2.1(4) does.

No issue was found in the mathematics of the single-block law, the product induction, the AM--GM step, the exactness at $k_0=0$, the use of S41160(1), the hull bound, the passage to $\mathrm{cap}_r$, or either residual bound.

## Verdict

- **(a): Fixable gap (minor).** The contraction law, the product and uniform bounds, exactness at $k_0=0$ ($m\ge3$) and the recovery of S41321(a) are correct; only the "$+\frac54$ per block" sharpness phrase is inexact when $J\nmid k_0$ (Issue 1).
- **(d): Fixable gap (minor).** The hull bound, the bound on $\mathrm{cap}_r$ and both residual fidelity bounds are correct; only the "strictly sharpening S0062 whenever $r\ll m$" remark is false as quantified and should read "for $2\le r\le2m^{2/3}$" (Issue 2).

Both fixes touch only remarks inside the immutable Statement, so they need a successor card if the ledger wants the Statement literally true; the mathematical content of (a) and (d) can be refereed as is.
