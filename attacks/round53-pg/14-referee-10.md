# Referee 14 of line 10 (round 53): the triple W-product

Status: DONE. Every identity and rank count of S35540 checks, and the proofs behind S35540, S35541, S35543, S35544, S35545, S35547 are complete in `10-triple-product.md`. Two Statements claim an exponent that does not follow (S35542 "$\epsilon=3/\beta-1$", S35549 "$\epsilon=1$"); corrected cards S35690, S35691. One claim in the file is false (Section 1.4, Reading, last sentence; counterexample in S35544 below). Descriptions overclaim in three places: the equivalence S34138 $\Leftrightarrow$ JP$_3$ is proved for $\gamma(m,m)\le m^{1+o(1)}$, which is not the whole open regime; a yes to S35548 gives only "S34138 $\Rightarrow\gamma(m,m)\ne O(m)$", not equivalence with superlinear $\gamma$; the tensoring barrier S35545(a) only excludes rules that are valid at a stabilizer input. No counterexample to any other Statement.

I did not write the work under review. Ids used: S35690, S35691 (S35692–S35719 unused). Nothing here is 2-adic; the only NORM-BASED item checked is the file's labelled extent remark.

## 0 Inputs read

`00-brief.md`, `00-brief-wave2.md`; `10-triple-product.md` in full; all ten cards in `cards-10/`; ledger cards S34138, S0339, S34132, S34739, S0338, S0316, S0317, S0320, S0350, S34130, `TEMPLATE.md`; INDEX rows for S0030, S0031, S34371; `01-pg-from-E-structure.md` Sections 0–1.7 (Lemma 1.0, the definition of DL$_3$, Theorem 1.8).

Notation as in the file: on one block, $W=\mathbf 1_{\Lambda_1}$, $\sigma=\mathbf 1_{\{|x|\equiv1(4)\}}$, $J=\mathbf 1_{E}$ with $E=\{|x|\equiv1\ (4),|x|\ge5\}$, $\delta=W-J$; $g=\gamma(m,m)$, $y=\chi(J_m^{\otimes3})$, $\Gamma=\Gamma(m)$, $\rho=12m+44$.

## 1 Verdicts per card

### S35540 (junk localization): Correct with fixes

Checked line by line.
- One block, by weight $w$: at $w=1$, $W=\sigma=\delta=1$, $J=0$; at $w\in\{5,9,\dots\}$, $W=0$, $J=\sigma=1$, $\delta=-1$; at every other $w$ all four vanish. So $W=\frac12(\sigma+\delta)$, $J=\frac12(\sigma-\delta)$.
- Identities. On $\operatorname{supp}\sigma^{\otimes k}$ put $\epsilon_b=\delta_b\in\{\pm1\}$. For $k=3$: $\frac18[(1+\epsilon_1)(1+\epsilon_2)(1+\epsilon_3)+(1-\epsilon_1)(1-\epsilon_2)(1-\epsilon_3)]=\frac14(1+\epsilon_1\epsilon_2+\epsilon_1\epsilon_3+\epsilon_2\epsilon_3)$, which is the right side $\frac14(\sigma\sigma\sigma+\sigma\delta\delta+\delta\sigma\delta+\delta\delta\sigma)$. For $k=2$: $\frac14[(1+\epsilon_1)(1+\epsilon_2)-(1-\epsilon_1)(1-\epsilon_2)]=\frac12(\epsilon_1+\epsilon_2)$. Off $\operatorname{supp}\sigma^{\otimes k}$ both sides vanish. The general expansion, with coefficient $2^{-k}(1-(-1)^{k+|S|})$ and the $S=[k]$ term zero, is correct.
- Ranks. $\sigma_n=\frac12\mathbf 1_O-\frac i2\,i^{|x|}\mathbf 1_O$: at $|x|\equiv1$ it is $\frac12+\frac12=1$, at $|x|\equiv3$ it is $\frac12-\frac12=0$; both terms are stabilizer states for $n\ge1$, so $\chi(\sigma_n)\le2$. Then $\chi(\delta_n)\le\lceil n/2\rceil+2$ (from $\delta=2W-\sigma$ and [[S0030]]), $\chi(\sigma_a\otimes\delta_b)\le2\lceil b/2\rceil+4$, and $\delta_x\otimes\delta_y=4W_xW_y-2W_x\sigma_y-2\sigma_xW_y+\sigma_x\sigma_y$ gives $\chi(\delta_x\otimes\delta_y)\le\gamma(x,y)+2\lceil x/2\rceil+2\lceil y/2\rceil+4$; $\chi(\sigma^{\otimes3})\le8$. So $R(a,b,c)$ is as stated. $R(m,m,m)=6g+24\lceil m/2\rceil+32\le6g+12m+44$, and the two-block constant is $4\lceil m/2\rceil+8\le2m+10$.
- (c): the expansion of $\delta^{\otimes S}$, the restriction of extra blocks to a weight-one point, $\chi(\delta^{\otimes S})\le3^{|S|}\chi^{(k-1)}$, and $\sum_{S}2^{k-|S|}3^{|S|}\le5^k$ are correct; also at $k=1$, with $\chi^{(0)}=1$. The constant $5^k$ makes (c) informative only for $m\gg5^k$; the card does not claim more.
- "Moreover": $J_a\otimes J_b\otimes J_c$ is supported on $E_a\times E_b\times E_c$.

Fixes. (F1) The sanity check writes $J_5=\delta_{11111}$, which clashes with $\delta_n=W_n-J_n$; write $\mathbf 1_{\{11111\}}$. (F2) The $k=1$ sieve identity is in the Description of [[S34132]], whose Statement is the case $k=3$; put the one-line check above into the card. (F3) "in the open regime of [[S34138]] ($\gamma(m,m)\le m^{1+o(1)}$)": see S35541, (F1).

### S35541 (JP$_3$ implies S34138; the equivalence): Correct with fixes

Checked. $\Gamma\ge g$ by the product bra $\langle1|_{v}\bigotimes_{u\ne v}\langle0|_u$ on one block. $\Gamma\ge y-6g-\rho$ and $\Gamma\le y+6g+\rho$ by S35540(b). $6g+(y-6g-\rho)=y-\rho\le7\max(g,y-6g-\rho)$, and $\max(g,\frac{y-\rho}7)\ge\frac18g+\frac78\cdot\frac{y-\rho}7=\frac{g+y-\rho}8$. So $y\ge m^{1+\epsilon}$ gives $\Gamma\ge(m^{1+\epsilon}-12m-44)/8\ge m^{1+\epsilon/2}$ for large $m$: the Statement holds. Converse: $\Gamma\ge m^{1+\epsilon}$ gives $g+y\ge(m^{1+\epsilon}-\rho)/6$. So "S34138 iff $g+y\ge m^{1+\epsilon}$ eventually, for some $\epsilon$" is correct, and so is Corollary 1.3(iii).

Fixes. (F1) The Description (and S35540, S35546, the file's Status line and Reading 2 of 1.2) calls $\gamma(m,m)\le m^{1+o(1)}$ "the only regime where S34138 is open". It is not. Superlinear $\gamma$ (some $\epsilon$ with $\gamma(m,m)\ge m^{1+\epsilon}$ for all large $m$) settles S34138; its negation is $\liminf_m\log\gamma(m,m)/\log m=1$. That contains sequences with $\limsup>1$: monotonicity and $\gamma(2m,2m)\le4\gamma(m,m)$ do not prevent the exponent from oscillating. There JP$_3\Rightarrow$S34138 still holds, but S34138 $\Rightarrow$ JP$_3$ is not shown: at the $m$ where $g$ is large, $y$ may be small. Write "in the regime $\gamma(m,m)\le m^{1+o(1)}$ (where S34138 is open), S34138 is equivalent to S35546".

### S35542 (PG($\beta<3$) gives the triple bound): Gap in the last clause; corrected card S35690

Checked. $W_m^{\otimes3}$ on $3m$ qubits is supported on weight-3 strings, so it vanishes on $\Lambda_7\cup\Lambda_{11}\cup\cdots$; an optimal decomposition is a set of $\Gamma(m)$ states with coefficients vanishing there and nonzero at $m^3$ weight-3 points, so $m^3\le N(\Gamma(m))\le C_0\Gamma(m)^\beta$. The inequality $\Gamma(m)\ge(m^3/C_0)^{1/\beta}$ is proved for every $m$.

Gap. "In particular S34138 holds with $\epsilon=3/\beta-1$" needs $\Gamma(m)\ge m^{3/\beta}$ for large $m$, which follows from $C_0^{-1/\beta}m^{3/\beta}$ only when $C_0\le1$. What follows is S34138 with every $\epsilon<3/\beta-1$. Since a Statement is immutable after adoption, I give the corrected card S35690 instead of an edit.

Description. Checked the DL$_3$ one-liner against line 01's definition (vectors on $\Lambda_3$ with $|V(g)|=n$ and $|H(g)|\ge n^{3-\eta}$ have $\chi\ge cn^{1+\epsilon}$): $\Psi_m$ has $|V|=3m$ and $|H|=m^3=(3m)^3/27\ge(3m)^{3-\eta}$ once $(3m)^\eta\ge27$. The PG$_2$ one-liner ($m^2\le S_2(\gamma(m,m))\le C\gamma(m,m)^b$) is correct. The last sentence ("none of these routes can bypass ... they would all prove JP$_3$") holds only in the regime of S35541 (F1), where it is a tautology. Fine.

### S35543 (block support form, Loomis–Whitney, sieve form): Correct with fixes

Checked.
- (a) Colour every qubit uniformly from $[k]$. A $k$-edge is rainbow with probability $k!/k^k$. If $H\ne\emptyset$, some colouring has at least that fraction of rainbow edges (so all classes are nonempty). $\prod_b\frac12(1-Z_{B_b})$ keeps the strings with odd weight in every class, and a weight-$k$ string with $k$ odd class weights has all class weights $1$. Every qubit is coloured, so the image is a block-transversal vector ("all other qubits 0" holds vacuously), with $\chi$ not increased ([[S34130]]).
- (b) $\langle0|+\omega\langle1|$, $\omega\in\{\pm1,\pm i\}$, is a stabilizer bra. On a block-3 weight-one string $e_k$ the product bra gives $\omega_k$, so the image has entries $h_{ij}=\sum_kg_{ijk}\omega_k$, rank $\le K$, supported on $\Lambda_1(B_1)\times\Lambda_1(B_2)$ with the other qubits $0$. Given the other phases, at most one of four values of $\omega_{k_0}$ kills $h_{ij}$. In expectation $\ge\frac34|\pi_{12}H|$ entries survive, and the image is nonzero. Discrete Loomis–Whitney then gives the $(\frac43)^{3/2}$ bound.
- (c) On odd $x_b$, $\frac12(1-i\,i^{|x_b|})=[|x_b|\equiv1\ (4)]$; three factors give $\le8$ states per term. The hypothesis also covers strings with block weights $(1,1,1)$ and a $1$ outside the blocks, so the image is supported on $\Lambda_1^3$.

Fixes. (F1) Description and file, after Proposition 1.4: "At $\Psi_m$ every inequality in (b) is an equality up to the constant" is not shown. The projections and Loomis–Whitney are exact there. But the step $m^2=|\pi_{12}H|\le\frac43S^{\rm bl}_2(\Gamma(m))$ can lose a lot: if $\gamma$ is linear and $\Gamma(m)\ge m^{1+\epsilon}$, then $S^{\rm bl}_2(\Gamma(m))\ge(\Gamma(m)/C)^2\gg m^2$. What is true, and is all the conclusion needs: the shadow route certifies only $\Gamma(m)\ge\min\{K:S^{\rm bl}_2(K)\ge\frac34m^2\}$, and this is $\le\gamma(m,m)$ because $S^{\rm bl}_2(\gamma(m,m))\ge m^2$. So it never beats restriction. (F2) The clause "DL$_3$ is equivalent to its block-transversal form" (file 1.4(a), card Description) is a SKETCH. The colouring keeps a constant fraction of the edges, but it can also lose vertices. The missing step: the rainbow part has $m'\le m$ vertices and $m'\ge|H'|^{1/3}$, so the transfer holds with $(\eta,\epsilon)$ changed. Write it or drop the clause. The PG clause is fine: $S_3\le\frac92S_3^{\rm bl}$ and line 01, Lemma 1.0 (I rechecked $f\mathbf 1_M=\frac12(f'+iS^{\otimes n}f')$ on odd strings).

### S35544 (profile of decompositions of $W_m^{\otimes3}$): Correct with fixes; one claim in the file is false

Checked (a)–(f).
- (a) $\langle e_v|_{B_b}s\ne0$ iff some $x\in A_s$ has $x_{B_b}=e_v$, i.e. $v\in U_b(s)$. The surviving terms decompose $\Phi_{m,m}$, so at least $\gamma(m,m)$ of them survive. This holds for every decomposition, optimal or not. $\gamma(m,m)\ge2\lceil m/2\rceil-1\ge m-1$ ([[S0317]]).
- (b) Every point of $\Lambda_1^3$ lies in some $A_s$. $A_s\cap\Lambda_1^3\subseteq U_1\times U_2\times U_3$. Information-set projection gives $\le\binom d{\le3}$.
- (c) Distinct unit vectors are affinely independent, and their affine span is the odd-weight strings on $U$. The roots-of-unity count is $\frac14(2^u+2\,\mathrm{Re}(-i(1+i)^u))$; the $t=2$ term vanishes for $u\ge1$, and I checked $u=1$ (count $1$) and $u=5$ (count $6$). The bound $\ge2^{u-2}-2^{u/2-1}-u$ follows.
- (d) $V=A_s-A_s$ has even weight in every block because the terms are (odd, odd, odd); this hypothesis is in the Statement. $V_p$ has codimension $\le3$ and $p+V_p\subseteq A_s$. $Q_b(u+v)=Q_b(u)+Q_b(v)+|u_b\wedge v_b|\bmod2$, so each $Q_b$ is a polynomial of degree $\le2$ in coordinates on $V_p$. The common zeros are exactly the $v$ with every block weight of $p+v$ $\equiv1\ (4)$. Warning's second theorem (three polynomials, degree sum $6<d'$, common zero $0$) gives $\ge2^{d'-6}\ge2^{d_s-9}$ common zeros. If $d'\le6$ then $d_s\le9$ and the bound is trivial. A nonzero zero has some $v_b\ne0$ with $|v_b|\equiv0\ (4)$, so that block weight is $\ge5$ and $p+v\notin\Lambda_1^3$.
- (e) $m(m-1)\le\sum_su_b(s)\le N_bm+rt$ with $rt\le\frac{m(m-1)}2$. The term maximizing $|A_s\cap\Lambda_1^3|$ covers a point and has $\binom{d_s}{\le3}\ge m^2/K$, so the dimension claim of the Reading applies to a covering term, as (d) requires.
- (f) A covering term has $2^{d_s-9}-1\le B_0$, so $d_s\le D$ because $d_s$ is an integer. It covers $\le\binom D{\le3}$ points, and summing over covering terms gives the bound. $B_0\le m^C$ gives $\binom D{\le3}=O(C^3\log^3m)$.

Fixes. (F1) Card: define "$s$ covers $p$" ($p\in A_s$, equivalently $s(p)\ne0$) and $\Lambda_1^3=\Lambda_1(B_1)\times\Lambda_1(B_2)\times\Lambda_1(B_3)$. (F2) **False claim, file only.** Section 1.4, Reading, last sentence: "Terms with reach $\le1$ in some block never meet $X_3$." Counterexample, $m\ge5$: $s=|11111\,0^{m-5}\rangle^{\otimes3}$ is an (odd, odd, odd) stabilizer state with $u_b(s)=0$ for every $b$ and $A_s=\{(11111,11111,11111)\}\subseteq X_3$. With reach $1$ in every block, take $s=\bigotimes_b(|e_1\rangle+|11111\rangle)$, a product of two-point flats. Reach counts only the weight-one strings of $\pi_b(A_s)$, and $\dim\pi_b(A_s)\ge u_b-1$ is only a lower bound. Delete the sentence. The true statement is the trivial "a term whose block-$b$ projection has no string of weight $\ge5$ never meets $X_3$". The card does not contain the claim. (F3) The $2^{m^{1-o(1)}}$ heavy strings of (c) are strings of $\pi_b(A_s)$, not points of $A_s$. The card's "there" and the file's Reading are consistent with that, but the hand-back's "heavy junk strings in that block" should say "in the block projection".

### S35545 (tensoring and product-class barriers): Correct with fixes

Checked. (a) $\langle X|\otimes1$ sends $X\otimes W_c$ to $\langle X|X\rangle W_c\ne0$ and stabilizer states to multiples of stabilizer states or $0$, so $\lceil c/2\rceil=\chi(W_c)\le\chi(X\otimes W_c)\le\kappa$. (b) $\phi W_c^{\top}=TW^{\top}$ has rank $1$, and Sylvester gives $r\ge\operatorname{rank}T+\operatorname{rank}W-1$. $\phi\in\operatorname{col}(TW^\top)\subseteq\operatorname{col}T$, and a column basis of $T$ consists of stabilizer states, so $\operatorname{rank}T\ge\chi(\phi)$; likewise $\operatorname{rank}W\ge\chi(W_c)$. (c) By S35540(a), $g=O(m)$ iff $\chi(J^{\otimes2})=O(m)$. If $g\le Cm$, then $|\Gamma-y|\le(6C+12)m+44$.

Fixes. (F1) The Description ("A proof that linear $\gamma$ forces near-linear triple rank must use the specific hypothetical decompositions") and the file's Reading of 1.5 ("the number of summands must depend on $(a,b)$") are not implied by (a). Part (a) excludes only families with a uniform number $\kappa$ of summands that are valid at a stabilizer input. $\Phi_{a,b}$ is a stabilizer state exactly when $a,b\le2$, since $W_1$ and $W_2$ are stabilizer states. A family with uniform $\kappa$ valid only for $a,b\ge3$, or with $\kappa(a,b)=m^{o(1)}$, is not touched, and neither kind needs a specific decomposition. Correct reading: "a rule with $\kappa<\lceil c/2\rceil$ summands must fail at every $(a,b)$ with $a,b\le2$." (F2) The title ("only bounded by $\chi(\phi)+\lceil c/2\rceil-1$") and the file's "nothing better follows from dimensions alone" are unproved. Write "bounded below by $\chi(\phi)+\lceil c/2\rceil-1$ (Sylvester); no better bound is known in this class." (F3) File 1.7(c): "i.e. JP$_2$ fails linearly $\Rightarrow$ JP$_3$ fails" is loose. The conclusion of the conditional is $\chi(J^{\otimes3})\le m^{1+o(1)}$, which is stronger than "JP$_3$ fails". Use the card's wording (c).

### S35546 (question JP$_3$): well posed; Correct with fix

The question concerns one explicit sequence of vectors and is well posed. $J_m=0$ for $m\le4$. The claim "each factor has rank $\lceil m/2\rceil\pm2$" holds because $|\chi(J_m)-\chi(W_m)|\le2$, also at $m\le4$. Fix: "(the regime in which S34138 is open)" should read as in S35541 (F1).

### S35547 (basics and the W-slope): Correct

Checked every clause.
- Monotonicity: $\langle0|_v W_c=W_{c-1}$. Subadditivity: $W_{c+c'}=W_c\otimes|0^{c'}\rangle+|0^c\rangle\otimes W_{c'}$, tensored with $\phi$; this works for any $\phi$, so Fekete applies in general. The limit equals the infimum.
- Lower bounds: the product bra on one block, and [[S0317]] at $k=3$.
- Upper bound: $\lceil c/2\rceil$ pairing states $|e_{2i-1}\rangle+|e_{2i}\rangle$ (and $|e_c\rangle$).
- Slope bounds: $\Gamma(a,b,c)/c\ge\gamma(a,c)/c\to\lambda(a)$ ([[S0350]]) and $\Gamma(a,b,c)/c\le\gamma(a,b)\lceil c/2\rceil/c\to\gamma(a,b)/2$. Then $\Gamma(a,b,c)\ge c\lambda$ because the limit is the infimum.

### S35548 (question: linear $\gamma$ implies near-linear triple rank): well posed but degenerate; the Description is wrong

The question asks whether one statement about fixed integers implies another. So it is the same as asking whether "$\gamma(m,m)\ne O(m)$, or $\Gamma(m)\le m^{1+o(1)}$" holds. Any proof that $\gamma(m,m)$ is not $O(m)$ answers it yes, and such a yes carries no transfer. [[S0339]] predicts $\gamma\ge m^2/4$, so it predicts a vacuous yes (the Description's last sentence says this without drawing the consequence).

The Description (also the file's Section 2 and the hand-back) says: "A yes would make S34138 equivalent to ... $\chi(W_m\otimes W_m)$ is superlinear". That is false. A yes gives only S34138 $\Rightarrow$ $\gamma(m,m)\ne O(m)$, as S35549's Description correctly says, and "$\ne O(m)$" is much weaker than "$\ge m^{1+\epsilon}$ eventually".

Fix: correct the Description. If the intended content is a transfer, a non-degenerate unconditional form is **U: for every $\delta>0$, $\Gamma(m)\le m^{\delta}\gamma(m,m)$ for all large $m$.** Then:
- U implies S35548.
- Under U, S34138 is equivalent to superlinear $\gamma$: $\Gamma\ge m^{1+\epsilon}$ gives $\gamma\ge m^{1+\epsilon/2}$.
- U is close to the complement of the file's "rank-level Loomis–Whitney" ($\Gamma(m)\ge m^\epsilon\gamma(m,m)$).

I do not card U: it is a reformulation of a question, not a correction of a wrong statement. It is for the coordinator.

### S35549 ([[S0338]] implies the triple bound): Gap in the last clause; corrected card S35691

Checked. The product bra gives $\Gamma\ge\gamma$. [[S0338]] is equivalent to $\gamma(m,m)=\Omega(m^2)$ ([[S0320]]), and since $\gamma\ge1$ some $c>0$ works for every $m\ge1$. (With [[S0350]], $c=c^{**}$ works: $\gamma(a,b)\ge b\lambda(a)\ge c^{**}ab$.)

Gap. "In particular S34138 holds with $\epsilon=1$" needs $\Gamma(m)\ge m^2$ for large $m$. Only $\Gamma\ge cm^2$ follows. Along this route $c\le c^{**}\le\lambda(1)=\frac12<1$, and nothing else in the card bounds $\Gamma$ further. What follows is S34138 with every $\epsilon<1$: corrected card S35691.

## 2 PROVED labels in `10-triple-product.md`

Complete proofs are in the file for: Lemma 1.1; Theorem 1.2; Corollary 1.3; Proposition 1.4(a) (PG clause), (b), (c); Proposition 1.5(a)–(e) (with the exponent caveat of S35542, S35549); Proposition 1.6(a)–(f); Proposition 1.7(a), (b) (the inequality), (c). Confirmed.

Downgrade or relabel:
1. Proposition 1.4(a), the clause "DL$_3$ ... equivalent to their block-transversal forms": SKETCH (S35543, F2).
2. The remark after Proposition 1.4, "every inequality in (b) is an equality up to the constant": false as worded, true as "the route certifies at most $\gamma(m,m)$" (S35543, F1).
3. Section 1.4, Reading, "Terms with reach $\le1$ in some block never meet $X_3$": FALSE (S35544, F2).
4. Proposition 1.7(b), "nothing better follows from dimensions alone": an unproved remark inside a PROVED block (S35545, F2). The 1.5 Reading, "must depend on $(a,b)$": overclaim (S35545, F1).
5. NORM-BASED remark (Section 2). I checked:
   - $|\langle s|\Psi\rangle|\le2^{-d/2}\binom d{\le3}$, with maximum $\frac{93}{16}$ at $d=8$ (values $5.66, 5.81, 5.75$ at $d=7,8,9$);
   - $\xi\ge1/F\ge abc\cdot\frac{256}{8649}\ge abc/34$;
   - $\xi\le\lceil\frac a2\rceil\lceil\frac b2\rceil\lceil\frac c2\rceil$, including odd $a$, where $((a-1)/\sqrt2+1)^2/a\le\frac{a+1}2$.

   These are PROVED. The rank–extent law attributed to Sinha–Lovitz ($\xi\le2^{O(\sqrt{k\log k})}$) is an unchecked citation, though consistent with their $\Omega(n^2/\log n)$. "A NORM-BASED proof would need an extent law with $\alpha<3$" is a heuristic, not a theorem: label it a remark.
6. Overclaims outside the PROVED blocks: S35541 (F1), which also affects the Status line, Reading 2 of 1.2, S35540 and S35546; S35548 (Description), which also affects Section 2 and the hand-back.

## 3 List of fixes

Statements (cards must be replaced, not edited, once adopted):
1. S35542: "S34138 holds with $\epsilon=3/\beta-1$" becomes "every $\epsilon<3/\beta-1$". Corrected card `cards-14/S35690-R-polynomial-group-lemma-implies-triple-W-superlinear-corrected.md`.
2. S35549: "S34138 holds with $\epsilon=1$" becomes "every $\epsilon<1$". Corrected card `cards-14/S35691-R-second-layer-quadratic-implies-triple-W-superlinear-corrected.md`.

Descriptions and titles:
3. S35540, S35541, S35546, and the file's Status line and 1.2 Reading 2 say that $\gamma(m,m)\le m^{1+o(1)}$ is "the only regime where S34138 is open". It is not: the oscillating case $\liminf_m\log\gamma/\log m=1<\limsup_m\log\gamma/\log m$ is also open, and there only JP$_3\Rightarrow$S34138 is shown. Say "in the regime $\gamma\le m^{1+o(1)}$".
4. S35548 Description, file Section 2, file hand-back: a yes gives S34138 $\Rightarrow\gamma(m,m)\ne O(m)$, not equivalence with superlinear $\gamma$. Also record that a yes follows vacuously from $\gamma\ne O(m)$ (predicted by [[S0339]]). The non-degenerate form is U ($\Gamma(m)\le m^{o(1)}\gamma(m,m)$).
5. S35545: the Description's "must use the specific hypothetical decompositions" becomes "must fail at every stabilizer input $a,b\le2$ or have non-uniform $\kappa$"; the title's "only bounded by" becomes "bounded below by"; and file 1.7(c) "JP$_3$ fails" becomes "$\chi(J^{\otimes3})\le m^{1+o(1)}$".
6. S35543: the "equality at $W_m^{\otimes3}$" remark becomes "the shadow route certifies at most $\gamma(m,m)$"; the DL$_3$ block-form clause is a SKETCH (write the vertex-count step or drop it).
7. S35544: define "covers" and $\Lambda_1^3$ in the card.
8. S35540: rename $\delta_{11111}$ in the sanity check, and give the $k=1$ sieve identity in the card (the Statement of [[S34132]] is the case $k=3$).

File only:
9. Section 1.4 Reading: delete "Terms with reach $\le1$ in some block never meet $X_3$". It is false, by $|11111\rangle^{\otimes3}$.
10. NORM-BASED remark: mark the Sinha–Lovitz rank–extent law as an unchecked citation and the "would need $\alpha<3$" sentence as a heuristic.

Not affected: every identity and rank count of Theorem 1.2, the Warning step ($\ge2^{d_s-9}-1$ three-block junk points), the class bound $cm^3/\log^3m$, Loomis–Whitney with $(\frac43)^{3/2}$, the colouring constant $k^k/k!$, Sylvester's bound, and the W-slope.

## Hand-back

Referee 14 of line 10, file `attacks/round53-pg/14-referee-10.md`, corrected cards in `attacks/round53-pg/cards-14/`.
- Correct: S35547. Correct with fixes: S35540, S35541, S35543, S35544, S35545, S35546. I checked the identities $W^{\otimes3}+J^{\otimes3}=\frac14(\sigma\sigma\sigma+\sigma\delta\delta+\delta\sigma\delta+\delta\delta\sigma)$ and $W^{\otimes2}-J^{\otimes2}=\frac12(\sigma\delta+\delta\sigma)$ pointwise. The rank counts $\chi(\sigma)\le2$ and $\chi(\delta)\le\lceil n/2\rceil+2$ give $R(m,m,m)=6\gamma+24\lceil m/2\rceil+32\le6\gamma+12m+44$ and the two-block $4\lceil m/2\rceil+8\le2m+10$; the $5^k$ gap and Corollary 1.3(ii), (iii) also check. Also checked: Warning's second theorem step ($2^{d-9}-1$), reach counting, the class bound $cm^3/\log^3m$, colouring $k^k/k!$, Loomis–Whitney $(\frac43)^{3/2}$, sieve $\times8$, Sylvester, the W-slope (Fekete).
- Gap, last clause of the Statement: S35542 ("$\epsilon=3/\beta-1$" needs $C_0\le1$) and S35549 ("$\epsilon=1$" needs $\Gamma\ge m^2$; only $cm^2$ with $c\le\frac12$ follows). Corrected: `cards-14/S35690-R-polynomial-group-lemma-implies-triple-W-superlinear-corrected.md` (every $\epsilon<3/\beta-1$) and `cards-14/S35691-R-second-layer-quadratic-implies-triple-W-superlinear-corrected.md` (every $\epsilon<1$). Both are `proved`, `referees: []`.
- False claim (file only, Section 1.4 Reading): "terms with reach $\le1$ in some block never meet $X_3$". Counterexample: $|11111\,0^{m-5}\rangle^{\otimes3}$ has reach $0$ in every block and support in $X_3$.
- Overclaims in Descriptions:
  - "$\gamma\le m^{1+o(1)}$ is the only regime where S34138 is open" ignores the oscillating case, where only JP$_3\Rightarrow$S34138 is shown.
  - S35548: a yes gives only S34138 $\Rightarrow\gamma\ne O(m)$, not equivalence with superlinear $\gamma$. S35548 is well posed but degenerate: it is answered yes by any proof of $\gamma\ne O(m)$, which [[S0339]] predicts. A non-degenerate form is U: $\Gamma(m)\le m^{o(1)}\gamma(m,m)$. Not carded; your call.
  - S35545(a) excludes only uniform-$\kappa$ rules valid at a stabilizer input ($a,b\le2$), not "every rule that ignores the decompositions".
- PROVED labels: all main proofs are complete. Downgrade the DL$_3$ block-form clause of Proposition 1.4(a) to SKETCH. Treat as unproved remarks: "equality at $W_m^{\otimes3}$" (true only as "shadows certify at most $\gamma$") and "nothing better follows from dimensions alone". NORM-BASED extent bounds ($93/16$ at $d=8$, $abc/34\le\xi\le\prod\lceil\cdot/2\rceil$) are proved; the Sinha–Lovitz law is an unchecked citation.
- S35546 (JP$_3$) is well posed. No counterexample to any other card Statement. Ids S35692–S35719 unused.
