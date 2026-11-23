# Line 07: referee of line 03 (`03-d2-slope.md`, cards S32860–S32875)

Status: DONE. No claim of line 03 is wrong. Theorem A (S32860) and all PROVED cards check, some with Description, `uses` or proof fixes. One unlabelled overstatement in the Theorem D "Reading" (local $X$-symmetries) is not proved. Two fix cards: S32960, S32961.

Referee: line 07, round 52. I did not write the object of review. Ids for fix cards: S32960–S32979 (`cards-07/`).

## 0 Inputs read

- Brief `00-brief.md`; object `03-d2-slope.md` (all sections) and every card in `cards-03/` (S32860–S32863, S32865–S32875).
- Ledger cards: [[S0004]], [[S0030]] (statement), [[S0031]], [[S0301]] (via uses), [[S0311]], [[S0314]], [[S0316]], [[S0317]], [[S0320]], [[S0323]], [[S0324]], [[S0326]], [[S0328]], [[S0350]], [[S0363]], [[S0364]], [[S0366]], [[S0367]], [[S0368]], [[S0371]], [[S0372]], [[S3425]] (only to exclude an extent bound at $k=2$), [[S4100]]; `ledger/TEMPLATE.md`.
- Grep of `ledger/cards/` for lower bounds on $D^n_2$ (`D^n_2`, `chi(D^n_2)\ge`, `\lfloor n/2\rfloor+1`, `n/2+1`, `gamma(3,b)\ge`, `liminf`): no card states $\chi(D^n_2)\ge\lfloor n/2\rfloor+1$, $\chi(D^{10}_2)\ge6$, a row-$3$ linear lower bound, or the targets S32866/S32867. The only cards using [[S0366]] are [[S0368]] and itself. The extent bounds ([[S3425]] and successors) are for $k=\lfloor cn\rfloor$ and say nothing at $k=2$.
- Not read: `attacks/dicke-program/proofs/separability_3b/REPORT.md` (the one bullet that cites it, Section 1.4, I re-proved from [[S0363]] and [[S0367]], see 1.7).

Method: every inequality re-derived by hand; every small $n$ tabulated; each card's Statement compared with the route file.

## 1 Verdicts

### 1.1 S32860 (Theorem A): Correct (with Description fixes, no Statement change)

Ingredients, each checked against its card.
1. [[S0320]] (refereed): $\chi(D^n_2)\ge\gamma(|A|,|B|)$ for every partition into nonempty parts; so $\chi(D^n_2)\ge\gamma(3,n-3)$ for $n\ge4$. Direct check: $\Pi_{-Z^A}\Pi_{-Z^B}\delta_{n,2}$ keeps exactly the edges with one end in each part, i.e. $W_3\otimes W_{n-3}$ up to reordering.
2. Row step. [[S0366]] (refereed) states $\gamma(3,b)-\gamma(3,b-2)\in\{1,2\}$ for $b\ge3$. The lower half is [[S0364]] (optimal $T$ of $\psi_{a,b}$, $a\ge1$, $b\ge2$: some triple with $|u_R|\ge2$ has drop $\ge1$) plus [[S0363]] with the sides exchanged (drop $\le|T|-\gamma(a,b-2)$ for $|u_R|\ge2$, needs $b\ge2$, $\gamma(a,0)=0$). So $\gamma(a,b)\ge\gamma(a,b-2)+1$ holds for every $a\ge1$, $b\ge2$, not only for $b\ge3$ (at $b=2$ it says $\gamma(a,2)\ge1$, trivial). The restriction $b\ge3$ in [[S0366]] comes from the upper half. Theorem A uses the step only at $b\ge7$, inside the range of [[S0366]] as stated, so citing [[S0366]] is enough. The Remark's "every $a$" is also correct, by the same two cards.
3. [[S0323]]: $\gamma(3,5)=\gamma(3,6)=5$. Only the lower bounds are used, and $\gamma(3,6)\ge5$ already follows from $\gamma(3,5)\ge5$ by monotonicity in $b$ ([[S0350]]). So for $n\ge8$ everything rests on one number: $\gamma(3,5)\ge5$.
4. Induction: $\gamma(3,b)\ge\lfloor(b+5)/2\rfloor$ for $b\ge5$. Base cases $b=5$ ($5$) and $b=6$ ($\lfloor11/2\rfloor=5$). Step: $\gamma(3,b)\ge\lfloor(b+3)/2\rfloor+1=\lfloor(b+5)/2\rfloor$. With $b=n-3$: $\lfloor(n+2)/2\rfloor=\lfloor n/2\rfloor+1$. Correct.
5. $n=7$: the claim is $\chi(D^7_2)\ge4$, and [[S0371]] gives $\ge5$. Only $\ge4$ is needed, and that also follows from [[S0320]] and $\gamma(3,4)=4$ ([[S0372]]). This avoids [[S0328]], whose referee report (History of S0328, 2026-10-04) says "Not established".

Small $n$ by hand (claim, value, source):

| $n$ | claim | known before | via the proof | upper bound |
|---|---|---|---|---|
| 6 | (excluded) | $\chi=3$ ([[S0371]]) | n/a | 3 |
| 7 | 4 | $\ge5$ ([[S0328]]) | $\gamma(3,4)=4$ | 6 |
| 8 | 5 | $\ge5$ ([[S0328]] + [[S0314]]) | $\gamma(3,5)=5$ | 6 |
| 9 | 5 | $\ge5$ (monotonicity) | $\gamma(3,6)=5$ | 8 ([[S0370]]) |
| 10 | 6 | $\ge5$ | $\gamma(3,7)\ge\gamma(3,5)+1=6$ | 9 ([[S0760]]) |
| 11 | 6 | $\ge5$ ([[S0311]]) | $\gamma(3,8)\ge\gamma(3,6)+1=6$ | not checked |

No conflict with any upper bound. The range $n\ge7$ is sharp: at $n=6$ the formula gives $4>3=\chi(D^6_2)$, and at $n=4,5$ it gives $3>2$.

Novelty. No card states $\chi(D^n_2)\ge\lfloor n/2\rfloor+1$ or $\chi(D^{10}_2)\ge6$ (grep, Section 0). The first new value is $n=10$, since $n=7,8,9$ are already known through [[S0328]]. But the bound is a three-line corollary of [[S0320]], [[S0366]] and [[S0323]], all of which were already in the ledger. It is new as a card and as a number, not as a method.

Status. `proved` is consistent with ledger practice, since a chain through `proved` computation cards is treated as proved. The card should still say that the $n\ge8$ part rests on the unrefereed computation [[S0323]], and the $n=7$ part on [[S0372]] or [[S0328]].

Fixes (Description and uses only; the Statement stays):
- F1.1: add [[S0372]] to `uses`, and state that $n=7$ needs only $\chi(D^7_2)\ge4=\gamma(3,4)$ ([[S0320]], [[S0372]]), so the card does not depend on the rank-$4$ exclusion [[S0328]].
- F1.2: add one sentence: "for $n\ge8$ the bound rests on $\gamma(3,5)\ge5$ ([[S0323]], a `proved` computation without a referee file); $n=7,8,9$ were already known ([[S0328]], [[S0314]]); the first new value is $n=10$."
- F1.3: the Remark's last sentence ("never produces $f(n)\to\infty$") is about one fixed cell. Reword it as "each fixed cell transports a fixed gain $t$; $f\to\infty$ would need cells with unbounded $\gamma(a,b)-\frac{a+b}2$, which is R2-type information".

### 1.2 S32861 (Lemma B): Correct

- Each allowed map (Hermitian Pauli projection, restriction $=$ projection followed by removal of $|\beta\rangle$, Clifford, removal of a tensor factor) sends a stabilizer state to a scalar multiple of a stabilizer state, or to $0$. So $\Phi T\setminus\{0\}$ is a set of (scalar multiples of) stabilizer states, a basis of $\operatorname{span}\Phi T$ can be chosen inside it, and $\Phi\psi\in\operatorname{span}\Phi T$ gives $\chi(\Phi\psi)\le\dim\operatorname{span}\Phi T$. Hence $\rho\le|T|-\operatorname{drop}_T(\Phi)$ for each $\Phi$ in the support. Averaging is linear.
- Second inequality: $\dim\operatorname{span}\Phi T\le|\{s:\Phi s\ne0\}|$, so $\operatorname{drop}_T(\Phi)\ge|\{s:\Phi s=0\}|$. Coincident images only increase the drop. $\mathbb E\sum_s\mathbf 1[\Phi s=0]=\sum_s\mu\{\Phi s=0\}$.
- The case $\Phi\psi=0$ is harmless ($\rho\le0$).
- Novelty: the point-mass case is projection monotonicity and the drop cap form of [[S0363]]; the averaged form is one line more. Fine as a technique card.

Description nit, not an error: "the slope is $\ge\frac1{2(1-\beta)}$" assumes $\rho=\frac n2-C$ and drops $\beta|T|$. Then $|T|\ge(\frac n2-C)/(1-\beta)$, slope $\frac1{2(1-\beta)}$. Correct as written.

### 1.3 S32862 (Lemma C, admissible maps): Correct with fixes (notation only)

(a), (b) Restrictions. $\delta|_{x_i=1}$ keeps the strings of weight $1$ on the other $n-1$ coordinates, which is $W_{n-1}$ unnormalized, of rank $\lceil\frac{n-1}2\rceil$ by [[S0030]]. $\delta|_{x_i=0}=\delta_{n-1,2}$, of rank $\ge\lceil\frac{n-2}2\rceil$ by [[S0311]] with $k=2$. A term is killed iff $A_s$ misses the hyperplane. Correct.

(c) Cuts. $\Pi_{-Z^C}s(x)=s(x)\,[\mathbf 1_C\cdot x=1]$, so $\Pi_{-Z^C}s=0$ iff $\mathbf 1_C\perp U_s$. Phases play no role. The image of $\delta$ is the set of cut edges, i.e. $W_{|C|}\otimes W_{n-|C|}$ reordered. [[S0317]] gives $\gamma(c,n-c)\ge\lceil c/2\rceil+\lceil(n-c)/2\rceil-1\ge\lceil n/2\rceil-1$, and at $c=1$ it is $\chi(W_{n-1})$. So the claimed residual for odd cuts, $\ge\lceil n/2\rceil-1$, is correct for every $\emptyset\ne C\subsetneq[n]$.

(d) $X$-projections, with $\sigma_q=i^{a\cdot b}X^aZ^b$ (Hermitian; $(\sigma_q\psi)(x)=i^{a\cdot b}(-1)^{b\cdot(x+a)}\psi(x+a)$ checked).
- $|a|=1$, $a=e_p$. On $x_p=0$: $\delta$ contributes $\delta_{n-1,2}$ (even weight), and $\sigma_q\delta$ contributes $i^{b_p}(-1)^{b_p}(-1)^{b'\cdot y}[|y|=1]$. The odd-weight projection kills the first part, leaving a $W_{n-1}$ with nonzero $\pm1,\pm i$ weights, of rank $\ge\lceil\frac{n-1}2\rceil$ ([[S0317]], $k=1$). Correct.
- $2\le|a|\le n-1$, with $p\ne p'$ in $\operatorname{supp}a$ and $x_p=x_{p'}=0$. Then $x+a$ has ones at $p,p'$, so it lies in $\Lambda_2$ iff $x=a''=a+e_p+e_{p'}$, and $a''$ is zero at $p,p'$, so it lies in the slice. When $|a|=4$, $a''$ is itself an edge of the slice, and its coefficient $1+\epsilon\theta$ can be $0$. This does not matter: the next step restricts $x_l=1$ with $l\notin\operatorname{supp}a$, and $l$ exists because $|a|\le n-1$. That kills $\delta_{a''}$, since $a''_l=0$, and leaves $\frac12W_{n-3}$, of rank $\lceil\frac{n-3}2\rceil$. Correct.
- $|a|=n$. With three coordinates restricted to $0$, $x+a$ has weight $\ge3$ and the image is $\frac12\delta_{n-3,2}$. Needs $n-3\ge2$, true for $n\ge5$. Rank $\ge\lceil\frac{n-4}2\rceil$ by [[S0311]]. Correct.
- Hence $\chi(\Pi^\epsilon_q\delta)\ge\lceil\frac{n-4}2\rceil$ for every $a\ne0$, which is the claimed residual. The composite kills every term that $\Pi^\epsilon_q$ kills, i.e. every $s$ with $\sigma_qs=-\epsilon s$.

Junk-robustness remark. The cut statement $\chi(\delta_{m,2}+\eta)\ge\gamma(|C|,m-|C|)$ for $\mathbf 1_C\perp\operatorname{supp}\eta$ is correct: no cut edge lies in $\operatorname{supp}\eta$, so the cut image is exactly the cut-edge state. If $|J|\le m-2$, then $\dim J^\perp\ge2$ gives a $C\ne\emptyset,[m]$. The peel bookkeeping is also correct: since $a_p=a_{p'}=1$, at most one of $y,y+a$ survives $x_p=x_{p'}=0$, and $\sigma_q\delta$ adds the single point $a''$. So $|J|\le t$ after $t$ steps, and $3t\le n-2$ keeps $|J|\le m-2$. What is proved is a lower bound on the residual rank. The sentence "certifies exactly the split bound and nothing more" is interpretive: an upper bound on what the peel can certify is not proved. Label it SKETCH (F3.2).

Fixes:
- F3.1: the card's Statement uses $E_{n-1}$, which is not defined in any card under `uses`. ([[S0004]] defines only $D^n_k$, $W_n$.) The same file uses $E_3$ for the even-weight subspace in Proposition G'. Before the build, replace $\mathbf 1_{E_{n-1}}$ by "$W_{n-1}$ (unnormalized)" and define $\delta_{n,2}=\sum_{|x|=2}|x\rangle$ in the Statement.
- F3.2: in the route file, relabel the last sentence of the junk-robustness remark, and Section 2 item 4 ("matched exactly"), as SKETCH.

### 1.3 S32862 (Lemma C)

### 1.4 S32863 (D2) and its corollary: Correct

Setup: Lemma B with $\mu$ uniform on the $2^n-2$ maps $\Pi_{-Z^C}$, $\emptyset\ne C\subsetneq[n]$, and $\rho=\lceil n/2\rceil-1$ (1.3(c)).

Kill count. $\{C:\mathbf 1_C\in U_s^\perp\}$ has $2^{n-u}$ elements, $u=\dim U_s$. It always contains $\emptyset$, and it contains $[n]$ iff $A_s\subseteq$ even weight (always the case for terms of optimal decompositions, by [[S0316]]). So at least $2^{n-u}-2$ proper nonempty cuts kill $s$. For $u=0$, i.e. $A_s=\{0\}$, all $2^n-2$ cuts kill $s$, and the bound $2^{-u}-2^{2-n}<1$ still holds.

Arithmetic. $(2^{n-u}-2)/(2^n-2)\ge2^{-u}-2^{2-n}$. Multiply by $2^n-2>0$: the right side becomes $2^{n-u}-2^{1-u}-4+2^{3-n}$, so the claim is $2^{1-u}+2\ge2^{3-n}$, true for $n\ge2$. This is the route file's "last step".

So $r\ge\lceil\frac n2\rceil-1+\sum_s(2^{-u_s}-2^{2-n})$, which is the Statement. The hypothesis $n\ge6$ is more than needed ($n\ge2$ suffices) but harmless.

Corollary. $|\{s:\dim U_s\le t\}|\,2^{-t}\le\sum_s2^{-u_s}$, so the count is at most $2^t(\cdots)$. For "$d_s\le t-1$" use $\dim U_s\le d_s+1$. Correct.

Description claims:
- With $r\le\frac n2+K$ and $r2^{2-n}\le1$: $r-\lceil\frac n2\rceil+1+r2^{2-n}\le K+2$. Correct, so at most $2^t(K+2)$ terms have span dimension $\le t$.
- "All but $o(n)$ terms have dimension $\ge\log_2n-\omega(1)$": take $t=\log_2n-g(n)$, $g\to\infty$. Correct for fixed $K$, and for $K=o(2^{g(n)})$ in general.
- Covering bound, from [[S4100]]: clause 2 gives $|A\cap\Lambda_2|\le\binom{d+1}2\le D_2(d)$ for $0\in A$, clause 3 gives $\le D_2(d)$ otherwise. Every edge is in some $A_s$ since $\delta(x)=1\ne0$. So $\sum_sD_2(d_s)\ge\binom n2$. Correct.
- Sanity checks by hand. At $D^4_2$ the two-term decomposition $\frac12\mathbf 1_{E}(1-(-1)^{\sum_{i<j}x_ix_j})$ on the even-weight $3$-space has $\sum2^{-u}=\frac14$, against the bound $\frac32$. At $D^6_2$, $r=3$, the bound is $\frac{19}{16}$. No conflict.

No fix needed. One suggestion: since the Statement is still pre-build, it could drop "$n\ge6$" or keep it. Either is true.

### 1.5 Reductions S32866, S32867, S32868, S32870, S32872, S32874

**S32866, S32867 (target cards): Correct.**
- Both are well-posed, and no duplicates exist. [[S0338]] and [[S1125]] are the quadratic and superlinear forms; the grep found no slope-$\frac12$ or excess target.
- The implications in the Descriptions check. [[S1125]] $\Rightarrow$ S32867 $\Rightarrow$ S32866. If $\lambda(a)>\frac12$ for one fixed $a$, then [[S0350]] gives $\gamma(a,b)\ge\lambda(a)b$, because $\lambda(a)=\inf_b\gamma(a,b)/b$, and [[S0320]] gives $\chi(D^n_2)\ge\lambda(a)(n-a)$.

**S32868 (Theorem H.1, $W$-stability $\Rightarrow$ unbounded excess): Correct with one proof fix.**
- Slice step. $T^{(1)}$ spans a space containing $\delta|_{x_1=1}=W_{n-1}$, and $|T^{(1)}|\le r$. Pick one preimage per element, so distinct elements have distinct preimages. If $\dim A_u\le w$, then $A_s\cap\{x_1=1\}$ is either all of $A_s$ or a hyperplane coset of it, so $d_s\le w+1$ and $\dim U_s\le w+2$. Then [[S32863]] with $t=w+2$ applies.
- Algebra. With $r\le n$ and $n\ge8$: $r2^{2-n}\le n2^{2-n}\le\frac18$, so $\beta(n-1)\le2^{w+2}(r-\lceil\frac n2\rceil+2)$, i.e. $r\ge\lceil\frac n2\rceil-2+\beta2^{-w-2}(n-1)$. Correct.
- Gap. The case $r>n$ uses "$\beta\le1$", which is not a hypothesis. Patch (F5.1): if no set of at most $\frac m2+\kappa$ stabilizer states spans $W_m$ ($m$ odd, $\kappa<\frac12$), then $\chi(D^n_2)\ge\lceil\frac m2\rceil>\frac m2+\kappa$ by [[S0311]], and the first term of the min holds. Otherwise apply the hypothesis to an optimal decomposition of $W_m$ ([[S0030]]): $\beta m\le\lceil m/2\rceil\le m$, so $\beta\le1$. With this, the quantitative Statement is true for all $\kappa\ge0$, $\beta>0$, $w$, as written.
- Part 1. Given $K$: for $n-1\ge m_K$ and $\beta_K2^{-w_K-2}(n-1)>K+2$, the min is $\frac{n-1}2+K$, so $\chi(D^n_2)-\frac n2\ge K-\frac12$ eventually. Since $K$ is arbitrary, the excess tends to infinity. Correct. The variant with $w(m)$ growing and $\beta m2^{-w(m)}\to\infty$ is also correct, since nothing else uses $w$ fixed.
- `uses` should add [[S0030]] and [[S0311]] for the patch (F5.2).

**S32870 (Theorem H.2): Correct, with the same patch.** With $\kappa=\epsilon(n-1)$ the min is $\min\{(\frac12+\epsilon)(n-1),\frac n2-2+\beta2^{-w-2}(n-1)\}$, and its liminf over $n$ is $\frac12+\min(\epsilon,\beta2^{-w-2})$. [[S32869]] is $\mathrm{LW}(\epsilon m,\beta,w)$ for all $m\ge m_0$, which is exactly what is used.

**S32872 (Theorem F, good triple $\Rightarrow$ R2): Correct.**
- $\Pi_C=\frac14(1-Z^C)(1-Z^{\bar C})$ is a product of two commuting Pauli projections. On $\Lambda_2$ it keeps the strings of odd weight on both $C$ and $\bar C$, i.e. one end in $C$: $\Pi_C\delta=\psi_{3,n-3}$ reordered.
- A nonzero $\Pi_Cs$ is a stabilizer state with $Z^C$ and $Z^{\bar C}$ eigenvalue $-1$, hence in $\mathcal D(C,\bar C)$ ([[S0326]]). [[S0367]] applies to any decomposition inside $\mathcal D(3,b)$, optimal or not. $E_C(s)$ is literally the $T_E$ condition of [[S0367]], and choosing preimages gives $|T_{C,E}|\le|\{s:E_C(s)\}|$, $|T_C|\le|T|$.
- Constants. $49|T|\ge\frac{51(n-3)}2-(1-2\varepsilon)n=\frac{49}2n+2\varepsilon n-\frac{153}2$, and $\frac{153}{98}<2$, which gives $(\frac12+\frac{2\varepsilon}{49})n-2$. If $|T|>n$, the bound holds trivially because $\varepsilon\le\frac12$ is forced. Item 2: $51B-2(B-g)=49B+2g$. All correct.
- Suggest adding [[S0326]] to `uses`.

**S32874 (Theorem G, superadditivity $\Rightarrow$ slope $\frac47$): Correct.**
- $h=\chi-C$ superadditive on $[a_0,\infty)$ gives $h(km)\ge kh(m)$ for $m\ge a_0$ by induction on $k$.
- [[S0314]] gives $\chi(D^n_2)\ge\chi(D^{km}_2)$ for $km\le n<(k+1)m$, hence the liminf. With $C=1$, $m=7$, $\chi(D^7_2)\ge5$: $\frac47$.
- The $\frac47$ rests on $\chi(D^7_2)\ge5$, i.e. on [[S0328]], whose referee verdict is "Not established". Using only $\chi(D^7_2)\ge4$ would give $\frac37<\frac12$, which is useless. Using $m=8$ gives $\frac48=\frac12$, also useless. So the R2 conclusion of S32874 depends on S0328. Fix F5.3: say so in the Description.
- Dichotomy for general $C$: if some $m\ge a_0$ has $\chi(D^m_2)>\frac m2+C$, then the liminf is $>\frac12$. Correct.

### 1.6 S32875, S32873

**S32875 ($\chi(\delta_{3,2}\oplus\delta_{3,2})=2$): Correct.**
- $E_3=\{000,110,101,011\}$ is the even-weight $2$-space; $x_3=x_1+x_2$. On $E_3$, $[x\ne0]=x_1\lor x_2=x_1+x_2+x_1x_2\pmod 2$. Checked at the four points: $0,1,1,1$.
- The direct sum is supported on $E_3\times E_3$, $6$ points. It equals $1$ iff exactly one of $x,y$ is nonzero. At $(0,0)$ it is $0$; at two nonzero points it is $0$, since $[y=0]=[x=0]=0$. So it equals $\frac12(1-(-1)^{Q(x)+Q(y)})$ on $E_3\times E_3$.
- $(-1)^{Q(x)+Q(y)}\mathbf 1_{E_3\times E_3}$ is a stabilizer state: a real quadratic phase on a $4$-dimensional subspace. So the rank is $\le2$. It is $\ge2$ because $6$ is not a power of $2$.
- $\chi(D^3_2)=2$ (three points; $\mathbf 1_{E_3}-\delta_0$). $\mathrm{DS}(1,3)$ would need $\sigma(3,3)\ge3$, so it fails. The sandwich $\max\le\sigma\le\chi(D^{a+b}_2)\le\sigma+\gamma$ is checked: the restriction $x_B=0$, $\Pi_{+Z^A}$ (even weight on $A$, i.e. $|x_A|\in\{0,2\}$), and the three-part edge split of [[S0320]].
- The degree remark ($[x\ne0]$ has degree $a-1$ on $E_a\cong\mathbb F_2^{a-1}$) is correct, and it only says that this trick stops at $a=3$.
- Nit: the card's $E_3$ (even-weight space) clashes with the route file's $E_m$ (weight-one strings). The card defines it explicitly, so it is fine as a card.

**S32873 (superadditivity up to one, $a,b\ge7$; conjecture): small-cell check Correct, one clarification.**
Values used: $\chi(D^2_2)=1$, $\chi(D^3_2)=\chi(D^4_2)=\chi(D^5_2)=2$, $\chi(D^6_2)=3$, $\chi(D^7_2),\chi(D^8_2)\in\{5,6\}$, $\chi(D^9_2)\ge5$, $\chi(D^{10}_2)\ge6$.

| cell | needs | have |
|---|---|---|
| $(2,b)$, $b\le8$ | $\chi(D^{b+2}_2)\ge\chi(D^b_2)$ | [[S0314]] |
| $(3,3)$ | $\ge3$ | $3$, tight |
| $(3,4)$, $(3,5)$, $(4,4)$, $(4,5)$, $(5,5)$ | $\ge3$ | $\ge5$ |
| $(3,6)$, $(4,6)$ | $\ge4$ | $\ge5$ |
| $(3,7)$ | $\chi(D^{10}_2)\ge\chi(D^7_2)+1$ | open |

All cells other than $(3,7)$ hold from [[S0371]] and monotonicity alone; [[S32860]] is not needed for any of them. Clarification (F6.1): [[S32860]] settles $(3,7)$ when $\chi(D^7_2)=5$, since then $6\ge5+1$. So $(3,7)$ is open only in the case $\chi(D^7_2)=6$. Both the route file and the card say "except $(3,7)$ ... open" without this. The card Description cites [[S32860]] for the cell check; it should say instead that S32860 decides $(3,7)$ when $\chi(D^7_2)=5$.

The conjecture is consistent with every value I know. It is genuinely strong: with $h=\chi-1$ superadditive, $h(n)/n\to\sup_mh(m)/m\ge\frac47$. So it is incompatible with $\chi(D^n_2)=\frac n2+O(1)$, and it is not a weak hypothesis.

### 1.7 Theorem D (labelled PROVED): D1–D4 Correct; the unlabelled "Reading" paragraph overstates one point

- (D1) Point-mass Lemma B on the restrictions $x_i=1$ ($\rho=\lceil\frac{n-1}2\rceil$) and $x_i=0$ ($\rho\ge\lceil\frac{n-2}2\rceil$). $\lceil\frac{n-1}2\rceil+\lceil\frac{n-2}2\rceil=n-1$: checked for $n=2k$ ($k+(k-1)$) and $n=2k+1$ ($k+k$). Summing over $i$ gives $n(2r-n+1)$. Correct.
- (D2) $=$ S32863, Correct (1.4).
- (D3) Point mass on $\Pi^\epsilon_q$, with $\chi(\Pi^\epsilon_q\delta)\ge\lceil\frac{n-4}2\rceil$ from 1.3(d). Correct.
- (D4) Every edge has $\delta(x)=1\ne0$, so it lies in some $A_s$. [[S4100]] gives $|A\cap\Lambda_2|\le D_2(d)$ in both regimes, since $\binom{d+1}2\le D_2(d)$. $D_2(d)\le\frac{(d+2)^2}2$ for $d\ge0$ gives $d_s\ge\sqrt{n(n-1)/r}-2$. Correct.

"Reading" bullets, checked one by one:
- "Each coordinate constant on $\le2K+1$ terms": $2r-(n-1)\le2K+1$. Correct.
- "Average $\le4K+2+o(1)$ constant coordinates": $n(2K+1)/r$ with $r\ge\lceil\frac{n-1}2\rceil$. Correct.
- "$2^t(K+2)$": correct (1.4).
- "Some term of dimension $\ge\sqrt{2n}-3$": $n(n-1)/r\ge2n-2-4K$, and $\sqrt{2n-2-4K}\ge\sqrt{2n}-1$ once $2\sqrt{2n}\ge3+4K$. Correct for large $n$.
- "$\le24(K+2)$ terms with a $C$-local $X$-symmetry after $\Pi_C$": I did not use the REPORT. Direct proof: the $C$-local Paulis commuting with $Z^C$ that have nonzero $X$-part form $3\times4=12$ classes, and with the sign that kills a term, $24$ maps $\Phi=\Pi^{\epsilon}_P\Pi_C$. Each has $\chi(\Phi\delta)\ge\gamma(1,n-3)=\lceil\frac{n-3}2\rceil$ by the restriction computation of [[S0363]] at $a=3$. By Lemma B, each kills $\le r-\lceil\frac{n-3}2\rceil\le K+\frac32$ terms of $T$. A term with such a symmetry is killed by one of the $24$. Correct, and at the level of $T$, not only $T_C$.
- **Overstatement (F7.1).** "a decomposition with $\frac n2+O(1)$ terms consists, up to $o(n)$ terms, of spread terms ... with almost no local $X$-symmetries". (D3) bounds the number of terms sharing one fixed Pauli symmetry, at most $K+2$. It does not bound the number of terms having some local symmetry. There are $\Theta(n^2)$ $2$-local $X$-type Paulis alone, so every term could have a $2$-local $X$-symmetry, each on its own support, without violating (D3). The "for every $3$-set $C$" bullet is again per fixed $C$. What is proved: each fixed non-$Z$ Pauli is a symmetry of at most $K+2$ terms, and for each fixed $3$-set at most $24(K+2)$ terms have a $C$-local $X$-symmetry after $\Pi_C$. Section 2, item 2 ("terms without local symmetries, which by (D3) and Section 1.4 are almost all terms") rests on the same overstatement. It is labelled SKETCH, but the justification it gives is not valid: the phrase must be dropped or relabelled OPEN. This does not affect any card. [[S32863]]'s Description does not repeat it, and Theorems F and H do not use it.
- Brief rule 5: the "Reading" paragraph carries unlabelled claims. Label the five correct bullets PROVED and the summary sentence SKETCH (F7.2).

### 1.8 Other items (lower priority)

- Lemma C kill probabilities (Section 2, item 2, PROVED part): cuts kill with probability $\le2^{-u}$. This checks: $(2^{n-u}-1)/(2^n-2)\le2^{-u}$ iff $u\ge1$, and $u=0$ gives $1$. Uniform $(q,\epsilon)$ with $a\ne0$ kill with probability $\le2^n/(2(4^n-2^n))\le2^{1-n}$. Correct.
- Section 2, item 3, contractions: $\langle\tau|_B\delta=\overline{\tau(0)}\delta_{n-|B|,2}$ holds when $\operatorname{supp}\tau$ is a linear code of minimum distance $\ge3$. If $0\notin\operatorname{supp}\tau$ the image is $0$ and the map is useless. The kill criterion checks. Correct as PROVED.
- S32865, Description, and Section 2 ("weaker forms suffice ... span dimension in place of support dimension"). This is backwards. Span dimension $\le w$ implies support dimension $\le w$, so the span form of LW is a *stronger* hypothesis. It also suffices, trivially, and gives the same $\dim U_s\le w+2$, but it is not a weaker form (F7.3). The other weakening ($w(m)$ with $\beta m2^{-w(m)}\to\infty$) is correct. The calibration $w\ge3$ is correct: the $W_4$-block decomposition of $W_{4k}$ has $2k=\frac m2$ terms, all of support dimension $3$, so $\mathrm{LW}(K,\beta,2)$ fails at $m=4k$.
- Theorem F remark (ii) and Section 2 items 1, 3 (last sentence), 4: labelled SKETCH. Not refereed as proofs; no false step seen.
- NORM-BASED note: Unchecked. It is a negative remark, and $F(W_m)=\frac9{4m}$ is consistent with [[S0345]]'s $81/(16ab)$; I did not re-derive the per-slice $\ell_1$ estimate.
- Is LW plausible? Not decided. I looked for a cheap counterexample (diagonal Cliffords fixing $W_m$ keep supports; shared-junk pairings need extra cancelling terms of rank about $m/2$) and found none. The reductions are correct whatever the truth of LW.

## 2 Fixes collected (for the coordinator)

No Statement of a line-03 card is false. All fixes are Description, `uses`, or route-file label fixes, plus one Statement notation edit that is allowed because the card has not been built yet.

- F1.1–F1.3 (S32860): add [[S0372]] to `uses`. Note that $n=7$ needs only $\gamma(3,4)=4$, so the card does not depend on [[S0328]], and that $n\ge8$ rests on the unrefereed computation [[S0323]]. Say that the first new value is $n=10$. Reword "never produces $f\to\infty$" as a per-cell statement. The every-$a$ Remark is carded as S32960.
- F3.1 (S32862, pre-build Statement edit). Proposed text for (a): "$\delta|_{x_i=1}$ is the unnormalized $W_{n-1}$, of rank $\lceil\frac{n-1}2\rceil$, and $\delta|_{x_i=0}=\delta_{n-1,2}$", with "$\delta_{m,2}=\sum_{|x|=2}|x\rangle$" defined in the first sentence. If the card has already been built, leave it and rely on the Description.
- F3.2: in the route file, label the "nothing more" sentence of the junk-robustness remark, and Section 2 item 4's "matched exactly", SKETCH.
- F5.1–F5.2 (S32868, S32870), proof patch for "$\beta\le1$". If $\lceil m/2\rceil>\frac m2+\kappa$, the first term of the min follows from [[S0311]]. Otherwise an optimal decomposition of $W_m$ ([[S0030]]) forces $\beta m\le\lceil m/2\rceil$. Add [[S0030]] and [[S0311]] to `uses` of S32868.
- F5.3 (S32874): the Description should say that the $\frac47$ uses $\chi(D^7_2)\ge5$ ([[S0328]], referee verdict "Not established"), and that the values certified without S0328 ($m=8$, $10$ via [[S32860]]) give only $\frac12$.
- S32872: add [[S0326]] to `uses` (optional).
- F6.1 (S32873): $(3,7)$ is open only if $\chi(D^7_2)=6$, since [[S32860]] settles it when $\chi(D^7_2)=5$. Replace the citation of [[S32860]] for the cell check accordingly.
- F7.1–F7.2 (route file Section 1.4 "Reading" and Section 2 item 2): drop "with almost no local $X$-symmetries" and "which by (D3) and Section 1.4 are almost all terms", or relabel them OPEN. Label the remaining bullets PROVED. The precise version is carded as S32961.
- F7.3 (S32865 Description, route file Section 2): the span-dimension form of LW is stronger, not weaker. Delete it from "weaker forms suffice".

## Hand-back

No Wrong verdicts. Fix cards are in `cards-07/`: S32960 and S32961. Fix list is in Section 2.
- S32860 ($\chi(D^n_2)\ge\lfloor n/2\rfloor+1$, $n\ge7$): **Correct**. Every ingredient checks. The row step holds for all $a\ge1$, $b\ge2$; Theorem A uses it only at $b\ge7$. The small $n$ were checked by hand: sharp at $n=6$, no conflict with upper bounds. New as a card and as a number from $n=10$ on, but it is a corollary of [[S0320]], [[S0366]] and [[S0323]]. For $n\ge8$ it rests on the unrefereed computation [[S0323]] ($\gamma(3,5)\ge5$). $n=7$ needs only $\gamma(3,4)=4$ ([[S0372]]), not [[S0328]]. Description fixes F1.1–F1.3.
- S32861 (averaging lemma): **Correct**.
- S32862 (admissible maps): **Correct with a notation fix** ($E_{n-1}$ undefined, F3.1). Residuals verified: cuts $\ge\lceil n/2\rceil-1$, $X$-projections $\ge\lceil\frac{n-4}2\rceil$. In the case $|a|=4$ a coefficient can cancel, which is harmless. The junk-robustness remark is correct up to one interpretive sentence (F3.2).
- S32863 ($\sum2^{-\dim U_s}\le r-\lceil n/2\rceil+1+r2^{2-n}$) and its corollary: **Correct**.
- S32866, S32867 (targets): **Correct**, no duplicates in the ledger.
- S32868, S32870 ($W$-stability reductions): **Correct with a proof patch**. The step "$\beta\le1$" is unjustified; it is closed with [[S0030]] and [[S0311]] (F5.1). The Statements are true as written.
- S32872 (good triple $\Rightarrow$ R2): **Correct**, constants checked.
- S32874 (superadditivity $\Rightarrow\frac47$): **Correct**. The $\frac47$ needs $\chi(D^7_2)\ge5$ from [[S0328]], whose referee verdict is "Not established" (F5.3).
- S32875 ($\chi(\delta_{3,2}\oplus\delta_{3,2})=2$): **Correct**.
- S32873, small-cell check: **Correct**. $(3,7)$ is open only if $\chi(D^7_2)=6$ (F6.1).
- Theorem D: D1–D4 **Correct**. The per-$3$-set bound $24(K+2)$ is correct; I re-proved it without the REPORT. "Almost no local $X$-symmetries" is not proved (F7.1). It affects only the SKETCH in Section 2, item 2, and no card.
- S32865 Description: the span-dimension form of LW is stronger, not weaker (F7.3).
- Fix card S32960: row step $\gamma(a,b)\ge\gamma(a,b-2)+1$ for every $a\ge1$, $b\ge2$, with the transport to $\chi(D^n_2)$; split off from S32860.
- Fix card S32961: the profile caps D1, D3, D4 and the per-$C$ bound, with exactly the proved quantifiers.
- Unchecked: the NORM-BASED note (negative), and the SKETCH items, which were read for false steps only.
