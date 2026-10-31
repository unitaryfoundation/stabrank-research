# Referee R01 (round 37)

Date 2026-10-31. Cards S3843, S3849, S3850, S3851, S3852, S3853, S3856. Each verdict was reached from the sealed Statement and the proof pointer, before any History or earlier referee file was read. No such file was opened.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3843 | Correct | yes | Closed form equals the recursion; both size hypotheses of S3842 hold for $d>d^{\mathrm{par}}_{\mathrm{cut}}(m)$; the partner has dimension $\ge d^{\mathrm{par}}_{\mathrm{cut}}(m+1)+2$. |
| S3849 | Correct | yes | Tier step at gap $\ge2$ and bottom gap $\ge3$ gives anti-alignment on every pair; then $B$ alone has exact valuation $-e_{2m+1}<-e_{\mathrm{sh}}$, contradicting S2240(1). |
| S3850 | Minor | yes | Inequality is the union form of note section 3 with $T_*=a_N+17$; it is not a corollary of sealed S3846 and needs S4170(3), which `uses` omits. Repair is the `uses` line. |
| S3851 | Minor | yes | Off $U\cup X$ the pointwise formula gives $G=\mathbf 1_{\Lambda_k}$, so $\binom nk\le|L|D_k(T_*)+h_X(k)$. The formula needs S2940(3), which `uses` omits. Rate follows from $T_*=O(\log n)$. |
| S3852 | Correct | yes | S3840(3) at $\mu_0=3$, $\bar e=2$, $T_*=a_N+17$; S4080(5) fixes one coordinate of $W_T$, so $|\mathcal F|\le2\binom{|H_{\mathrm{deep}}|}3$. Rate arithmetic checked. |
| S3853 | Correct | yes | Case check for $m_0\le4$ covers every point off $Y\cup E$; each triple costs at most $2D_7(d_3^*)$; S4170(3) closes. Rate holds under the hypotheses on $d_3^*$ and $|\mathcal J|$. |
| S3856 | Minor | yes | Identities are additivity; Kraft line is the support bound on $g_{T''\setminus T'}$ against S3855 at $T''$. The support bound is sealed in no `uses` card; it needs S2303, S2620, S2781. |

## 2. Clauses that stand

Every card is Correct or Minor with "yes": all clauses stand.

## 3. `uses` corrections

- S3843: none.
- S3849: S0001 listed, not invoked (the setting comes through S2240, S2952).
- S3850: add S4170 (clause 3, the exceptional-set closure), S2940 (clause 3, the pointwise formula), S3844 ($A_{T_0}\subseteq A_S$).
- S3851: add S2940 (clause 3, the pointwise formula).
- S3852: none.
- S3853: none.
- S3856: add S2303 (clause 2), S2620 (clause 3), S2781 (clause 3, with the complex repair). S0001 listed, not invoked.

All added cards are already reachable through S3846 or S3855, so the effective status does not change.

## 4. Notes

**S3843.** $\sum_{j=m}^{\mu_0}2(j-1)=\mu_0(\mu_0-1)-(m-1)(m-2)=(\mu_0-m+1)(\mu_0+m-2)$; at $\mu_0=m=2$ both forms give $T_*+\lceil\log_2M\rceil+4$. With $D:=d^{\mathrm{par}}_{\mathrm{cut}}$: $D(m+1)\ge T_*$ gives size hypothesis 1, using $\lceil\log_2(4|L|)\rceil\le\lceil\log_2M\rceil+2$ (and the S3842 reading at $L=\emptyset$). Size hypothesis 2: for $d\le d_0$ use monotonicity and $d-2(m-1)\ge T_*$; for $d>d_0$ use $D_k(d+1)\le2D_k(d)$ and $d_0\ge T_*+2(m-1)$. $|H\setminus T|\le M$ in the codimension bound. The operative proof is note section 2; route Theorem 4.3(2) still carries the old closed form.

**S3849.** All paired depths are $\ge e_{\mathrm{sh}}+4$, so $\equiv_{\mathrm{sh}}$ is defined on them. For $j<m$ the lower pairs lie in $\varpi^{\delta_j+1}R\subseteq\varpi^3R$, the terms of $B$ in $\varpi^5R$, the right side in $\varpi^4R$. For $j=m$ the terms of $B$ lie in $\varpi^3R$. So $\tau_{2j}=-\tau_{2j-1}$ for all $j$ by S2342(1). Hand check at $m=1$, $e=(4,4,1)$, $e_{\mathrm{sh}}=0$: $\tau_2=\tau_1$ gives valuation $-2$, $\tau_2=\pm i\tau_1$ gives $-3$, $\tau_2=-\tau_1$ leaves $c_3\tau_3$ of valuation $-1$: all outside $R$. R09's example has gap 2, so it is outside the hypotheses; it does balance, since $2\varpi^{-3}=-i\varpi^{-1}$.

**S3850.** $\lceil\frac52\cdot7\rceil=18$ gives $T_*=a_N+17$; (R) holds at $\mu_0=4$, $\bar e=4$. I rechecked the pointwise formula from the recursion for $\widehat c$ and the supports of $\tilde h$ (S2940(3); at $|S|=\mu_0$ only $S=T_0$ reaches $x$, and $x\in F_*$). With $E'=U_{\le T_*}\cup\bigcup\mathcal P_2\cup X$, every $x\notin E'$ has $G(x)=\mathbf 1_{\Lambda_5}(x)$. S4170(3) with $a=a_N$ and S3840(1)-(2) give $\binom n5\le h_{E'}(5)$. Sealed S3846 with $E:=X$ is too weak: it would charge $|\mathcal P_3|$ and $|\mathcal J_m|$ a second time. Then $|L|\le M$, $|\mathcal P_2|\le\binom M2$, $D_5(T_*)\le D_5(d_2^*)$, and $M+\binom M2\le M^2$ gives the rate.

**S3851.** For $x\notin U_{\le T_*}\cup X$: $m_0\le\mu_0$; $m_0\le2$ is S3840(2); high fibres are S3840(2); zero-residual low fibres are the pointwise formula; other low fibres lie in $X$. $L=\emptyset$ contradicts the hypothesis, so that case is vacuous. $T_*=a_N-1+\lceil\frac k2(\bar e+3)\rceil=O_{k,\bar e}(\log n)$ gives the rate.

**S3852.** $\lceil\frac72\cdot5\rceil=18$ gives $T_*=a_N+17$; (R) holds at $\mu_0=3$, $\bar e=2$. $\omega_{12}^2=(\bar\kappa_1\kappa_2)^2(-1)^{\lambda_1+\lambda_2}$, so S4080(5) makes $\lambda_{l_1}-\lambda_{l_2}$ constant mod 2 on $\Omega_T^\circ$, and at most 2 elements of $W_T\cong\mathbb F_2^2$ are active. $M+2\binom M3\le2M^3$ gives the rate.

**S3853.** $\lceil\frac72\cdot7\rceil=25$ gives $T_*=a_N+24$. $m_0=3$ low: $x\in A_{T_0}$ if $\dim A_{T_0}\le d_3^*$, otherwise $x$ is in one of the at most two low hulls of $T_0$. $m_0=4$, in $\mathcal L_4$: some triple has $\dim A_S\le d_3^*$, or $x\in\bigcup\mathcal J$. $\mathcal J$ here tests triples only, not pairs, and the case check needs no more. S4170(3) applies to $Y\cup E$ with the S3840 web. $T_*\le d_3^*\le C\log_2n$ gives the rate.

**S3856.** $g$ is additive on $E_{T''}\subseteq E_{T'}\subseteq A_{T'}$. Support bound $|\mathrm{supp}_F(g_S)|\ge2^{\dim F-b^*(S,F)}$ with $S=T''\setminus T'$, $F=E_{T''}$: $|S|=1$ nowhere zero. $|S|=2$: the zero locus lies in a hyperplane if $\lambda$ varies, otherwise it is a level of a degree $\le2$ polynomial whose complement is non-empty, so has density $\ge\frac14$. $|S|\ge3$: S2620(3) with $\mathcal S=\mathbb C\setminus\{0\}$, and S2303(2) with $s=\rho_S(F)$ on a basis of phases (each $\tau_l|_F$ is a constant times a $\mathbb Z_4$-quadratic phase). The upper bound is S3855 at $T''$, with $|E_{T''}\cap U_{\le T_*}|\le|L|2^{\min(d_{T''},T_*)}$. Last clause: $c_{l''}\tau_{l''}$ is nowhere zero against S3855's $g_{T''}^H=0$ on the pure cell. $d_{T''}$ is not defined in the card; it reads as $\dim E_{T''}$ by S3855. Test on $n=2$, $k=1$, coefficients $1,-1,\frac12,-\frac12$, $T=\{1\}$, $x_0=10$, $T'=\{1,2\}$, $T''=\{1,2,3\}$: $1\ge1$, and the pure cell is empty.

## 5. Flags outside the batch

- Note `attacks/round35-repair/W2-D-note.md` sections 1, 3 cite refuted S0052 and section 5 cites refuted S2401; the citations should read S4170 and S4080(5). The Descriptions of S3852, S3853 also cite S2401. The mathematics is unaffected.
- `attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md` Theorem 4.3(2), a `proofs` pointer of S3843, keeps the false closed form and saving; only note section 2 is correct.
- S3843 is about the in-layer hull of S3842 with $T\subseteq H$, not the full-cell hull $F_*(T,a)$ of S2940 with $T\subseteq H_{\mathrm{deep}}$. A user reading it for the latter would need a separate check.
