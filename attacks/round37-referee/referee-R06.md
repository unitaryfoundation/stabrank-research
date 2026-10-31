# Round 37 referee, batch R06

Cards: S3820, S3821, S3822, S3831, S3834. Proof pointer for all five: `attacks/round35-repair/W2-C-note.md`. Each verdict was reached before reading the card's History. No referee file was opened, and no private directory.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3820 | Correct | yes | Multiply the S2240(1) congruence by $\varpi^e\bar\tau_{l_1}$; the valuations $\ge3$, $2$, $1,1$ of $u_1+u_2\zeta$ on $\mu_4$ decide each gap. Hierarchy is S4080(1). |
| S3821 | Correct | yes | S2240(2) covers $Q\setminus U_{\le T_*}$ by the $A_{l'}$; union bound with $\lvert Q\cap U_{\le T_*}\rvert\le\lvert L\rvert2^{T_*}$. No phase structure used. |
| S3822 | Minor | yes | Proof holds for Clifford phases, the setting of S2242 and route 29; S2240's sealed text says only $\tau_l(x)\in\mu_4$, and the bound fails for arbitrary $\mu_4$ phases (note). |
| S3831 | Correct | yes | S2880(3) at $e_{\mathrm{sh}}=0$ with cover $E$, subadditivity of $h$, $h_Y(k)\le\lvert Y\rvert$, S3829 at $\mu=t=3$. Threshold and $D_k$ match S2880 and S0041. |
| S3834 | Correct | yes | S2705(1) with $E_{\mathrm{hi}}=E$, re-derived from S4060 at $e=2$ and $T=a_N+7$; brackets equal $\lvert A_T\cap\Lambda_3\rvert$ by S2700; subadditivity pays $E_{\mathrm{off}}$. |

## 2. Clauses that stand

Every card is Correct or Minor, so every clause stands. Nothing to list.

## 3. `uses` corrections

- S3820: none. The sealed text cites refuted S2401(1); `uses` rightly has S4080, whose clause 1 carries it.
- S3821: none.
- S3822: add S0041 (Clifford phases). The first line of the proof needs the form of $\bar\tau_{l_1}\tau_{l_2}$, and S2240, the only setting card with sealed hypotheses on $\tau_l$, does not give it.
- S3831: S3100 is cited in the note and the Description but not listed. Not needed: $D_k(T)\le(T+1)^k$ and $T_*=O_k(\log n)$ are elementary. Leave it out.
- S3834: none. $v_\varpi(c_l)$ at a rank-attaining decomposition needs S4170(2), and $D_3$ needs S0041; both are reached through S2705 and S4060.

## 4. Notes

**S3820.** Checked: $\mu_4\to(R/\varpi^3)^\times$ is a bijection, so $\zeta_0$ exists and is unique. $u_1-u_2\zeta_0=(u_1+u_2\zeta_0)-2u_2\zeta_0$ has valuation exactly $2$; $u_1\pm iu_2\zeta_0$ differs from $u_1+u_2\zeta_0$ by $u_2\zeta_0(\pm i-1)$, valuation exactly $1$. The sum $u_1+u_2\zeta_{12}+\varpi^\Delta u_3\zeta_{13}$ lies in $\varpi^3R$ since $e\ge e_{\mathrm{sh}}+3$. So $v(u_1+u_2\zeta_{12})$ equals $\Delta$ for $\Delta\le2$ and is $\ge3$ for $\Delta\ge3$. Hierarchy: units reduce to $1$ mod $\varpi$, so the number of leaders is even, and it is at most $3$. Hand test at $e=3$, $e_3=2$, $e_{\mathrm{sh}}=0$, $u_r=1$: $\tau_1=1,\tau_2=i,\tau_3=\pm1$ pass, and $\tau_2=\pm1$ fail. No phase structure is used.

**S3821.** Checked: S2240(2) needs only S2240(1) and a deep coefficient. Edge cases: $H_{\mathrm{deep}}=\{l\}$ gives $Q\subseteq U_{\le T_*}$, which is the inequality with an empty sum; a piece with $A_{l'}\supseteq Q$ contributes $1$. $T_*\ge2k$ and layer terms are indeed not needed.

**S3822.** Each step checks for Clifford phases. Ratio: $\bar\tau_{l_1}\tau_{l_2}=i^{\lambda}(-1)^q$ with $\lambda$ the sum mod $2$ of the two forms and $q$ of degree $\le2$. The sign from the integer difference $\lambda_2-\lambda_1=-1$ is $(-1)^{\lambda_1(1+\lambda_2)}$, quadratic. That is the one-line repair. Density of $B$: as in the note, with Reed-Muller distance at $\dim Q\ge2$ and direct at $\dim Q\le1$. Cover: S2242(3), and a point of $\mathrm{Ov}_3$ in $A_{l_1}\cap A_{l_2}$ lies in a third deep flat.

The Clifford hypothesis is really used. Arbitrary $\mu_4$ phases fail: $n=12$, $k=2$, $T_*=2$, $e_{\mathrm{sh}}=0$; low pieces $\mathbf 1_{\{y\}}$ for $y\in\Lambda_2$ and $-2\varpi^{-3}\mathbf 1_{\{0\}}$; high pieces on $\mathbb F_2^{12}$ with $c_{l_1}=\varpi^{-3}$, $\tau_{l_1}\equiv1$, $c_{l_2}=-\varpi^{-3}$, $\tau_{l_2}\equiv1$ except $\tau_{l_2}(0)=-1$. Then $\zeta_{12}=1$, $Q=\mathbb F_2^{12}$ has ratio $-1$ at $0$, the sum is empty, and the right side is $\frac14-\frac{67}{1024}>0$. This $\tau_{l_2}$ has degree $12$, so it is no stabilizer piece and is not a counterexample to the card: S2242(3) names $\lambda_l,q_l$, and route 29 line 104 fixes $\tau_l=i^{2q_l+\lambda_l}$. The Description's chain $\frac14-\frac{84+64}{512}=-\frac5{128}$ and sum $\frac12$ recheck.

**S3831.** Checked: $T_*\ge k$; $T_*$ is the threshold of S2880(3) at $e_{\mathrm{sh}}=0$. $\Delta_3(H_{\mathrm{deep}})\subseteq E$, so $E$ is a legal cover. S2880(3) is Hilbert in $h$: the step is S4170(3) with $E\mapsto U_{\le T_*}\cup\Delta_3$, $e=2$, strict $\dim>T_*$, which holds at $k=2$ as well. $D_k$ is S0041's. Normalization touches only $\tau_l$ and $c_l$, not flats or depths. Route Theorem 1.1 normalizes only $H_{\mathrm{deep}}$, so zero coefficients in $L$ are harmless, although sealed S2880 writes the form for all $l$. $Y\subseteq\mathrm{Ov}_3(H_{\mathrm{deep}})\cap\Lambda_k$, $k\ge2$ and $\mu=t=3$ meet S3829. $\Omega$: $\binom nk\ge(n/k)^k$, $D_k(T_*)\le(T_*+1)^k$. Degenerate $n=k$: $H=\emptyset$, fine.

**S3834.** Re-derived S2705(1) rather than citing it: $c_l\in\mathbb Q(i)$ at a rank-attaining decomposition (S4170(2)); S2343 gives $G$ on all of $H$ with coefficients in $\varpi^{-2}R$ and dimensions $>T_*$, equal to $\mathbf 1_{\Lambda_3}$ off $U_{\le T_*}\cup\mathrm{Ov}_3$; take $\mathcal F$ the flats of $L$ and $\mathcal F_{\mathrm{lo}}^{\max}(T_3)$, and the exception set $E$. A point off $\bigcup\mathcal F\cup E$ is not in $\mathrm{Ov}_3$. S4060's $T=a_N-1+\lceil15/2\rceil=T_*$. $a_2=a_N$ agrees with round 31 route 41 lines 33 and 102. $D_3$ is $\binom T{\le3}$: the sealed $\log^3n$ needs that reading, and route 21 line 216 has $h_F(3)=D_3(\dim F)$. Brackets checked against S2700 in both regimes, including $\lvert\mathcal F_{3,3}\rvert=\lvert\mathcal F^{\mathrm{pair}}\rvert+N_3^{\mathrm{odd}}$. $A_T=\emptyset$ falls in neither sum and costs $0$.

## 5. Flags outside the batch

- S2240, S2400: sealed text has $\tau_l(x)\in\mu_4$ with no Clifford form and no $c_l\in\mathbb Q(i)$; route 29 line 104 assumes both, and subflat density claims need the first.
- S2242(3): $\lambda_l,q_l$ are undefined in the card.
- S2705: $a_2$, $D_3$, $h$ undefined in the sealed text. S2346 seals a different $D_k$ (slice formula), so the symbol is overloaded.
- S2880: sealed normal form is for all $l$ and excludes $c_l=0$; route Theorem 1.1 assumes it on $H_{\mathrm{deep}}$ only.
- S3820: now contained in S4080 clauses 2, 3, 4(a), which also drop $e\ge e_{\mathrm{sh}}+3$; its sealed text still cites refuted S2401(1).
