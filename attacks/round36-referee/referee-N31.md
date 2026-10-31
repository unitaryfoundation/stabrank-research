# Referee N31 (round 36, new cards)

Date 2026-10-30. Batch: S3791, S3828, S3829, S3844, S3854, S3861, S3871, S3881. Verdict: no card fails. Six are Correct, two are Minor, and all eight hold as sealed.

Independence: no referee file was opened, including the R-files the proofs cite. The Read tool shows a card whole, so each card's Description and History lines were in view; those of the batch cards carry no referee verdict on the card. Every step below was re-derived by hand. No script was run.

## 1. Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3791 | Correct | yes | Clauses 1-2 follow from $2^{n-1}\mid\det$, Hadamard and Smith valuations. Clause 3 rechecked: forest with two components, $k=\lvert\delta\rvert$, and $\lvert\delta\rvert=2$ would leave a one-sided component. |
| S3828 | Correct | yes | Pair count $3N_3\le\sigma(\binom Q2-N_2)$ valid. Final polynomial identity recomputed: $48(\dots)=y^2+7y+12s_0=(y+3)(y+4)+12(s_0-1)\ge0$. |
| S3829 | Correct | yes | Double count, S2722(2),(3) on each $A_T$, and S2725(2) for the "Moreover". Summands are non-negative, so the restriction to $A_T\cap Y\ne\emptyset$ holds. |
| S3844 | Correct | yes | Containments are set theory; $F_*(T,a)\subseteq A_{T,a}\subseteq A_T\subseteq A_S$. $h_{A_S}(k)=\dim\mathrm{RM}(k,\dim A_S)=D_k(\dim A_S)$ with the S0041 formula. |
| S3854 | Minor | yes | Every step checks, including the $\lvert T\rvert=2$ repair for complex $c_l$. Sealed text does not define $r_{\lambda,\mathrm{rel}}(S,F)$; read it as S2620's quantity on $A=F$, any basis choice. |
| S3861 | Correct | yes | $\Omega_T^\circ\subseteq\Lambda_k$ gives $\lvert\Omega_T^\circ\rvert=h_{\Omega_T^\circ}(k)\le h_{F_*(T)}(k)$. S2620 on $F_*(T)$ gives the degree; S2621(1) gives the support split. |
| S3871 | Correct | yes | $\tau_{l_2}=\zeta\tau_{l_1}$ on the atom. With $s=u_1+\zeta_{12}u_2$, $v(s)\ge3$, the valuations of $\pm i-1$ and $-2$ give all three claims. |
| S3881 | Minor | yes | Lemma 1.1, all four expansions and the $k\ge3$ boundary check. "S2880 on $F$" is not the sealed theorem but a rerun; I reran it from the congruence off $U_{\le T_*}(F)$. |

## 2. Clauses that stand

Every card is Correct or Minor, so every clause stands. Nothing to list.

## 3. uses corrections

No card invoked but unlisted that matters logically. Listed but not invoked:

- S3791: S3788. Only the Cramer and Hadamard two-liner from S3788's proof is used, and the note reproves it; nothing in S3788's Statement is invoked.
- S3828: S2700. It supplies only the name $P_b(A)$; the count is done directly from $N_2^{\mathrm{odd}}$.
- S3829: S2567. Only a one-line double count, done directly. Not an error to keep it.
- S3854: S2782 never invoked ($b^*$ is restated in the card). S2781 is cited only to say it does not apply; the note's $\lvert S\rvert=2$ argument is self-contained.
- S3861: S4090 not needed. The chain $\lvert\Omega_T^\circ\rvert=h_{\Omega_T^\circ}(k)\le D_k(d_*)$ never uses the pivot bound, and the Description's mention of it is redundant.
- S3844, S3871, S3881: none.

Definitions used and not listed, no logical dependence: S3829 uses $\mathrm{Ov}_\mu$ in the sense fixed in S3870, $\lvert T_{\mathrm{deep}}(x)\rvert\ge\mu$.

## 4. Notes

**S3791.** Clause 1: $16\mid m_l$ and $\lvert m_l\rvert\le5^{5/2}<64$ give $\lvert m_l\rvert\le48$; $m$ is a non-zero kernel vector, $m/16$ is integral, $w_0$ is primitive. Clause 2: gcd of 2-minors even gives $v_2(d_i)\ge1$ for $i\ge2$, so valuations are $(0,1,1,1,1)$ or $(0,1,1,1,2)$. For $k=2$, $4D^{-1}\equiv\mathrm{diag}(0,0,0,0,1)$, and $\mathbf 1^TA^{-1}=e_0^T$ gives $(\mathbf 1\cdot p)q^T\equiv0$, $q\ne0$. Clause 3: rows are $\pm\mathbf 1$ or $\pm(\mathbf 1-2e_i-2e_j)$. With $C_1\ni c$, $l\notin C_1$, the cofactor vector of the four edge rows off column $l$ is $\pm\mathbf 1_{C_1}$ after negating $J$ (TU, primitive), so $\lvert\det E_l\rvert=\lvert\delta\rvert$. The note's "tree meets both sides or is a single vertex" must be applied to both components: $(3,1)$ would leave two vertices of $J$ with no edge. It does cover this.

**S3828.** Checked: a counted pair has column sum $b$, a pair inside a rainbow triple has column sum $b+Me_k\ne b$, and the third class is determined. $N_2\le\frac\sigma2Q$ is S2721(3). Case $s_0\le\sigma/3$: $\frac13\le\frac38$. Case $s_0>\sigma/3$: $-\sigma Q/6\le-Q/6$ uses $\sigma\ge1$. Expansion: $9(Q+s_0)(Q+s_0-1)-24s_0Q-8Q(Q-2)=(Q-3s_0)^2+7Q-9s_0$, which is the note's form with $y=Q-3s_0$. Small cases tried by hand: $n=3,s_0=1$ gives $1\le\frac98$; $n=5,s_0=3$ gives $3\le\frac{15}4$.

**S3829.** For $T\in\mathcal N_t^{(0)}$, $0\in A_T$; for $T\in\mathcal N_t\setminus\mathcal N_t^{(0)}$, $0\notin A_T$, by S2560(2). Then S2722(2) and (3) bound $\lvert A_T\cap\Lambda_k\rvert$ by the head plus either term of $R_k$, so plus the minimum. Both terms of $R_k$ are $\ge0$ since $\dim A_T\ge s_0(A_T)$. "Moreover": $\sum_{T\in\mathcal T_t^{(1)}}s_1(A_T)$ counts pairs $(T,i)$ with $T\subseteq T_{\mathrm{deep}}(e_i)$ and $T\not\subseteq T^{(0)}_{\mathrm{deep}}(e_i)$, which is S2725(2) with $\deg_{\mathcal F}(e_i)=\lvert T_{\mathrm{deep}}(e_i)\rvert$ by S2724(3).

**S3844.** $C_T^{\mathrm{deep}}\subseteq A_T$ by the definition in route 33 section 1. $A_{T,a}$ is a flat, so the hull stays inside it. A $T$ with $A_T=\emptyset$ contributes nothing. Capacity is monotonicity of $h$ plus surjectivity of restriction onto $\mathrm{RM}(k,d)$; for $d<k$ both sides are $2^d$.

**S3854.** The symbol: with $I(S)$, $l_0$ any choice in S2620 on $A=F$, the bound holds for each choice, so the sealed inequality holds however the symbol is read. Support: off $x_0$, $U_{\le T_*}$ and the Ref flats, S2960(3) puts $y$ in $C_T^H\setminus U_{\le T_*}$, S2761(2) gives $\lvert y\rvert>k$, S2621(1) gives $g=0$. Lower bound. $\lvert T\rvert=1$: $c_l\ne0$. $\lvert T\rvert=2$: zero locus is one level of $\kappa i^\lambda(-1)^q$; if $\lambda$ varies the complement has density $\ge\frac12$, and if not, it is a non-zero quadratic, density $\ge\frac14$. $\lvert T\rvert\ge3$: S2620(3) on $E_0$, and S2303(2) with $s=\rho$. Edge $d_0=0$: left side is $0$, right side $\le0$.

**S3861.** Route 35 Theorem 1.1(1)(a),(b),(2) proves it; the card's own proof is a shorter route to the first chain. Upper bound: a support point off $U_{\le T_*}\cup U_T^H$ lies in $C_T^H\setminus U_{\le T_*}$, where $P=\mathbf 1_{\Lambda_k}$, so it lies in $\Omega_T^\circ$. The in-layer $\Omega_T^\circ$ of S3760 is what makes $h=\lvert\cdot\rvert$ valid; do not read it as the full cell of S3870.

**S3871.** $v(\zeta\bar\zeta_{12}-1)=1$ for $\zeta=\pm i\zeta_{12}$ and $2$ for $\zeta=-\zeta_{12}$; since $v(s)\ge3$ these are exact. $e_{\mathrm{diff}}=e_1-v(s)\le e_1-3$, with $-\infty$ allowed. S3870 fixes $\zeta_{12}$ mod $\varpi^3$, which the route needs and which S3870 shows exists uniquely.

**S3881.** Rerun of S2880 on $F$. Off $U_{\le T_*}(F)$ every active piece has $\dim(A_l\cap F)>T_*$, so it is shallow, full or proper; hence the proper sum lies in $\varpi^{-e_{\mathrm{sh}}}R$. Edges of the graph are read off cells in $F$ for the web $F_{\mathrm{prop}}^{\mathrm{deep}}(F)$. On an edge, $\varpi^3$-normalization forces $\tau_1+\tau_2=0$, so $c_1-c_2\in\varpi^{-(e_{\mathrm{sh}}+2)}R$. Discrepancy vanishes on proper multiplicity $\le2$ (multiplicity 1 is impossible by valuation). Lemma 1.1: $a\le a_N$, inner sum valuation $\ge2d'/k-2$ by Lemma 4.1 of round 24 route 04, integers finish it. Kind (A): $-(e+2)+(e+5)-2=1$. Kind (B), $a=3$: $1-2/k>0$ iff $k\ge3$. $\rho=3$ Smith: $a_1+a_2\ge1$, $a_1+a_2+a_3\le4$ as $27<32$. $\rho=3$, $d\ge T_*+3$: on same-flat triples S0183's list gives only (T1) or (T2) exchanges, so rays have codimension $\le1$, within the $\le2$ claimed.

## 5. Flags outside the batch

- S0183: the codimension of the exchanged rays, which S3881(ii) needs, is in the Description's precise list, not the sealed Statement. Users who need supports should cite that list.
- S0052: already flagged on the card. S3881 relies only on Lemma 4.1 of `attacks/round24-k5/04-slack.md` and reruns the closure itself, so it does not rest on the sealed threshold.
- S2781(3) is sealed for $\mathbb Q(i)$ while S3854, and any other complex-coefficient user, needs it over $\mathbb C$. The repair in `attacks/round35-repair/W2-D-note.md` section 6 is general; a card would be cleaner.
- S3797: "the discrepancy locus of S2880(3) for the web on $F$" leaves implicit that $\widetilde G$ on $F$ includes the full sector. The formula of S2880(2) with the proper active set is the safe reading.
- S2560 assumes $d\ge1$. S3828 covers $d=0$; the definitions and the proof extend verbatim.
- `attacks/round35-repair/W2-A-note.md` section 8 labels parts (a), (b), (c); the card has 1, 2, 3. Cosmetic.
