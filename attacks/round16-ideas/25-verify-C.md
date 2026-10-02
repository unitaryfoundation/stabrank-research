# Verifier C: route 23 (Theorem L, Lemma P, Y4/M) and route 21 (Theorems J, E)

Adversarial referee, 2026-09-19. Hand verification only, no computation.

## Plan

1. Route 23 Theorem L: $c_m\ge c_{m-2}+1$. Check the trichotomy on stabilizer groups, each projection case, signs, and the projection–separation step.
2. Route 23 Lemma P.
3. Route 23 Theorems Y4 / M.
4. Route 21 Theorem J and Theorem E.

### 2026-09-19, entry 1: Route 23 Theorem L (Lemma V + Lemma K)

**Lemma V (trichotomy).** $L_s$ Lagrangian, $\pi$ = $X$-part, $\ker\pi$ = $Z$-type elements, $\dim\pi(L_s)=m-\dim\ker\pi$. If $\ker\pi\not\subseteq\{0,1^m\}$: some $\pm Z^b$, $b\notin\{0,1^m\}$, type (2). Else $\dim\pi(L_s)\ge m-1$; an odd vector in $\pi(L_s)$ gives an element anticommuting with $Z^{\otimes m}$ (anticommutation with $Z^{\otimes m}$ = parity of the $X$-part), type (1); otherwise $\pi(L_s)=E_m\ni e_1+e_2$, type (3). Checked. Remark: the extra alternative "$-Z^{\otimes m}$" and the step "no optimal term has $-Z^{\otimes m}$" are harmless but **not needed**: if $\ker\pi=\{0,1^m\}$ then $\pi(L_s)\subseteq E_m$ is forced (commutation with $\pm Z^{\otimes m}$) and type (3) exists anyway. (The step itself is also correct: $\Pi_{+Z^{\otimes m}}$ kills such a term and fixes $\mathrm{cat}_m$.)

**Block splitting.** For $a,r$ odd: $-i\cdot i^{(a+1)/2}i^{(r+1)/2}=-i\cdot i\cdot i^{(a+r)/2}=i^{(a+r)/2}$. Checked.

**Gluing** (needed in case 2). Contract qubit $u$ of $\mathrm{cat}_a$ and of $\mathrm{cat}_b$ with $\bra{00}-i\bra{11}$: $u=0$ term $i^{(\lvert x\rvert+\lvert y\rvert)/2}$ (both even), $u=1$ term $(-i)\,i^{(\lvert x\rvert+1)/2}i^{(\lvert y\rvert+1)/2}=i^{(\lvert x\rvert+\lvert y\rvert)/2}$ (both odd). Gives $\mathrm{cat}_{a+b-2}$. Checked, also for $a=1$ ($\mathrm{cat}_1=\ket0$).

**Lemma K case (1).** $\Pi_{+Z^{\otimes m}}\Pi_{\pm Q}=\tfrac12\Pi_{+Z^{\otimes m}}\pm\tfrac12Q\,\Pi_{-Z^{\otimes m}}$ (anticommutation), and $\Pi_{-Z^{\otimes m}}\mathrm{cat}_m=0$. So $\Pi_{+Z^{\otimes m}}\Pi_{\pm Q}\mathrm{cat}_m=\tfrac12\mathrm{cat}_m$. Checked. (In Theorem L this case even gives $c_m\le r-1$ directly, a contradiction, so optimal terms never have type-(1) stabilizers only.)

**Case (2).** $\Pi_{+Z^b}\mathrm{cat}_m=\mathrm{cat}_s\otimes\mathrm{cat}_{m-s}$ (even–even part of the block splitting), $\Pi_{-Z^b}\mathrm{cat}_m=-i\,\mathrm{cat}^o_s\otimes\mathrm{cat}^o_{m-s}$. Checked $\mathrm{cat}^o_k=S_1X_1\mathrm{cat}_k$: at odd $x$ with $x_1=1$, $X_1$ brings amplitude $i^{(\lvert x\rvert-1)/2}$ and $S_1$ multiplies by $i$; with $x_1=0$ amplitude $i^{(\lvert x\rvert+1)/2}$ directly. Then gluing gives $\mathrm{cat}_{m-2}$. Correct for $1\le s\le m-1$.

**Case (3).** Hermitian Paulis with $X$-part $\{1,2\}$ are $\pm P_A\otimes Z^{b_R}$, $P_A\in\{XX,XY,YX,YY\}$. On $v_A\otimes w^{(\eta)}_R$ ($Z^{b_R}$-eigenvalue $\eta$), $\Pi_{\sigma Q}$ acts as $\Pi_{\sigma\eta P_A}\otimes I$: the displayed formula is right.
- $XX$: $XX\Psi^+=\Psi^+$, $XX$ swaps $\ket{00},\ket{11}$. $YY\ket{01}=(i\ket1)(-i\ket0)=\ket{10}$, so $YY\Psi^+=\Psi^+$; $YY\ket{00}=-\ket{11}$: $YY=-\mathrm{swap}$ on the even sector. $\mathrm{cat}_2=\tfrac{1+i}2\Phi^++\tfrac{1-i}2\Phi^-$ (checked on $\ket{00},\ket{11}$). $\bra{00}$ kills $\Pi(\Psi^+)\propto\Psi^+$. For $P_A=XX$, $\sigma=+$: result $\tfrac{1+i}2\mathrm{cat}^{(+)}_R+\tfrac{1-i}2\mathrm{cat}^{(-)}_R=\tfrac{1+i}2(\Pi_+-i\Pi_-)\mathrm{cat}_R$, and $\Pi_+-i\Pi_-=\bar\omega\,e^{i\pi Z^{b_R}/4}$ (eigenvalues $\bar\omega\omega=1$, $\bar\omega^2=-i$): Clifford. Other signs/$YY$: swap the two coefficients, still nonzero, still Clifford.
- $XY$: $XY\ket{00}=\ket1(i\ket1)=i\ket{11}$, $XY\ket{11}=-i\ket{00}$, so $XY\,\mathrm{cat}_2=\ket{00}+i\ket{11}$: eigenvalue $+1$ (same for $YX$). Odd sector: $XY(\ket{01}+i\ket{10})=-(\ket{01}+i\ket{10})$, $XY(\ket{01}-i\ket{10})=+(\ket{01}-i\ket{10})$; $\Psi^+=\tfrac{1-i}2(\ket{01}+i\ket{10})+\tfrac{1+i}2(\ket{01}-i\ket{10})$ (checked). $\bra{01}$ kills the even sector and gives $\propto(\Pi_+\pm i\Pi_-)\mathrm{cat}^o_R$ with both coefficients nonzero. Clifford image of $\mathrm{cat}_{m-2}$. Checked.
- Edge cases $b_R\in\{0,1^{m-2}\}$ and $m=3$ ($\mathrm{cat}_R=\ket0$): fine.

**Theorem L.** Optimal $\mathrm{cat}_m=\sum_{k\le r}c_ks_k$; $s_1$ has $(Q,\sigma)$ of type (1)–(3) with $\sigma Qs_1=s_1$; $\Pi_{-\sigma Q}s_1=0$, other $\Pi_{-\sigma Q}s_k$ stabilizer or $0$; Lemma K for the sign $-\sigma$ gives $c_{m-2}\le r-1$. Every step checked; the lemma is proved for both signs, which is what is used. Monotonicity $c_{m-2}\le c_m$ (bra $\bra{00}$) used in case (1): fine. Data check $c_3\ge c_1+1=2$, $c_4\ge c_2+1=2$ ($\mathrm{cat}_2$ is stabilizer), $c_5,c_6\ge3$: consistent/tight.

**Consequences.** $c_9\ge c_7+1=7$, $c_{10}\ge c_8+1=7$ (input: the note's computer-assisted $c_7=6$; $c_8=6$). With route 09 (verifier A, correct): $\chi(T^{\otimes9})\ge8$, $\chi(T^{\otimes10})\ge8$. Gain-7 code states: $\chi\ge\min(c_9,\chi(T^{\otimes7}))\ge7>3^{7/4}\approx6.84$: closed. All correct.

**Adversarial attempts that failed.** (a) A stabilizer state all of whose non-identity elements have $X$-part of weight $\ge3$ even and $Z$-type part $\subseteq\{\pm Z^{\otimes m}\}$: impossible, since then $\pi(L_s)$ is a code of dimension $\ge m-1$ inside $E_m$, hence $=E_m$, containing weight-2 vectors. (b) Sign issues: Lemma K is sign-independent in all three cases (checked coefficient-by-coefficient above). (c) Could $\Pi_{-\sigma Q}\mathrm{cat}_m=0$? No: in every case its image under a stabilizer bra is a nonzero Clifford image of $\mathrm{cat}_{m-2}$.

**Verdict item 1: CORRECT** (98% conditional on $c_7=6$; the consequences inherit the computer-assisted $c_7=6$).

### 2026-09-19, entry 2: Route 23 Lemma P (conjugation lift)

**Identity 1.2.** For odd $m$ and odd $z$: $(X^{\otimes m}\overline{\mathrm{cat}_m})(z)=\overline{\mathrm{cat}_m(\bar z)}=i^{-(m-\lvert z\rvert)/2}$ ($m-\lvert z\rvert$ even), and $i^{(m+1)/2}i^{-(m-\lvert z\rvert)/2}=i^{(\lvert z\rvert+1)/2}=\mathrm{cat}^o_m(z)$. Since $\mathrm{cat}_{m+1}=\mathrm{cat}_m\ket0+\mathrm{cat}^o_m\ket1$, the lemma's identity holds. Also re-derived the "no relation for even $m$" remark: the ratio is $\propto i^{\lvert x_{\bar A}\rvert}(-1)^{b\cdot(x+a)}$ on odd $x$, and comparing $x=e_j$ ($j\in A$) with $x=e_k$ ($k\notin A$) gives $\pm1$ vs $\pm i$ unless $A=[m]$. Correct. (Cross-check with route 21's $J$: $D_m=-i\,\mathrm{cat}^o_m$, so $J\mathrm{cat}_m=i^{(1-m)/2}D_m$, consistent.)

**Lift.** $\tilde L$ is additive (indeed $\mathbb R$-linear), so it can be applied to a sum $\sum_kv_k$ with the coefficients absorbed. For a $\mu_4$-stabilizer vector $t$ (amplitudes $i^{\ell}(-1)^q$ on an affine support), $\bar t$ has amplitudes $i^{-\ell}(-1)^q=i^{\ell}(-1)^{\ell}(-1)^q$, and $(-1)^{\ell}$ is an affine character: $\bar t=\lambda Z^ct$, $\lambda\in\mu_4$. Then for $v=\rho\omega^at$,
$$\tilde Lv=\rho\omega^a\big[t\ket0+i^{(m+1)/2}\omega^{-2a}\lambda\,X^{\otimes m}Z^c\,t\ket1\big],$$
$\omega^{-2a}=i^{-a}$, so $\nu=i^{(m+1)/2-a}\lambda\in\mu_4$ (uses $m$ odd), and the bracket is $\mathrm{C}(X^{\otimes m}Z^c)\,(t\otimes(\ket0+\nu\ket1))$, a $\mu_4$-stabilizer vector. So $\chi_8(\mathrm{cat}_{m+1})\le\chi_8(\mathrm{cat}_m)$ and $c_{m+1}\le\chi_8(\mathrm{cat}_m)$. Checked.

**Side claims.** (i) $c\le c^8\le2c$: correct ($(a+bi)t=a\,t+b\,(it)$ with $a,b$ real). (ii) Gluing-submultiplicativity: amplitudes of the contraction lie in $\{0\}\cup\mu_4\cup(1+i)\mu_4\cup2\mu_4$, and a stabilizer vector has constant modulus on its support, so it is $\rho\zeta t$ with $\rho\in\{1,\sqrt2,2\}$: correct. (iii) Monotonicity under $\mu_4$-bras: a general $\mu_4$ bra gives $\mathbb Z[i]$-entries of constant modulus $2^{j/2}$ (Gauss sum), and elements of $\mathbb Z[i]$ of norm $2^j$ are $(1+i)^j\mu_4$: $\mu_8$-phased. Correct (the route only uses $\bra0$ anyway). (iv) P2: QPG coefficients $\tfrac{-1\pm i}2\cdot$, $2$ are $\tfrac{\sqrt2}2\omega^3,\tfrac{\sqrt2}2\omega^5,2$; re-checked the $\mathrm{cat}_6$ identity on $w=0,2,4,6$: $\alpha+\beta+2=1$, $\alpha-\beta=i$, $\alpha+\beta=-1$, $\alpha-\beta-2i=-i$. $\mathrm{cat}_3=\tfrac{1+i}2E_3+\tfrac{1-i}2K_3$ is $\mu_8$-phased. $c_7\le6$ via glued $\mu_8$ pieces. So $c^8_m=c_m$ for $m\le8$. (v) $T$ contrast: $T^{\otimes n}=\omega^nX^{\otimes n}\overline{T^{\otimes n}}$ (amplitude $\omega^n\bar\omega^{n-\lvert x\rvert}=\omega^{\lvert x\rvert}$), lift works for odd $n$ since $\omega^{n+1}\in\mu_4$; so $\chi_8(T^{\otimes3})\ge\chi(T^{\otimes4})=4>3$. Correct.

**Verdict item 2: CORRECT** (97%). Note that the useful direction for beating QPG ($\chi_8(\mathrm{cat}_9)\le8\Rightarrow c_{10}\le8$) is exactly what is proved; Conjecture P is correctly labelled as a conjecture.

### 2026-09-19, entry 3: Route 23 Theorems Y4 and M

**3.1 (aligned terms).** A termwise $S_B$-symmetric term is invariant up to a character of $S_B$; the sign isotypic part of $(\mathbb C^2)^{\otimes\lvert B\rvert}$ is $0$ for $\lvert B\rvert\ge3$, so it is genuinely invariant. Slices over the other qubits are Pauli-related symmetric stabilizer states on $B$; each lies in some $\mathrm{Rep}_P$ (route 14 / round 15; e.g. $(-1)^{\binom w2}=\tfrac{1-i}2i^w+\tfrac{1+i}2(-i)^w$ is in $\mathrm{Rep}_Y$). The witnesses $Z_1Z_2$ vs $X_1X_3$, $Z_1Z_2$ vs $Y_1Y_3$, $X_1X_3$ vs $Y_1Y_2$ each overlap in one qubit with different letters: anticommute. Every state of $\mathrm{Rep}_Z,\mathrm{Rep}_X,\mathrm{Rep}_Y$ (stabilizer ones: products and GHZ-type) is stabilized by all $Z_iZ_j$, $X_iX_j$, $Y_iY_j$ respectively. So Pauli-related slices lie in one code. Correct (and route 23's correction of route 10's witnesses is right: $X_2X_3$ and $Z_1Z_2$ commute).

**3.2.** $\sum_{\zeta\in\mu_4}\zeta^w=4[4\mid w]$, so on $w=0..4$ the relation $1+(-1)^w+i^w+(-i)^w=4\delta_0+4\delta_4$ holds; the four characters plus $\delta_0$ are independent (characters are $4$-periodic, $\delta_0(0)\ne\delta_0(4)$), so the relation is unique. $v\mapsto v(4)-v(0)$ kills all $4$-periodic profiles. I checked directly (not via "up to phases") that $F_Y=\bra{-i}^{\otimes4}-\bra{+i}^{\otimes4}$ kills $\delta_0,\delta_4$ (values $1,1$ resp. $1,1$), $1$ (both $(1\mp i)^4=-4$) and $(-1)^w$ (both $-4$). $F_X=\bra{-}^{\otimes4}-\bra{+}^{\otimes4}=F_ZH^{\otimes4}$ exactly. All three are GHZ-type stabilizer bras.

**Y4 evaluation.** $\sum_{x_B}\mathrm{cat}_4=1+6i-1=6i$, $\sum_{x_B}\mathrm{cat}^o_4=4i-4$, so $\bra{\pm}^{\otimes4}\mathrm{cat}_{m+4}\propto6i\,\mathrm{cat}_m\pm(4+4i)\mathrm{cat}^o_m$: matches. $Y$: I computed directly $\bra{+i}^{\otimes4}\mathrm{cat}_{m+4}\propto-6i\,\mathrm{cat}_m-(4+4i)\mathrm{cat}^o_m$ and $\bra{-i}^{\otimes4}\mathrm{cat}_{m+4}\propto-6i\,\mathrm{cat}_m+(4+4i)\mathrm{cat}^o_m$, so $F_Y\mathrm{cat}_{m+4}\propto\mathrm{cat}^o_m$. $F_Z\mathrm{cat}_{m+4}=-2\mathrm{cat}_m$. Each has rank $c_m$; counting gives $\sum_kn_B(w_k)\ge3c_m$, and aligned terms have $n_B\le1$. Correct.

**Theorem M.** $X$ = terms assigned to $B_1$, $Y=\mathrm{cat}-X$ is $S_{B_1}$-invariant (cat symmetric) and $S_{B_2}$-invariant (termwise), $\langle S_{B_1},S_{B_2}\rangle=S_{B_1\cup B_2}$ when $B_1\cap B_2\ne\emptyset$; transport $Y$'s terms by $\pi$ with $\pi B_0'=B_0$; all terms now symmetric on $B_0$. Correct. (Terms symmetric on both blocks are simply assigned to $B_1$.)

**Minor overstatement.** "Every Young subgroup with a part of size $\ge4$ gives exactly QPG's 9": Y4 gives $\ge9$ for $\mathrm{cat}_9,\mathrm{cat}_{10}$; the matching upper bound $9$ needs a QPG decomposition invariant under that particular Young subgroup (true for parts $\le5$ arranged compatibly with a $\mathrm{glue}(\mathrm{cat}_6,\cdot)$ splitting; for a part $\ge6$ the model is empty, round 15). Should read "gives $\ge9$".

**Verdict item 3: CORRECT WITH (cosmetic) FIX** (95%).

### 2026-09-19, entry 4: Route 21 Theorems J and E

**J1.** $X\overline{\ket T}=\bar\omega\ket0+\ket1=\bar\omega\ket T$. For odd $n$, odd $y$: $\overline{C_n(\bar y)}=i^{(w-n)/2}=i^{(1-n)/2}i^{(w-1)/2}$, so $JC_n=i^{(1-n)/2}D_n$; $J^2=1$ and antilinearity give $JD_n=i^{(1-n)/2}C_n$. Consistency: $J(C+\omega D)=i^{(1-n)/2}(D+\bar\omega C)$, and $i^{(1-n)/2}\bar\omega=\omega^{-n}$, $i^{(1-n)/2}=\bar\omega^{n-1}$, i.e. $\bar\omega^nT^{\otimes n}$. Checked. A cleaner view: $C_n=\tfrac12(T^{\otimes n}+(ZT)^{\otimes n})$, $\omega D_n=\tfrac12(T^{\otimes n}-(ZT)^{\otimes n})$, and one-qubit $XK_c$ multiplies $T$ by $\bar\omega$ and $ZT$ by $-\bar\omega$ (ratio $-1$), $SK_c$ fixes both, $G=XS^\dagger$ multiplies them by $\bar\omega,\omega^3$ (ratio $-1$). So "swap iff $\lvert Q\rvert$ odd" is correct.

**Theorem J.** Trivial once J1 holds; $\chi_J(T^{\otimes n})=\chi_J(\mathrm{cat}_n)$ uses route 09's rationality lemma (verifier A: correct). Correct.

**J2.** Letter map of $J$: $\bar Y=-Y$, $X(-Y)X=Y$, $XZX=-Z$: $X\mapsto X$, $Y\mapsto Y$, $Z\mapsto-Z$. With real signs $\sigma$, $JPs=\sigma Js$, so $Js$ has group $\{(-1)^{\#Z(h)}h\}$, which equals $\mathcal G$ iff no element has odd $Z$-count ($-I\notin\mathcal G$). $\#Z(a\vert b)\equiv\lvert b\rvert+a\cdot b$; the cross term of a product is the symplectic form, $0$ on isotropic groups: homomorphism. Correct.

**"Both rank-9 decompositions are termwise $J$-real."** I counted $Z$ letters in all 63 generators of the note's appendix table: every one has $0$, $2$ or $4$ (term 9: $\mathtt{IIZZIZZ}$ has 4; all others $\le2$). Confirmed. Also re-checked the explicit $n=3$ decomposition on all four weights and $Js_1=is_1$, $Js_2=-is_2$, $Js_3=s_3$.

**Theorem E.** Checked each step:
- Letter maps: $G$: $X\mapsto Y$ ($S^\dagger XS=-Y$, then $X(-Y)X=Y$), $Y\mapsto X$ ($S^\dagger YS=X$), $Z\mapsto-Z$; $SK_c$: $X\leftrightarrow Y$, $Z\mapsto Z$. Local (anti)unitary Cliffords fixing the $T$ ray are $\{1,G\}$ and $\{XK_c,SK_c\}$ mod phase ($GXK_c\propto SK_c$), so powers of $M\pi$ stay in the family.
- E1: $h$ vs $\psi(h)$ anticommute at exactly the positions of $R$ carrying $X/Y$; so $h$ commutes with $Z_R$; maximality gives $\pm Z_R\in\mathcal G$. E2 (unitary, $\lvert Q\rvert$ odd): $\pm Z_Q$ and its image $\mp Z_Q$ both in $\mathcal G$, contradiction. Correct.
- (a) No cycle length divisible by 4 means $\pi^{L'}$ has order $\le2$; odd powers of a swap are swaps. Correct (includes $\pi^{L'}=\mathrm{id}$, handled as $\pi Q=Q$).
- (b)/(c) $g^2\propto G_{Q\triangle\pi Q}$: checked per qubit ($XX=1$, $S\bar S=1$, $X\bar S=G$, $S\bar X\propto G$). $\pi Q=Q$: $\lvert F\rvert$ odd; 2-cycles contribute $2[h_a,\phi h_b]$ (uses $\phi$ commutation-preserving and $\phi^2=\mathrm{id}$ on letters): even. Unitary case contradiction ($G_F$ flips $Z_F$), antiunitary case gives the split by $Z_F$, $F\subseteq\bar Q\subsetneq[n]$.
- (d) Split: $W=(W\cap V_+)\oplus(W\cap V_-)$ with each part spanned by its terms, $\Pi_\pm T^{\otimes n}=C_m\otimes T^{\otimes(n-m)}$, $\omega D_m\otimes T^{\otimes(n-m)}$. Gluing a cat qubit to a $T$ qubit: $a\equiv\lvert y\rvert$, amplitude $i^{(\lvert y\rvert+a)/2}\omega^a(-i)^a=\omega^{\lvert y\rvert}$ in both parities: gives $T^{\otimes(n-2)}$. $m=n$ only for a fixed-point-free involution with $\lvert Q\rvert=n/2$ odd, giving $2c_n$. So $r\ge\min(2c_n,2\chi(T^{\otimes(n-2)}))$. Correct.
- 8-cycle closure: $e_q=\lvert R\cap\mathrm{orb}_{\pi^2}(q)\rvert\equiv\lvert Q\rvert$ on both $\pi^2$-orbits; $g^8\propto G^{\otimes8}$; E1 with $R=[8]$ gives the $Z^{\otimes8}$ split. Correct.

Scope caveats (not errors): Theorem E covers only termwise invariance under a single local-Clifford-times-permutation swap $g$ with no 4-cycles (the displayed first version "$r\ge2\chi(T^{\otimes(n-2)})$" is wrong for $n\equiv2\pmod4$ and was corrected by the author to the $\min$); the $(4,1^4)$, $(4,2,1^2)$ classes and non-local symmetries are open; $n=8$ numbers use the computer values $c_8=\chi(T^{\otimes6})=6$.

**Verdict item 4: Theorem J CORRECT** (98%); **Theorem E CORRECT** in its corrected $\min$ form (95%).

## Verdict

| item | verdict | confidence |
|---|---|---|
| Route 23 Theorem L, $c_m\ge c_{m-2}+1$; $c_9,c_{10}\ge7$; $\chi(T^{\otimes9}),\chi(T^{\otimes10})\ge8$ | CORRECT (consequences conditional on computer-assisted $c_7=6$) | 98% |
| Route 23 Lemma P, identity and $c_{m+1}\le\chi_8(\mathrm{cat}_m)$ | CORRECT | 97% |
| Route 23 Y4 / M | CORRECT WITH cosmetic FIX ("exactly 9" should be "$\ge9$" for Young models) | 95% |
| Route 21 Theorem J (+ J2, $J$-reality of both rank-9 decompositions) | CORRECT | 98% |
| Route 21 Theorem E, $\min(2c_n,2\chi(T^{\otimes(n-2)}))$ | CORRECT (corrected form; scope: single local swap, no 4-cycles) | 95% |

No counterexample found. The one redundancy: in Theorem L the "no term has $-Z^{\otimes m}$" step is unnecessary, since Lemma V's trichotomy (1)/(2)/(3) already holds for every stabilizer state.
