# Referee N01, round 36

Batch: S2400, S2401, S2402, S2403, S2404, S2405.
Proof file: `attacks/round31-argon/06-outside-layer-3cell-protrusion.md`.

## 1. Verdicts

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2400 | Correct | yes | Every clause follows from S2240(1) and $R/\varpi R\cong\mathbb F_2$; Kraft and the codimension bound re-derived by hand. |
| S2401 | Wrong | no | Clause 4(b) fails: an explicit deep 3-cell has density $1$, not $\le1/4$. The proof's independence hypothesis was dropped, and its sign-lock has $s$ swapped. Clauses 1 to 4(a) stand. |
| S2402 | Wrong | no | Clause 3 range $e_3\in\{0,1,2\}$ fails: explicit example with $e_3=-1$, $e_1=1$. The proof calls this case "impossible" without reason. The caps $e_3\le2$, $e_1\le4$ stand. |
| S2403 | Minor | yes | All displays proved. "Codimension-1 hyperplane" needs $\lambda_{l_1}+\lambda_{l_2}$ non-constant on $A_{l_1}\cap A_{l_2}$; otherwise $H_{12}^{\mathrm{odd}}$ is empty or everything, and the containment still holds. |
| S2404 | Minor | yes | All clauses proved. $\lambda_{l_j}$ and the Clifford form of $\tau_l$ are not in the sealed setting of S2400; import them from route section 1.1, with $\tilde\lambda_{l_j}=\lambda_{l_j}+$const. |
| S2405 | Gap | unknown | Web identities proved. $a_N$ is undefined in the card; the proof's $M$-based value is below S0052's threshold $\log_2\binom nk$. Clause 3's "so" needs a Hilbert bound that S2149 does not give. |

## 2. Clauses that stand

**S2401.** Everything except the second bullet of clause 4.
- Clause 1 ($e_1=e_2>e_3$).
- Clause 2 (Regime A).
- Clause 3, both bullets (Regime B). The single-atom conclusion in fact holds already at $e_3=e_{\mathrm{sh}}+1$, since then $e_1-e_{\mathrm{sh}}\ge3$.
- Clause 4, first bullet ($v_\varpi(u_1+u_2\omega_{12})=1$, confinement to $H_{12}^{\mathrm{odd}}$).
- Clause 4, second bullet, only as this weaker form: at $e_3\ge e_{\mathrm{sh}}+2$ the sign is locked by $\kappa_1i^{(1+s(x))/2}+\kappa_3\omega_{13}(x)\equiv0\pmod{\varpi^2}$, with $u_1\equiv\kappa_1$ and $u_3\equiv\kappa_3\pmod{\varpi^2}$. No density claim survives.

**S2402.** Everything except the set $\{0,1,2\}$ in clause 3.
- Clause 1 and clause 2, in full.
- Clause 3: the identity at $y_0$, the caps $e_3\le2$ and $e_1=e_2\in\{1,2,3,4\}$, and the final "Consequently" sentence for $e_3\ge3$.
- Corrected range: $e_3\in\{-1,0,1,2\}$, with $e_3=-1$ only at $\delta=2$, $e_1=1$.

**S2405.**
- Clauses 1(a), 1(b), 2: existence of the webs, their depths $4,5,6$, and the identity with $\mathbf 1_{\Lambda_k}$ off $U_{\le T_*}\cup\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$, for every $T_*\ge k$.
- The three displays, if $a_N$ is read as $\lceil\log_2\binom nk\rceil$. Repair in Notes.
- Clause 3 as a conditional, if the Hilbert bound $h_{\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}})\setminus U_{\le T_*}}(k)\le(1-\delta)\binom nk$ is itself the hypothesis, at that same $T_*$.

## 3. `uses` corrections

| id | invoked but not listed | listed but never invoked |
|---|---|---|
| S2400 | none | S0052, S2140 (neither appears in route section 1; S2140 enters S2240(3) only for the protrusion rule, which S2400 does not state) |
| S2401 | none | S2241, S2242 (context only; Lemma 2.1 is self-contained) |
| S2402 | none | S0047, S2140, S2401 (S2401 supplies only the notation $Q_{12}$) |
| S2403 | none | none |
| S2404 | none | none |
| S2405 | S2244 (route line 331, "just as in S2244"; deprecated, so listing it taints the card). S2149 is a hypothesis of clause 3, so it belongs in `assumes`, not `uses` | S0420, S2103 |

## 4. Notes

**S2400.**
1. Clause 1: off $U_{\le T_*}$ only $H$ is active, so $\sum_{l\in T}c_l\tau_l(x)\in\varpi^{-e_{\mathrm{sh}}}R$. Multiply by $\varpi^{e_T}$. Non-leaders have valuation $\ge1$, leaders are units, each $\equiv1\pmod\varpi$.
2. Clause 3: if no other piece of $H_{\ge e}$ passes through $x\in A_l\setminus U_{\le T_*}$, then $T_{\mathrm{deep}}(x)$ has unique leader $l$, contradicting clause 1. For $l$ of depth above $e$, use its own stratum, which lies in $H_{\ge e}$.
3. Kraft: $|A_l\cap U_{\le T_*}|\le|L|2^{T_*}$. The codimension bound needs only $|L|2^{T_*-\dim A_l}\le\frac12$.
4. Conventions, no effect: $c(l,l')=\infty$ when $A_l\cap A_{l'}=\emptyset$. $C_T^{\mathrm{deep}}$ for $|T|>1$ and $\operatorname{Ov}_m$ are defined in route section 1.1 and S2243, not in the card.

**S2401.**
1. Checked: $\mu_4\to(R/\varpi^3R)^\times$ is bijective, so $\zeta_{12}$ exists for every unit pair. The congruence $u_1+u_2\omega_{12}+\varpi^\delta u_3\omega_{13}\in\varpi^{e_1-e_{\mathrm{sh}}}R$ gives clauses 1 to 3 and the first bullet of clause 4.
2. Counterexample to clause 4, second bullet: $n=3$, $k=1$, $T_*=1$, $e_{\mathrm{sh}}=0$. $A_1=\{x_1=1\}$, $A_2=\{x_2=1\}$, $A_3=\{x_1=x_2\}$, all $\tau_l\equiv1$, $c_1=\varpi^{-3}$, $c_2=i\varpi^{-3}$, $c_3=-\varpi^{-2}$. All pairwise intersections equal $B=\{110,111\}$, which misses $\Lambda_1$, and $c_1+c_2+c_3=\varpi^{-3}(1+i)-\varpi^{-2}=0$.
3. Let $g=\sum_{j\le3}c_j\mathbf 1_{A_j}$. Add point pieces $d_y\mathbf 1_{\{y\}}$ for the six $y\notin B$, with $d_y=\mathbf 1_{\Lambda_1}(y)-g(y)$. Then the nine pieces sum to $\mathbf 1_{\Lambda_1}$. Each such $y$ lies in exactly one $A_j$ (000, 001 in $A_3$; 100, 101 in $A_1$; 010, 011 in $A_2$), so $g(y)=c_j\notin R$ and $d_y\ne0$.
4. Points have dimension $0\le T_*$; the $A_j$ have dimension $2>T_*$. So $H=H_{\mathrm{deep}}=\{1,2,3\}$, $U_{\le T_*}=\mathbb F_2^3\setminus B$, $(e_1,e_2,e_3)=(3,3,2)$, $\delta=1$, $e_3\ge e_{\mathrm{sh}}+2$. Then $C_T^{\mathrm{deep}}\setminus U_{\le T_*}=B=A_{123}$ has density $1$. Any locus containing the cell has density $1$, so no reading of "locus" rescues the clause.
5. Source: route line 186 says "density $1/4$ ... whenever the two forms are independent"; the card drops that condition. Even with it, a non-constant quadric on a hyperplane can have density $3/4$, so the bound there is $3/8$, not $1/4$.
6. Sign-lock, same example: $\zeta_{12}=i$, $\omega_{12}=1=-i\zeta_{12}$, $s=-1$, $\omega_{13}=1$. With the proof's $\kappa_1=1$, $\kappa_3=\pm1$, the sealed expression is $i\pm1$, of valuation $1$, so it is not $0$ mod $\varpi^2$.
7. Source: route line 159 computes $(1-si)/(1+i)=-i,\,1$ at $s=1,-1$, then writes $i^{(1-s)/2}=1,\,i$. The right exponent is $(1+s)/2$. The sealed text also leaves $\kappa_1,\kappa_3$ undefined.

**S2402.**
1. Checked: clauses 1 and 2 by direct valuation, using $1-\eta\in\{0,2,1\mp i\}$ for $\eta\in\mu_4$.
2. Counterexample to clause 3: $n=3$, $k=1$, $T_*=1$, $A=\{x_3=0\}$, $\phi_1=\mathbf 1_A$, $\phi_2=i^{1+x_2}\mathbf 1_A$, $\phi_3=(-1)^{1+x_1}\mathbf 1_A$, $c_1=\frac{-1+i}2$, $c_2=\frac{1-i}2$, $c_3=1-i$. The three states are distinct.
3. Values of $g=\sum c_j\phi_j$: $g(100)=1$, $g(110)=0$, $g(000)=-1+2i$, $g(010)=-2+2i$. So $\mathbf 1_{\Lambda_1}=g+(1-2i)\mathbf 1_{\{000\}}+(3-2i)\mathbf 1_{\{010\}}+\mathbf 1_{\{001\}}$.
4. $H=\{1,2,3\}$ (dimension $2>1$), $U_{\le T_*}=\{000,010,001\}$, $x_0=110\notin\Lambda_1$, $y_0=100\in\Lambda_1$, $c_2=-c_1$ ($\zeta_{12}=1$). At $y_0$ the identity reads $c_1(1-i)+c_3=i+1-i=1$. But $e_1=e_2=1$ and $e_3=-1\notin\{0,1,2\}$.
5. Source: route line 225, "$e_1=1$ (impossible since $\delta=2$)". Nothing forbids it; $\delta=2$ just gives $e_3=-1$. Clause 2's law holds in the example ($c_3=-2c_1$).
6. Full case table, by $\eta=\bar\zeta_{12}\omega_{12}(y_0)$: at $\delta=2$, $(e_1,e_3)$ is $(2,0)$ for $\eta=1$, $(1,-1)$ for $\eta=\pm i$, and $(3,1)$ or $(4,2)$ for $\eta=-1$. At $\delta=1$ it is $(1,0)$ for $\eta=\pm1$ and $(2,1)$ or $(3,2)$ for $\eta=\pm i$.

**S2403.**
1. Clause 1 is proved directly in route section 4, not by quoting S2401. That matters at $\delta=2$, $e_3=e_{\mathrm{sh}}+1$, where the second bullet of S2401(3) does not apply as sealed. Since $e_1-e_{\mathrm{sh}}\ge3$, ultrametric gives $v_\varpi(u_1+u_2\omega_{12})=2$ exactly, so $\omega_{12}=-\zeta_{12}$.
2. Clause 2: $x\in A_{l_1}\cap A_{l_2}$ off $U_{\le T_*}\cup\operatorname{Ov}_4(H_{\mathrm{deep}})$ with $\omega_{12}(x)\ne\zeta_{12}$ is not in the 2-cell by S2242(2), so it lies in a 3-cell, and clause 1 fixes $e_3$. The bound $e_3\ge e_{\mathrm{sh}}+1$ puts $l_3$ in $H_{=e_1-1}$ or $H_{=e_1-2}$.
3. Repair of the last sentence: read "the set $H_{12}^{\mathrm{odd}}$, a hyperplane when $\lambda_{l_1}+\lambda_{l_2}$ is non-constant on $A_{l_1}\cap A_{l_2}$". The containment is what the proof shows, and it holds in all cases.
4. $Q_{12}$ means the atoms of $A_{l_1}\cap A_{l_2}$ here (S2242), of $A_{123}$ in S2401. Clause 1 is unaffected.

**S2404.**
1. Clause 2: multiply by $\varpi^{e_3}$. Then $\varpi^{-\delta}\tau_{l_1}(u_1+u_2\omega_{12})+u_3\tau_{l_3}\in\varpi R$, because $e_3>e_4\ge e_{\mathrm{sh}}+1$. So the valuation is exactly $\delta$, and $v_\varpi(1-\eta)\in\{\infty,2,1\}$ gives the three atoms.
2. Clause 3: $u_j\equiv\kappa_j\pmod 2$ and $(-1)^{\tilde q}\equiv1\pmod2$, so the sum reduces to $(4-a)+ai$ with $a=\sum_j\tilde\lambda_{l_j}(x)$. This vanishes mod $2$ iff $a$ is even.
3. Repair: the sealed setting gives only $\tau_l\in\mu_4$. Import $\tau_l=\kappa_{l,0}i^{\lambda_l}(-1)^{q_l}$ from route section 1.1. Then $\tilde\lambda_{l_j}=\lambda_{l_j}+b_j$, so the non-constancy hypothesis on $\sum_j\lambda_{l_j}$ transfers.

**S2405.**
1. Web: off $U_{\le T_*}\cup\operatorname{Ov}_4(H_{\mathrm{deep}})$, $|T_{\mathrm{deep}}(x)|\in\{0,2,3\}$ (S2240(2)) and triples lie in $\mathcal T_{2+1}$ (S2401(1)). I re-derived the Moebius cancellation. Since $t_{\mathrm{deep}}\in\varpi^{-2}R$ on the cell and $c$ solves the system over $\mathbb Q(i)$, the local exponent $\epsilon$ gives $f\in\varpi^{-2-\epsilon}R$, with $\epsilon\le2,2,3,4$ from S2100(ii) for pairs, real triples, triples, real 4-tuples.
2. Level 4: each $A_{Q,\bar a}$ refines the phase cell of every sub-triple, so the three-stage subtraction is defined. The counts $4$ and $8$ are right.
3. Citation: the pair step cites S0425/S2122, but S0425 is about flats and S2122 about $0/1$ targets. The right source is S2100(ii), $s(2)=2$, which is in `uses`.
4. Gap: the S0052 proof isolates $y$ with $\lceil\log_2|\Lambda_k\setminus U|\rceil$ affine forms, so it needs $T\ge\lceil\log_2\binom nk\rceil-1+\frac k2(e+3)$. Route line 314 has $a_N=\lceil\log_2N_{\mathrm{active}}\rceil\le\lceil\log_2(M+\binom M2+4\binom M3)\rceil$. That is too small for $M\lesssim n^{k/3}$, exactly the regime clause 3 needs at $\mu_0=3$.
5. The display's derivation is only "just as in S2244" (route line 331). S2244's proof (round 30 file, line 240) quotes a "main term" of S0052 that S0052 does not contain.
6. Repair, with $a_N=\lceil\log_2\binom nk\rceil$: put $Z=U^{\mathrm{rep}}\cup E$ and write $\mathbf 1_{\Lambda_k}=\widetilde G^{>T_*}+\sum_{z\in Z}d_z\mathbf 1_{\{z\}}$. Point pieces are low with unrestricted coefficients, so S0052 gives $\binom nk\le h_Z(k)$, and subadditivity gives all three displays, without needing $D_{k-1}(n)$.
7. Clause 3: the route writes "i.e.", the card writes "so". S2149 bounds multiplicity at layer points; closure needs $h_{\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}})\setminus U_{\le T_*}}(k)$ on $\mathbb F_2^n$. A flat $E$ missing $\Lambda_k$ has $|E\cap\Lambda_k|=0$ but $h_E(k)=D_k(\dim E)$. The step is missing.
8. No counterexample found: a display failure needs an exact decomposition with $M\lesssim n^{k/3}$ and few deep pieces, and I know of none.

## 5. Flags outside the batch

- S2244 is deprecated, but S2405's displays rest on its argument, and S2405's `uses` omits it.
- Any card with an $M$-based $a_N$ applied through S0052 likely has the same threshold gap (the round 30 file also does this at S2141, its line 43).
- Route 06 line 159 (Lemma 2.1(2)) has the swapped sign. Any card quoting $\kappa_1i^{(1-s)/2}$, or S2401's density $\le1/4$, needs a recheck.
- Any card quoting $e_3\ge0$ from S2402(3) needs a recheck. The cap $e_3\le2$ is safe.
- S2405 clause 3 is a reduction but has empty `assumes` and `concludes`. It shares S2150's missing Hilbert step (round 35).
- S2405 clause 3 identifies $H_{\mathrm{deep}}$ at $T_*$ and $e_{\mathrm{sh}}=2$ with S2149's $W_{>T_0}$; these are different sets.
- Route 06 line 207 claims density $\le1/16$ for $Q_{12}\cap Q_{13}$. The card rightly omits it: when the phases are constant, the joint atom can be all of $A_{123}$.
