# Referee report on line 20 (`20-halving-ratio.md`)

Independent referee. I did not write the file under review and did not edit it.
Method: reading and hand computation only (no code was run).

Status: COMPLETE.

## 0. Scope and conventions

Read: `00-brief.md`, note `04` (Sections 2, 3), line 13 (Sections 1, 3, 5, 6), and all of `20-halving-ratio.md`.
Quoted and not re-derived here: (P1) [[S2305]], the stabilizer fidelity $F^n$ of $T^{\otimes n}$, (P4), and the statement of line 13's Theorem 6.1 (I re-derived the profile inequality it gives, see A5). Line 10's gadget (used only in an unlabelled paragraph of Section 5) was not checked.

Constants recomputed by hand:
$F=\frac{2+\sqrt2}4=0.853553$, $\xi=1/F=4-2\sqrt2=1.171573$, $\ln\xi=0.158347$, $\log_2\xi=0.228447$, $\log_\xi2=4.3774$, $1-F=\frac12(1-2^{-1/2})=0.146447$, $\rho=2^{-1/2}$.

Inner product linear in the second argument; $a_i=\langle s_i,t\rangle$, $c=G^{-1}a$, $v=\sum_ic_is_i$ gives $\langle s_j,v\rangle=(Gc)_j=a_j$, so $v=P_Wt$ and $p=c^*Gc=a^*G^{-1}a$, as the file says.

Verdicts: **Correct**, **Minor** (correct after the stated fix), **Wrong**.
Overall: I found no wrong step in any of A1 to A7. The defects are in the prose around the theorems (Section "PROVED labels" below), not in the propositions.

## A1. Section 1: abstract collective capture

**Verdict: Correct.**

*Proposition 1.1.* $W_I\subseteq W$ gives $P_{W_I}P_W=P_{W_I}$, so $P_{W_I}t=P_{W_I}v$. Then $\|P_{W_I}v\|^2=p-\|(1-P_{W_I})v\|^2$ and $(1-P_{W_I})v=(1-P_{W_I})v_J=\sum_{j\in J}c_js_j^\perp$. Gram matrix of the $s_j^\perp$: $\langle s_j,(1-P_{W_I})s_k\rangle=G_{jk}-G_{jI}G_{II}^{-1}G_{Ik}$, the Schur complement, equal to $((G^{-1})_{JJ})^{-1}$ by block inversion. For $J=\{i\}$: $S_J=1/(G^{-1})_{ii}=\mathrm{dist}(s_i,W_{[R]\setminus i})^2$. All correct.

*Proposition 1.2.*
(a) $a_I^*G_{II}^{-1}a_I\ge\|a_I\|^2/\lambda_{\max}(G_{II})$, $p\le\|a\|^2/\lambda_{\min}(G)$, one of two complementary halves has $\|a_I\|^2\ge\frac12\|a\|^2$, and $\lambda_{\max}(G_{II})\le\lambda_{\max}(G)\le\mathrm{tr}\,G=R$. Correct.
(b) Redone. For a uniform $I$ of size $R/2$: $\Pr[i\in I]=\frac12$, $\theta'=\Pr[i,j\in I]=\frac{R-2}{4(R-1)}\le\frac14$. Mean of $\langle v_I,t\rangle$ is $\frac12c^*a=\frac p2$. $\mathbb E\|v_I\|^2=\theta'(p-\|c\|_2^2)+\frac12\|c\|_2^2=\theta'p+(\frac12-\theta')\|c\|_2^2\le\frac p4+\frac12\|c\|_2^2$. With $X=\langle v_I,t\rangle$, $Y=\|v_I\|^2$ ($Y=0$ only if $c_I=0$, and then $X=0$): $\mathrm{cap}_{W_I}\ge|X|^2/Y$ and $(\mathbb E|X|)^2\le\mathbb E[|X|^2/Y]\,\mathbb EY$, so $\mathbb E\,\mathrm{cap}_{W_I}\ge\frac{p^2/4}{p/4+\|c\|_2^2/2}=\frac{p^2}{p+2\|c\|_2^2}$. Correct. (Not needed: since $\frac12-\theta'=\frac R{4(R-1)}$, the same proof gives the slightly better $p^2/(p+\frac R{R-1}\|c\|_2^2)$.)
(c) One of the two overlaps is at least $\frac p2$ in modulus; $|\langle v_I,t\rangle|=|\langle v_I,P_{W_I}t\rangle|\le\|v_I\|\sqrt{p/K}$; triangle inequality. Correct. It holds for any split, not only halves.

*Remarks.* $p=\sum_i\bar c_ia_i\le\|c\|_1F^{n/2}$ gives $\|c\|_1\ge pF^{-n/2}$ and $\|c\|_2^2\ge p^2\xi^n/R$: correct. Two stabilizer states: $\lambda_{\min}=1-|G_{12}|\ge1-2^{-1/2}$, so $\mathrm{cap}\le\frac{2F^n}{1-2^{-1/2}}=2\sqrt2(\sqrt2+1)F^n=(4+2\sqrt2)F^n=6.83F^n$: correct.

*Remark 1.3, recomputed.* $G=\mathrm{tridiag}(\gamma,1,\gamma)$, solve $Gx=\mathbf 1$: $x_1=x_3=1-\gamma x_2$ and $2\gamma(1-\gamma x_2)+x_2=1$, so $x_2=\frac{1-2\gamma}{1-2\gamma^2}$ and $\mathbf 1^Tx=2+(1-2\gamma)x_2=2+\frac{(1-2\gamma)^2}{1-2\gamma^2}$.
At $\gamma=0.7$: $x_2=-0.4/0.02=-20$, $x_1=x_3=15$; check $15-14=1$ and $10.5-20+10.5=1$; sum $=10$. So $\mathrm{cap}=10a^2$.
Second check through the spectrum: eigenvalues $1,1\pm\gamma\sqrt2=1,\ 1.98995,\ 0.01005$ (positive definite exactly for $\gamma<2^{-1/2}$); $\mathbf 1$ has squared components $2.9142$ and $0.0858$ on the top and bottom eigenvectors $(1,\pm\sqrt2,1)/2$ and $0$ on the middle one; $2.9142/1.98995+0.0858/0.01005=1.464+8.536=10.00$.
Superadditive iff $(1-2\gamma)^2>1-2\gamma^2$ iff $\gamma>\frac23$: correct, so the window is $\frac23<\gamma<2^{-1/2}$. A unit target with equal overlaps $a$ exists iff $10a^2\le1$. Best pair: $\{1,3\}$ with capture $2a^2$, so the triple is collective by the factor $5$.
Stabilizer exclusion: the only stabilizer modulus in $(\frac23,2^{-1/2}]$ is $2^{-1/2}$, where $G$ is singular with kernel $(1,-\sqrt2,1)$, so $s_2=(s_1+s_3)/\sqrt2$ (the Gram matrix of a path can be made real by rephasing). Correct. Small wording point: "all overlaps are positive" should be "nonnegative" ($G_{13}=0$).

## A2. Propositions 2.1 and 2.2

**Verdict: Correct.**

*Setup.* In the magic basis $2^{-n}\sum_hC^h$ has matrix elements $2^{-n}\sum_h(-1)^{\langle h,S\rangle}=[S=\emptyset]$, so it is $|t\rangle\langle t|$. Each $C^h$ is a Hermitian Clifford unitary fixing $t$.

*Proposition 2.1(a).* With $r=t-v\perp W$ and $\sigma'\notin W$, the new capture is $p+|\langle\hat u,t\rangle|^2$, $\hat u$ the normalised $(1-P_W)\sigma'$, and $\langle(1-P_W)\sigma',t\rangle=\langle\sigma',r\rangle$; so the gain is $|\langle\sigma',r\rangle|^2/\mathrm{dist}(\sigma',W)^2\ge|\langle\sigma',r\rangle|^2$. For $\sigma'=C^h\sigma$: $\langle C^h\sigma,r\rangle=\langle\sigma,t\rangle-\langle\sigma,C^hv\rangle$, and the average of $C^hv$ is $\langle t,v\rangle t=pt$. So the average is $(1-p)\langle\sigma,t\rangle$ and some $h$ has at least that modulus; if that modulus is positive then $C^h\sigma\notin W$ automatically. $C^h\sigma$ is a stabilizer state. With $\sigma=|+\rangle^{\otimes n}$ and $W$ optimal: $f_n(R+1)\ge f_n(R)+(1-f_n(R))^2F^n$. Correct. The integrated form $f_n(R)\ge\min(\frac12,RF^n/4)$ also checks (increments at least $F^n/4$ while $f\le\frac12$).

*Proposition 2.1(b).* Remove $s_i$, apply (a) to $W_{-i}$ ($R-1$ states, capture $p-\ell_i$), compare with $f_n(R)=p$: $\ell_i\ge(1-p+\ell_i)^2|\langle\sigma,t\rangle|^2$ for every stabilizer $\sigma$. $\sigma=|+\rangle^{\otimes n}$ and $\sigma=s_j$ give the two statements. Correct (for $p<1$).

*Two optimal spans (labelled PROVED).* With $v=\sum_Se_ST_S$ (coefficients of $v$, so $e_\emptyset=p$): $v_+=\sum_{\langle h,S\rangle=0}e_ST_S\in W+C^hW$, $\langle v_+,t\rangle=p$, $\|v_+\|^2=p-\|v_-\|^2$, hence $f_n(2R)\ge p^2/(p-\|v_-\|^2)$ and $\|v_-\|^2\le p-p^2/f_n(2R)$. Correct. The $e_S$ here are those of $v$, not of $\hat v$ as in Corollary 3.2; the file does not say so.

*Proposition 2.2.* $W$ is $H$-invariant, so $P_W$ commutes with $C^h$ ($h\in H$) and $C^hP_Wt=P_Wt$: $P_Wt\in W^H=P_HW=P_HW'$ (using $P_HC^h=P_H$). For a subspace $U\subseteq W$ containing $P_Wt$, $P_Ut=P_Wt$; so $\mathrm{cap}_W(t)=\mathrm{cap}_{P_HW'}(t)=\max_{w\in W'}|\langle P_Hw,t\rangle|^2/\|P_Hw\|^2$ and $\langle P_Hw,t\rangle=\langle w,t\rangle$. Correct.
Transversal: $\gamma$ exists because $P_Wt\in P_HW'$. $p=\langle P_Wt,t\rangle=2^d\sum_k\bar\gamma_k\langle s_k,t\rangle$, so $\langle w,t\rangle=2^{-d}p$ for every choice of the $h_k$. $\mathbb Ew=\sum_k\gamma_kP_Hs_k=2^{-d}P_Wt$ and, the summands being independent, $\mathbb E\|w\|^2=\|\mathbb Ew\|^2+\sum_k|\gamma_k|^2(1-\|P_Hs_k\|^2)\le2^{-2d}p+\|\gamma\|_2^2$. Some choice has $\|w\|^2$ at most the mean, and $\mathrm{cap}_{W''}\ge|\langle w,t\rangle|^2/\|w\|^2\ge p/(1+2^{2d}\|\gamma\|_2^2/p)$. Correct.
Follow-up bound: $2^{-d}p\le\|\gamma\|_1F^{n/2}$ gives $\|\gamma\|_2^2\ge2^{-2d}p^2\xi^n/R'$. Correct.

*Prose after 2.2.* "Thinning costs exactly the mass of the optimal $w$ outside the invariant sector" is not what is proved: the two maxima in the display are attained at different $w$, and what follows is $\mathrm{cap}_{W'}\ge\mathrm{cap}_W\cdot\|P_Hw^*\|^2/\|w^*\|^2$ for the maximiser $w^*$ of the first. "Closure under symmetries does not make thinning easier" is an interpretation of the fact that the random-transversal bound degenerates; it is not a theorem. See the list of labels below.

## A3. Lemma 3.1 and Corollary 3.2

**Verdict: Correct.**

*Definitions.* $\pi_b=\|L_bt\|^2$ and $y_b=\|L_bv\|^2/p$ both sum to $1$ because $\sum_bL_b^\dagger L_b=1$ and $\|t\|^2=1$, $\|v\|^2=p$. $\mathrm{cap}_b$ is defined when $\pi_b>0$; for $\pi_b=0$ the term $\pi_b\mathrm{cap}_b$ is $0$ and $x_b=0$, so nothing is lost. $B=\sum_b\sqrt{\pi_by_b}\le1$.

*First inequality.* $p=\langle t,v\rangle=\sum_b\langle L_bt,L_bv\rangle$; since $L_bv\in L_bW$, $|\langle L_bt,L_bv\rangle|=|\langle P_{L_bW}L_bt,L_bv\rangle|\le\sqrt{\pi_b\mathrm{cap}_b}\,\|L_bv\|$; Cauchy–Schwarz over $b$ with $\sum_b\|L_bv\|^2=p$ gives $p\le(\sum_b\pi_b\mathrm{cap}_b)^{1/2}p^{1/2}$. Correct.

*Second inequality.* $\mathrm{cap}_b\ge|\langle L_bt,L_bv\rangle|^2/(\pi_b\|L_bv\|^2)=p|x_b|^2/(\pi_by_b)$, and $1=\sum_bx_b\le\sum_b\frac{|x_b|}{\sqrt{\pi_by_b}}\sqrt{\pi_by_b}\le B\max_b\frac{|x_b|}{\sqrt{\pi_by_b}}$ (terms with $\pi_by_b=0$ have $x_b=0$). So $\max_b\mathrm{cap}_b\ge p/B^2$. Correct. Consistency: $p\le\sum_b\sqrt{\pi_b}\sqrt{py_b}=\sqrt pB$, so $p\le B^2$ and the bound never exceeds $1$.

*Tests.* $t=T$, $W=\mathbb C|0\rangle$, $p=\frac12$: in the $Z$ basis $\pi=(\frac12,\frac12)$, $y=(1,0)$, $B^2=\frac12$, bound $1$, true branch capture $1$. In the $X$ basis $\pi=(F,1-F)$, $y=(\frac12,\frac12)$, $B=0.6533+0.2706=0.9239$, bound $0.586\le1$. The file's own check ($W=\mathbb C|+\rangle$, $X$ basis, $B^2=F$) is right.

*Corollary 3.2.* For $L_b=\langle P,b|\otimes1$ on qubit $j$: $L_bt=\langle P,b|T\rangle\,T^{\otimes(n-1)}$ with $\pi_b\in\{\frac12,F,1-F\}$, all positive, and $L_bW$ is spanned by at most $R$ stabilizer states. So $f_{n-1}(R)\ge\max_b\mathrm{cap}_b$.
- $\omega_j$: on qubit $j$ the vector $T_S$ carries $T$ if $j\notin S$ and $ZT\perp T$ if $j\in S$, so $\langle T|\rho_j|T\rangle=1-\omega_j$. Correct.
- Outcome laws: $\pi_\pm=\frac12(1\pm\tau_P)$, $y_\pm=\frac12(1\pm r_P)$, total variation $|r_P-\tau_P|/2$. Correct. $\vec\tau=(2^{-1/2},2^{-1/2},0)$ is the Bloch vector of $T$. Correct.
- $1-B\ge\frac12\mathrm{TV}^2$: for two-point laws $(a,1-a)$, $(b,1-b)$ one has $1-B^2-(a-b)^2=a(1-a)+b(1-b)-2\sqrt{a(1-a)b(1-b)}\ge0$, so $B^2\le1-\mathrm{TV}^2$, which implies the inequality used ($1-B\ge\mathrm{TV}^2/(1+B)$). Then $B^2\le B\le1-(r_P-\tau_P)^2/8$. Correct.
- $1-\omega_j=\frac12(1+\vec r\cdot\vec\tau)$ gives $(\vec\tau-\vec r)\cdot\vec\tau=2\omega_j$, so $|\vec r-\vec\tau|\ge2\omega_j$ and some coordinate has $|r_P-\tau_P|\ge2\omega_j/\sqrt3$. Hence $B^2\le1-\omega_j^2/6$ and $\max_b\mathrm{cap}_b\ge p/(1-\omega_j^2/6)\ge(1+\frac16\omega_j^2)p$. Correct.
- $\sum_j\omega_j=\sum_S|S||\hat e_S|^2\ge\Pr[S\ne\emptyset]=1-|\hat e_\emptyset|^2=1-p$ (as $\hat e_\emptyset=\langle t,\hat v\rangle=\sqrt p$). Correct.
- Dichotomy and the unconditional factor $1+\frac{(1-p)^2}{6n^2}$ (from $\max_j\omega_j\ge(1-p)/n$): correct.

*Two remarks, neither a defect.*
1. The constant can be doubled at no cost: using $B^2\le1-\mathrm{TV}^2$ directly gives $B^2\le1-\omega_j^2/3$, so $f_{n-1}(R)\ge(1+\frac13\max_j\omega_j^2)f_n(R)$.
2. The equality case must be read as "$B=1$ in all three Pauli bases iff $\hat v=T\otimes v'$", that is, Lemma 3.1 gives no gain. It does not say $f_{n-1}(R)=f_n(R)$ in that case, and the file should not be quoted that way.

*Question Boost (OPEN in the file).* The stated consequence is right: for $R<R_1(m)$ and $m\le n'\le n$, (P3) gives $f_{n'}(R)\le f_m(R)<\frac12$, so Boost applies at every step and $f_n(R)\le(1+c)^{-(n-m)}f_m(R)<\frac12(1+c)^{-(n-m)}$.

*Unlabelled paragraph "Why counting survivors fails".* The sentence "a generic stabilizer state has no stabilizer supported on fewer than about $n/2$ qubits" is true for a fixed set of fewer than $n/2$ qubits (the expected number of stabilizers supported in $M$ is about $2^{2|M|-n}$), not as a statement about minimum weight (which is about $0.19n$ for random states). For the instrument in question (one fixed Pauli type per measured qubit) the count is $2^{|M|-n}$, so the conclusion of the paragraph holds and is understated. Heuristic, and labelled as such by its position.

## A4. Proposition 3.3

**Verdict: Correct.**

*Chain.* $R^{(0)}=R_1(n)$, $n^{(j)}=n-jk$, $R^{(j+1)}=\lceil R^{(j)}/2\rceil$. The hypothesis is applied at $(n^{(j)},R^{(j)})$ for $j\le J-1$; it needs $n/2\le n^{(j)}\le n$ (true since $Jk\le n/2$) and $R^{(j)}\le R_1(n)$ (true). Induction from $f_n(R_1(n))\ge\frac12$ gives $f_{n^{(J)}}(R^{(J)})\ge\frac12K^{-J}$.

*Comparison with (P1).* $K^J\le2^{n/20-2}$, so $\frac12K^{-J}\ge2^{1-n/20}>2^{-n/20}\ge2^{-n^{(J)}/10}$ because $n^{(J)}\ge n/2$. (P1) gives $f_m(R)\le2^{-m/10}$ for $R\le R_0(m)$, $m$ large; I rechecked the constant: $12\sqrt{R\log_2(2R)}\le(0.228447-0.1)m$ needs $R\log_2(2R)\le1.1457\cdot10^{-4}m^2$, and $R=m^2/(17600\log_2m)$ gives at most $m^2/8800=1.1364\cdot10^{-4}m^2$. So $R^{(J)}>R_0(n^{(J)})\ge R_0(n/2)$.

*Rounding.* $R^{(j)}\le2^{-j}R^{(0)}+(1-2^{-j})$, so $R^{(J)}<2^{-J}R_1(n)+1$; with $R^{(J)}\ge R_0(n/2)+1$ (integers) this gives $R_1(n)>2^JR_0(n/2)$, as stated.

*The numerical instance.* $\log_2K=n/(40\epsilon\log_2n)$ gives $(n/20-2)/\log_2K=2\epsilon\log_2n-80\epsilon\log_2n/n$, so $J\ge2\epsilon\log_2n-1-o(1)$ (the file writes $-1$; the $o(1)$ is immaterial) and $J\le2\epsilon\log_2n$, whence $Jk\le n/2$ for $k\le n/(4\epsilon\log_2n)$. $R_0(n/2)\ge n^2/(70400\log_2n)$ for large $n$. So $R_1(n)\ge n^{2+2\epsilon}/(140800(1+o(1))\log_2n)\ge n^{2+\epsilon}$ once $n^\epsilon\ge140800(1+o(1))\log_2n$. Correct for $n\ge n_0(\epsilon)$; for $\epsilon=0.1$ this is $n$ about $2^{250}$, the same order as the threshold recorded in note `04`.

*For the proposed card S41707.* The hypothesis is needed for one value of $k$, not for all $k\le n/(4\epsilon\log_2n)$; by (P3) it is weakest at the largest $k$. The card should say "for $k=\lfloor n/(4\epsilon\log_2n)\rfloor$, all $n/2\le n'\le n$, all $R\le R_1(n)$, $n\ge n_0(\epsilon)$".

## A5. Propositions 3.4, 3.5, 5.1 and the side result

**Verdict: Correct** for the four mathematical statements. The barrier is correct in the sense "HR is not a formal consequence of the listed inequalities for the function $f_n(R)$"; its wording in the file is wider than that in three places (A5.5).

### A5.1 Proposition 3.4

(a) $P_{W_m\otimes\mathbb Cu}=P_{W_m}\otimes|u\rangle\langle u|$, so the padded span has capture $\mathrm{cap}_{W_m}(T^{\otimes m})\,F^{n-m}\ge\frac12F^{n-m}$ with $R_1(m)$ stabilizer states. Correct.
(b) $D(n)$ exists and is at least $1$ once $R_1(n)\ge2$ (that is $n\ge5$, since $F^4=0.531$, $F^5=0.453$), because $R_1(0)=1$. $R_1(n-D)\le R_1(n)/2$ gives $\lfloor R_1(n)/2\rfloor\ge R_1(n-D)$, then (a). For $k<D$: $R_1(n-k)>R_1(n)/2\ge\lfloor R_1(n)/2\rfloor$. Correct.
(c), first part. Each step sends $n'\mapsto n'-D(n')\ge n'(1-\frac1{4\beta})$ and halves $R_1$. The number of steps that stay above $n/2$ is $s^*=\lfloor\ln2/\ln(1-\frac1{4\beta})^{-1}\rfloor$; the file drops the floor. With $\ln(1-x)^{-1}\le x/(1-x)$: $s^*>(4\beta-1)\ln2-1=2.77\beta-1.69$, which exceeds $\beta$ for $\beta\ge1$. So $R_1(n)\ge2^{s^*}R_1(\lceil n/2\rceil)$ ($R_1$ is nondecreasing in $n$ by (P3)) and iterating gives $R_1(n)=\Omega(n^{s^*})$ with $s^*>\beta$: contradiction. Correct. The exponent "$1.38\beta$" is right up to the floor for $\beta\ge1.22$; nothing depends on it. For $\beta<1$ the hypothesis is false anyway.
(c), second part. Steps of size at most $n/(C\log_2(n/2))$ on $[n/2,n]$: at least $\lfloor\frac C2\log_2(n/2)\rfloor$ steps, so $R_1(n)\ge\frac12(n/2)^{C/2}R_1(\lceil n/2\rceil)$ (the file omits the $\frac12$ from the floor). Two rounds give $\frac14(n^2/8)^{C/2}\ge n^{C/2}$ for $n\ge8\cdot4^{2/C}$. Correct.
The sentence after the proposition also checks: if $D(n)\le k+\log_\xi K$ then $f_{n-k}(\lceil R_1(n)/2\rceil)\ge\frac12F^{(D-k)_+}\ge\frac1{2K}$.

### A5.2 Proposition 5.1 and the side result

First part: if $\lceil R/2\rceil\ge R_1(m)$ for some $n-k\le m\le n$, then 3.4(a) gives $f_n(\lceil R/2\rceil)\ge\frac12F^{n-m}\ge\frac12F^k$, against the hypothesis. So $R_1(m)>R/2$ for $m\ge n-k$ and, as $R\ge R_1(n)$, $R_1(n)<2R_1(n-k)$. Correct.

Side result. If $D(n)>\lambda n$ for all $n\ge n_0$, then with $k=\lfloor\lambda n\rfloor<D(n)$: $R_1(n)<2R_1(n-k)=2R_1(\lceil(1-\lambda)n\rceil)$. Iterating ($n_j\le(1-\lambda)^jn+1/\lambda$): $R_1(n)=O(n^{1/\log_2(1/(1-\lambda))})$. For $\lambda>1-2^{-1/2}$ the exponent is below $2$, against $R_1(n)>R_0(n)=\lfloor n^2/(17600\log_2n)\rfloor$. So $D(n)\le\lambda n$ infinitely often and then $f_n(\lfloor R_1(n)/2\rfloor)\ge\frac12F^{\lambda n}$ by 3.4(b). Correct.
Constant: $(1-2^{-1/2})\log_2\xi=0.292893\cdot0.228447=0.066911$. Taking $\lambda=0.2930$ gives exponent $0.066935$, and $\frac12F^{\lambda n}\ge2^{-0.067n}$ as soon as $n\ge1/(0.067-0.066935)$, about $1.5\cdot10^4$. So $f_n(\lfloor R_1(n)/2\rfloor)\ge2^{-0.067n}$ for infinitely many $n$: **Correct.** It is a constant in the exponent from the known quadratic bound, as the file says.

### A5.3 Proposition 3.5: the padded model, property by property

$h=\ln\rho$ is continuous, piecewise smooth, with slope $\ln\xi$ on $[0,m_0]$ and $\beta/m\le\beta/m_0\le\ln\xi$ on $[m_0,\infty)$; so (i) $\rho(m+s)\le\xi^s\rho(m)$, (ii) $\rho(m)\le\xi^m$, and (iii) $h$ is concave with $h(0)=0$ (used below; the file does not use it). For $\beta=2$: $m_0=\lceil12.63\rceil=13$, $\xi^{13}=7.83$, $\rho(m)=0.0463m^2$ for $m\ge13$.

1. *Monotone, $\Phi_n(1)=F^n$, sparsification.* $\mu(1)=0$; $R=\rho(\mu(R))\le\xi^{\mu(R)}$ gives $RF^n\le F^{n-\mu(R)}$. Correct. (The model satisfies more than the true profile is known to: the proved lower bound is $\min(\frac12,RF^n/4)$.)
2. *(P1).* Both for $\mu(R)\le n$ and for $\mu(R)>n$ it suffices that $\xi^{\mu}\le2^{12\sqrt{R\log_2(2R)}}$, and since $\log_2(2R)\ge1$ that $\mu\le(12/\log_2\xi)\sqrt{\rho(\mu)}=52.53\sqrt{\rho(\mu)}$. For $\mu\le m_0$: $\max_\mu\mu\xi^{-\mu/2}=2/(e\ln\xi)=2/0.43043=4.647$. For $\mu\ge m_0$: $\sqrt{\rho(\mu)}=\xi^{m_0/2}(\mu/m_0)^{\beta/2}\ge\xi^{m_0/2}\mu/m_0$, **which uses $\beta\ge2$**, and $m_0\xi^{-m_0/2}\le4.647$. Correct, with a factor $11$ to spare.
   *Range of $\beta$.* (P1) holds for the model for every $\beta\ge2$ and fails for every $\beta<2$: at $R=\rho(n)$ the model has $\Phi_n=1$ while the exponent $12\sqrt{R\log_2(2R)}=O(n^{\beta/2}\sqrt{\log n})$ is $o(n)$. So the stated range "$\beta\ge2$" is exact. This is as it must be, since (P1) alone forces $R_1(n)\ge n^2/(17600\log_2n)$.
3. *Symmetrisation.* I re-derived the profile inequality from the proof of line 13's Theorem 6.1: with $g=P_Wt$, $e_\emptyset=c$, $\sum_{S\ne\emptyset}|e_S|^2=c-c^2$, some $L$ of codimension $d$ has $\sum_{S\in L\setminus\emptyset}|e_S|^2\le2^{-d}(c-c^2)$, so $f_n(2^dR)\ge c^2/(c^2+2^{-d}(c-c^2))=\frac{2^dc}{2^dc+1-c}$. This is the inequality the file tests, and it implies both the upper bound of Theorem 6.1 and (P2) of note `04`. For the model the claim is $\xi^{j'}-1\le2^{-d}(\xi^j-1)$; if $j'>0$ then $j-j'=\mu(2^dR)-\mu(R)\ge0$ and (i) gives $2^d\le\xi^{j-j'}$, so $2^{-d}(\xi^j-1)\ge\xi^{j'}-\xi^{j'-j}\ge\xi^{j'}-1$. Correct.
4. *(P3).* $(n+1-\mu)_+-(n-\mu)_+\in[0,1]$. Correct.
5. *(P4).* If $\mu(R)\ge k$: left side $1$, right side below $\frac12$. Otherwise the right side is at most $\Phi_n(R)n^2/56=F^{k-\mu}\cdot F^{14k}\cdot\frac{225}{56}k^2$; $F^{14}=2^{-3.198}=0.10896$, $\frac{225}{56}=4.018$, product $0.4378$ at $k=1$, and $k^2F^{14k}$ decreases for $k\ge1$ ($0.191$ at $k=2$). Correct.
6. *Boost and padding.* $\Phi_n(R)\le\frac12$ means $n-\mu(R)\ge\log_\xi2=4.38>1$, so $\Phi_{n-1}(R)=\xi\Phi_n(R)$: Question Boost holds in the model with $c=\xi-1$. $\Phi_m(R)\ge\frac12$ iff $\mu(R)\ge m-\log_\xi2$, and then $\Phi_n(R)\ge\frac12F^{n-m}$. Correct.

*Rank and ratio.* $\Phi_n(\rho(n))=1$, so $R_1^\Phi(n)\le\lceil\rho(n)\rceil=O_\beta(n^\beta)$ (exactly $\lceil\rho(n-\log_\xi2)\rceil$). For $m\ge2^{1/\beta}m_0$: $\rho(m')=\rho(m)/2$ at $m'=2^{-1/\beta}m\ge m_0$, ratio $\xi^{m-m'}=\xi^{(1-2^{-1/\beta})m}$. At $\beta=2$, $m=n$: $2^{0.0669n}$; the exponent decreases with $\beta$ ($0.0642$ at $\beta=2.1$), so "$2^{0.067n}$" is an upper value attained at $\beta=2$. Correct.
I also checked that the model violates HR on the **whole** window of Theorem 3.2, not only near the top: at $\beta=2$, $\mu(R_0(n))=n/\sqrt{815\log_2n}$, so the ratio is at least $2^{n/(426\sqrt{\log_2n})}$ throughout $(R_0(n),R_1^\Phi(n)]$, above $2^{n/(20\epsilon\log_2n)}$ for large $n$.

### A5.4 Properties the file did not test (attempts to break the barrier)

The file claims "every property of the capture profile used in this round" and lists six. I tested four more; the model passes all of them, so the barrier is slightly stronger than stated.

- *Tensoring* ($f_{n+n'}(RR')\ge f_n(R)f_{n'}(R')$, the source of $\varrho_{n+n'}\le\varrho_n\varrho_{n'}$ in Theorem 6.1, which item 3 of the file does not cover). By (iii) $h$ is subadditive, so $\rho(\mu(R)+\mu(R'))\le RR'$ and $\mu(RR')\ge\mu(R)+\mu(R')$; hence $(n+n'-\mu(RR'))_+\le(n-\mu(R))_++(n'-\mu(R'))_+$. Holds.
- *The file's own exchange inequality 2.1(a)* ($f_n(R+1)\ge f_n(R)+(1-f_n(R))^2F^n$). Put $g(R)=\xi^{\mu(R)}$. For $R\le\xi^{m_0}$, $g(R)=R$. For $R\ge\xi^{m_0}$, $g'(R)=\xi^\mu\ln\xi\cdot\frac{\mu}{\beta R}\ge1$ because $\xi^\mu\ge R$ and $\mu\ln\xi\ge m_0\ln\xi\ge\beta$. So $g(R+1)-g(R)\ge1$ and $\Phi_n(R+1)-\Phi_n(R)\ge F^n$ while $\mu(R+1)\le n$; if $\mu(R+1)>n$ the claim is $1\ge\Phi+(1-\Phi)^2F^n$. Holds.
- *The unconditional boost of the Dichotomy* ($f_{n-1}(R)\ge(1+\frac{(1-p)^2}{6n^2})f_n(R)$). For $\mu\le n-1$ the ratio is $\xi$; for $n-1<\mu<n$ it is $1/p$ and $\frac1p-1\ge1-p$. Holds.
- *The two-state bound* $f_n(2)\le(4+2\sqrt2)F^n$: $\Phi_n(2)=2F^n$. Holds.

*One property the model does violate.* $\Phi_n(R)=1$ for $R\ge\rho(n)=O(n^\beta)$, that is, the model has polynomial **exact** rank. It therefore contradicts the hypothesis $c_T>0$ (S41570), which the brief allows a proof to use. So the barrier covers proofs from the listed inequalities alone; it says nothing about a proof that also uses $c_T>0$. HR concerns only $R\le R_1(n)$, so I expect that the model can be capped above the top (for instance by $R/(R+R_1^\Phi(n))$, the closure of the truncated model under item 3) without losing the six properties, but I did not verify this and the file does not address it. The file should state the limitation.

### A5.5 What the propositions do and do not show

- Unconditional: the top halving ratio is at most $2\xi^{D(n)}$ (3.4(b)); short doubling at all scales implies large $R_1$ (3.4(c)); the six (ten) inequalities do not imply HR (3.5).
- Conditional on the open Question Boost: $f_n(\lfloor R_1(n)/2\rfloor)\le\frac12(1+c)^{-(D(n)-1)}$ (the file omits the harmless $\frac12$), so the top ratio is $\exp(\Theta(D(n)))$.
- Not shown: that HR is equivalent to the goal. If $R_1(n)$ grows like $n^3$, the goal holds, $D(n)\approx0.21n$, and under Boost HR fails at the top. The file's third bullet says this correctly (the little-$o$ form of HR is strictly stronger than the goal). The headline of Summary item 1 ("HR at fixed $n$ is the goal in another form") and the sentence of the wave-4 brief ("HR is the goal restated") are therefore too strong: the accurate statement is "at the top, HR is implied by, and under Boost equivalent to, a short doubling length of $R_1$, which is a growth statement stronger than the goal".
- "HR cannot be derived from (P1)–(P4), Theorem 6.1 of line 13 **and Lemma 3.1**": Lemma 3.1 is a statement about spans, not about the profile, and the model can only respect its profile-level consequences ((P3), the unconditional boost, Question Boost). Used on actual spans the lemma proves things no profile inequality gives (Theorems 4.1, 4.2). Fix: replace "and Lemma 3.1" by "and the profile-level consequences of Lemma 3.1".

## A6. Theorem 4.1

**Verdict: Correct.**

*Constant, recomputed.* $1-F=0.146447$, $2(2-F)=2.292893$, $\mu=0.063870$, $F_1=0.936130$; $\ln F_1=-0.066001$, $\log_2F_1=-0.09522$. So $F_1=2^{-0.0952}$ as stated. Identity used: $2\mu+\frac{2\mu}{1-F}=2\mu\cdot\frac{2-F}{1-F}=1$. Correct.

*Proof, redone.* $L_b=\langle P,b|\otimes1$ on the first qubit. A product state $u\otimes s'$ is sent to $\langle P,b|u\rangle s'$, which vanishes iff $u$ is the other eigenstate of $P$. So $L_bW$ is spanned by at most $R-N_{P,b}$ product stabilizer states on $n-1$ qubits, the branch target is $T^{\otimes(n-1)}$, and $\pi=(\frac12,\frac12)$ for $Z$, $(F,1-F)$ for $X$ and for $Y$ (since $|\langle+|T\rangle|^2=\frac12(1+\cos\frac\pi4)$, $|\langle{+i}|T\rangle|^2=\frac12(1+\sin\frac\pi4)$). By the first inequality of Lemma 3.1 and the induction hypothesis,
$$\mathrm{cap}_W\le\sum_b\pi_b(R-N_{P,b})F_1^{n-1}=\Big(R-\sum_b\pi_bN_{P,b}\Big)F_1^{n-1}\le\big(R-\min_b\pi_b\,R_P\big)F_1^{n-1},$$
using $N_{P,+}+N_{P,-}=R_P$. $R_Z+R_X+R_Y=R$; if $\frac12R_Z<\mu R$, $(1-F)R_X<\mu R$ and $(1-F)R_Y<\mu R$ all held, the sum would be below $(2\mu+\frac{2\mu}{1-F})R=R$. So some $P$ gives the factor $1-\mu=F_1$. Base case $n=0$: capture at most $1\le R$, and $0$ for $R=0$. The induction is on arbitrary spans of product stabilizer states, so it applies to each branch. No gap.

*Hand tests.*
- $n=1$, $R=1$: true maximum $F=0.8536\le F_1=0.9361$.
- $n=1$, $R=2$: two distinct stabilizer states span $\mathbb C^2$, capture $1$; the bound is $2F_1=1.872\ge1$. **The bound allows capture $1$ at $R=2$**, as it must.
- $n=1$, family $\{|+\rangle,|{+i}\rangle\}$ through the proof: $R_X=R_Y=1$, $(1-F)R_X=0.1464\ge\mu R=0.1277$, choose $X$: branch $+$ keeps both states (bound $2$), branch $-$ kills $|+\rangle$ (bound $1$): $2F+(1-F)=1.854\le2F_1=1.872$.
- $n=1$, family $\{|0\rangle,|1\rangle\}$: $R_Z=2$, each branch keeps one state: $\frac12+\frac12=1$, equal to the true capture.
- $n=2$, $R=1$: $F^2=0.7286\le F_1^2=0.8763$. $n=2$, $R\ge2$: the bound is $2F_1^2=1.753\ge1$, vacuous, hence true. (For orientation: $T^{\otimes2}$ is not a combination of two product stabilizer states, since $a\otimes b+c\otimes d$ is a product only if $a\parallel c$ or $b\parallel d$, which would make a factor of the sum proportional to a stabilizer state; so the product-dictionary rank of $T^{\otimes2}$ is at least $3$, consistent with the bound.)
- $n$ general, $R=1$: $F^n\le F_1^n$. $R=2^n$ (a product basis): $1\le(2F_1)^n$.
- Consistency with line 13's Theorem 5.5′ (capture at most $RF^n$ for sub-families of $\{|+\rangle,|{+i}\rangle\}^{\otimes n}$): weaker here, $F_1>F$, no conflict. For that sub-dictionary the proof gives $1-\frac{1-F}2=0.9268$, as the file says.

*Corollary.* Distance at most $\delta$ gives capture at least $1-\delta^2$, so $R\ge(1-\delta^2)F_1^{-n}=(1-\delta^2)2^{0.0952n}$. Correct.

Novelty: not checked by me either. A lower bound of this kind for decompositions into product stabilizer states is the sort of statement that may exist in the literature; the card should carry that warning.

## A7. Theorem 4.2

**Verdict: Correct.**

*Proof, redone.* Induction on the number of blocks $L$; base $L=0$ as before.
- Every stabilizer state $\phi$ on the first block has a nontrivial stabilizer $\epsilon\prod_{j\in J}P_j$, $\epsilon=\pm1$, $J\ne\emptyset$ (stabilizer elements are Hermitian). A pattern $Q\in\{X,Y,Z\}^{B_1}$ agreeing with it on $J$ exists, so by pigeonhole over the $3^{B_1}$ patterns some $Q$ is compatible with at least $3^{-B_1}R$ of the states.
- For $|b\rangle$ the product eigenstate of $Q$ with eigenvalues $b_j$: $\langle b|\phi\rangle=\langle b|\epsilon\prod_{j\in J}P_j|\phi\rangle=\epsilon\prod_{j\in J}b_j\,\langle b|\phi\rangle$, so $\langle b|\phi\rangle=0$ unless $\prod_{j\in J}b_j=\epsilon$. Correct.
- Under the law $\pi$ of $T^{\otimes B_1}$ the $b_j$ are independent with means $\langle T|Q_j|T\rangle$, equal to $2^{-1/2}$ for $X$ and $Y$ and $0$ for $Z$, all nonnegative. $\Pr[\prod_{j\in J}b_j=-\epsilon]=\frac12(1-\epsilon\prod_{j\in J}\mathbb Eb_j)\ge\frac12(1-2^{-|J|/2})\ge\frac12(1-2^{-1/2})=1-F$. Correct; the bound is uniform over the compatible states although each has its own $(J,\epsilon)$.
- Every $\pi_b=\prod_j|\langle Q_j,b_j|T\rangle|^2$ is positive, the branch target is $T^{\otimes(n-B_1)}$, and the survivors are block products over the remaining blocks. With $R_b$ the number of survivors, $\sum_b\pi_bR_b=\sum_i\Pr_\pi[i\text{ survives}]\le R-3^{-B_1}R(1-F)$. Lemma 3.1 and the induction hypothesis give the factor $1-(1-F)3^{-B_1}=1-0.1464\cdot3^{-B_1}$. Correct.

*Consequences.* Equal blocks: $(1-0.146\cdot3^{-B})^{n/B}\le\exp(-0.146\,n/(B3^B))$. For $B\le0.6\log_2n$: $3^B\le n^{0.6\log_23}=n^{0.951}$, so the exponent is at least $0.146\,n^{0.049}/(0.6\log_2n)$, which is $\omega(\log n)$: superpolynomial rank, but only for astronomically large $n$ (the exponent $0.243\,n^{0.049}/\log_2n$ exceeds $\ln n$ only beyond about $n=2^{380}$: at $\log_2n=382$ it is $2^{18.73}\cdot0.243/382=276$ against $\ln n=265$). Correct as an asymptotic statement.

*Tests.* $B=1$: factor $1-(1-F)/3=0.9512$, weaker than $F_1=0.9361$ of Theorem 4.1 (which optimises over three bases with their own death rates): consistent. One block of size $n$, $R=1$: $F^n\le1-0.146\cdot3^{-n}$, true ($n=1$: $0.854\le0.951$). One block, $R\ge2$: vacuous.

The remark that the partition must be common to the family is right and is needed in the step "the survivors are block products over the remaining blocks".

## A8. Section 5 examples (labelled "PROVED by the computations indicated")

Not in my list, checked because of the label.
- *Path.* $w_i\propto\delta_{x_{i-1}}+\delta_{x_i}$ are stabilizer states; their span is $\{g$ on the path$:\sum_i(-1)^ig(x_i)=0\}$; the target restricted to the path is $\cos^n\theta\,(-1)^i(1-\epsilon)^i$; so the capture is $\cos^{2n}\theta$ times the sum of squared deviations of $(1-\epsilon)^i$ from its mean. With $(1-\epsilon)^i\approx1-\epsilon i$: all states $\epsilon^2n(n+1)(n+2)/12\approx\epsilon^2n^3/12$; alternate states (orthonormal, each overlap squared $\approx\epsilon^2/2$) $\epsilon^2n/4$; first half $\epsilon^2n^3/96$. Ratios $n^2/3$ and $8$. Correct to leading order in $\epsilon n$, which is all that is claimed.
- *Anti-aligned pair.* $\||0\rangle-|+\rangle\|^2=2-\sqrt2$, overlap squared with $|0\rangle$ and with $|+\rangle$ equal to $(1-\rho)^2/(2-\sqrt2)=\frac{1-\rho}2=0.1464$, pair capture $1$, ratio $6.83=2/(1-\rho)$. $\psi=(\sin\frac\pi8,-\cos\frac\pi8)$ has Bloch vector $(-1,0,-1)/\sqrt2$, a Clifford image of $T$, fidelity $0.854$ with $|1\rangle$ and $|-\rangle$. Correct.
- The paragraph on line 10's gadget ("the first half of the chain captures that direction up to $3^{-n/2}$") rests on line 10 and was **not checked**; the file marks the general statement HEURISTIC.

## PROVED labels that are only heuristic

Every proposition, lemma, corollary and theorem labelled PROVED has a complete proof (up to the floor constants noted in A5.1). The following statements are presented with the weight of results, or sit in the PROVED list or the Attempts lines, and are in fact interpretation or one-directional.

1. **Summary item 1, headline: "HR at fixed $n$ is the goal in another form, not a reduction".** Not proved as an equivalence. Proved: HR implies the goal (note `04`); at the top, a short doubling length implies HR; under the OPEN Question Boost the converse at the top. A profile with $R_1(n)\approx n^3$ satisfies the goal and (under Boost) violates HR. The wave-4 brief repeats the headline as "HR is the goal restated"; that sentence should be corrected to the form given in A5.5.
2. **Summary item 1: "The little-$o$ form of HR is equivalent in strength to superpolynomial rank".** Only the implication HR $\Rightarrow R_1(n)=n^{\omega(1)}$ is proved (Theorem 3.2 of note `04`). No converse is proved, and under Boost the top form needs $D(n)=o(n/\log n)$, which by iterating 3.4(c) forces $R_1(n)=n^{\omega(\log n)}$, more than superpolynomial.
3. **Summary item 3: "collectivity is exactly large coefficients", and the Attempts line "random half or random transversal: works iff $\|c\|_2^2\lesssim p$".** Proved: a collective family has $\|c\|_2^2\ge\frac{K-1}2p$ (from 1.2(b)) and large partial sums (1.2(c)); and the random-half bound is useless when $\|c\|_2^2\gg p$. Not proved: that large coefficients make a family collective (the file's own Section 5 gives ill-conditioned families that are not collective), nor that random halves actually fail. Replace "exactly" by "requires" and "iff" by "if; the bound is empty otherwise".
4. **Summary item 4 and the text after Proposition 2.2: "thinning by $|H|$ loses exactly the non-invariant mass of the optimal vector"; "closure under symmetries does not make thinning easier".** The first is an inequality evaluated at one vector (A2). The second is the observation that one method (random transversal) degenerates; it is not a lower bound on what a structured transversal can do.
5. **Barrier bullet after Proposition 3.5: "HR cannot be derived from (P1)–(P4), Theorem 6.1 of line 13 and Lemma 3.1".** True for the profile inequalities; "and Lemma 3.1" must be restricted to its profile-level consequences (A5.5). Also the barrier does not cover proofs that use the allowed hypothesis $c_T>0$, which the model violates (A5.4).
6. **Proposition 3.5, "every property of the capture profile used in this round".** The proof covers the six listed items. Completeness of the list is an assertion. I added tensoring, 2.1(a), the unconditional boost and the two-state bound (all hold, A5.4); I did not audit lines 10 to 12 for further profile properties.
7. **Corollary 3.2, "no boost ... if and only if".** Proved for "no gain from Lemma 3.1 ($B=1$ in the three bases)", not for "$f_{n-1}(R)=f_n(R)$".
8. **Section 5, "Conditioning with few states is not the issue".** Depends on line 10's gadget; unverified here, and its general form is labelled HEURISTIC by the author.

None of these affects a card proposed in the hand-back except in wording: S41706 should say "profile inequalities" and name the $c_T>0$ limitation; S41707 should fix the quantifier on $k$ (A4); S41702 can state the constant $\frac13$ (A3) and should phrase the equality case as in item 7.

## Summary table

| claim | verdict | one-line reason |
|---|---|---|
| A1. Section 1 (loss formula, half with capture $p^2/(p+2\|c\|_2^2)$, three-vector example) | Correct | every step redone; example recomputed two ways ($x=(15,-20,15)$, capture $10a^2$, window $\frac23<\gamma<2^{-1/2}$) |
| A2. Propositions 2.1, 2.2 (exchange; $H$-closed families) | Correct | averaging over $C^h$ and the variance computation for the random transversal check; only the prose "loses exactly" overstates |
| A3. Lemma 3.1, Corollary 3.2 | Correct | both Cauchy–Schwarz steps and the Bloch-vector argument check; constant improves to $\frac13$; "no boost iff" means $B=1$ |
| A4. Proposition 3.3 | Correct | chain, (P1) constant and rounding verified; card must fix the quantifier on $k$ and say $n\ge n_0(\epsilon)$ |
| A5. Propositions 3.4, 3.5, 5.1; side result $2^{-0.067n}$ | Correct | model passes (P1)–(P4), symmetrisation, sparsification, boost, plus tensoring and 2.1(a); (P1) holds exactly for $\beta\ge2$; $0.292893\cdot0.228447=0.0669$ |
| A5, barrier wording | Minor | restrict to profile inequalities (not "Lemma 3.1"), state that the model violates $c_T>0$, and drop "HR is the goal restated" |
| A6. Theorem 4.1 ($R\cdot0.936^n$) | Correct | $F_1=0.93613=2^{-0.0952}$; induction airtight; $n=1$, $R=2$ gives $1\le1.872$ |
| A7. Theorem 4.2 (block products) | Correct | pigeonhole over $3^{B_1}$ patterns and death probability at least $\frac12(1-2^{-1/2})=1-F$ check |

No claim is Wrong. Not verified: the inputs quoted from elsewhere ((P1), (P4), the fidelity $F^n$, line 10's gadget) and novelty of Theorems 4.1, 4.2 against the literature.
