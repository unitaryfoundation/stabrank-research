# Referee 15 on line 12 (round 53, wave 3): uncertainty on faces of giant webs

Referee of `12-uncertainty-giant-webs.md` and `cards-12/` (S35610-S35617). Ids S35720-S35749 reserved for corrected cards (`cards-15/`); none needed, none used.

**Status: DONE. No counterexample; every card statement is correct. S35611, S35614, S35615, S35617 Correct; S35616 Correct with a description fix; S35610, S35612, S35613 Correct with fixes.** The mathematics of Lemma 1.1, Lemma 2.2, Corollary 2.3, Proposition 2.5, Proposition 2.1 and Theorems 2.6, 2.7 checks line by line. One PROVED claim has a real gap: 2.4(c), "the face lever is strictly stronger than S35505". As written it holds only if $\chi(D^{n-1}_2)<cn^2/\log n$, which is open. The fix (heavy-point padding, Section 4) makes it unconditional. The rest are scope and precision fixes: the S35612 description, the Prop 2.5 Reading, the S35616 description, $C\ge1$ in S35610(b), and constants.

## 0 Inputs read

- `00-brief.md`, `00-brief-wave3.md`; `12-uncertainty-giant-webs.md` in full; all eight cards of `cards-12/`.
- Ledger cards S2303, S34730, S34253, S34131; round 52 `68-bounded-E-multiplicity.md` Sections 1.0-1.5 (Lemma 1.3 with the gap argument).
- `09-superlinear-third-layer.md` Sections 0-1.7; cards S35500, S35505.

Notation as in the file: $F_\tau$, $U_y$, $S(y)$, $k(y)$, $N(y)$, traces $P_t$, $\beta(D)=\sum_{j\le3}\binom Dj$, $\mathcal B(s)=2^{12\sqrt{s\log_2(2s)}}$.

## 1 Lemma 1.1 (stabilizer states restricted to flats): Correct

(a) Bit identity: for $k$ ones, $\sum u_j-2\sum_{j<j'}u_ju_{j'}=k(2-k)$. This is $\equiv0$ mod 4 for even $k$ ($4j(1-j)$) and $\equiv1$ for odd $k$ ($1-4j^2$), so $i^{\oplus u_j}=i^{\sum u_j}(-1)^{\sum_{j<j'}u_ju_{j'}}$. Composing the Dehaene-De Moor form $\kappa\,i^{\ell}(-1)^q$ with an affine map gives $i^{b_0}i^{m\cdot z}(-1)^{q'(z)}$ with $q'$ of degree $\le2$. The cross terms $b_0m_iz_i$ are linear and so allowed in $q'$. This is exactly the hypothesis of S2303(2): $a_j=m_j\cdot x+2q_j$, arbitrary complex coefficients, $s\ge1$; S2303 is refereed. Checked.
(b) $S^{\otimes n}$ is diagonal Clifford, so the support is unchanged. On odd $x$, $\frac12(1+i\cdot i^{|x|})=\frac12(1+i^{|x|+1})$ is $0$ for $|x|\equiv1$ and $1$ for $|x|\equiv3$ (mod 4). Checked.
(c) Checked: $\mathbf 1_{w=0}=2^{-c}\sum_b(-1)^{b\cdot w}$, $(-1)^{b\cdot w}=i^{2b\cdot w}$. Implicit step: going from the coordinates $(u,w)$ back to $\phi$ uses that the class of $\mathbb Z_4$-quadratic phases is closed under products and affine changes of variables. Both follow from the identity in (a), whose proof does handle affine compositions. Fix F9: say it in one sentence.
"Exactly" (hand-back item 2, S35611 description): only the inclusion needed by S2303 is proved. The converse (every such phase on a flat is a stabilizer state) is Dehaene-De Moor; it is not used.

## 2 Lemma 2.2, the face lemma (S35611): Correct

(a) Checked line by line.
- Killing hyperplane: for $x\in P$, $\lambda(x-y)=\lambda(x-p)+\lambda(p-y)=0+1$, so $H\cap P=\emptyset$ and $y\in H$.
- Codimension monotonicity: $P\cap W'$ is cut from $W'$ by the same $c$ affine equations.
- On $W'$ every term of $Q$ vanishes ($A_t\cap W'\subseteq P_t\cap H_t=\emptyset$), and so does every term with empty trace. Hence $F=g(y)\delta_y-\sum_Yc_tt$ on $W'\subseteq F_\tau$, whose only weight-3 point is $y$.
- Full terms give one phase each, $X$-terms at most $2^{c_t}$ each (Lemma 1.1(c) on $W'$, with codimension $\le c_t$). $F(y)=g(y)\ne0$ since no term of $Y$ contains $y$. S2303(2) applies with at most $s$ phases ($\mathcal B$ is increasing).
- The support of $F$ lies in the union $\{y\}\cup\bigcup_Y(A_t\cap W)$.
The hypothesis $W\subseteq\mathrm{Odd}$ is not used in (a), so the card's $W\subseteq F_\tau$ is right.
(b) $\mathrm{Full}(U_y)=S(y)$, since a term containing $U_y\ni y$ is in $S(y)$. Ratios: for $t=\kappa_ti^{m_t\cdot z+2q_t}$ on $W'$, $t/s_0=\kappa\,i^{(m_t-m_0)\cdot z+2(q_t-q_0)}$. The entries $-1$ of $m_t-m_0$ are rewritten as $i^{z_i}(-1)^{z_i}$, and the identity of (a) turns $i^{\sum_Dz_i}$ into $i^{\oplus_Dz_i}$ times a quadratic sign. So the ratio is $\kappa i^{L}(-1)^{Q}$ with $L$ linear and $Q$ quadratic. Then $[F\ne0]$ is a Boolean function of $2(k-1)$ bits of degrees 1 and 2, so its degree is $\le3(k-1)$. Its support is $\{y\}$, and RM gives $\dim W'\le3(k-1)$. Checked.
(c) $f\mathbf 1_M$ is supported on $\Lambda_3$ (since $f|_E=0$), and the sieve is exact because the terms are odd. Doubled terms have the same traces, so one hyperplane still kills both copies, and the proof bounds the support by the union of the $Y$-traces, not by the sum over terms. So $1+\sum_Y$ over the original terms is correct. $s\mapsto2s$ is correct. In the degree form, $e_2=[x\in M]$ on $W'\subseteq U_y\subseteq\mathrm{Odd}$, and $h$ has degree $\le3(k-1)+2$ and support $\{y\}$. Checked.
Corollaries 1-4: immediate from (a), (b) with the stated splits. Checked.
Corollary 5: the exponent "$+o(1)$" is loose. The precise form, which Corollary 3 gives, reads: if $K\le n^{1+\epsilon}$, $c_0=\delta\log_2n$ and $\dim U_y/(n^{(1+\epsilon+\delta)/2}\sqrt{\log n})\to\infty$, then $\sigma_{c_0}(y)\ge(1-o(1))\dim U_y$. Fix F6.
Sanity check (mine): at $K=2$, $|S|=1$ the atom bound $K+2|S|+2=6$ of Corollary 2.3 is attained. Take $A_1$ a 6-flat whose hyperplane complement $A_1\setminus A_2$ is the odd vectors on a 6-set, $s_1=\mathbf 1_{A_1}$, $s_2=-\mathbf 1_{A_2}$; their sum is E-free. So the lemma is consistent with the known sharp case.

## 3 Corollary 2.3, group lemma with linear atom dimension (S35612): Correct with fixes

- Proof checked. The kill-all argument in the group setting, Lemma 2.2(c)(b): every term not through $y$ either has empty trace on $U_y$ or is killed on $W'$, so $f=\sum_{S}c_tt$ on $W'$. Then $h=[F\ne0]e_2$ has support $\{y\}$, so $\dim W'\le3|S|-1$ and $\dim U_y\le(K-|S|)+3|S|-1$. Face dimension: $U_y=F_S\cap F_\tau$ is cut from $F_S\ni y$ by 3 equations, so $\dim F_S\le\dim U_y+3$. A $D$-flat holds at most $\beta(D)$ triples, and there is one atom per $S$. Correct.
- Numbers recomputed: $26$; $2\cdot42+93=177$; $3\cdot64+3\cdot130+232=814$; $4\cdot93+6\cdot176+4\cdot299+470=3094$. The comparison with S35223 is also right: at $K=8$ the sum is $271184<349525$, at $K=9$ it is $737560>497664$.
- No gap: the nested scales of S34730 are only needed there because small traces are absorbed in the RM error. With $|G|\le K$ every trace can be killed at one dimension each.
- **Scope fix (F5).** The card's statement covers only the clause of S34730 where $|G|\le K$ ($m'=0$). S34730 also bounds groups with at most $K$ large terms and $m'$ arbitrary small ones. Its classes $(c)_{K,D_1}$ in S34731 and S34732(b),(c) use that form, and the gap argument exists for it. Killing all $m'$ small traces costs $m'$ dimensions, so the card does not replace that form. The description ("the group lemma S34730 with its gap argument replaced") and the file's "This replaces $R_K+3\le6K^K$" should say "in the bounded-size clause". (A hybrid that kills the large traces and absorbs the small ones as in S34730 looks routine. It is not in the file and I did not referee it.)
- `uses` should contain S35611, a proved card whose part (b),(c) is the proof.

## 4 Section 2.4: sharpness, junk, strength (S35613 part a): (a), (b) Correct; (c) Gap, fixed

(a) Checked.
- $\dim A=n-4$, and $L_j$ has codimension $j$ in $A$ for $j\le n-4$: $j$ coordinate conditions plus parity, independent since $j<n-3$.
- $L_{n-3}\cap A=\emptyset$, since its only candidate $\mathbf 1_\tau+e_{a_{n-3}}$ has weight 4.
- $A\setminus\{\mathbf 1_\tau\}=\bigsqcup_jL_j$, split by the first free one.
- $S(y)=\{A\}$, $U_y=A$, $N(y)=n-4$: Corollary 1 holds with equality.
- The mixed bound with $s\le1+c_02^{c_0}$ is consistent, and no bound $(1-\eta)\sigma_{c_0}+o(n)$ holds.

Duplicate check ("2.4(a) is the Alon-Furedi covering count"): acceptable, with a precision.
- The fact used is the $\mathbb F_2$ statement: flats avoiding a point that cover $\mathbb F_2^D$ minus that point number at least $D$. Each such flat lies in a hyperplane avoiding the point (the killing hyperplane), and the uncovered set of $k$ such hyperplanes is a flat of dimension $\ge D-k$ through the point. So at $q=2$ it is linear algebra.
- It is the case $\mathbb F=\mathbb F_2$, $S_i=\{0,1\}$ of the Alon-Furedi grid-covering theorem in its arbitrary-field form, and the $q=2$ case of the Jamison / Brouwer-Schrijver blocking theorem. The real-cube statement of Alon-Furedi (real hyperplanes) is a different statement.
- I had no web access, so I checked only the mathematics, not the citations. Suggest citing the field version or Jamison.

(b) Checked: $\sum_j|L_j\cap E|=|A\cap E|$ because $y\notin E$.

(c) **Gap (F3).** The two families shown to "pass every flat-and-junk count of S35505" ($K$ copies of Odd, and Odd plus the hyperplane states) must also pass the reach inequality of S35505, $\sum_s|\mathrm{act}(s)|\ge n\chi(D^{n-1}_2)$. That needs $K+2n\ge\chi(D^{n-1}_2)$. The face lever needs $K\ge c\,n^2/\log n$. So strictness is proved only when $\chi(D^{n-1}_2)<c'n^2/\log n$, which is open (it would follow from neither known bound). **Fix (heavy-point padding):**
- Take the $2n$ states $\mathbf 1_{H_a}$, $S^{\otimes n}\mathbf 1_{H_a}$ with $H_a=\{x\in\mathrm{Odd}:x_a=1\}$, any $K\ge0$ copies of Odd, and at most $2\chi(D^{n-1}_2)\le n^2$ distinct points of odd weight $\ge n-5$, each of activity $\ge n-5$. There are $\ge\binom n4>n^2$ such points for $n\ge10$, and $2\chi$ of them pay $n\chi(D^{n-1}_2)$ since $2(n-5)\ge n$, and $\chi(D^{n-1}_2)\le\binom{n-1}2$ by the basis decomposition.
- Reach then holds. Every other S35505 inequality holds already for the $2n$ hyperplane states: $P_2(H_a)=m_1m_2$ for $a\in B_3$, $N_2(H_a)=\binom n2$, $d=n-2$, junk about $2^{n-3}$ each. All of them are monotone under adding flats.
- At $W=U_y=\mathrm{Odd}\cap F_\tau$ take the split with $X$ = the $2(n-3)$ codimension-1 traces of the $H_a$, $a\notin\tau$ (cost 2 each), $Y$ = the points (one point of $W$ each at most), $Q=\emptyset$. Lemma 2.2(a) becomes $2^{n-4}\le\mathcal B(K+4n-6)(1+n^2)$, which fails unless $K\ge c\,n^2/\log n$.
- So the multiset satisfies S35505 and violates the lever whenever $K+4n=o(n^2/\log n)$, unconditionally. (The points are distinct flats, so they can be distinct terms.)

Constant (F7): with $K\le n^3$, $\log_2(2K)\le3\log_2n+1$, so the copies bound is $K\ge(n-4)^2/(144(3\log_2n+1))$, not $/(432\log_2n)$.

## 5 Proposition 2.5, the cap (S35613 part b): Correct, with three precision fixes

Checked line by line.
- $L^\pi_j$ is a nonempty odd flat for every $j\le n$ ($L^\pi_n=\{e_{a_n}\}$). $y\in L^\pi_j$ iff $j=j(\pi,\tau)$, and the face formula holds since $\{a_1,\dots,a_{j-1}\}=\mathrm{pre}_\pi(\tau)$ for that $j$.
- Existence of $\Pi$: Chernoff $\Pr[X\le(1-\delta)\mu]\le e^{-\delta^2\mu/2}$ with $\mu=r/4$, $\delta=\frac12$ gives $e^{-r/32}\le n^{-4}$. There are $(n-3)\binom n3<n^4/6$ pairs, and orderings are independent.
- $U_y=\{y\}$, since every $a\notin\tau$ lies in some prefix.
- Reduction to the terms through $y$: a term avoiding $y$ placed in $Q$ lowers the left side, in $X$ raises $s$, in $Y$ raises the right side. So it suffices that $2^m\le\mathcal B(s_0)$, $s_0=K_0+\sum_\pi2^{c_\pi}$ with $c_\pi=0$ when $L^\pi\supseteq W$. The file's "$|\mathrm{Full}(W)|+\sum_\pi$" double counts such $L^\pi$; this is harmless, since only a lower bound on $s_0$ is used.
- $c_\pi$ is the rank of $\{x_a:a\in\mathrm{pre}_\pi(\tau)\}$ on the direction space $V_W\subseteq\{v_\tau=0\}$, so $c_\pi\ge\#\{i:b_i\in\mathrm{pre}_\pi(\tau)\}$ and $\sum_\pi c_\pi\ge mr/8$. Jensen gives $s_0\ge r2^{m/8}$. And $12\cdot2^{m/16}-m$ has its minimum $\approx8$ near $m\approx15$. Checked.
- S35505 family: each inequality is monotone under adding flats. Reach, pair links, block counts and dimension reach are sums. The budgets of S34733 and S35501 are nondecreasing in $|T|$ at fixed $B$ and in $B$. The component inequality is $\min(C_1|G|^3,9\sum(d+2)^2)$. Checked.

Precision fixes (F4).
1. *Admissible $W$.* S35611 allows $W\subseteq F_\tau$; the proof treats $W\subseteq F_\tau\cap\mathrm{Odd}$. The extension is immediate: on $W\not\subseteq\mathrm{Odd}$ parity is one more condition, so every $c_\pi$ keeps the lower bound and each copy of Odd costs 2.
2. *E-components.* $L^\pi_j\cap E\ne\emptyset$ iff $j\le n-6$ (the free part must have even weight $\equiv2\pmod 4$, $\ge6$). So if $\tau$ lies in the last six places of some $\pi$, the flat $L^\pi_{j(\pi,\tau)}$ is a singleton E-component, and the big component's face at $y$ need not be a point. Lemma 2.2(c) applied per E-component (legitimate, as in S35503) is still satisfied if such $y$ are assigned to the singleton. There $k=1$, $N=0$, $\dim(L\cap F_\tau)\le2$ (at most 3 free non-$\tau$ coordinates minus parity), and the singleton holds $\le\beta(4)=15\le26$ triples. The big component then carries only triples whose co-covering flats it contains, and the computation above applies unchanged. The file checks (c) only for $\Sigma^*$ as one group, which is valid (a decomposition is a cancelling group) but is not the strongest reading.
3. *What the cap proves.* The bound $s_0\ge r2^{m/8}$ never uses the copies of Odd. So the $n\lceil128\ln n\rceil$ staircase flats alone satisfy every face inequality, and the face lever alone proves at most $O(n\log n)$; the copies are needed only for S35505. Hence "in particular it cannot prove [[S33281]]" (Reading after Prop 2.5, and S35613's description) is right for the lever alone. For the lever together with S35505 the cap is $\max(\chi(D^{n-1}_2),O(n\log n))$. That cap is superlinear if $\chi(D^{n-1}_2)$ is, so that combination fails to give S33281 only absent a superlinear layer-2 input, which is the reach inequality's input. The same goes for the table row "per-face ... nothing beyond $O(n\log n)$" (F10).

## 6 Proposition 2.1, padding (S35610): Correct with one fix

- Padding identity: $\mathbf 1_{\mathrm{Odd}}=[x_1=0]\mathbf 1_{\mathrm{Odd}(2..n)}+[x_1=1]\mathbf 1_{\mathrm{Even}(2..n)}$, with all three odd and of dimensions $n-1,n-2,n-2$. Checked.
- Exclusion count: $Z^{a+a'}p_j\propto p_j$ iff $a+a'\in V_j^\perp$, where $V_j$ is the direction space of $\operatorname{supp}p_j$. Here $V_1^\perp=\{0,1^n\}$ and $V_2^\perp=V_3^\perp=\langle e_1,1^n\rangle$, so each $t$ excludes at most $2+4+4\le12$ values of $a$. Checked.
- (a) Arithmetic checked: $K\le\binom n3$ gives $\log_2(K+3)\le3\log_2n$, and $n-1-C\ge0$ for large $n$.
- (b) Checked; in fact $K\log_2K\ge(2-o(1))c\,n^2$. **Fix (F1):** the card defines UD$(C)$ for $C\ge1$, so take $C=\max(1,2/\sqrt c)$; $2/\sqrt c<1$ when $c>4$. This is a wording fix of a proposed card, to be made before adoption. No new card is needed.
- (c) Checked for $n\ge4$ ($a=0$): the sum is $|\mathbf 1_{123}\rangle$, which vanishes on $E$. The per-group form of UD is false, as claimed.
- Reading 2 checked. In S35500(b), a term survives the restriction iff its flat realises the pattern, and a pattern is realised by points of any weight on $B_3$, so non-covering terms count. The illustration $\frac12(\mathbf 1_{\mathrm{Odd}}-iS^{\otimes m}\mathbf 1_{\mathrm{Odd}})=\mathbf 1_{\{|x|\equiv1\,(4)\}}$ is correct. The brief's "UD + S35500" therefore does not go through as written; the covering route (2.6(a)) is the right replacement.

## 7 Section 2.6: weaker forms and reductions (S35614-S35617): Correct

- Theorem 2.6(a): $\frac12\binom n3\le\sum_{T_0}|A_s\cap\Lambda_3|\le K\beta(CK^\mu)$. Here $\beta(D)\le\frac{(D+1)^3}6$ iff $3D^2-2D-5\ge0$, i.e. $D\ge\frac53$, and $(x+1)^3\le8x^3$ for $x\ge1$. So $K^{1+3\mu}\ge\frac3{8C^3}\binom n3$. Points: $|A_s\cap\Lambda_3|\le\beta(\dim(A_s\cap\mathrm{Odd}))$, and a union of supports holding half the triples bounds the sum. Checked.
- Theorem 2.6(b): $(d+2)^2\le2d^2+8$, plus Corollary 1.3(b) of line 09. Checked.
- Theorem 2.7: $W=A_s\cap F_\tau\subseteq\mathrm{Odd}$ with $\dim W\ge d_s-3$ (S34131). By (i), every term through $y$ is Full or in $X$; $Q$ = the (ii)-terms, $|Q|\le K^{1-\eta}$; the dense terms avoiding $y$ go to $X$. Then $s'\le K+K^{1+\gamma}$ and $d_s\le3+K^{1-\eta}+12\sqrt{2K^{1+\gamma}\log_2(4K^{1+\gamma})}$.
  - This is $\le K^\mu$ for large $K$ iff $\mu>\max(1-\eta,\frac{1+\gamma}2)$, and the range below $\frac23$ is nonempty iff $\eta>\frac13$, $\gamma<\frac13$.
  - The constant of S35615 is absorbed by shrinking $\mu$ inside the open range.
  - $\eta=1$, $\gamma\to0$ gives $\frac65$. Checked. NORM-BASED label correct.
- Well-posedness of S35614: it is a clean existential statement. It holds if $\chi(D^n_3)\ge cn^{1/\mu}$ (odd-part dimensions are $\le n-1$) and implies $\chi\ge cn^{3/(1+3\mu)}$, so it is neither trivially true nor trivially false at present knowledge.
- Well-posedness of S35616: likewise. It holds if the basis decomposition is near-optimal ($\chi=\Theta(n^3)$). Implicitly $\gamma\ge0$ and $\eta\le1$; both are harmless.
- **Description fix for S35616 and the file's Section 3 (F8).**
  - "Both clauses are needed" is a statement about the lever, not about ST. The staircase is a decomposition of $|\mathbf 1_\tau\rangle$, not of $\delta_{n,3}$.
  - $\Sigma^*$ is not a decomposition. It fails (i) at every triple of a copy of Odd: $\max_\pi|\mathrm{pre}_\pi(\tau)|\ge\frac{n-3}8>\gamma\log_2K$. Whether it also fails (ii) depends on $K_0$: the sparse traces number $\ge\frac{(n-3)r}8-r\gamma\log_2K$, against $K^{1-\eta}$.
  - The real evidence that (i) is needed is the proof of Prop 2.5, where the co-covering flats alone satisfy the lever.
  - "Codimension about $n/4$" is the typical value of $|\mathrm{pre}_\pi(\tau)|$, not a bound.
- Minor: the parenthetical in Section 3 (symmetric states $\mathbf 1_{\mathrm{Odd}}$, $\mathbf 1_{H_a}$) needs $n\ge11$, so that weights $7,11$ exist. Otherwise it is correct: averaging over $S_n$, then an affine function of $|x|$ on $|x|\equiv3\ (4)$.

## 8 PROVED labels and verdicts per card

PROVED audit of the file.
- The full proofs are in the file for: Lemma 1.1; Proposition 2.1; Lemma 2.2; Corollaries 1-4; Corollary 2.3; 2.4(a),(b); Proposition 2.5; Theorems 2.6, 2.7.
- Corollary 5 is proved in the precise form of F6.
- **2.4(c): the "strictly stronger than S35505" conclusion is SKETCH as written**, because it is conditional on $\chi(D^{n-1}_2)<cn^2/\log n$. It becomes PROVED with F3. Its two requirements (the copies need $\Omega(n^2/\log n)$; so do the copies plus hyperplanes) are PROVED.
- The same applies to "strictly beats every flat-and-junk count of S35505" in the Status line and in hand-back item 4.
- No NORM-BASED label is missing or wrong. Nothing is 2-adic.

| card | verdict |
|---|---|
| S35610 | **Correct with fixes**: F1 ($C=\max(1,2/\sqrt c)$ in (b)). Padding, equivalence and the 4-term counterexample to per-group UD checked. |
| S35611 | **Correct.** Statement (a)-(c) checked line by line; F9 (cosmetic: "exactly", closure under affine maps) in the description. |
| S35612 | **Correct with fixes**: F5. The statement is right and the numbers are right. The description must say it replaces only the bounded-size clause of S34730, not the $D_1$/$m'$ form. `uses` add S35611. |
| S35613 | **Correct with fixes.** Statement (a), (b) correct (F4.1 for $W\not\subseteq\mathrm{Odd}$, F4.2 for E-components). Description: "strictly stronger" needs F3; "cannot prove more than" needs F4.3. `uses` add S35505 (F12). |
| S35614 | **Correct** (well-posed conjecture). |
| S35615 | **Correct.** |
| S35616 | **Correct** (well-posed conjecture); description fix F8. |
| S35617 | **Correct.** NORM-BASED. |

No statement is wrong as stated, so no corrected cards; ids S35720-S35749 unused.

## 9 Fixes

- F1 (S35610(b)): $C=\max(1,2/\sqrt c)$.
- F2 (2.4(a), hand-back item 7): cite the arbitrary-field Alon-Furedi grid theorem, or Jamison / Brouwer-Schrijver at $q=2$. Over $\mathbb F_2$ the count is linear algebra; the real-cube statement is a different theorem.
- F3 (2.4(c), Status (2), hand-back item 4, S35613 description): pay the reach inequality with at most $n^2$ distinct heavy odd points. The Odd + hyperplane multiset then satisfies every S35505 inequality and violates Lemma 2.2(a) ($X$ = codimension-1 traces, $Y$ = points) unless $K\ge cn^2/\log n$. This holds unconditionally.
- F4 (Prop 2.5, S35613): (1) admissible $W\subseteq F_\tau$ outside Odd is covered; (2) the per-E-component reading of Lemma 2.2(c) needs singleton components ($L^\pi_j$, $j\ge n-5$); (3) the staircases alone cap the lever at $O(n\log n)$, while with S35505 the cap is $\max(\chi(D^{n-1}_2),O(n\log n))$. "Cannot prove S33281" is unconditional only for the lever alone.
- F5 (S35612, Section 2.3): scope is $|G|\le K$ only; `uses` add S35611.
- F6 (Corollary 5): precise hypothesis $\dim U_y/(n^{(1+\epsilon+\delta)/2}\sqrt{\log n})\to\infty$.
- F7 (2.4(c)): $(n-4)^2/(144(3\log_2n+1))$.
- F8 (S35616 description, file Section 3): "both clauses needed" is about the lever. The staircase decomposes $|\mathbf 1_\tau\rangle$; $\Sigma^*$ fails (i), and fails (ii) only for small $K_0$; the evidence for (i) is the proof of Prop 2.5.
- F9 (Lemma 1.1(c)): one sentence on closure under affine reparametrisation. "Exactly" means only the proved inclusion (the converse is Dehaene-De Moor).
- F10 (table in 2.6): "per-face" row should read $\max(\chi(D^{n-1}_2),O(n\log n))$ with S35505, and $O(n\log n)$ for the lever alone.
- F11 (Section 3 parenthetical): $n\ge11$.
- F12 (S35613): `uses` add S35505.

## Hand-back

Referee 15 on line 12, `attacks/round53-pg/15-referee-12.md`. No counterexample; every card statement is correct; no corrected cards written (S35720-S35749 unused).
1. **Lemma 1.1 + Lemma 2.2 (S35611): Correct.** The restricted stabilizer states are $\mathbb Z_4$-phases $i^{m\cdot z+2q}$ (bit identity $k(2-k)\equiv k\bmod2$ mod 4), which is the exact hypothesis of S2303(2). Expansion of a trace into $2^c$ phases, killing hyperplanes, the support bound via the union of $Y$-traces, sieve doubling with unchanged $|Q|$ and union: all checked. Corollary 5 needs a precise hypothesis (F6).
2. **Prop 2.5 (S35613b): Correct.** Checked: Chernoff $e^{-r/32}\le n^{-4}$, $U_y=\{y\}$, the reduction to terms through $y$, $\sum_\pi c_\pi\ge mr/8$, $s_0\ge r2^{m/8}$, $12\cdot2^{m/16}\ge m$, S35505 monotonicity. Precision (F4):
   - $W\not\subseteq\mathrm{Odd}$ is covered.
   - The per-E-component reading needs singleton components for $L^\pi_j$, $j\ge n-5$ (they meet no $E$); the cap survives.
   - The staircases alone cap the lever at $O(n\log n)$; with S35505 the cap is $\max(\chi(D^{n-1}_2),O(n\log n))$. So "cannot prove S33281" is unconditional only for the lever alone.
3. **Prop 2.1 (S35610): Correct with fix F1** ($C=\max(1,2/\sqrt c)$). Checked: padding identity, $\le10$ excluded $a$ per term, (a) arithmetic, the 4-term counterexample to per-group UD, and Reading 2 (S35500 counts non-covering terms).
4. **S35612: Correct with fixes.** $\dim F_S\le K+2|S|+2$ checked; $26/177/814/3094$ and the $K=8,9$ comparisons recomputed. Sanity check: the $K=2$, $|S|=1$ bound 6 is attained. Scope (F5): it replaces only the $|G|\le K$ clause of S34730, not its $D_1$/$m'$ form (used by S34731, S34732). `uses` add S35611.
5. **Gap in 2.4(c)** ("face lever strictly stronger than S35505"): as written it is conditional on $\chi(D^{n-1}_2)<cn^2/\log n$, because the reach inequality must be paid. SKETCH as written. Fixed unconditionally in Section 4 (F3): add at most $n^2$ distinct heavy odd points, and the multiset (Odd + hyperplane states) satisfies S35505 but violates Lemma 2.2(a) unless $K\ge cn^2/\log n$. The same correction applies to the S35613 description and to Status (2).
6. **2.4(a) duplicate check:** true and classical. It is the $\mathbb F_2$ case of the arbitrary-field Alon-Furedi grid theorem, equivalently Jamison / Brouwer-Schrijver at $q=2$, and over $\mathbb F_2$ it is linear algebra; the real-cube version is a different theorem (F2). Citations not checked (no web).
7. **S35614-S35617: Correct.** Both conjectures are well-posed and non-trivial: UD$_\exists(\mu)$ holds if $\chi\ge cn^{1/\mu}$; ST holds if $\chi=\Theta(n^3)$. Theorems 2.6(a) and 2.7 checked, including the range $\max(1-\eta,\frac{1+\gamma}2)<\mu<\frac23$ and the exponent $\frac65$. S35616 description (F8): "both clauses needed" is about the lever; $\Sigma^*$ fails (i) but fails (ii) only for small $K_0$.
8. Minor: F7 (constant $144(3\log_2n+1)$), F9-F12. NORM-BASED labels are right; nothing 2-adic.
