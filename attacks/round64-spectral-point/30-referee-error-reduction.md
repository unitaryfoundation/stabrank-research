# Referee report: error reduction and the approximate goal (notes 03 and 04)

Referee: independent agent, round 64. I did not write notes 03 or 04 and have not edited them.

Scope: note `03-error-reduction-and-approximate-goal.md` Sections 1 to 4, note `04-wave2-synthesis-capture-profile.md` Sections 2 and 3.
Taken as given: (P1) = statement of S2305, (P2) = the symmetrisation bound quoted in note 04, definitions from S41577.

Method: every step redone by hand; no code was run.

## C1. Note 03, Lemma 1.1

**Verdict: Correct.**

Recomputation, step by step.

1. *Code facts.* The generator matrix of $G_0$ has the 15 nonzero vectors of $\mathbb F_2^4$ as columns; a nonzero functional vanishes on 7 of them, so every nonzero word has weight 8. Since 8 is even, $\mathbf 1\perp G_0$, so $\mathbf 1\in U=G_0^\perp$ (Hamming $[15,11,3]$: the columns are nonzero and distinct, and three of them sum to zero). $\mathbf 1\notin G_0$, so $\dim(G_0+\langle\mathbf 1\rangle)=5$, $\dim G_1=10$, and there are $2^{10}$ cosets. $X^h$ and $Z^g$ commute because $G_1\subseteq G_0^\perp$; $4+10=14$ independent generators, one logical qubit. The joint $+1$ space of the $Z^g$ is $\mathrm{span}\{|y\rangle:y\in G_0+\langle\mathbf 1\rangle\}$ (dimension 32), and $G_0$-invariance cuts it to $\mathrm{span}(|\bar0\rangle,|\bar1\rangle)$; both vectors have 16 terms of size $\frac14$, norm 1.

2. *The identity for $\Pi_Z^{(c)}t$.* $\Pi_Z^{(c)}t=\sum_{y\in G_0+\langle\mathbf 1\rangle}\zeta^{|x_0+y|}|x_0+y\rangle$. With $|x_0+y|=|x_0|+|y|-2|x_0\wedge y|$ and $\zeta^{-2}=-i$: $\zeta^{|x_0+y|}=\zeta^{|x_0|}\,\zeta^{|y|}\,(-i)^{|x_0\wedge y|}$. For $y=h$: $|y|\in\{0,8\}$, $\zeta^{|y|}=1$. For $y=h+\mathbf 1$: $|y|\in\{15,7\}$, $\zeta^{|y|}=\zeta^{-1}$. And $\mathrm{Cl}_c|y\rangle=X^{x_0}(S^\dagger)^{x_0}|y\rangle=(-i)^{|x_0\wedge y|}|y+x_0\rangle$. Hence
$$\Pi_Z^{(c)}t=\zeta^{|x_0|}\,\mathrm{Cl}_c\sum_y\zeta^{-b(y)}|y\rangle=\zeta^{|x_0|}\,\mathrm{Cl}_c\cdot4\,(|\bar0\rangle+\zeta^{-1}|\bar1\rangle).$$
Confirmed. (At $x_0=0$ this is the familiar fact that $T^{\otimes15}$ acts on the code as logical $T^\dagger$.)

3. *Conjugation.* $\mathrm{Cl}_c^{-1}Z^S\mathrm{Cl}_c=S^{x_0}X^{x_0}Z^SX^{x_0}(S^\dagger)^{x_0}=(-1)^{\langle S,x_0\rangle}S^{x_0}Z^S(S^\dagger)^{x_0}=(-1)^{\langle S,x_0\rangle}Z^S$. Confirmed. $Z^S$ commutes with the diagonal projector $\Pi_Z^{(c)}$.

4. *$\Pi_XZ^S|\bar b\rangle$.* $Z^S|\bar0\rangle=\frac14\sum_h(-1)^{\langle S,h\rangle}|h\rangle$, and averaging over shifts by $G_0$ gives $\frac14\sum_k|k\rangle\cdot\frac1{16}\sum_h(-1)^{\langle S,h\rangle}=[S\in U]\,|\bar0\rangle$. For $|\bar1\rangle$ the extra factor is $(-1)^{\langle S,\mathbf 1\rangle}=(-1)^{|S|}$. Confirmed.

5. *Assembling.* $K_cZ^St=(-1)^{\langle S,x_0\rangle}\,4\,\zeta^{|x_0|}\,[S\in U]\,(|0\rangle+(-1)^{|S|}\zeta^{-1}|1\rangle)$, and $2^{-15/2}\cdot4\sqrt2=2^{-5}$, so
$$K_cT_S=[S\in U]\,(-1)^{\langle S,x_0\rangle}\,\zeta^{|x_0|}\,2^{-5}\,Z^{|S|}\tau .$$
This is the lemma, with the sign made explicit.

6. *Orthogonality.* $\langle K_cT_{S'},K_cT_S\rangle=2^{-10}(-1)^{\langle S+S',x_0\rangle}\langle Z^{|S'|}\tau,Z^{|S|}\tau\rangle$ for $S,S'\in U$. Different parity: zero since $\tau\perp Z\tau$. Same parity: $S+S'\in U$ has even weight, so $S+S'\perp G_0+\langle\mathbf 1\rangle$, i.e. $S+S'\in G_1$; the sign is then a character of the quotient $\mathbb F_2^{15}/(G_0+\langle\mathbf 1\rangle)$, trivial only for $S=S'$, and the sum over the $2^{10}$ cosets is $2^{10}[S=S']$. So $\sum_cK_c^\dagger K_c=P_U$. Confirmed.

7. *Independent check by traces.* $K_c^\dagger K_c=\mathrm{Cl}_c\,P_{\mathrm{code}}\,\mathrm{Cl}_c^{-1}$ (its range already lies in the range of $\Pi_Z^{(c)}$), a projector of rank 2. Total trace $2\cdot2^{10}=2^{11}=|U|=\mathrm{tr}\,P_U$. Consistent.

8. *Stabilizer map.* After $\mathrm{Cl}_c^{-1}\Pi_Z^{(c)}$ the vector lies in $\mathrm{span}\{|y\rangle:y\in G_0+\langle\mathbf 1\rangle\}$, after $\Pi_X$ in the code space, so $\mathrm{Enc}^\dagger$ is only used where it is defined; it equals $(1\otimes\langle0^{14}|)E^\dagger$ for a Clifford encoder $E$. $\Pi_Z^{(c)}$ and $\Pi_X$ are products of commuting projectors $\frac12(1\pm P)$, $P$ Pauli. Each factor sends a stabilizer state to a multiple of a stabilizer state or to zero, so $\chi(K_cv)\le\chi(v)$. Confirmed.

Remarks (no change to the statement needed).
- $\mathrm{Cl}_c$, hence $K_c$, depends on the representative $x_0$ and not only on the coset. One representative per coset must be fixed; the computation holds for any choice.
- The family $\{K_c\}$ is sub-normalised ($\sum_cK_c^\dagger K_c=P_U\ne1$). Only $\sum_c\|K_cx\|^2\le\|x\|^2$ is used later, so this is harmless.
- The tensor form at the start of Section 2 follows: $\sum_{\vec c}K_{\vec c}^\dagger K_{\vec c}=P_U^{\otimes k}$ in the permuted block structure, and $K_{\vec c}T_S=\pm\zeta^{|x_0|}2^{-5k}\,\tau_{\bar S}$ with $\bar S=\{b:|S_b|\text{ odd}\}$.

## C2. Note 03, Lemma 2.1

**Verdict: Correct.**

1. *Branch structure.* With $x_0=(x_{0,b})_b$ the chosen representatives: $K_{\vec c}T_\emptyset=2^{-5k}\zeta^{|x_0|}\tau^{\otimes k}$ and, since $S_b=\mathbf 1$ has odd weight and $\langle\mathbf 1,x_{0,b}\rangle=|x_{0,b}|$, $K_{\vec c}T_{[n]}=2^{-5k}\zeta^{|x_0|}(-1)^{|x_0|}(Z\tau)^{\otimes k}$. So
$$K_{\vec c}M=2^{-5k}\zeta^{|x_0|}\big(e_\emptyset\tau^{\otimes k}+(-1)^{|x_0|}e_{[n]}(Z\tau)^{\otimes k}\big),$$
with $\varepsilon=(-1)^{|x_0|}$. The two vectors are orthogonal, so $\|K_{\vec c}M\|=2^{-5k}(|e_\emptyset|^2+|e_{[n]}|^2)^{1/2}$ in every branch. The claim "same norm in every branch" is right, and more is true: the main term is the same vector up to a phase and the sign $\varepsilon$.

2. *Averaging.* $\mathrm{Rest}$ lies in the range of $P=\sum_{\vec c}K_{\vec c}^\dagger K_{\vec c}$, so $\sum_{\vec c}\|K_{\vec c}\mathrm{Rest}\|^2=\|\mathrm{Rest}\|^2$; there are $2^{10k}$ branches, so one has $\|K_{\vec c}\mathrm{Rest}\|\le2^{-5k}\|\mathrm{Rest}\|$. Put $w=2^{5k}\zeta^{-|x_0|}K_{\vec c}v$ and $\rho=2^{5k}\zeta^{-|x_0|}K_{\vec c}\mathrm{Rest}$: $\|\rho\|\le\|\mathrm{Rest}\|$ and $\chi(w)\le\chi(v)$. Because the main term does not depend on the branch, choosing the branch by the size of $K_{\vec c}\mathrm{Rest}$ costs nothing. Confirmed.

3. *Probability bound.* For uniform $\pi$, $\pi(S)$ is a uniform $|S|$-subset, so $\mathbb E\|\mathrm{Rest}\|^2=\sum_{S\ne\emptyset,[n]}|e_S|^2p_{|S|}$ with $p_w=A_w(U^k)/\binom nw$. A uniform $(w-2)$-subset followed by a uniform pair from the other $n-w+2$ positions is a uniform $w$-subset (each $w$-subset arises in $\binom w2$ equally likely ways). The check matrix of $U^k$ is $I_k\otimes H$, columns $e_b\otimes h$, $h\ne0$, all distinct and nonzero. For the pair to cancel the syndrome $\sigma$ of the first part:
   - $\sigma=0$: two equal columns are needed, none;
   - $\sigma$ on one block: $\{h,h+\sigma_b\}$ with $h\notin\{0,\sigma_b\}$, that is 14 values, 7 unordered pairs (at most 7 are available);
   - $\sigma$ on two blocks: the pair is forced, at most one;
   - otherwise none.

   So $p_w\le7/\binom{n-w+2}2$ for $2\le w\le n$, and $p_1=0$ (no zero column). For $w\le n/2$: $\binom{n-w+2}2\ge\frac12(\frac n2+2)(\frac n2+1)>\frac{n^2}8$, so $p_w<56/n^2$. The complement map is a weight-reversing bijection of $U^k$ because $\mathbf 1\in U^k$, and $\binom nw=\binom n{n-w}$, so $p_w=p_{n-w}$ and the bound holds for all $1\le w\le n-1$. Confirmed.

4. *Small cases* ($n=15$, weight enumerator of the Hamming code $1,0,0,35,105,168,280,435,435,280,168,105,35,0,0,1$, total $2048$):

| $w$ | $p_w$ | $7/\binom{17-w}2$ | $56/n^2$ |
|---|---|---|---|
| 3 | $35/455=1/13$ | $7/91=1/13$ | $0.249$ |
| 4 | $105/1365=1/13$ | $7/78$ | $0.249$ |
| 5 | $168/3003\approx0.056$ | $7/66$ | $0.249$ |
| 7 | $435/6435\approx0.068$ | $7/45$ | $0.249$ |

   The bound $7/\binom{n-w+2}2$ is an equality at $n=15$, $w=3$: the single first element has a nonzero syndrome on one block and exactly 7 pairs complete it. So the requested check $35/455$ is consistent, and the count 7 cannot be lowered. For $k$ blocks the largest $p_w$ is $p_3=p_{n-3}=35k/\binom{15k}3\approx0.062/k^2$ for large $k$ (tied with $p_4$ at $k=1$), against the bound $0.249/k^2$; the constant 56 has a factor of about 4 of slack but the order $n^{-2}$ is exact.

Attempts to break it.
- *Normalisation of $v$.* Not needed: the statement is homogeneous of degree one in $v$ and no division occurs.
- *$e_\emptyset=0$.* Harmless: the lemma is then a statement about $\rho$ and the $(Z\tau)^{\otimes k}$ term only. (It is Theorem 2.2 that needs $|e_\emptyset|>|e_{[n]}|$.)
- *Zero branches.* If $M\ne0$ no branch is zero; if $M=0$ a zero output is allowed by the statement.
- *$\rho$ is not off-plane.* $\rho$ may have components along $\tau^{\otimes k}$ and $(Z\tau)^{\otimes k}$ (from patterns $S\ne\emptyset,[n]$ with all block weights of one parity). The statement does not claim otherwise and Theorem 2.2 accounts for it.
- *Dependence of $\pi$ on $v$.* The permutation is chosen after $v$ (it depends on the $|e_S|^2$). Fine for an existence statement.

## C3. Note 03, Theorem 2.2

**Verdict: Correct.** One line of justification is missing (item 4), and the hypothesis $\delta\le\frac14$ is a convenience, not a need (item 6).

Notation: $n_j=n/15^j=15^{\ell-j}m$, $w^{(0)}=v$, $w^{(i)}$ the output of level $i$, $\vartheta_i$ its off-plane norm, $\rho^{(i)}$ the remainder of Lemma 2.1 at level $i$.

1. *Start.* Parseval in the magic basis: $|e_\emptyset-1|^2+|e_{[n]}|^2+\vartheta_0^2=\|v-T^{\otimes n}\|^2\le\delta^2$. Confirmed.

2. *Even levels.* The input of level 2 is close to $\tau^{\otimes n_1}$. Let $\overline{K}$ be the entrywise conjugate of $K$ in the computational basis. It is again a postselected stabilizer map, $\overline{K_{\vec c}}\,\overline{T_S}=\overline{K_{\vec c}T_S}$ with $\overline{T_S}=Z^S\tau^{\otimes n}$, and $\sum\overline{K_{\vec c}}^\dagger\overline{K_{\vec c}}$ is the projector onto $\mathrm{span}\{\overline{T_S}:\pi(S)\in U^k\}$. So Lemma 2.1 holds verbatim with $T$ and $\tau$ exchanged; the map is linear, so no coefficient is conjugated. The maps at even levels are well defined. The output is a $\tau$-power for odd $\ell$ and a $T$-power for even $\ell$, and $\chi_\epsilon(\tau^{\otimes m})=\chi_\epsilon(T^{\otimes m})$ by conjugation.

3. *Iteration and drift.* $\vartheta_i\le\|\rho^{(i)}\|\le\frac{\sqrt{56}}{n_{i-1}}\vartheta_{i-1}$, so $\|\rho^{(i)}\|\le\vartheta_0\prod_{j<i}\frac{\sqrt{56}}{n_j}$. Each in-plane coefficient changes at level $i$ by at most $\|\rho^{(i)}\|$. Consecutive terms have ratio $\sqrt{56}/n_i\le\sqrt{56}/15<0.4989$ (all $n_i\ge15$ for $i\le\ell-1$), so
$$\sum_{i\le\ell}\|\rho^{(i)}\|\le\frac{\sqrt{56}}n\cdot\frac{\vartheta_0}{1-0.4989}<\frac{14.94\,\delta}n<\frac{15\delta}n .$$
Confirmed. $|e_\emptyset|-|e_{[n]}|\ge1-|e_\emptyset-1|-|e_{[n]}|\ge1-\sqrt2\delta$, hence $|a|-|b|\ge1-\sqrt2\delta-30\delta/n$. With $\delta\le\frac14$ and $n\ge15$: $1-0.3536-0.5=0.1464\ge\frac17$. Confirmed; the constant is $6.83$, rounded to 7.

4. *Plane fix.* $Q^2=1$ gives $(a-bQ)(a+bQ)=a^2-b^2$, so $(a-bQ)w=(a^2-b^2)t_m+(a-bQ)\rho$. Confirmed. For the error bound the note states $\|u-t_m\|\le\|\rho\|/(|a|-|b|)$ without proof. The crude estimate $\|(a-bQ)\rho\|\le(|a|+|b|)\|\rho\|$ only gives $(|a|+|b|)/(|a|-|b|)^2$. The stated bound is nevertheless true: $(a-bQ)/(a^2-b^2)=(a+bQ)^{-1}$, and on the $\pm1$ eigenspaces of $Q$ this is multiplication by $1/(a\pm b)$, so its norm is $1/\min|a\pm b|\le1/(|a|-|b|)$. This sentence should be added. $u$ lies in the span of the $s_i$ and the $Qs_i$, rank at most $2r$; $a^2\ne b^2$ because $|a|>|b|$.

5. *The formula.* $\prod_{j=0}^{\ell-1}\frac{\sqrt{56}\,15^j}n=\frac{56^{\ell/2}15^{\ell(\ell-1)/2}}{n^\ell}$, and $\|u-t_m\|\le7\delta$ times this. Confirmed. Both readings of the sentence "the output is $w=at_m+bQt_m+\rho$" work: $\rho=\rho^{(\ell)}$ with $a,b$ the in-plane coefficients before the last level, or $\rho$ the off-plane part of the output.

6. *Is $\delta\le\frac14$ needed?* No. The proof needs only $1-\sqrt2\delta-30\delta/n>0$ and then gives the constant $(1-\sqrt2\delta-30\delta/n)^{-1}$ in place of 7. At $n=15$ this allows $\delta<1/(2+\sqrt2)\approx0.293$; for every fixed $\delta<1/\sqrt2$ it holds for $n>30\delta/(1-\sqrt2\delta)$. The theorem could be stated for all $\delta<1/\sqrt2$ with a $\delta$-dependent constant.

7. *Corollary 3.1 ($\delta=n^{-C}$).* With $\ell=\lceil C\rceil+1$: $\delta_\ell\le1.75\cdot56^{\ell/2}15^{\ell(\ell-1)/2}n^{-\ell}\le n^{-C}$ once $n\ge1.75\cdot56^{\ell/2}15^{\ell(\ell-1)/2}$. So $\frac12\chi_{n^{-C}}(T^{\otimes n/15^\ell})\le\chi_\delta(T^{\otimes n})\le\chi_{n^{-C}}(T^{\otimes n})$. For $n$ not divisible by $15^\ell$ use that $\chi_\delta(T^{\otimes n})$ is nondecreasing in $n$ (S41577). The exponent statement follows. Confirmed. The remark on $\ell=\epsilon\log_{15}n$ levels is also right for $\epsilon<1$.

Further checks in Section 3 (not on the list, done because they use the theorem).
- 3.3 (TE): correct, but the reduction needs both the theorem and monotonicity in the number of qubits. Run $\ell=\lceil BK/c'\rceil+1$ levels from $n$ qubits (error $O(n^{-\ell})$ at $n/15^\ell$ qubits) and then discard qubits down to $m=\lceil(K\log_2n+1)/c'\rceil$. Starting from $15^\ell m$ qubits instead would only give error $(\log n)^{-\ell}$. The note's one-line proof does not say this.
- 3.3 (converse): with $n=15^\ell k$, $\ell=\sqrt k$: $\log_2\delta_\ell=-\frac{\ell^2}2\log_215-\ell\log_2k+O(\ell)=-1.95k-o(k)$. Confirmed.

Remark on the first remark after the theorem. The even part of $T^{\otimes n}$ shows that the plane fix fails at $\delta=1/\sqrt2$. It does not show that every statement of this kind fails there; that would need a rank separation that is not proved. "Necessary for this proof" is what is established.

## C4. Note 03, Propositions 4.1, 4.2 and Corollary 4.3

**Verdict: Correct.** Two points of wording below.

*Proposition 4.1.*
- $\zeta^{|x|}=i^{|x|/2}$ for even $|x|$ and $\zeta\,i^{(|x|-1)/2}$ for odd $|x|$, so $\sum_x\lambda_x\tau_m(x)=p+\zeta q$ with $p,q\in\mathbb Z[i]$ and $|p|+|q|\le\sum_x|\lambda_x|=\|\lambda\|_1$. Confirmed.
- $(p+\zeta q)(p-\zeta q)=p^2-\zeta^2q^2=p^2-iq^2$. Is it nonzero for Gaussian integers not both zero? Yes. If $q=0$ it is $p^2\ne0$. If $q\ne0$ and $p^2=iq^2$ then $(p/q)^2=i$ in $\mathbb Q(i)$, but the square roots of $i$ are $\pm\zeta=\pm(1+i)/\sqrt2$ and $\sqrt2\notin\mathbb Q(i)$. Equivalently $p-\zeta q$ is the conjugate of $p+\zeta q$ under the automorphism $\zeta\mapsto-\zeta$ of $\mathbb Q(\zeta)$ over $\mathbb Q(i)$. A nonzero Gaussian integer has modulus at least 1.
- So $|p+\zeta q|\ge1/|p-\zeta q|\ge1/\|\lambda\|_1$. On the other side $\sum_x\lambda_xg(x)=0$ by linearity, so $|p+\zeta q|=|\sum_x\lambda_x(\tau_m-g)(x)|\le\epsilon\|\lambda\|_1$. Hence $\epsilon\ge\|\lambda\|_1^{-2}$. The exponent $-2$ is right.
- Test: $m=1$, $R=1$, $s_1=(1,1)$, $\lambda=(1,-1)$. The bound gives $\epsilon\ge\frac14$; the true best sup error is $|1-\zeta|/2=\sin(\pi/8)\approx0.383$. Consistent.

*Proposition 4.2.*
- Take an independent subfamily of size $R'\le R$. The $2^m\times(R'+1)$ matrix $[s_i(x)\,|\,\tau_m(x)]$ has rank $R'+1$, so some $R'+1$ rows give a nonsingular square matrix $A$. With $\lambda_j$ the cofactor of the entry $(j,R'+1)$: $\sum_j\lambda_js_i(x_j)$ is a determinant with a repeated column, zero; $\sum_j\lambda_j\tau_m(x_j)=\det A\ne0$. The relation extends to all $s_i$ because they lie in the span of the subfamily. Confirmed.
- Each $\lambda_j$ is an $R'\times R'$ determinant with entries in $\{0,\pm1,\pm i\}$: a Gaussian integer, and at most $R'^{R'/2}$ in modulus by Hadamard. So $\|\lambda\|_1\le(R'+1)R'^{R'/2}\le(R+1)R^{R/2}$ and $\epsilon\ge(R+1)^{-2}R^{-R}$. Confirmed.

*Corollary 4.3.*
- The proof of 4.2 only uses the values on the chosen points and the dimension of the span, so it applies to the restrictions to $X$ with $R$ replaced by $D$: if $\tau_m|_X\notin\mathrm{span}\{s_i|_X\}$ then $\epsilon\ge\|(g-\tau_m)|_X\|_\infty\ge(D+1)^{-2}D^{-D}$, which contradicts $\epsilon<2^{-Bm}$ when $D\log_2D+2\log_2(D+1)\le Bm$. Confirmed.
- Subcubes: with $L=\log_2(Bm)$ and $d\le L-\log_2L-1$, $D\le2^d\le Bm/(2L)$ and $D\log_2D+2\log_2(D+1)\le\frac{Bm}2+2L<Bm$ for $L>4$. For $L\le4$ the bound allows $d=1$ only at $L=4$ (then $D\le2$ and the left side is at most $2+2\log_23<16$) and otherwise $d=0$, where the claim is trivial whenever $\epsilon<1$. Confirmed.

*The balanced-relation form.* For $\lambda$ with rational integer entries, $\sum_x\lambda_x\zeta^{|x|}=\sum_{a=0}^3(N_a-N_{a+4})\zeta^a$ with $N_a=\sum_{|x|\equiv a\ (8)}\lambda_x$, and $1,\zeta,\zeta^2,\zeta^3$ are independent over $\mathbb Q$. So the relation is balanced exactly when the pairing with $\tau_m$ vanishes, which 4.1 forces when $\|\lambda\|_1<\epsilon^{-1/2}$. Confirmed for entries in $\mathbb Z$; for entries in $\mathbb Z[i]$ the condition is the vanishing of $p$ and $q$, a different pair of equations.

Wording.
1. $\epsilon$ is the sup norm of unnormalised functions. "No dependence on $m$" is true in that norm only. For the unit vector $T^{\otimes m}$ and the $\ell_2$ distance the bound reads $\mathrm{dist}\ge2^{-m/2}(R+1)^{-2}R^{-R}$. The comparison with the Gram form $2^{-m(R+1)}$ stands.
2. The paragraph "The limit of this route" and the third bullet of Section 0 speak of "the exact bound $\chi(T^{\otimes m})\ge2^{c_Tm}$". No such bound is known; the best exact lower bound is of order $m^2/\log m$ (S2305). The paragraph is correct only as a conditional: even if an exact exponential bound were available, this route would give no more than about $\log n/\log\log n$ at constant $\delta$ (or $\log^2n/\log\log n$ with $\Theta(\log n)$ levels). It should say so.

## C5. Note 04, properties (P3) and (P4)

**Verdict: Correct.**

Conventions used: $\mathrm{cap}_W(\psi)=\|P_W\psi\|^2=\max\{|\langle\psi,u\rangle|^2:u\in W,\|u\|=1\}$; the maximum defining $f_n(R)$ exists because there are finitely many stabilizer states; $R_1(n)=\chi_{1/\sqrt2}(T^{\otimes n})$ since the distance from a unit vector to $W$ is $(1-\mathrm{cap}_W)^{1/2}$.

*(P3), lower bound.* $\langle+|T\rangle=\frac12(1+\zeta)$ and $|1+\zeta|^2=2+\sqrt2$, so $|\langle+|T\rangle|^2=(2+\sqrt2)/4=\cos^2(\pi/8)=F$. $W\otimes|+\rangle$ is spanned by at most $R$ stabilizer states and captures $F\cdot\mathrm{cap}_W(T^{\otimes n})$. Confirmed.

*(P3), upper bound.* Let $W$ be optimal on $n+1$ qubits and $v=P_WT^{\otimes n+1}$, so $\langle T^{\otimes n+1},v\rangle=\|v\|^2$. With $L_b=\langle b|\otimes1$: $\sum_bL_b^\dagger L_b=1$ and $L_bT^{\otimes n+1}=\frac{\zeta^b}{\sqrt2}T^{\otimes n}$. Write $q_b=\mathrm{cap}_{L_bW}(T^{\otimes n})$. Since $L_bv\in L_bW$,
$$\|v\|^2=\sum_b\langle L_bT^{\otimes n+1},L_bv\rangle\le\frac1{\sqrt2}\sum_b\sqrt{q_b}\,\|L_bv\|\le\frac{\max_b\sqrt{q_b}}{\sqrt2}\cdot\sqrt2\,\Big(\sum_b\|L_bv\|^2\Big)^{1/2}=\max_b\sqrt{q_b}\;\|v\|,$$
where the second step is Cauchy–Schwarz over the two branches. So $\max_bq_b\ge\|v\|^2=f_{n+1}(R)$, and $L_bW$ is spanned by at most $R$ stabilizer states. Confirmed. Test: $f_1(1)=F$, $f_2(1)=F^2$, and indeed $F\cdot F\le F^2\le F$.

*(P4).*
1. $p'\le p$: $P_{Z^{\otimes n}W}=Z^{\otimes n}P_WZ^{\otimes n}$, so $\mathrm{cap}_{Z^{\otimes n}W}(T^{\otimes n})=\mathrm{cap}_W((ZT)^{\otimes n})=p'$, and $Z^{\otimes n}W$ is spanned by at most $R$ stabilizer states, so $p'\le f_n(R)=p$. Confirmed. This step uses that $W$ is optimal; for an arbitrary span $p'$ can exceed $p$.
2. $e_\emptyset=\langle T_\emptyset,P_WT_\emptyset\rangle/\sqrt p=\sqrt p$. $e_{[n]}=\langle P_WT_{[n]},P_WT_\emptyset\rangle/\sqrt p$, so $|e_{[n]}|\le\sqrt{p'}\sqrt p/\sqrt p=\sqrt{p'}$. Confirmed. $\|v\|=1$, so $\vartheta\le1$.
3. Parseval over syndromes. Let $\mathcal U_\emptyset$ be the surviving patterns with every block weight even. For $S\in\mathcal U_\emptyset$, $K_{\vec c}T_S=(-1)^{\langle S,x_0\rangle}\zeta^{|x_0|}2^{-5k}\tau^{\otimes k}$; all other surviving patterns go to vectors orthogonal to $\tau^{\otimes k}$. So
$$\sum_{\vec c}|\langle\tau^{\otimes k},K_{\vec c}v\rangle|^2=2^{-10k}\sum_{x_0}\sum_{S,S'\in\mathcal U_\emptyset}e_S\overline{e_{S'}}(-1)^{\langle S+S',x_0\rangle}=\sum_{S\in\mathcal U_\emptyset}|e_S|^2=p+r_0,$$
by the same character sum as in Lemma 1.1 ($S+S'\in G_1^k$). $[n]\notin\mathcal U_\emptyset$ since 15 is odd. And $\sum_{\vec c}\|K_{\vec c}v\|^2=\|P_U^{\otimes k}v\|^2=p+|e_{[n]}|^2+\|\mathrm{Rest}\|^2$. Confirmed.
4. Ratio of sums. With $A_{\vec c}=|\langle\tau^{\otimes k},K_{\vec c}v\rangle|^2\le B_{\vec c}=\|K_{\vec c}v\|^2$ and $\sum B_{\vec c}\ge p>0$: $\max_{B_{\vec c}>0}A_{\vec c}/B_{\vec c}\ge\sum A_{\vec c}/\sum B_{\vec c}$ (mediant inequality; branches with $B_{\vec c}=0$ have $A_{\vec c}=0$). The numerator is at least $p$ and the denominator at most $p+p'+56/n^2$ for the permutation of Lemma 2.1 (which gives $\|\mathrm{Rest}\|^2\le56\vartheta^2/n^2\le56/n^2$). Confirmed.
5. For that branch $K_{\vec c}v\in K_{\vec c}W$, spanned by at most $R$ stabilizer states on $k$ qubits, so its capture of $\tau^{\otimes k}$ is at least the ratio; the conjugate span captures $T^{\otimes k}$ equally. Hence $f_k(R)\ge p/(2p+56/n^2)$ with $p=f_n(R)$. Confirmed.

Sanity checks. $n=15$, $R=1$: $f_{15}(1)=F^{15}\approx0.093$, right side $0.093/(0.186+0.249)\approx0.21\le f_1(1)=F$. $n=15$, $f_{15}(R)=1$: right side $0.445\le1$. The sentence "capture $56/n^2$ becomes capture $\frac13$" is $p/(3p)$.

Remark. For a non-optimal span of capture $q$ the proof gives nothing directly (step 1), but $f_k(R)\ge q/(2q+56/n^2)$ still follows from (P4) because the right side is increasing in $p$. This is what the "efficiency form" at the end of Section 3 uses.

## C6. Note 04, Lemma 3.1, Theorem 3.2, Corollary 3.3

**Verdict: Minor.** Theorem 3.2 and the definition of $R_0(n)$ are correct as written. Lemma 3.1 needs one hypothesis, and Corollary 3.3 needs "$n$ large" and a correction to its gloss. Fixes are listed at the end.

*$R_0(n)$ from (P1).* For $1\le R\le n^2/(17600\log_2n)$: $2R\le n^2$, so $\log_2(2R)\le2\log_2n$ and $R\log_2(2R)\le n^2/8800$. Then $12\sqrt{R\log_2(2R)}\le12n/\sqrt{8800}=0.12792\,n\le0.128\,n$. With $\log_2F=-0.22845$: $f_n(R)\le2^{(0.12792-0.22845)n}=2^{-0.1005n}\le2^{-n/10}$. Confirmed, and it holds for every $n\ge2$ for which $R_0(n)\ge1$; "$n$ large" is only needed for $R_0(n)\ge1$. The margin is thin by design ($0.12792$ against $0.12845$), so 17600 cannot be lowered much.

*Lemma 3.1, first inequality.* $p=\langle T,P_WT\rangle=\langle T,v_I\rangle+\langle T,v_J\rangle$ and $|\langle T,v_I\rangle|=|\langle P_{W_I}T,v_I\rangle|\le\sqrt{\mathrm{cap}_{W_I}}\,\|v_I\|$. So $p\le(\|v_I\|+\|v_J\|)\max\sqrt{\mathrm{cap}}$. Confirmed for every decomposition $v=v_I+v_J$.

*Lemma 3.1, second inequality.* $\|v_I+v_J\|^2\ge\|v_I\|^2+\|v_J\|^2-2|\langle v_I,v_J\rangle|$, and if $|\langle v_I,v_J\rangle|\le\cos\theta\,\|v_I\|\|v_J\|$ this is at least $(1-\cos\theta)(\|v_I\|^2+\|v_J\|^2)\ge\frac12(1-\cos\theta)(\|v_I\|+\|v_J\|)^2$. The step $|\langle v_I,v_J\rangle|\le\cos\theta\|v_I\|\|v_J\|$ with the *Friedrichs* angle requires one of $v_I,v_J$ to be orthogonal to $W_I\cap W_J$. As stated (arbitrary decomposition) the middle inequality is false when $W_I\cap W_J\ne0$.

Counterexample to the statement as written: $W_I=W_J=W$ (or any dependent family split so that the spans coincide). The Friedrichs angle is $\frac\pi2$, $\cos\theta=0$. Take $v_I=10v$, $v_J=-9v$: $p^2/(\|v_I\|+\|v_J\|)^2=p/361<\frac12p$.

What survives without change: the end-to-end bound $\max(\mathrm{cap}_{W_I},\mathrm{cap}_{W_J})\ge\frac12(1-\cos\theta)p$ is true with the Friedrichs angle, by choosing the decomposition $v_I\in W_I\ominus(W_I\cap W_J)$, $v_J=v-v_I$ (then $\langle v_I,v_J\rangle$ only sees the part of $v_J$ orthogonal to the intersection). And when $W_I\cap W_J=0$, which is the case for the two parts of a linearly independent family, the lemma is correct as written and the decomposition is unique.

*Theorem 3.2, first statement.* Let $\rho_0=R_1$, $\rho_{i+1}=\lceil\rho_i/2\rceil$, and $j$ the first index with $\rho_j\le R_0$ ($j\ge1$ because $f_n(R_0)\le2^{-n/10}<\frac12$ for $n>10$). For $i<j$, $R_0<\rho_i\le R_1$, so the hypothesis applies and $f_n(\rho_j)\ge f_n(R_1)K^{-j}\ge\frac12K^{-j}$; with $f_n(\rho_j)\le2^{-n/10}$ this gives $j\ge(n/10-1)/\log_2K$. From $\rho_{i+1}\le(\rho_i+1)/2$: $\rho_i-1\ge2(\rho_{i+1}-1)$, so $R_1-1\ge2^{j-1}(\rho_{j-1}-1)\ge2^{j-1}R_0$. Hence $R_1\ge\frac12R_0\,2^{(n/10-1)/\log_2K}$, slightly better than stated. Confirmed. $K\ge2$ is not needed; $K>1$ suffices.

*Theorem 3.2, second statement.* With $\log_2K=n/(20\epsilon\log_2n)$: $(n/10-1)/\log_2K=2\epsilon\log_2n-20\epsilon\log_2n/n$, so the first statement would give $R_1\ge\frac12(R_0-1)\,n^{2\epsilon}\,n^{-20\epsilon/n}=\frac{n^{2+2\epsilon}}{35200\log_2n}(1-o(1))$. This exceeds $n^{2+\epsilon}$ once $n^\epsilon>35200\log_2n\,(1+o(1))$. Confirmed. "Large $n$" depends on $\epsilon$: about $n>7\cdot10^5$ for $\epsilon=1$ and about $n>2^{230}$ for $\epsilon=0.1$.

*Corollary 3.3.*
- (1) is Theorem 3.2 with $K=\kappa^2$, applied to a family optimal for $f_n(R)$: a sub-family of at most $\lceil R/2\rceil$ states captures at most $f_n(\lceil R/2\rceil)<\kappa^{-2}f_n(R)$. Confirmed.
- (2) From the first inequality of Lemma 3.1 and (1): $(\|v_I\|+\|v_J\|)^2>\kappa^2p$, for every choice of coefficients. From the end-to-end bound: $\frac12(1-\cos\theta)p<\kappa^{-2}p$. Confirmed, given the fix to Lemma 3.1.
- (3) $\|v\|^2=\sum_g\langle T,v_g\rangle\le\sum_g\|v_g\|\sqrt{f_n(R_0)}\le\sum_g\|v_g\|\,2^{-n/20}$. Confirmed. With groups of size one the factor is $F^{n/2}$, which is the extent bound.

*The paragraph "The same statement through error reduction"* (checked although not on the list). The halving argument stopped at capture $56/n^2$ gives $R_1(n)-1\ge2^{j-1}(R_{1/3}(n/15)-1)$ with $K^j>n^2/112$, and $R_1(k)\le12R_{1/3}(k)$ is (P2) at $f_k(R)\ge\frac13$. Correct up to a $-1$. The claim "$K\le n^{1/7}$ gives a gain above $15^{2.4}$" is true only in the limit: the factor is $\frac1{24}\cdot2^{14}\cdot112^{-7/\log_2n}\to682.7=15^{2.41}$, against $15^{2.4}=665$, and it passes 665 only for $\log_2n$ above about 1240. It passes $15^2=225$ for $\log_2n>30$. The efficiency form is correct (use the remark at the end of C5 for non-optimal spans).

Fixes.
1. Lemma 3.1: add "$W_I\cap W_J=0$" (or "$v_I\perp W_I\cap W_J$", or replace the Friedrichs angle by the minimal angle, for which the statement is true for every decomposition and empty when the spans meet).
2. Corollary 3.3: add "for $n\ge n_0(\epsilon)$"; say that the family may be taken linearly independent (drop dependent members of an optimal family), so that the partial sums in (2) and (3) are defined.
3. The gloss after Corollary 3.3 says $T^{\otimes n}$ would be "up to constant error" the ill-conditioned direction of the family. The family produced by Theorem 3.2 is optimal for some $R\in(R_0,R_1]$ and captures $f_n(R)$, which is not shown to be a constant; (P2) bounds it only from above by $4R/R_1$. The gloss should read "the best approximant of the family", without "up to constant error".

## Novelty (from memory)

Everything in this section is **memory, not checked**: I had no access to the literature while writing this report.

- *Lemma 1.1 is known in substance.* It is the Bravyi–Kitaev (2005) analysis of 15-to-1 distillation with the punctured Reed–Muller code, written in the magic basis: $Z$-errors on $T$ states are the labels $S$, the code detects every $Z$-pattern outside the Hamming code, all syndrome branches are Clifford-equivalent, and the output is the conjugate magic state. The number 7 in Lemma 2.1 is the same count as the 35 weight-3 Hamming words behind the textbook rate $\epsilon\mapsto35\epsilon^3$ ($35=15\cdot7/3$). The note says this itself.
- *Lemma 2.1 and Theorem 2.2 as statements about approximate stabilizer rank: I do not recall seeing them.* The standard distillation analysis is for independent noisy copies (or for inputs made permutation-symmetric and treated by de Finetti-type arguments; I recall that such treatments of correlated inputs exist but cannot name a precise reference). The form here is different in two ways: the input is one vector at global $\ell_2$ distance $\delta$ from $T^{\otimes n}$, and the gain is a factor of order $1/n$ per level obtained from a random permutation and a count of low-weight codewords. I do not recall an inequality of the form $\chi_{\delta'}(T^{\otimes m})\le2\chi_\delta(T^{\otimes15^\ell m})$, nor the consequence that the polynomial exponent of $\chi_\delta(T^{\otimes n})$ is the same for all $\delta$ between $n^{-C}$ and a constant, in the papers on approximate stabilizer rank that I remember (Bravyi–Gosset 2016; Bravyi, Browne, Calpin, Campbell, Gosset, Howard 2019; Peleg–Shpilka–Volk 2022; Mehraban–Tahmasbi; and, as cited in the ledger, Kalra–Sinha and Sinha–Lovitz).
- *Nearby known ideas.* Monotonicity of stabilizer rank and of other magic monotones under postselected stabilizer maps is standard, and distillation protocols have been combined with monotones to bound resource costs (Beverland, Campbell, Howard, Kliuchnikov 2020, as far as I remember). The averaging over branches of an instrument is the same device as in S41577. So each ingredient is standard and the combination is short.
- *My estimate.* Likely not stated in print as a theorem, but close to folklore for anyone who knows both distillation and approximate rank: an expert would accept it as a quick corollary of Bravyi–Kitaev. It should be presented as an observation with the mechanism credited, and a literature search (distillation of correlated inputs; "error reduction" or "amplification" for approximate stabilizer rank; the Liu–Zhou paper the note mentions, which I cannot place) is needed before any claim of novelty.
- *Propositions 4.1 and 4.2* are a Liouville-type norm bound and Cramer's rule. The technique is classical; I do not recall it applied to stabilizer spans, but I would not call it new mathematics.

## Not checked

- (P1) and (P2) were taken as given, as instructed. I only verified the arithmetic that derives $R_0(n)$ from (P1).
- Note 03: Section 3.2 (it rests on S4233), the sentence citing S3601 after Lemma 2.1, the second remark after Theorem 2.2 (codes of distance $d$), and Sections 5 and 6.
- Note 04: Sections 1, 4 and 5.

## Summary table

| Claim | Verdict | Reason |
|---|---|---|
| C1. Note 03, Lemma 1.1 | Correct | All four identities recomputed; $K_cT_S=[S\in U](-1)^{\langle S,x_0\rangle}\zeta^{|x_0|}2^{-5}Z^{|S|}\tau$; trace check $2\cdot2^{10}=2^{11}$; each $K_c$ is a product of Pauli projectors, a Clifford and a decoder. |
| C2. Note 03, Lemma 2.1 | Correct | Main term is branch-independent up to phase and sign; $p_w\le7/\binom{n-w+2}2<56/n^2$ holds and is an equality at $n=15$, $w=3$ ($35/455=7/91$); no normalisation of $v$ needed, $e_\emptyset=0$ harmless. |
| C3. Note 03, Theorem 2.2 and Corollary 3.1 | Correct | Drift $<14.94\,\delta/n$, $|a|-|b|\ge0.1464\ge\frac17$, formula for $\delta_\ell$ right; plane-fix bound true but needs the line $\|(a+bQ)^{-1}\|=1/\min|a\pm b|$; $\delta\le\frac14$ not needed (any $\delta$ with $1-\sqrt2\delta-30\delta/n>0$); conjugate maps at even levels are well defined. |
| C4. Note 03, Propositions 4.1, 4.2, Corollary 4.3 | Correct | $p^2-iq^2\ne0$ since $i$ is not a square in $\mathbb Q(i)$; $\epsilon\ge\|\lambda\|_1^{-2}$ and the Cramer–Hadamard bound are right. Wording: $\epsilon$ is an unnormalised sup norm; the "exact exponential bound" in the last paragraph is hypothetical, not a theorem. |
| C5. Note 04, (P3) and (P4) | Correct | Cauchy–Schwarz over the two measurement branches gives $\max_bq_b\ge\|v\|^2$; $p'\le p$ by optimality of $W$; Parseval over syndromes and the mediant inequality check out. |
| C6. Note 04, Lemma 3.1, Theorem 3.2, Corollary 3.3 | Minor | Theorem 3.2 and $R_0(n)$ correct ($12\sqrt{R\log_2(2R)}\le0.12792\,n$). Lemma 3.1's second inequality fails for arbitrary decompositions when $W_I\cap W_J\ne0$ (example $W_I=W_J$): add $W_I\cap W_J=0$. Corollary needs $n\ge n_0(\epsilon)$; its gloss "up to constant error" is not justified. |

Overall: the error-reduction theorem (Lemma 1.1, Lemma 2.1, Theorem 2.2) is correct as stated. The only mathematical repair needed anywhere is the hypothesis in Lemma 3.1 of note 04; it does not affect Theorem 3.2 or the three items of Corollary 3.3.
