# Round 59, referee 14: line 11 (beyond the mod-4 wall)

Status: DONE. Every proof re-derived by hand; no Bash, no code, no numerics, nothing 2-adic. No Statement is wrong, no Gap, no new cards.
- **Correct:** S39021, S39022, S39025, S39026.
- **Correct with fixes** (Description or route-file wording only):
  - S39020: Lemma 1, Theorem 2 and the small cases check. The "three channels" reading overreaches. It holds for terms complete on the set of units a map reads. A term missing $\ge3$ units of $C$ carries weight-$\ge5$ data (signs, and from 4 missing units also entanglement and kill status under weight-5 maps) that its weight-$\le3$ slices do not fix (explicit examples, §1.1). Also, the reason round-58 consequences hold for relaxed families is that their maps lie in $\mathfrak M_3$ (referee 08), not Theorem 2.
  - S39023 (NORM-BASED): Statement and arithmetic right. "Fixed $r_0$ at $j=1$ *is* $\lambda(r_0)>\frac12$" must read "*is implied by*".
  - S39024 (conjecture): well posed, not a witness form, implied by CG. Three fixes:
    - check (4): "$f_4$-growth is implied by $\lambda(3)>\frac12$" holds at $j=1$ only;
    - check (8) is false for $\Pi=GL_m(\mathbb F_2)$, which is a $\rho_{m-1}$-family (§1.5);
    - add the S38721-type split: CG$_\theta$ = TG$'$ $\wedge$ relaxed growth at high steps.
- TG$'$, PBIL and CG are not proved; the window is unchanged.

## 0 Inputs read

- Round 59: `00-brief-wave2.md`, `00-brief.md`, `README.md`; `11-weight-five.md` in full; all seven cards in `cards-11/` in full; `02-entangled-regime.md` in full; `08-referee-02.md` in full (R1, R2, R3, R4, S38850, S38851 as stated there); `cards-02/S38642`, `cards-02/S38646` in full; `cards-05/S38763` in full; `04-calibration-adversary.md` lines 1-69 (S38720 and Lemma 3 = S38721).
- Round 58: `01-near-full-rigidity.md` in full (Lemma C = S38250, Theorems F, S = S38251, S38252, Prop B = S38253); `08-referee-03.md` lines 1-60 (S38331, RB = S38332).
- Round 57: `02-increment-law.md` in full (Theorem D = S37700); `cards-16/S38190` in full.
- Not opened:
  - the card files S38250-S38253, S38330, S38334, S38605, S38850, S38851 (used as stated in the route and referee files that reproduce them);
  - the ledger.
- Private folders untouched.

## 1 Checks

### 1.1 S39020 (cube lemma, termwise weight-3 determinacy, three channels)

**Lemma 1 (cube lemma), re-derived.**
- From $M=\{l\}$: $O'_lv=O_lv$. Put $g_l=O_l^{-1}O'_l$. This needs $O_l$ invertible, i.e. a *nonzero* scalar times a Pauli; that is implicit in the route and true in the application ($O^t_l=i^{\lambda_l}Q_l$). Then $g_l$ is a scalar times a Pauli with $g_lv=v$.
- Paulis commute or anticommute, so $g_lO_k=\varepsilon_{lk}O_kg_l$ with $\varepsilon_{lk}=\pm1$.
- From $M=\{l,k\}$: $O'_lO'_kv=O_lg_lO_kg_kv=\varepsilon_{lk}O_lO_kv$, and $O_lO_kv\ne0$. Hence $(-1)^{b'_{lk}}\varepsilon_{lk}=(-1)^{b_{lk}}$. Commutation of the $O'$ forces $\varepsilon_{lk}=\varepsilon_{kl}$, so the order convention is harmless.
- Triple: $O_1g_1O_2g_2O_3g_3v=\varepsilon_{23}O_1g_1O_2O_3v=\varepsilon_{12}\varepsilon_{13}\varepsilon_{23}O_1O_2O_3v$. The signs cancel pairwise against the $b'$. ✓

**Theorem 2, re-derived.**
- Representation. From the normal form $t=\kappa\sum_{x\in P_t}i^{a(x)}|x\rangle U|\tau(x)\rangle$, take the affine coordinates $y=1_L$ of $O_I$ ($x(y)=e_i+\sum y_l(e_i+e_l)$). Then $\tau(x(y))=\tau(e_i)+\sum y_lv_l$, and $a=a_0+\sum\lambda_ly_l+2\sum b_{ll'}y_ly_{l'}$. So $t_{x(L)}=(-1)^{B(L)}\prod_L(i^{\lambda_l}Q_l)\,t_{e_i}$ with commuting $Q_l$ (S38642). ✓
- The listed points are $x(L)$ for $|L|\le2$: $e_i$, the $e_l$, and $e_i+e_l+e_k$. ✓
- Inductive step. For $|L|\ge3$ write $L=L'\sqcup\{l_1,l_2,l_3\}$. Then $B(L'\cup M)-B(L')=B(M)+\sum_{l\in M}\beta_l$ with $\beta_l=\sum_{k\in L'}b_{lk}$, so the slices over $L'\cup M$ form a cube with base $v=t_{x(L')}$ and operators $(-1)^{\beta_l}O_l$. $v\ne0$ because $x(L')\in O_I\subseteq P_t$. Strong induction gives agreement at $|M|\le2$, and Lemma 1 gives the triple. ✓
- The hypothesis $P_t,P_{t'}\subseteq O$ is superfluous: $O_I\subseteq P_t$ whenever $I\subseteq S_t$. It is harmless.

**Small cases by hand.**
- $|I|=3$: $O_I$ has 4 points, all listed ($e_i,e_l,e_k,e_i+e_l+e_k$). The claim is trivially true.
- $|I|=5$: 11 of the 16 points of $O_I$ are listed. The 5 unlisted points are the four weight-3 points avoiding $i$ ($|L|=3$, $x(L)=\sum_Le_l$) and $1_I$ ($|L|=4$).
  - Scalar case ($R=\emptyset$): $t(x(y))=\kappa i^{\lambda\cdot y}(-1)^{\sum b_{lk}y_ly_k}$. The data at $|y|\le2$ fix $\kappa$, $\lambda$ (mod 4) and $b$, hence all 16 values. ✓
  - Twisted case, $R$ one qubit, $u=t_{e_i}=|0\rangle$. Let $t$ have $Q_l=X$ for all $l$, and $t'$ have $Q'_l=Y$ with $\lambda'_l=\lambda_l-1$ (so the unit slices agree: $i^{\lambda_l-1}Y|0\rangle=i^{\lambda_l}|1\rangle$). Then $g_l\propto Z$, $\varepsilon_{lk}=-1$, and the pair slices force $b'=b+1$. At $|L|=3$: $t'$ gives $(-1)^{\sum b+3}i^{\sum\lambda-3}Y|0\rangle=(-1)^{\sum b}i^{\sum\lambda}|1\rangle$, which is $t$'s value. ✓
- Sharpness: $\mathrm{CZ}_{lk}$ on $C$ ($l,k\in I\setminus i$) fixes every unit slice and flips the slice at $e_i+e_l+e_k$. So weight 1 alone does not suffice. ✓

**Corollary 3 ("three channels"): precise for complete terms; overreaches as worded.** The first sentence is right as stated: for $t\in T_I$ (that is, $I\subseteq S_t$) and $F$ factoring through $R_I$, $Ft$ is a function of the weight-$\le3$ slices on $I$, because $R_It$ has $C$-support exactly $O_I$. The conclusion "weight $\ge5$ enters only through (A) or (B)", and channel (B)'s "each $t_x$ with $|x|\ge5$ is the multiplicative extension of weight-$\le3$ data", are stated without that scope in the Status, the hand-back, the README and the card Description. Three corrections follow.

*(i) Incomplete terms carry their own weight-$\ge5$ data (PROVED here).* Let $x\in P_t$ have support $A\sqcup B$ with $A\subseteq S_t$ and $\emptyset\ne B\subseteq C\setminus S_t$. Adding an even number of units of $A$ shows that $1_B$ (if $|A|$ is even) or $e_a+1_B$ (if $|A|$ is odd) lies in $P_t$. Since $P_t\subseteq O$ and no unit outside $S_t$ lies in $P_t$, we get $|B|\ge2$.
- **At most 2 missing units:** the term is determined by its weight-$\le3$ slices.
  - With 1 missing unit, $P_t=O_{S_t}$, and Theorem 2 applies with $I=S_t$.
  - With 2 missing units ($B$ the missing pair), either $P_t=O_{S_t}$ or $P_t=O_S\cup(1_B+O_S)$.
  - In the second case use the frame with base $e_i$ and directions $e_i+e_l$ and $1_B$. Every base, single-step and pair point has weight $\le3$ ($e_i+1_B$, $e_l+1_B$, $e_i+e_l+e_k$), and the cube induction goes through verbatim.
- **3 missing units, $|B|=3$:** $P_t=O_S\cup(1_B+E_S)$, with $E_S$ the even strings of $S$.
  - Its points of weight $\le3$ are those of $O_S$ and the single point $1_B$.
  - $t'=\mathrm{CZ}_{a,b}\,t$ ($a\in S$, $b\in B$) has every slice of weight $\le3$ equal to $t$'s.
  - It differs at $1_B+e_a+e_s$ (weight 5).
- **4 missing units, $|B|=4$:** $P_t=O_S\cup(1_B+O_S)$, and the second coset has minimum weight 5. Take $t=\sum_{x\in P_t}|x\rangle|0\rangle_R$ ($r_t=0$) and $t'=\Lambda_{b_1}(X_R)\,t$ ($b_1\in B$).
  - $t'$ is a stabilizer state, and its slices agree with $t$'s at every weight $\le4$.
  - $r_{t'}=1$.
  - The weight-5 two-point map $\langle e_i|-\langle1_B+e_i|$, which is legal for $W_m$ (S38250), kills $t$ but not $t'$.

So **kills, entanglement and frames are weight-3 data only for terms complete on (or missing at most two units of) the set a map reads.** This matters in exactly the regime the line's Obstruction points to:
- Theorem F(a),(e) allow each term to miss up to $\approx\sqrt\delta\,m$ units, and $\sum_t(m-n_t)\le m\Delta$ allows every term to be incomplete.
- A restriction to $|I|=\lceil m^\theta\rceil$ units meets up to $|I|\Delta\gg K$ (term, missing unit) incidences.
- The Obstruction's "each a degree-$\le m^\theta$ consistency condition on the weight-$\le3$ data of the terms" therefore holds for the complete part only. The off-hull slices of incomplete terms are a further termwise source of weight-$\ge5$ information (call it channel (C)).

*(ii) Misattributed explanation.* Reading (1) and the card say Theorem 2 "explains why every termwise stall consequence (S38251, S38252) holds for relaxed families". The reason is different: the proofs of S38251 and S38252 use only maps in $\mathfrak M_3$ (they factor through $\Pi_{B_3}$), so they bound $\rho_3$ (referee 08 §1.2, §1.7). Two examples show these quantities are not weight-3 data in general:
- $r_t$ is not weight-3 data for an incomplete term (example in (i));
- $n_t$ is unit data, so it is weight-1 data.

Theorem 2 adds something else: *for complete terms* the bounded quantities are themselves weight-$\le3$ data.

*(iii) (A) and (B) are one hypothesis.* $F\Phi=\sum_tc_tFt$, so legality (A) is the coefficient identity (B) pushed through $F$. "Weight $\ge5$ enters only through (A) or (B)" is then a tautology: the vanishing is a property of $\Phi$, and $\Phi$ enters only through $\Phi=\sum c_tt$. The non-tautological content of Corollary 3 is the termwise determinacy, and that content is correct with the scope of (i). The route's own Reading (2) ("on the complete part") has the right scope. Status (i), the hand-back, the README row and the card Description do not.

**Verdict S39020: Correct with fixes.** Statement right and proof complete. Description and route-file reading need the completeness scope, channel (C), and the $\mathfrak M_3$ attribution (§3, fix 1).

### 1.2 S39021 (weight-5 legality maps, 1/9 gain law, barrier)

**(a) The three maps.**

*$D=\langle e_i|\otimes I-\langle1_I|\otimes Q$.*
- It is $F_{i,1_I,Q,-1}$ of Lemma C. Admissibility does not depend on $|x|$: by frame matching, $t_{e_i}-Qt_{1_I}$ is $(I-\mu P)t_{e_i}$ or a single state.
- $D\Phi=\Psi-W(1_I)Q\Psi=\Psi$.
- $f_4(e_i)=f_4(1_I)=1$ ($|1_I|=5\equiv1$), so $D(f_4\otimes\Psi)=(I-Q)\Psi$, which is $0$ for $Q=I$. ✓

*The product bra $\phi$.*
- In the $y$-coordinates of $O_I$, $\phi=\bigotimes_s(|0\rangle+\bar\zeta_s|1\rangle)$ with $\zeta_s\in\{\pm1,\pm i\}$, transported by the affine bijection $y\mapsto x(y)$ (CNOTs and an $X$). So $\phi$ is a stabilizer state.
- $\langle\phi|W_m\rangle=1+\sum\zeta_s=1+(i-i+1-1)=1$.
- Weights on $O_I$ are $1,1,3,3,5$ for $|L|=0,\dots,4$. So $\langle\phi|f_4\rangle=1+\sum\zeta+\prod\zeta=1+0+(i)(-i)(1)(-1)=0$. ✓

*The folds $N^\pm=(\langle00|\pm\langle11|)_{ab}$.*
- $\langle00|\pm\langle11|$ is a stabilizer bra, so the folds are admissible.
- $\langle11|_{ab}W_m=0$, so $N^\pm\Phi=W_{m-2}\otimes\Psi$, with rank $\ge g$.
- $\langle00|f_4=\sum_{|y|\equiv1}|y\rangle$ and $\langle11|f_4=\sum_{|y|\equiv3}|y\rangle$. Their sum is the uniform state on the odd coset. Their difference is $-i\sum_{\rm odd}i^{|y|}|y\rangle$: at $|y|\equiv1$ it is $-i\cdot i=1$, at $|y|\equiv3$ it is $-i\cdot(-i)=-1$. Both are stabilizer states, so $\chi(N^\pm(f_4\otimes\Psi))=g$. ✓
- The folds are rank-preserving for both $W$ and $f_4$. They "collapse" $f_4$ only in the sense that the image is a stabilizer state, which is exactly what the Statement says.

**(b) The $\frac19$ law, re-derived with constants.**
- Lemma C(i) holds for any spanning set, with no need for $c_t\ne0$. Each map in the mixture maps $\Phi$ to $\Psi$, using $W(1_I)=0$ for all four $\alpha$. So $\Delta\ge\sum_t\Pr[t\text{ killed}]$.
- $\langle e_i|$, with probability $\frac59$: it kills $t$ iff $i\notin S_t$, which has probability $1-\nu_t$.
- Five-point maps, with probability $\frac49$, given $I\subseteq S_t$.
  - $\tau_t(1_I)=\tau_t(e_i)+\sum_s\tau_t(e_{l_s})$, an odd affine combination.
  - So Lemma C(iii) with $Q=I$ kills for exactly one of the four $\alpha$ iff $\sum_sv_{l_s}=0$, where $v_l=\tau_t(e_l)+\tau_t(e_i)\in D_t$ and $|D_t|=|\tau_t(P_t)|=2^{r_t}$.
  - Zero-sum tuples in $[N]^4$, $N=n_t-1$: their number is $\frac1{|D_t|}\sum_\chi(\sum_l\chi(v_l))^4\ge N^42^{-r_t}$ (real characters, fourth powers).
  - Tuples with a repeated index number $\le\binom42N^3$.
  - Dividing a nonnegative count by $(N)_4\le N^4$ gives conditional probability $\ge2^{-r_t}-\frac6N$. If the count bound is negative, the inequality is trivial. ✓
- $\Pr[I\subseteq S_t]=\frac{(n_t)_5}{(m)_5}$.
  - For $n_t\ge5$, each factor $\frac{n_t-k}{m-k}\ge\nu_t-\frac km$, so the ratio is $\ge(\nu_t-\frac4m)^5\ge\nu_t^5-\frac{20}m$.
  - $\frac{(n_t)_5}{(m)_5}\cdot\frac6{n_t-1}=\frac{6n_t(n_t-2)(n_t-3)(n_t-4)}{(m)_5}\le\frac6{m-1}\le\frac{19}m$.
  - The two error terms are bounded separately, so the sign of $2^{-r}-\frac6N$ does not matter.
- Total: $\Pr\ge h(\nu_t)-\frac{39}{9m}$ with $h(\nu)=\frac59(1-\nu)+\frac192^{-r}\nu^5$. Since $h'=\frac59(2^{-r}\nu^4-1)\le0$, $h\ge h(1)=\frac192^{-r}$. And $\frac{39}{9}<5$.
- $n_t\le4$: $\frac59(1-\frac4m)\ge\frac5{12}>\frac19$ at $m\ge16$.
- Summing over $t$ gives the Statement. ✓

Remarks on (b):
- No parity projection is needed.
- The weight-5 vanishing is used only to make the four maps legal. As the card says, the law is S38252's with a worse constant.

**(c) Barrier.**
- $t_\pi=\sum_x|x\rangle|\pi x\rangle|0\rangle$ is maximally entangled across $C|R'$, so $\langle\varphi|_Ct_\pi\ne0$ for every nonzero $\varphi$. Hence neither $\phi$ nor the folds kill any member: in $N^\pm t_\pi$ the strings $\pi(y,00)\ne\pi(y,11)$ give distinct basis vectors. ✓
- $\langle e_i|+\alpha\langle1_I|\otimes Q$ kills $t_\pi$ only if the $X$-part of $Q$ is $\pi(1_I+e_i)$ on $R'$, so the count is $\max_{v\ne0,w}|\{\pi:\pi v=w\}|$. ✓
- Route Prop 6(ii) (S38334, S38605(d)) is cited, not re-derived here. It is not in the card's Statement.
- The barrier is scoped as the card scopes it: unkillable families meet these kill inequalities. It says nothing about families of intermediate $r$.

Wording: "the bra of (a)" in (c) should name $\langle\phi|_C$, since $D$ is also "of (a)" and does kill members when the $X$-part of $Q$ is $\pi(1_I+e_i)$.

**Verdict S39021: Correct** (one wording precision, §3 fix 2).

### 1.3 S39022 (mass law in every stabilizer basis)

**Definitions.** $s_U(v)=|\{\lambda:(I_C\otimes\langle\lambda|U^\dagger)v\ne0\}|$ is the support of the $R$-marginal in the basis $\{U|\lambda\rangle\}$. For $v=\Psi$ on $R$ it is $|\mathrm{supp}\,\psi|$, with $\psi_\lambda=\langle\lambda|U^\dagger\Psi\rangle$. $\beta_U(\Psi)\ge\chi(\Psi)$ because $\Psi$ is a combination of $\beta_U$ stabilizer states $U|\lambda\rangle$. Well defined. ✓

**(a), re-derived.** Write $\Theta=\sum_ta_tt$. For $\psi_\lambda\ne0$:
- $u_{t,\lambda}=(I\otimes\langle\lambda|U^\dagger)t$ is a stabilizer state on $C$ or $0$ (contraction with a stabilizer bra, (F1)).
- $\psi_\lambda^{-1}\sum_ta_tu_{t,\lambda}$ agrees with $W_m$ at every $|x|\le r$. It is a combination of the nonzero $u_{t,\lambda}$, so their number is $\ge\iota_r(m)$.
- Double counting the pairs $(t,\lambda)$ with $u_{t,\lambda}\ne0$ gives $\sum_ts_U(t)\ge\iota_r(m)s_U(\Psi)$.
- $\iota_m(m)=\chi(W_m)=\lceil m/2\rceil$ ([[S0030]]). ✓

No coefficient condition is needed, and $r\le m$ is only notational.

**(b).**
- Every slice $t_x$ lies in $\mathrm{span}\{U|\lambda\rangle:u_{t,\lambda}\ne0\}$. So $2^{r_t}=\dim Y_t\le s_U(t)$, with equality iff $Y_t$ is spanned by basis vectors. ✓
- Single frame: every slice is a multiple of some $U|\lambda\rangle$, so equality holds. Also $\Psi=\sum a_tt_{e_i}$ is a combination of $\le|T^{(i)}|$ basis vectors, so $s_U(\Psi)\le|T|$ (this is card (c)). ✓

**(c).** At a stall, $\frac1{|T|}\sum s_U(t)>\frac{\lceil m/2\rceil}{1+\delta}\frac{\beta_U}{\chi}\ge\frac m{2(1+\delta)}$, and a single-frame stall has $\beta_U(\Psi)\le|T|<(1+\delta)\chi(\Psi)$. ✓ The fidelity remark: for unit $\Psi$, $\beta_U\ge1/F_U$, so a single-frame stall needs $F_U(\Psi)>\frac1{(1+\delta)\chi(\Psi)}$. ✓

**Small cases.**
- $m=3$, $\Psi=|0\rangle$, $T=\{(|e_1\rangle+|e_2\rangle)|0\rangle,\ |e_3\rangle|0\rangle\}$, $U=I$: $\sum s=2=\iota_3(3)\cdot1$. Tight. ✓
- Referee 08's three affine-line terms for $\Psi=|0\rangle+|1\rangle$ ($m=3$): $\sum s=6\ge2\cdot2$. ✓
- $T\otimes T=t_1+\omega t_2$, with $t_1=|00\rangle+i|11\rangle$ and $t_2=|01\rangle+|10\rangle$ (check: $\omega^2=i$). Here $s(t_1)=s(t_2)=2$, and the analogue of (a) with $T$ in place of $W$ reads $4\ge\chi(T)\beta(T)=4$. Tight, as the route says. ✓
- Generalization of S38851(c): with (b)'s equality, (a) at $r=m$ is exactly $\sum2^{r_t}\ge\lceil m/2\rceil|\mathrm{supp}\,\psi|$. ✓

**The "jump at weight 5" reading.** The factor in (a) is $\iota_r(m)$:
- 2 for $r\in\{3,4\}$, $m\ge4$ (R3, via $f_4$);
- $\to\infty$ for $r=5$ (R4, Ramsey rate);
- $\lceil m/2\rceil$ for $r=m$.

So "jumps from 2 to unbounded at weight 5" is right qualitatively. For any fixed $m$ the value $\iota_5(m)$ may still be small. The reading that stalls absorb the factor through frame misalignment (large $s_U$ without entanglement) is correct, and (a) contradicts no stall.

**Verdict S39022: Correct.**

### 1.4 S39023 (weight-local growth from S37700, NORM-BASED)

**Inputs.**
- R1 (referee 08 §1.7): for $m\ge r$, $\rho_r(m;\Psi)\ge\chi(W_r\otimes\Psi)$. Restrict a minimizing family with $\langle0|$ on $m-r$ units; every string of the sub-block has weight $\le r$. ✓
- S37700 (Theorem D, round 57): $\chi(\Psi\otimes W_r)\ge(r^2g)^{2/5}2^{-c\sqrt{\log(rg)}}$ for $r\ge8$ and every $\Psi\ne0$, with $c$ absolute.
- Uniformity in $\Psi$: $2^{-c\sqrt{\log(rg)}}=(r^2g)^{-c\sqrt{\log(rg)}/\log(r^2g)}$, and the exponent is $\le c/\sqrt{\log r}$ for every $g\ge1$. So "$(r^2g)^{2/5-o(1)}$ with $o(1)\to0$ as $r\to\infty$ uniformly in $\Psi$" is right, and the card's caveat about uniformity can be dropped.

**Arithmetic.** Let $g\le r^{4/3-\eta}$.
- $(r^2g)^{2/5}/g=r^{4/5}g^{-3/5}\ge r^{4/5-\frac35(\frac43-\eta)}=r^{3\eta/5}$.
- $rg\le r^{7/3}$, so the loss is $\ge2^{-c'\sqrt{\log r}}$.
- So the ratio is $\ge r^{3\eta/5}2^{-c'\sqrt{\log r}}\ge2$ for $r\ge r_\eta$ (take $r_\eta\ge8$). ✓

**$j=1$.** $g=\lceil m/2\rceil\le m$, and $r\ge m^{3/4+\eta}$ with $\eta<\frac14$. Apply the theorem with $\eta'=\eta$:
- $r^{4/3-\eta}\ge m^{(3/4+\eta)(4/3-\eta)}=m^{1+\frac7{12}\eta-\eta^2}\ge m\ge g$ for $\eta<\frac7{12}$.
- $r\ge m^{3/4}\to\infty$.
- So $\rho_r(m;W_m)\ge2\lceil m/2\rceil$. ✓
- For $r>m$ (outside the card's range $m\ge r$) the claim still holds: $\rho_r=\gamma(m,m)\ge m^{6/5-o(1)}$ (S37385).

**Readings.**
- "CG$_r$ at every step with $r_j\le r^{4/3-\eta}$" holds for $\delta\le1$. ✓
- In the window, $r_j\ge m^{4/3-o(1)}$ needs $r\ge r_j^{3/(4-3\eta)}>m$, so nothing is gained there. ✓
- "Cutoff $m^\theta$ lowers the reachable rank to $m^{4\theta/3}$" is a correct reading of the tools.
- One error. "Fixed $r_0$ at $j=1$ **is** $\lambda(r_0)>\frac12$" (card Description, route §1.4 Reading (1), §2 first paragraph) is wrong as an equivalence.
  - R1 gives only $\rho_{r_0}(m;W_m)\ge\gamma(r_0,m)$, so $\lambda(r_0)>\frac12\Rightarrow$ CG at $j=1$.
  - The converse would need $\rho_{r_0}(m;W_m)\le\gamma(r_0,m)(1+o(1))$, which is not known.
  - Referee 08 wrote "implied by". Fix 3.

**Verdict S39023: Correct with fixes** (NORM-BASED; Statement and proof right; Description wording).

### 1.5 S39024 (Conj CG$_\theta$): well posed, restatement checks

**Well posed.**
- $\rho_r$ is a minimum over finite sets and is finite: an optimal decomposition of $W_m\otimes\Psi$ qualifies.
- $\theta\in(0,1)$, $\delta$, $\epsilon$ and $m_0$ are explicit; the $j$-range and the cap are those of S38190 verbatim.
- $1\le\lceil m^\theta\rceil\le m$ for every $m\ge1$, so R1 applies at the cutoff. ✓

**Implications (all re-checked).**
- $\rho_r$ is nondecreasing in $r$. So CG$_{\theta'}\Rightarrow$ CG$_\theta$ for $\theta'\le\theta$ (same constants, once $\lceil m^{\theta'}\rceil\le\lceil m^\theta\rceil$, which always holds). The $\exists\theta$ form is the weakest member.
- CG (S38646) $\Rightarrow$ CG$_\theta$ (S39026).
- Capped TG$_{\lceil m^\theta\rceil}\Rightarrow$ CG$_\theta$ (R1).
- Capped TG$_3\Rightarrow$ capped TG$_{\lceil m^\theta\rceil}$ for $m\ge3^{1/\theta}$ (monotonicity of $l\mapsto\chi(W_l\otimes\Psi)$).
- CG$_\theta\Rightarrow$ TG$'$ (S39025).
- No converse of any arrow is known. "Genuinely weaker than CG": weaker in the sense of implication, yes; no separation is known.

**Witness or growth? Comparison with S38721 and S38763.**
- CG$_\theta$ asks for no map, kernel or decomposition, so the tautology of S38721(i)-(ii) (a collapse witness at a stall is impossible, so its stall form is TG$'$) does not apply. Check (1) is right.
- It does share the *split* of S38721(iii). Call a step *high* if $\chi(W_m\otimes\Psi)\ge\min\{(1+\delta)g,m^{2+\epsilon}\}$. At a non-high step CG$_\theta$ fails, since $\rho\le\chi$. Hence
$$\text{CG}_\theta\iff\text{TG}'\ \wedge\ \big(\rho_{\lceil m^\theta\rceil}\ge\min\{(1+\delta)g,m^{2+\epsilon}\}\text{ at every high step}\big),$$
and S39025 uses the hypothesis only at non-high steps, as in S38721(v).
- The difference from BK$^*_{\rm high}$: the high part here is *relaxed growth where the true rank grows*. A proof by contradiction from a *relaxed* small family (size $<\min\{\cdot\}$, weight-$\le m^\theta$ identities only) proves it automatically.
- So CG$_\theta$ is the growth statement at **relaxed** stalls. It is a statement about all relaxed families of a size range, the kind S38721's Decision asks for, and it is not TG$'$ in disguise.
- It is **never easier than TG$'$**: a relaxed stall has strictly fewer hypotheses than a true stall. Its role is to name the exact target of weight-$\le m^\theta$ arguments, not to shorten the chain.
- PBIL (S38761, S38763) is likewise a strengthening of TG$'$ reached by restart telescoping. CG$_\theta$ and PBIL are incomparable as far as I can see.
- At $j=1$ the surplus is visible for small $\theta$. TG$'$ at $j=1$ is a theorem (S37385), while CG$_\theta$ at $j=1$ is proved here only for $\theta>\frac34$ (S39023). For $\theta\le\frac34$ no result I checked covers it (S37700 needs $\theta\ge\frac34$): by R1 it is implied by $\gamma(\lceil m^\theta\rceil,m)\ge(1+\delta)\lceil m/2\rceil$, the S38721(iv) pattern. Because $\theta$ is existential, a prover may take $\theta>\frac34$, so this is a calibration, not a defect.

**Restatement checks of the card (route §2 checks 1-8).**
1. ✓ (see above).
2. ✓ in the card ("at least as strong as TG$'$"). The route's "*Stronger than TG$'$*" should read "at least as strong (no separation known)", the same fix referee 08 made for CG. "Implied by capped TG$_3$" needs $m_0\ge3^{1/\theta}$.
3. ✓: $\iota_{\lceil m^\theta\rceil}(m)\ge\lceil\lceil m^\theta\rceil/2\rceil\ge\lceil m^\theta/2\rceil$ (R3).
4. **Fix.** $f_4(1_I)=1\ne0$ at weight 5, so $f_4$ is not an imitator once $\lceil m^\theta\rceil\ge5$ ✓, and CG$_4\Rightarrow$ CG$_\theta$ there ✓. But "$f_4$-growth, open and implied by $\lambda(3)>\frac12$" holds at $j=1$ only. In the tower, $f_4$-growth follows from *capped TG$_3$* by R2 ($\chi(W_3\otimes\Psi)\le\chi(f_4\otimes\Psi)$).
5. ✓ as a sanity check only. For a single magic qubit the cutoff relaxes nothing.
6. ✓. With $r=\lceil m^\theta\rceil$, $r^{4/3-\eta}\ge m^{\frac43\theta-\theta\eta}\ge m^{\frac43\theta-\eta}$; $j=1$ is covered iff $\frac43\theta-\eta>1$.
7. ✓.
8. **Fix: false as a blanket statement.** It holds for window-size families, w.h.p. (below). For the family S38253(ii) actually names, $\Pi=GL_m(\mathbb F_2)$ (kill bound $|\Pi|/(2^m-1)$), it fails:

*Claim (PROVED here).* Let $m\ge2$, $r\le m-1$, and $\Psi=\psi\otimes|0\rangle_{R\setminus R'}$ with $\psi\ne0$ on $R'\cong\mathbb F_2^m$, $\psi(0)=0$ and $\sum_y\psi(y)=0$. Then $\{t_\pi\}_{\pi\in GL_m}$ spans a vector agreeing with $W_m\otimes\Psi$ at every $|x|\le r$.
*Proof.*
- $\langle x|_C\sum c_\pi t_\pi=\sum_y M(y,x)|y\rangle|0\rangle$ with $M=\sum_\pi c_\pi P_\pi$, where $P_\pi$ is the permutation matrix of $\pi$ on $\mathbb F_2^m$.
- Every $P_\pi$ fixes $0$, and $GL_m$ is 2-transitive on $X=\mathbb F_2^m\setminus0$. So $\mathbb C^{\mathbb F_2^m}=2\cdot\mathbf 1\oplus V$ with $V$ irreducible, and the image of $\mathbb C[GL_m]$ is $\{a\oplus A:\ A\mathbf 1_X=a\mathbf 1_X,\ \mathbf 1_X^{\!\top}A=a\mathbf 1_X^{\!\top}\}$.
- Required: $a=0$ (column $x=0$, since $W(0)=0$); column $x$ equal to $W(x)\psi$ for $1\le|x|\le r$; zero row and column sums.
- The constrained columns have sums $\sum\psi=0$ or $0$. Choose the free columns ($|x|>r$, nonempty since $r<m$) with zero column sums and row sums $-m\psi(y)$. This is possible because $\sum_y m\psi(y)=0$.
- At $r=m$ there are no free columns, and the row sums force $\psi=0$. This is consistent with S38851. $\square$

The family has $\approx2^{m^2}$ members, far above the window, so the claim is no counterexample to anything. It does show that the weight-$\le m-1$ identities plus every kill inequality are jointly satisfiable by an unkillable family.

*Window sizes (PROVED here, strengthening S38851(d) to sub-families).* Let $\Pi$ be uniform random with $|\Pi|=K\le2^{m/4}$, and let $\Pi'$ be the support of $c$, of size $k\ge2$. At a fixed weight-3 point the values $\pi x$ are i.i.d. uniform on $N=2^m-1$ points, so $\Pr[\text{no singleton fibre}]\le(\frac{ek}{2N})^{k/2}$. A union bound over supports gives
$$\sum_{k\ge2}\binom Kk\Big(\frac{ek}{2N}\Big)^{k/2}\ \le\ \sum_{k\ge2}\Big(\frac{e^{3/2}K}{\sqrt{2kN}}\Big)^k\ \to\ 0 .$$
If $k=1$, the unit identities fail, since the $\pi e_i$ are distinct. So w.h.p. no coefficient vector makes the family a $\rho_3$-family. ✓

**Verdict S39024: Correct with fixes** (well posed; status `stated`; Description checks 4 and 8 and the split above; route check 2 wording).

### 1.6 S39025, S39026 (reductions)

**S39025.** Let $(\theta,\delta,\epsilon,m_0)$ be CG$_\theta$ constants, $m\ge m_0$, and $j$ in range.
- An optimal decomposition of $W_m^{\otimes(j+1)}=W_m\otimes W_m^{\otimes j}$ spans $\Theta=W_m\otimes\Psi$ exactly, so it is admissible for $\rho_r(m;W_m^{\otimes j})$ for every $r$. Hence $\chi(W_m^{\otimes(j+1)})\ge\rho_{\lceil m^\theta\rceil}(m;W_m^{\otimes j})\ge\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon}\}$.
- The $j$-range and the cap are those of S38190, so TG$'$ holds with $(\delta,\epsilon,m_0)$, and S38191 gives S0023.
- Front matter ($\mathtt{assumes}$ S39024, $\mathtt{concludes}$ S38190) is right.

**Verdict: Correct.**

**S39026.** Let CG hold with $(\delta,\epsilon,m_0,r_0)$, and let $m\ge\max\{m_0,\lceil r_0^{1/\theta}\rceil\}$.
- Then $m^\theta\ge r_0$, so $\lceil m^\theta\rceil\ge r_0$.
- Monotonicity gives $\rho_{\lceil m^\theta\rceil}\ge\rho_{r_0}\ge\min\{\cdot\}$, with the same $j$-range (same $\delta$). ✓
- The Description's "capped TG$_3\Rightarrow$ S39024" needs $m_0$ raised to $\max\{m_0,\lceil3^{1/\theta}\rceil\}$, so that $\lceil m^\theta\rceil\ge3$ in the monotonicity step. Wording only.
- "No converse of any arrow is known" ✓.

**Verdict: Correct.**

### 1.7 Section 1.5 sketches (route only, no cards)

- **(α) Moments.** For constant $\omega$ the piece $\prod_l(1+\omega z_l)$ has $z^L$-coefficient $\omega^{|L|}$, which depends on $|L|\bmod4$. $W$ fixes $|L|=0$ to $1$ and $|L|=4$ to $0$, while $\omega^4=1$. So weight 5 is the first moment symmetric pieces cannot match. ✓ This is consistent with R4, whose Ramsey proof is the rigorous form. The sketch assumes $b^t=0$; it stays SKETCH.
- **(γ) Exact cover.** In a single-frame stall, $t\mapsto\tau_t(e_i)$ maps $T^{(i)}$ onto $\supseteq\mathrm{supp}\,\psi$, with $|T^{(i)}|-|\mathrm{supp}\,\psi|\le K-g=\Delta$. "A bijection up to $\Delta$ exceptions" ✓. No contradiction is claimed. SKETCH.
- **(δ) Norm channel** (NORM-BASED, SKETCH).
  - At one unit, $\|\Psi\|\le\sum|c_t||\kappa_t|\le\sqrt K(\sum|c_t|^2|\kappa_t|^2)^{1/2}$.
  - With $\|t\|^2\ge2^{n_t-1}|\kappa_t|^2$ this gives $\sum|c_t|^2\|t\|^2\ge2^{(1-\eta)m-1}\|\Psi\|^2/K$ when every term is near-full, which is $2^{(1-\eta)m-1}\|\Phi\|^2/(mK)$.
  - The route's displayed order is right up to the factor 2 and the stated exception set. The round-7 Gram barrier assessment is right.
- **(β) Turning the per-fibre count into growth.** No claim is made; the reading is consistent with §1.3.

The Outcome paragraph and §2 "What is still missing" are correct only with the completeness scope of §1.1(i). The "degree-$\le m^\theta$ consistency condition on the weight-$\le3$ data" covers complete terms only. For CG$_\theta$-size reads, incomplete terms contribute their own off-hull data.

## 2 Verdicts

| card | verdict | note |
|---|---|---|
| S39020 cube lemma, weight-3 determinacy | **Correct with fixes** | Lemma 1 and Theorem 2 re-derived; $\lvert I\rvert=3$ trivial, $\lvert I\rvert=5$ checked (scalar case and an $X$-versus-$Y$ twist); parity hypothesis superfluous. The "three channels" reading holds only for terms complete on the read set; terms missing $\ge3$ units carry independent weight-$\ge5$ data (CZ example), and from 4 missing units also independent entanglement and weight-5 kill status ($\Lambda_{b}(X)$ example); terms missing $\le2$ units are determined by weight $\le3$. "Explains why S38251/S38252 hold for relaxed families" misattributed ($\mathfrak M_3$) |
| S39021 weight-5 maps, $\frac19$ law, barrier | **Correct** | all three maps re-derived; $\frac19$ and $\frac{5\lvert T\rvert}m$ re-derived with constants ($\frac{39}{9m}$, $\frac6{m-1}\le\frac{19}m$, $h'\le0$, the $n_t\le4$ case); barrier (c) right, Prop 6(ii) cited only; "the bra of (a)" should name $\langle\phi\rvert$ |
| S39022 mass law | **Correct** | re-derived; tight at $m=3$; generalizes S38851(c) exactly; $T\otimes T$ calibration right |
| S39023 weight-local growth (NORM-BASED) | **Correct with fixes** | arithmetic $r^{3\eta/5}2^{-O(\sqrt{\log r})}$ and $j=1$ exponent $1+\frac7{12}\eta-\eta^2$ checked; uniformity in $\Psi$ holds (caveat removable); "fixed $r_0$ at $j=1$ *is* $\lambda(r_0)>\frac12$" must be "*is implied by*" |
| S39024 Conj CG$_\theta$ | **Correct with fixes** (conjecture) | well posed; not a witness; CG$_\theta\iff$ TG$'\wedge$ relaxed growth at high steps (S38721-type split), never easier than TG$'$; check (4) "$\lambda(3)$" only at $j=1$ (capped TG$_3$ in general); check (8) false for $\Pi=GL_m$ ($\rho_{m-1}$-family), true w.h.p. at window sizes including sub-families |
| S39025 CG$_\theta\Rightarrow$ TG$'$ | **Correct** | same constants |
| S39026 CG $\Rightarrow$ CG$_\theta$ | **Correct** | constants right; "capped TG$_3\Rightarrow$" needs $m_0\ge3^{1/\theta}$ |

No Statement is wrong and there is no Gap, so no new cards are written (ids S39130-S39159 unused).

Status recommendation:
- S39020, S39021, S39022, S39023, S39025 and S39026 may go to `refereed` after the Description fixes below.
- S39024 stays `stated`.
- S39023 keeps its NORM-BASED tag.

## 3 Fixes

Statements are untouched.

1. **S39020** (card Description; route Status (i), §1.1 Corollary 3 and Readings (1), (3), §1.5 Outcome, §2, hand-back; README row 11).
   - (a) Scope the conclusion: "for terms complete on the set of units read by $F$ (more generally, missing at most two units of $C$), $Ft$ is a function of the weight-$\le3$ slices".
   - (b) Add channel (C): "a term missing $\ge3$ units has slices on $P_t\setminus\mathbb F_2^{S_t}$, at weight $\ge5$, not fixed by its weight-$\le3$ slices. Examples: $\mathrm{CZ}_{a,b}$ with $\lvert B\rvert=3$; $\Lambda_{b}(X_R)$ with $\lvert B\rvert=4$, which changes $r_t$ and the kill status under $\langle e_i\rvert-\langle1_B+e_i\rvert$. At a stall such terms may be typical (Theorem F(a), (e)), and restrictions to $\gg1/\delta$ units meet $\approx\lvert I\rvert\Delta$ of them."
   - (c) In (B), "each $t_x$ with $\lvert x\rvert\ge5$ is the multiplicative extension" becomes "for terms with $\mathrm{supp}\,x\subseteq S_t$".
   - (d) Replace "explains why every termwise stall consequence holds for relaxed families" by "those consequences hold for relaxed families because their maps lie in $\mathfrak M_3$ (referee 08); for complete terms the quantities they bound are moreover weight-$\le3$ data".
   - (e) Optional: note that (A) is (B) composed with $F$.
2. **S39021** (c): "the bra of (a)" becomes "$\langle\phi\rvert_C$".
3. **S39023** (card Description; route §1.4 Reading (1) and §2 first paragraph):
   - "fixed $r_0$ at $j=1$ is $\lambda(r_0)>\frac12$" becomes "is implied by $\lambda(r_0)>\frac12$ (R1); the converse is unknown";
   - the uniformity caveat may be replaced by the one-line check of §1.4.
4. **S39024** (card Description; route §2 checks):
   - check (4): "implied by $\lambda(3)>\frac12$" becomes "implied by capped TG$_3$ (R2); at $j=1$ by $\lambda(3)>\frac12$";
   - check (8): restrict to window-size random families ("w.h.p. for $4\le\lvert\Pi\rvert\le2^{m/4}$, including every sub-family by a union bound") and note that $\Pi=GL_m(\mathbb F_2)$ is a $\rho_{m-1}$-family for every $\Psi=\psi\otimes\lvert0\rangle$ with $\psi(0)=0$, $\sum\psi=0$ (size $\approx2^{m^2}$, outside the window);
   - add: "CG$_\theta\iff$ TG$'\wedge$ relaxed growth at high steps; S39025 uses only the stall part; for $\theta\le\frac34$ the surplus includes $j=1$, which S39023 does not cover";
   - route check 2: "Stronger than TG$'$" becomes "at least as strong; no separation known".
5. **S39026** Description: "capped TG$_3\Rightarrow$ S39024" with $m_0$ replaced by $\max\{m_0,\lceil3^{1/\theta}\rceil\}$.

## Hand-back

Referee 14 of line 11 (round 59), file `attacks/round59-bk-star/14-referee-11.md`. Every proof re-derived by hand. No Statement is wrong, no Gap, no new cards (S39130-S39159 unused). No Bash, numerics or 2-adic depth.
- **S39020 Correct with fixes.**
  - The cube lemma and Theorem 2 are right; $\lvert I\rvert=3$ is trivial, and $\lvert I\rvert=5$ was checked, including an $X$-versus-$Y$ twist.
  - The "three channels" reading overreaches. It holds for terms complete on the units a map reads; terms missing $\le2$ units are also determined by weight $\le3$ (PROVED here).
  - Terms missing $\ge3$ units carry weight-$\ge5$ data that weight-$\le3$ slices do not fix (CZ example). From 4 missing units this includes entanglement and the kill status under a weight-5 map legal for $W$ ($\Lambda_b(X)$ example).
  - Such terms may be typical at a stall and at CG$_\theta$-size reads, so the Obstruction's "conditions on weight-$\le3$ data" covers the complete part only.
  - The relaxed-family transfer comes from $\mathfrak M_3$, not from Theorem 2.
- **S39021 Correct.** The maps, the $\frac19$ law and the loss $\frac{5\lvert T\rvert}m$ were re-derived with constants; the barrier is right as scoped.
- **S39022 Correct.** The mass law and single-frame consequence were re-derived, tight at $m=3$; it is the all-frame form of S38851(c).
- **S39023 Correct with fixes** (NORM-BASED). The arithmetic and the $j=1$ cutoff $m^{3/4+\eta}$ check, and uniformity in $\Psi$ holds. Fix: "CG at $j=1$ *is* $\lambda(r_0)>\frac12$" should read "*is implied by*".
- **S39024 Correct with fixes** (conjecture, stays `stated`).
  - It is well posed, not a witness form, and implied by CG, by capped TG$_{\lceil m^\theta\rceil}$ and by capped TG$_3$.
  - Like S38721 it splits as TG$'$ $\wedge$ relaxed growth at high steps, so it is never easier than TG$'$; it is the exact target of weight-$\le m^\theta$ arguments.
  - Check (4): $\lambda(3)$ only at $j=1$.
  - Check (8) is false for $\Pi=GL_m$, a $\rho_{m-1}$-family (PROVED here, size $2^{m^2}$, outside the window); it is true w.h.p. at window sizes, sub-families included.
- **S39025, S39026 Correct** (constants checked; capped TG$_3$ needs $m_0\ge3^{1/\theta}$).
- TG$'$, PBIL and CG are not proved; the window is unchanged.

New cards: none.
