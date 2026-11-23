# Round 54 referee 08: line 01 (inequality system at layer 2)

Status: DONE. Main results confirmed: the cap $\Sigma^\flat$ (S35780), DR (S35781) and $\Sigma^\sharp$ (S35782) are correct, with fixes. Errors found: (1) four of the six numerical bounds in the proof of $12\cdot2^{m/32}\sqrt{1+m/16}\ge m$ are false, though the inequality itself is true (corrected chain in 2.3); (2) **the layer-3 remark rests on a false inequality**: $12\cdot2^{m/64}\sqrt{1+m/32}<m$ for every integer $19\le m\le154$ (e.g. $m=24$: $20.59<24$). The conclusion survives with a different proof (2.6). (3) (I5)(ii) is an unconditional inequality on flats outside $F_\tau$ and was never checked; it holds (2.4). (4) Q-DR (S35783) is not well posed as written: with restriction value $\lfloor n/2\rfloor+1$ at every flat, a yes does not give R2; with the true values it restates R2. Corrected question S36030 (`cards-08/S36030-Q-DR-capped-restriction-values.md`). Pure reasoning, small hand computations, no code.

## 0 Inputs read

- `00-brief.md`; `01-inequality-system.md` in full; cards S35780-S35783 (`cards-01/`).
- Sources: S35611, S35613 (`round53-pg/cards-12/`), S35660 (`cards-13/`), S35500, S35502 (`cards-09/`), ledger S2303, `ledger/TEMPLATE.md`.
- `round53-pg/12-uncertainty-giant-webs.md` Sections 0-2.5 (Lemma 1.1, Lemma 2.2 with proof, Corollaries, Proposition 2.5 with proof); `round53-pg/13-giant-web-adversary.md` Sections 0-1.6 head (Lemma 1.7 with proof, Corollary 1.8, Theorem 1.9, Lemma 1.10).
- INDEX rows S32860, S32862, S32863, S32867, S33090-S33094, S0311 neighbourhood (S0311 itself is only cited through S32862/S33280; not needed).
- Not re-verified (cited only, as in the attack file): S35221-S35224 and S35229 (round-53 line 01: shadows, group lemma, second junk budget). The cap passes those inequalities with a factor $\ge4$ to spare in every form I could imagine (one component of size $\approx n/2$, atom flats of dimension $1$), so no verdict depends on their exact constants.

## 1 Verdicts per card

### S35780 (cap $\Sigma^\flat$): Correct with fixes

The Statement is true for large $n$; I checked every item at every flat and split (Section 2). The written proof needs fixes F1-F5 (list in Section 3): F1 the numerical chain for $h(m)\ge m$ contains four false bounds (inequality true, chain replaced); F2 (I5)(ii) is not a dichotomy and is not checked in the proof, but it holds; F3 the per-term junk inequality of (I2) is not checked, but it holds; F4 Corollary 1.4 must say that (I5) is used only at support level (DR, and even a phase-aware reading of (I5)(i) on the example states, kills $\Sigma^\flat$); F5 the layer-3 remark in the card's Description uses a false inequality and needs the corrected proof of 2.6. No counterexample to the Statement.

### S35781 (DR): Correct

Checked line by line (2.7). It is an immediate corollary of S35660(i) (= round-53 file 13 Lemma 1.7(i), whose two-line proof I re-checked) plus the restriction identity: if the cover is below threshold then $\Phi_W\equiv0$, so $g\mathbf 1_W=\sum_{\rm partial}c_t\,(t\mathbf 1_W)$ and each $t\mathbf 1_W$ is a nonzero stabilizer state. NORM-BASED label right. One fix to the Description (F6): the exclusion of S35780 needs $K_0=o(n^2/\log n)$ (S35780 allows any $K_0\ge\lfloor n/2\rfloor+1$, and for $K_0\ge cn^2/\log n$ the threshold $2^{n-2}/\mathcal B(K_0)$ drops below $1$). It also needs $n$ quite large (about $n\ge2\cdot10^4$ for $K_0=\rho(n)$); "large $n$" covers it.

### S35782 ($\Sigma^\sharp$): Correct with fixes

The DR check and the count $K_0+n+R$ are right (2.8). The proof of Proposition 1.6(b) leaves out two items it claims: (I5) for $\Sigma^\sharp$ (immediate: every $W\subseteq\mathrm{Even}$ still has $K_0\ge2$ full terms, the only common support is still $\mathrm{Even}$, and (ii) only gets easier as terms are added) and the per-term junk inequality for the halves ($d=n-2$, $\log_2(1+J)+4\ge n$). Fix F7: add these two lines.

### S35783 (Q-DR): Gap (not well posed as stated)

The Statement fixes "restriction values $\lfloor n/2\rfloor+1$" (Section 2 of the attack file says "restriction values $\ge\rho$"). Read literally, that puts $\beta(L)=\rho(n)$ on every flat $L$. Then the configurations coming from real decompositions need not satisfy (I1). Example: the basis decomposition $\delta_{n,2}=\sum_{|y|=2}|y\rangle$ has a single term meeting $L=\{y\}$, while $\beta(L)=\rho(n)$. So "a yes gives R2" fails. Read instead with the true values $\beta(L)=\chi(\delta_{n,2}\mathbf 1_L)$, (I1) at $L=\mathbb F_2^n$ alone gives $|T|\ge\chi(D^n_2)$: a yes then follows from R2, and Q-DR is equivalent to R2, a restatement. The intended question needs values capped at the known level, $\beta(L)=\min(\chi(\delta_{n,2}\mathbf 1_L),\lfloor n/2\rfloor+1)$. With that $\beta$, a yes gives R2, R2 does not give a yes, and both caps are unchanged (2.9). Three more fixes:
- "assigned junk count" must be the determined count $|A\cap E^{(2)}|$;
- "phase class" should read "each member is an even stabilizer state, the members pairwise non-proportional";
- the independence clause must be the general one (second alternative of (I5)(i) at every flat that is the support of each of its full members), not "at $W=\mathrm{Even}$".

Corrected question: S36030.

### Section 1.1, Proposition 1.1, layer-3 remark (not carded separately)

- **1.1 (the system), PROVED: Correct with fixes.** I checked the transfer of S35611 (proof of Lemma 2.2(a),(b),(c) in file 12) and of S35660(i),(ii) (file 13 Lemma 1.7) line by line; it is right (2.1). Fixes F8, F9: in (I1a), "active" must mean "$A_t$ meets $\{x_i=1\}$" (terms with $x_i\equiv1$ count); read as "non-constant", the claim is false; and "$\binom n2\le4\sum(d_t+1)$, i.e. $\sum(d_t+1)\ge\lfloor\frac n2\rfloor\lceil\frac12\lceil\frac n2\rceil\rceil$" joins two different statements, S35500(c) and S35502(b), with "i.e.". (I4) and (I5) rest on S35611 and S35660, which are both still unrefereed (`referees: []`); their proofs are what I re-checked.
- **Proposition 1.1, PROVED: Correct.** (a) is immediate. (b): $\dim(F_\tau\cap\mathrm{Even})=n-3$; all $A_t\ni y$ lie in $\mathrm{Even}$, so $U_y=\bigcap_{S(y)}(A_t\cap F_\tau)$; codimensions of flats through a common point are subadditive; then (I4b) with $N(y)\le K-k(y)$. (c) follows (inactive means $A_t\subseteq\{x_i=0\}$, F8). The "Readings" are informal: "nothing more" in hand-back item 2 is not a proved claim.
- **Layer-3 remark, PROVED: Wrong as written, true with a different proof.** The inequality it uses, $12\cdot2^{m/64}\sqrt{1+m/32}\ge m$, fails for every integer $19\le m\le154$, and faces of dimension $m\le n-4$ occur. The conclusion holds for $n\ge60$ because the $K_0\ge n/2$ copies of Odd are full on every $W$, so $s\ge K_0+2^{m/32}$ (2.6). Fix F5. It is a remark inside S35780's Description, not a Statement, so no new card is needed; whoever cards it should cite 2.6.

## 2 Detailed checks

### 2.1 Transfer to layer 2 (confirmed)

Lemma 2.2(a) of file 12 uses four things:
- killing hyperplanes (pure linear algebra);
- the restriction rule $g|_{W'}=g(y)\delta_y$ for flats $y\in W'\subseteq W\subseteq F_\tau$;
- Lemma 1.1(a),(c) (a full term restricts to one $\mathbb Z_4$-quadratic phase, a trace of codimension $c$ to at most $2^c$, for any stabilizer state);
- S2303(2).

Parity enters only through the sieve in (c). At layer 2, $F_\tau=\{x_\tau=11\}$ and every point of $F_\tau$ other than $y$ has weight $\ge3$, so $F_\tau\cap\Lambda_2=\{y\}$ and the restriction rule holds verbatim; $W\subseteq\mathrm{Even}$ is harmless. The degree bound (b) is layer-free: $[F\ne0]$ is a function of $k-1$ affine and $k-1$ quadratic bits, so it has degree $\le3(k-1)$. For (c), on Even $\frac12(1-i^{|x|})=\mathbf 1[|x|\equiv2\ (4)]$ and $e_2(x)=\binom{|x|}2\bmod2=\mathbf 1[|x|\equiv2\ (4)]$ for even $|x|$; $W\cap M^{(2)}=\{y\}\cup(W\cap E^{(2)})$, so the sieved group sum is $f(y)\delta_y$ on $W$. S35660(i),(ii) are layer-free as proved (Lemma 1.7: $f=\Phi_W$ off the partial flats; (ii) cuts $T_1$ by hyperplanes through $u_0$ and applies (i) on $V$). The sentence "verbatim with Even for Odd" is correct.

### 2.2 Lemma 1.2 (confirmed)

For fixed $(\tau,a)$, $\Pr[\tau\subseteq P,\ a\notin P]=\frac18$, so the count is $\mathrm{Bin}(R,\frac18)$ with $\mu=R/8$. Failure means the count is below $R/16=\mu/2$, which has probability $\le e^{-\mu/8}=e^{-R/64}\le n^{-3}$ for $R\ge192\ln n$. There are $\binom n2(n-2)<n^3/2$ pairs $(\tau,a)$, so the union is $<\frac12$. The size condition fails with probability $\le2Re^{-n/16}$ (Hoeffding even gives $2Re^{-n/8}$). Together this is $<1$ once $n\gtrsim130$. Also $R/16\ge12\ln n\ge1$, so $r_\tau\ge1$. Two cosmetic remarks. The $P_t$ need not be distinct, and coincident $\mathrm{Ev}(P_t)$ would be equal states; this has probability $\le R^22^{-n}$, so add "pairwise distinct" to the lemma. And $R=\lceil192\ln n\rceil<n/2$ only for $n\gtrsim2700$, so the cap is asymptotic.

### 2.3 (I4) on $\Sigma^\flat$ (confirmed; numerical chain corrected)

Fix $\tau$ and $W=y+D$ with $y\in W\subseteq F_\tau\cap\mathrm{Even}$ and $m=\dim W$. The terms through $y$ are:
- the $\phi_k$ (full);
- $H_1$ if $1\in\tau$ (full, since $x_1=1$ on $F_\tau$);
- $\mathrm{Ev}(P_t)$ for $\tau\subseteq P_t$.

If $\tau\not\subseteq P_t$ then $\mathrm{Ev}(P_t)\cap F_\tau=\emptyset$. The only term that meets $W$ without passing through $y$ is $H_1$ when $1\notin\tau$, and placing it in $Q$, $X$ or $Y$ only weakens (a), since $\mathcal B$ is increasing.

Since $D\subseteq\{v_\tau=0\}$, the support of $y+v$ is the disjoint union $\tau\cup\mathrm{supp}\,v$. Hence $c_t=\mathrm{rank}\{x_a|_D:a\notin P_t\}$, which is at least $\#\{i:b_i\notin P_t\}$ for a basis $x_{b_1}|_D,\dots,x_{b_m}|_D$ of $D^*$ with $b_i\notin\tau$; such a basis exists because $x_b|_D=0$ for $b\in\tau$. Summing, $\sum c_t\ge mR/16$. Jensen with $1\le r_\tau\le R$ then gives $s_0\ge2^{m/16}$, and $\log_2\mathcal B(s_0)\ge h(m)=12\cdot2^{m/32}\sqrt{1+m/16}$. A full $\mathrm{Ev}(P_t)$ enters $s$ with weight $1=2^0$, consistent with $s_0$. All of this is correct.

**The chain is wrong in four places**:

| bound | claimed | actual |
|---|---|---|
| $h(12)$ | $>20.6$ | $=12\cdot2^{3/8}\sqrt{7/4}=20.587$ |
| $h(28.3)$ | $>37.2$ | $=36.86$ |
| $h(32)$ | $>41.6$ | $=24\sqrt3=41.569$ |
| $h(41.6)$ | $>56.2$ | $=56.06$ |

The other two claims, $h(20.6)>28.3$ and $h(56.2)>86$ ($86.11$), are right. The inequality itself is true: $h(m)-m$ has minimum about $7.75$, near $m=21$. A valid chain ($h$ is increasing, $h\ge12$ covers $[0,12]$): $h(12)>20.5$, $h(20.5)=28.26>28.2$, $h(28.2)=36.74>36.7$, $h(36.7)=48.22>48$, $h(48)=24\cdot2^{3/2}=67.88>64$. That covers $[0,64]$. The doubling step $h(m+32)=24\cdot2^{m/32}\sqrt{3+m/16}\ge2h(m)$ with $m'\in[32,64)$ is right as written. (I4b): $\bigcap_{\tau\subseteq P_t}P_t=\tau$, so $U_y=\{y\}$. Correct.

*Robustness (not needed, but it answers "every flat").* The face lemma holds on every flat $W\ni y$ with $W\cap\Lambda_2=\{y\}$, not only on $W\subseteq F_\tau$. $\Sigma^\flat$ passes that stronger form too. If $D\not\subseteq\{v_\tau=0\}$, the $x_b|_D$ with $b\notin\tau$ still span a subspace of codimension $\le2$ in $D^*$, so $\sum c_t\ge(m-2)R/16$ and $s\ge2^{(m-2)/16}$. We need $h(m-2)\ge m$, which holds because $\min(h(u)-u)\approx7.75>2$.

### 2.4 (I5) on $\Sigma^\flat$ (confirmed; (ii) was missing)

(i), (iii), (iv) are dichotomies or existence statements. Every $W\subseteq\mathrm{Even}$ has $K_0\ge2$ full terms, and no term meets any $W\not\subseteq\mathrm{Even}$ in a full way. So at support level, $\Phi_W\equiv0$ is available everywhere except at common supports. The only flat that is the support of each of its full members is $\mathrm{Even}$: every other member, and every other flat, is contained in the $\phi_k$, which have strictly larger support. There $H_1$ covers $2^{n-2}\ge2^{n-1}/\mathcal B(K_0)$ points. (iii): any other $\phi_k$ is a full companion. (iv): the cluster alternative with $j=2$, $W'=W$ holds at support level. Note that $|Z|\le1$ forces $W\ne\mathrm{Even}$.

**(ii) is not a dichotomy.** It applies to every flat $W$ with $\delta_{n,2}|_W=c\,\delta_{u_0}$, whether or not $W\subseteq F_\tau$, and the attack file never checks it. It holds. Let $u_0=\mathbf 1_\tau$ and $m=\dim W$.
- $T_0$ contains the $\phi_k$ and the $r_\tau$ flats $\mathrm{Ev}(P_t)$, $\tau\subseteq P_t$.
- For these, $\mathrm{codim}_W(\mathrm{Ev}(P_t)\cap W)\ge\mathrm{rank}\{x_a|_D:a\notin P_t\}$, since $\mathrm{supp}(u_0+v)\subseteq P_t$ forces $v_a=0$ off $P_t$.
- As in the robustness remark, $\sum_{T_0}\mathrm{codim}\ge(m-2)R/16\ge m$ for $m\ge4$ and $R\ge32$, and the term $12\sqrt{\cdot}\ge12$ covers $m\le3$.
- If $W\not\subseteq\mathrm{Even}$, every codimension only grows.

The same argument covers $\Sigma^\sharp$, since adding terms only raises the right side. Fix F2.

**Not in the system, though the brief lists it: aligned partners S35661.** It is a coefficient-level statement, so it has no support-level content. With the example phases (characters $(-1)^{\ell\cdot x}$) any two $\phi$'s are proportional on a hyperplane of every $W$ or orthogonal on $W$, so whether its conclusion can be met depends on the choice of $\ell$'s. Corollary 1.4 should say that S35661 is not covered.

### 2.5 (I1), (I2), (I3), (I6), (I7) and the scope of Corollary 1.4

- (I1): every $L$ meeting Even meets all $\phi_k$; $L$ missing Even has value $0$. (I1a) pointwise S35500(b) at $k=2$ gives $P_1(\mathrm{Even})=|B_1|$ and LHS $|B_1|\lceil|B_2|/2\rceil\le K_0|B_1|$. Confirmed, with the scope "input values $\le K_0$". The true values are unknown, and with $\beta(\mathbb F_2^n)=\chi(D^n_2)$ the statement would be circular.
- (I2): $|E^{(2)}|\ge2^{n-3}$ for $n\ge10$ (direct count: $2^{n-2}-2^{n/2}-\binom n2$). Both budgets hold, and both are nondecreasing under adding terms: $K\log(1+B/K)$ is increasing in $K$, and $\partial_K[K(a+L)^2]\ge(a+L)(a-2/\ln2)>0$ for $a=6$. **The per-term inequality $d_t\le\log_2(1+J_t)+4$ is not checked in the file** (F3). It holds for $|P|\ge10$: $J(\mathrm{Ev}(P))\ge2^{|P|-3}$, so the bound is $\ge|P|+1>|P|-1$. For $H_1$ and $\phi_k$ the right side is $\ge n+1$.
- (I3): one $E^{(2)}$-component; $32K^2\ge\binom n2$ once $K\ge n/8$; $16K\ge n$; the atom flats $\bigcap_{S(y)}A_t\subseteq\mathrm{Ev}(\tau)$ have dimension $\le1$. "For every cancelling group" can only mean unions of components at support level; say so.
- (I6): the left side is $(K_0+1)2^{1-n}+\sum_t2^{1-|P_t|}=o(1)$, the right side is $\ge1$. Confirmed; the statement agrees with INDEX row S32863.
- (I7): the INDEX row S33091 agrees. **No genericity is needed**: support Even is not a product set across any proper cut, so every state with support Even has $\mathrm{SR}\ge2$, and $2K_0\ge n+1\ge\rho(|A|)+\rho(|B|)-1$. (The file says $n+2$, which is right for even $n$ only.)

**Scope (F4).** Corollary 1.4 lists "the NORM-BASED face and dichotomy inequalities" without the qualifier "support level". That qualifier is essential. Combining (I5)(i) at a single flat with the restriction identity is DR, and $\Sigma^\flat$ fails DR. Worse, with the example states $\phi_k=(-1)^{\ell_k\cdot x}\mathbf 1_{\mathrm{Even}}$, $\ell_{k,1}=0$, chosen so that no two $\ell$'s differ by $\mathbf 1+e_1$, the restrictions to $W_1=\mathrm{Even}\cap\{x_1=0\}$ are distinct characters, hence linearly independent. So $\Phi_{W_1}\not\equiv0$ for every choice of nonzero coefficients, and (I5)(i) evaluated on the given states already fails at $W_1$. Fix: drop the phases from $\Sigma^\flat$, since (I7) holds for any states with support Even, and state in Corollary 1.4 that (I5) is used only as "if $\#\mathrm{full}(W)\le1$ or $W$ is a common support, the cover inequality holds". With that wording Corollary 1.4 is correctly scoped and true.

### 2.6 Layer-3 remark (false step; corrected proof)

Setting:
- $\Sigma_3$ consists of $K_0=\max(\chi(D^{n-1}_2),\lceil n/2\rceil)$ copies of Odd and the $R=\lceil512\ln n\rceil$ flats $\mathrm{Od}(P_t)$.
- Each triple $\tau$ and each $a\notin\tau$ satisfy $\#\{t:\tau\subseteq P_t,\ a\notin P_t\}\ge R/32$. Here $\Pr=\frac1{16}$, $\mu=R/16$, failure probability $\le e^{-R/128}\le n^{-4}$, and there are fewer than $n^4/6$ pairs $(\tau,a)$; this part is fine.
- Exactly as in 2.3, $\sum_{\tau\subseteq P_t}c_t\ge mR/32$, so $\sum_{\tau\subseteq P_t}2^{c_t}\ge2^{m/32}$, and $U_y=\{y\}$.

**The step that fails.** The file then asserts $h_3(m):=12\cdot2^{m/64}\sqrt{1+m/32}\ge m$, "checked as above in blocks of 64". This is false. Since $h_3(2u)=h(u)$, it would need $h(u)\ge2u$, and $h(12)=20.59<24$. Explicitly:

| $m$ | 19 | 24 | 40 | 100 | 150 | 154 | 155 |
|---|---|---|---|---|---|---|---|
| $h_3(m)$ | 18.61 | 20.59 | 27.76 | 71.99 | 145.27 | 153.36 | 155.45 |

So $h_3(m)<m$ for every integer $19\le m\le154$. These dimensions occur (faces have dimension up to $n-4$). As written, the proof does not establish the S35611(a) inequality there.

**Corrected proof (PROVED here, $n\ge60$).** On every $W\subseteq F_\tau\cap\mathrm{Odd}$ the $K_0$ copies of Odd are full, so
$$s\ \ge\ K_0+\sum_{\tau\subseteq P_t}2^{c_t}\ \ge\ \max(K_0,\ 2^{m/32}).$$
- For $m\le159$: $K_0\ge30$ gives $12\sqrt{s\log_2 2s}\ge12\sqrt{30\log_260}=12\sqrt{177.2}>159$.
- For $m\ge160$: $\log_2\mathcal B(s)\ge h_3(m)$. $h_3$ is increasing, with $h_3(160)=12\cdot2^{5/2}\sqrt6=166.28$, $h_3(166)=180.19$, $h_3(180)=216.98$ and $h_3(216)>224$. That covers $[160,224]$. Moreover $h_3(m+64)=24\cdot2^{m/64}\sqrt{3+m/32}\ge2h_3(m)$, so for $m=m'+64j$ with $m'\in[160,224)$ we get $h_3(m)\ge2^jm'\ge m'+64j=m$.

The other items S35613 lists then go through as in its Proposition 2.5:
- Lemma 2.2(b),(c), Corollaries 1-3 and 2.3 are trivial because $U_y=\{y\}$;
- Corollary 4 is a case of (a);
- the inequalities of S35505 are monotone under adding terms. The per-term junk inequality there needs $|P_t|$ large, so add the size condition $\frac n4\le|P_t|\le\frac{3n}4$ to the family; random sets satisfy it with high probability.

(Alternative fix: use $r_\tau\ge R/32$; then $\min_{r\in[R/32,R]}r\,2^{mR/(32r)}\ge\min(R2^{m/32},\ e\ln2\cdot mR/32,\ \frac R{32}2^m)$, which is also enough for large $n$.) So the remark's conclusion is true: the layer-3 face-lever cap becomes $\max(\chi(D^{n-1}_2),\lceil n/2\rceil)+O(\log n)$. Fix F5. The same remark about using $K_0$ would also have made the layer-2 chain of 2.3 unnecessary.

### 2.7 DR (Lemma 1.5, S35781) and Proposition 1.6(a)

The lemma is proved as follows. By S35660(i), a cover below $2^{\dim W}/\mathcal B(F)$ forces $\Phi_W\equiv0$. On $W$, $g=\Phi_W+\sum_{\rm partial}c_tt$, and terms that miss $W$ vanish there. So $g\mathbf 1_W=\sum_{\rm partial}c_t\,t\mathbf 1_W$. Each $t\mathbf 1_W$ is obtained from $t$ by Pauli projectors and is nonzero, so $\chi(g\mathbf 1_W)\le\#\mathrm{partial}$. $F\ge1$ is needed only so that $\mathcal B(F)$ is defined: for $F=0$ the conclusion holds trivially. Correct.

Proposition 1.6(a), at $W_1=\mathrm{Even}\cap\{x_1=0\}$:
- full terms: exactly the $\phi_k$ ($P_t\not\supseteq[2,n]$ because $|P_t|\le\frac{3n}4$; $H_1\cap W_1=\emptyset$);
- partial terms: the $R$ flats $\mathrm{Ev}(P_t\setminus\{1\})$, nonempty (they contain $0$) and proper;
- cover $\le R2^{3n/4}+\binom{n-1}2$.

This is $<2^{n-2}/\mathcal B(K_0)$ once $12\sqrt{K_0\log_22K_0}<\frac n4-2-\log_2(R+1)$. For $K_0=\rho(n)$ that holds for $n\gtrsim2\cdot10^4$; for $K_0\ge cn^2/\log n$ it never holds (F6). Then DR demands $R\ge\chi(D^{n-1}_2)\ge\rho(n-1)$, which is false for large $n$ (S32860, $n-1\ge7$). Correct.

### 2.8 $\Sigma^\sharp$ (Proposition 1.6(b), S35782)

**DR.** Take $W\subseteq\mathrm{Even}$ with $\dim W\ge1$ and let $N_W\ne\emptyset$ be the set of coordinates not constant on $W$.
- $H_i$ is partial on $W$ iff $i\in N_W$, and then it meets $W$ in a hyperplane of $W$.
- A point of $W$ outside every such $H_i$ has $x_{N_W}=0$; the remaining coordinates are constant on $W$, so there is at most one such point.
- Hence the cover is $\ge2^{\dim W}-1\ge2^{\dim W-12}\ge2^{\dim W}/\mathcal B(F)$, using $\mathcal B(1)=2^{12}$.
- $\dim W=0$: no term is partial on a point, and either $x\in\Lambda_2$ (cover $\ge1$) or $\delta\mathbf 1_W=0$.
- Every $W$ with $F\ge1$ lies in Even.

**The other items.**
- (I1), (I3), (I6), (I7) are monotone under adding terms. (I2) is too, by the derivative check in 2.5, and the per-term bound holds for the halves.
- (I4): the halves $H_i$ with $i\in\tau$ contain $F_\tau\cap\mathrm{Even}$, so they are full; the others do not contain $y$ and only weaken (a); $U_y$ stays $\{y\}$.
- (I5): as in 2.4. The only common support is still Even, where $\Phi_{\mathrm{Even}}=\sum c_k\phi_k\ne0$ under independence and the halves give a dense cover.
- Count: $K_0+R+1+(n-1)=K_0+n+R$.

Correct. The (I5) and per-term junk checks are missing from the file (F7).

### 2.9 Q-DR (S35783): well-posedness

Put $\beta^*(L):=\min\big(\chi(\delta_{n,2}\mathbf 1_L),\ \lfloor n/2\rfloor+1\big)$.
(a) *A yes with $\beta^*$ gives R2.* Take an optimal decomposition, project it to Even (this does not raise the count), merge terms, and keep it optimal, hence linearly independent. It satisfies (I1)-(I7) (theorems), the general independence clause, and DR with the true values. Since $\beta^*\le\chi$, it satisfies the system with $\beta^*$. So it has $\ge(\frac12+\epsilon)n$ terms.
(b) *R2 does not give a yes.* Configurations need not be decompositions, and $\beta^*\le\rho(n)$ everywhere, so R2 enters nowhere.
(c) *The caps stand.* $\Sigma^\sharp$ meets every $L\cap\mathrm{Even}\ne\emptyset$ with $K_0\ge\rho(n)\ge\beta^*(L)$ terms, and DR holds through its first alternative. For (I7) with $\beta^*$-values the right side is at most $2\rho(n)-1$, while $\sum_t\mathrm{SR}\ge2K_0\ge2\rho(n)$; this holds for $\Sigma^\flat$ as well. $\Sigma^\flat$ still fails DR at $W_1$, because $\beta^*(W_1)\ge\rho(n-1)>R$.
(d) *The literal readings fail*, as shown in Section 1. With $\beta\equiv\rho(n)$, (a) fails. With $\beta=\chi$, (I1) at $\mathbb F_2^n$ makes Q-DR equivalent to R2.

Any $\beta$ with (proved bounds) $\le\beta\le\beta^*$ gives (a)-(c) as well. I did not try to decide Q-DR.

## 3 Fixes

- **F1** (Prop 1.3 proof, item 3): replace the chain "$h(12)>20.6$, ..., $h(56.2)>86$" by $h(12)>20.5$, $h(20.5)>28.2$, $h(28.2)>36.7$, $h(36.7)>48$, $h(48)>64$ (2.3). Four of the six old bounds are false.
- **F2** (Prop 1.3 item 4): add the check of (I5)(ii) on every flat $W$ with $\delta_{n,2}|_W=c\delta_{u_0}$, not only $W\subseteq F_\tau$: $\sum_{T_0}\mathrm{codim}\ge(m-2)R/16$ (2.4).
- **F3** (Prop 1.3 item 2): add the per-term junk check $d_t\le\log_2(1+J_t)+4$ ($|P_t|\ge10$ suffices).
- **F4** (Corollary 1.4; Prop 1.3 items 4-5; S35780): say that (I5) is used only at support level ("if $\#\mathrm{full}\le1$ or $W$ is a common support, the cover inequality holds"); that cancelling groups in (I3) are unions of $E^{(2)}$-components; and that S35661 (aligned partners) is not covered. Drop the phase specification of the $\phi_k$: (I7) holds for any states with support Even. With the example characters, (I5)(i) evaluated on the states already fails at $\mathrm{Even}\cap\{x_1=0\}$.
- **F5** (layer-3 remark; S35780 Description; hand-back item 4): $12\cdot2^{m/64}\sqrt{1+m/32}\ge m$ is false for $19\le m\le154$. Replace the proof by 2.6 ($s\ge\max(K_0,2^{m/32})$, $n\ge60$) and add $\frac n4\le|P_t|\le\frac{3n}4$ to the family. As written the remark is not PROVED; with 2.6 it is.
- **F6** (S35781 Description; Prop 1.6(a)): the exclusion of $\Sigma^\flat$ needs $K_0=\rho(n)$ (or at least $12\sqrt{K_0\log_22K_0}<\frac n4-O(\log\log n)$) and $n$ large.
- **F7** (Prop 1.6(b)): add the (I5) check and the per-term junk check for the halves (2.8).
- **F8** ((I1a); Prop 1.1(c)): define "active in $t$" explicitly as "$A_t$ meets $\{x_i=1\}$", i.e. $x_i\not\equiv0$ on $A_t$, and "inactive" as "$A_t\subseteq\{x_i=0\}$". If "active" is read as "non-constant", the claim is false: split $\delta_{n,2}$ along $x_i$ and $x_i$ is constant on every term.
- **F9** ((I1a)): "$\binom n2\le4\sum(d_t+1)$, i.e. $\sum(d_t+1)\ge\lfloor\frac n2\rfloor\lceil\frac12\lceil\frac n2\rceil\rceil$": these are S35500(c) and S35502(b), not one statement.
- **F10** (Lemma 1.2): add "pairwise distinct" (failure probability $\le R^22^{-n}$); the lemma needs $n\gtrsim130$, and the cap is meaningful only for $n\gtrsim2700$ ($R<n/2$).
- **F11** (Section 2, S35783): replace "restriction values $\ge\rho$" and "restriction values $\lfloor n/2\rfloor+1$" by $\beta^*(L)=\min(\chi(\delta_{n,2}\mathbf 1_L),\lfloor n/2\rfloor+1)$; junk counts are $|A\cap E^{(2)}|$; members are even stabilizer states; independence clause in general form. Deprecate S35783 with `superseded_by: S36030`.
- **F12** (Prop 1.3 item 5): "$2K_0\ge n+2$" holds for even $n$ only; $2K_0\ge n+1$ is what is true, and it suffices.

Status recommendations for the coordinator:
- S35780: confirmed after F1-F5; add this file to `proofs`.
- S35781: confirmed.
- S35782: confirmed after F7.
- S35783: superseded by S36030.

## Hand-back

Referee 08 of line 01, round 54: `attacks/round54-second-layer/08-referee-01.md`. Ids used: S36030; S36031-S36059 are free.
1. **S35780 (cap $\Sigma^\flat$): Correct with fixes F1-F5.** The Statement is true; every item (I1)-(I7) checks at every flat and split.
   - F1: four of the six numerical bounds in the proof of $12\cdot2^{m/32}\sqrt{1+m/16}\ge m$ are false ($h(12)=20.587$, $h(28.3)=36.86$, $h(32)=41.57$, $h(41.6)=56.06$). The inequality is true; corrected chain in 2.3.
   - F2: (I5)(ii) is unconditional and was never checked; it holds (2.4).
   - F3: the per-term junk check was missing; it holds.
   - F4: Corollary 1.4 is right only with (I5) at support level. With the example character phases, (I5)(i) evaluated on the states already fails at $\mathrm{Even}\cap\{x_1=0\}$, so drop the phases ((I7) holds for any states with support Even).
2. **Layer-3 remark (S35780 Description): Wrong as written.** $12\cdot2^{m/64}\sqrt{1+m/32}<m$ for every integer $19\le m\le154$ (e.g. $20.59<24$ at $m=24$). The conclusion is still true, the $O(\log n)$ cap at layer 3, for $n\ge60$: corrected proof in 2.6, using $s\ge\max(K_0,2^{m/32})$. Not PROVED until that proof replaces the old one.
3. **S35781 (DR): Correct.** It is a two-line corollary of S35660(i); NORM-BASED. Its exclusion of $\Sigma^\flat$ needs $K_0=o(n^2/\log n)$ (F6).
4. **S35782 ($\Sigma^\sharp$, $\frac{3n}2+O(\log n)$): Correct with fix F7.** The proof omits the (I5) check and the per-term junk check for the halves; both are immediate (2.8).
5. **S35783 (Q-DR): Gap, not well posed.** With value $\lfloor n/2\rfloor+1$ at every flat, real decompositions violate (I1) at $L=\{y\}$, so a yes does not give R2. With the true values it is equivalent to R2. Corrected question with $\beta^*(L)=\min(\chi(\delta_{n,2}\mathbf 1_L),\lfloor n/2\rfloor+1)$, under which a yes gives R2, R2 does not give a yes, and both caps stand: `attacks/round54-second-layer/cards-08/S36030-Q-DR-capped-restriction-values.md`. Recommend deprecating S35783 with `superseded_by: S36030`.
6. Section 1.1, Prop 1.1: Correct. Transfer of S35611/S35660 to layer 2 verified line by line. Minor fixes F8 ("active" must mean $A_t\cap\{x_i=1\}\ne\emptyset$), F9, F10, F12. (I4) and (I5) rest on S35611 and S35660, which are themselves unrefereed.
7. Not in the system: aligned partners S35661 (listed in the brief), and admissible maps other than restriction to flats (S32862). Corollary 1.4 should say so.
8. Confirmed: the probability estimate in Lemma 1.2, the expansion cost $s\ge2^{m/16}$, $U_y=\{y\}$, the DR violation of $\Sigma^\flat$ at $\mathrm{Even}\cap\{x_1=0\}$, and the count $K_0+n+R$. No counterexample to any Statement.
