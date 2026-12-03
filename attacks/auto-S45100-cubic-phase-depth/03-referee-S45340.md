# Referee report on S45340 (fresh context)

Card: `ledger/cards/S45340-Barnes-Wall-depth-of-degree-r-phase-states-is-at-most-max-d-minus-2-ceil-d-over-r.md`
Proof: `attacks/auto-S45100-cubic-phase-depth/01-depth.md`
Definition: card S45101 (Barnes–Wall lattice $L_n$)

## 0. Statement as read

$L_n$ is the lattice of S45101: $L_0=\mathbb Z[i]$, $L_n=\{(a,a+\varphi c)/\sqrt2\}$, $(a,w)$ split on the first bit (components with first bit 0 are $a$). Claim: for $r\ge1$ and $\deg_{\mathbb F_2}p\le r$, $\varphi^{j_r(n)}u_p\in L_n$ with $j_r(n)=\max_{0\le d\le n}(d-2\lceil d/r\rceil)$; and $j_2=0$, $j_3=\lfloor n/3\rfloor$, $j_r(n)\le n(1-2/r)$ for $r\ge2$. The definition in the card matches S45101's Statement verbatim.

## 1. Lemma 1 (monomial description)

- Normalisation. $\Lambda_n=2^{n/2}L_n=\{2^{n/2}(a,a+\varphi c)/\sqrt2\}=\{(2^{(n-1)/2}a,\ 2^{(n-1)/2}a+\varphi\,2^{(n-1)/2}c)\}$, and $a,c$ range over $L_{n-1}$ iff $A=2^{(n-1)/2}a$, $C=2^{(n-1)/2}c$ range over $\Lambda_{n-1}$. So $\Lambda_n=\{(A,A+\varphi C):A,C\in\Lambda_{n-1}\}$. Correct.
- Conversion to functions. With $x=(x_1,x')$, the vector $(A,A+\varphi C)$ has value $A(x')$ at $x_1=0$ and $A(x')+\varphi C(x')$ at $x_1=1$, i.e. it is $A(x')+\varphi x_1C(x')$. Correct, and the first bit is the first coordinate, as in S45101.
- Forward inclusion. Substituting the inductive forms of $A,C$ (on coordinates $2,\dots,n$) gives terms $z_{T'}\varphi^{|T'|}x_{T'}$ ($1\notin T$) and $z'_{T'}\varphi^{|T'|+1}x_{T'\cup\{1\}}$ ($1\in T$, $|T|=|T'|+1$). Correct.
- Reverse inclusion. Given $\sum_Tz_T\varphi^{|T|}x_T$, put $A=\sum_{1\notin T}z_T\varphi^{|T|}x_T$ and $C=\sum_{1\in T}z_T\varphi^{|T|-1}x_{T\setminus\{1\}}$; both lie in $\Lambda_{n-1}$ by induction and the sum equals $A+\varphi x_1C$. The proof says only "split by whether $1\in T$", but this is the whole argument. Correct.
- Base $n=0$: $\{z_\emptyset x_\emptyset\}=\mathbb Z[i]=\Lambda_0$. Check $n=1$: $\{z_\emptyset+z_1\varphi x_1\}=\{(z_\emptyset,z_\emptyset+\varphi z_1)\}=\Lambda_1$. Correct.

## 2. Membership test

- The $x_T$ are unitriangular in the subset order against the point indicators: $x_T(1_U)=[T\subseteq U]$. Möbius inversion gives $c_T=\sum_{U\subseteq T}(-1)^{|T|-|U|}f(1_U)$, so the expansion exists and is unique over any commutative ring, in particular over $\mathbb C$.
- If $f\in\Lambda_n$ then $f=\sum z_T\varphi^{|T|}x_T$ and uniqueness forces $c_T=z_T\varphi^{|T|}\in\varphi^{|T|}\mathbb Z[i]$. Conversely, $c_T=\varphi^{|T|}z_T$ with $z_T\in\mathbb Z[i]$ exhibits $f$ in the form of Lemma 1. So membership is coefficientwise. Correct.

## 3. Lemma 2 (product formula, divisibility)

- The algebraic normal form of $p$ is unique; $\deg p\le r$ means every monomial $x_{S_i}$ has $|S_i|\le r$. Since $(-1)^{a\oplus b}=(-1)^a(-1)^b$, $(-1)^{p}=\prod_i(-1)^{x_{S_i}}$, and for $y\in\{0,1\}$, $(-1)^y=1-2y$. Correct.
- Constant term. If $p$ has constant term 1, one $S_i=\emptyset$ and its factor is $1-2x_\emptyset=-1$, the global sign. The formula then stays valid, and so does the divisibility: an index $I$ that contains the empty monomial still has $|T|\le\sum_{i\in I}|S_i|\le r|I|$ (the empty set adds 0 to the sum and 1 to $|I|$). For $T=\emptyset$ the claim is $1\mid c_\emptyset$, trivially true ($c_\emptyset=\pm1$). Degree-1 monomials need nothing special. Harmless.
- Expansion. $x_Sx_{S'}=x_{S\cup S'}$ holds for $\{0,1\}$-valued indicators, so $\prod_i(1-2x_{S_i})=\sum_{I}(-2)^{|I|}x_{\cup_IS_i}$ and by uniqueness $c_T=\sum_{I:\cup_IS_i=T}(-2)^{|I|}\in\mathbb Z$. Correct.
- Divisibility. Each $I$ with union $T$ has $|I|\ge|T|/r$, hence $|I|\ge\lceil|T|/r\rceil$ as $|I|$ is an integer, and each term is divisible by $2^{\lceil|T|/r\rceil}$. Correct (needs $r\ge1$, which the card assumes).
- Check of the constant-term case: $n=2$, $p=1+x_1+x_1x_2$. Formula: $-(1-2x_1)(1-2x_{12})=-1+2x_1-2x_{12}$. Values at $00,10,01,11$: $-1,1,-1,-1$; direct: $p=1,0,1,1$, so $(-1)^p=-1,1,-1,-1$. Agrees, and $c_{12}=-2$ is divisible by $2^{\lceil2/2\rceil}=2$.

## 4. Depth theorem and the values $j_r(n)$

- $\varphi^2=2i$, so $-i\varphi^2=2$. Correct; hence $2^e=(-i)^e\varphi^{2e}\in\varphi^{2e}\mathbb Z[i]$.
- $\varphi^jc_T\in\varphi^{j+2\lceil|T|/r\rceil}\mathbb Z[i]\subseteq\varphi^{|T|}\mathbb Z[i]$ when $j+2\lceil|T|/r\rceil\ge|T|$. Also implicitly needed: $j\ge0$ so that $\varphi^j\in\mathbb Z[i]$; this holds since $d=0$ gives $j_r(n)\ge0$. Since $|T|\le n$, $j=j_r(n)$ meets the condition for all $T$. Correct.
- Then $\varphi^j(-1)^p\in\Lambda_n$, and as a vector $u_p=2^{-n/2}(-1)^p$, so $\varphi^ju_p\in L_n$. The norm $\|\varphi^ju_p\|^2=2^j$ (proof file only, not in the card) is correct.
- $r=2$: $d-2\lceil d/2\rceil\le0$ with equality at $d=0$; $j_2(n)=0$. Correct.
- $r=3$: $d=3m\mapsto m$, $3m+1\mapsto m-1$, $3m+2\mapsto m$. For $n=3m,3m+1,3m+2$ the maximum is $m$ (at $d=3m$, $3m$, $3m+2$), i.e. $\lfloor n/3\rfloor$; also $n=0,1,2$ give $0$. Correct.
- General: $\lceil d/r\rceil\ge d/r$ gives $d-2\lceil d/r\rceil\le d(1-2/r)\le n(1-2/r)$, the last step using $1-2/r\ge0$, i.e. $r\ge2$. The card states $r\ge2$; line 26 and the last bullet of the proof file omit it. It is needed: $j_1(n)=0>-n$. Wording only; the card is right.

## 5. Hand checks

- $n=1$, $p=x_1$ ($r=1$ or any $r$; $j_r(1)=0$). $u_p=(1,-1)/\sqrt2$. In $L_1$: $a=1$, $a+\varphi c=-1$ gives $c=-2/\varphi=-(1-i)=-1+i\in\mathbb Z[i]$. Via the test: $(-1)^{x_1}=1-2x_1$, $c_{\{1\}}=-2=i\varphi^2\in\varphi\mathbb Z[i]$. Agrees.
- $n=3$, $p=x_1x_2x_3$, $j_3(3)=1$. $(-1)^p=1-2x_{123}$, $c_{123}=-2=i\varphi^2$. With $j=0$: $\varphi^2\notin\varphi^3\mathbb Z[i]$ (as $1/\varphi=(1-i)/2\notin\mathbb Z[i]$), so by uniqueness $u_p\notin L_3$. With $j=1$: $\varphi c_{123}\in\varphi^3\mathbb Z[i]$, so $\varphi u_p\in L_3$.
  Direct check through the recursion: $\varphi(-1)^p=(A,A+\varphi C)$ with $A=(\varphi,\varphi,\varphi,\varphi)$, $A+\varphi C=(\varphi,\varphi,\varphi,-\varphi)$, so $C=(0,0,0,-2)$. In $\Lambda_2$: $A=((\varphi,\varphi),(\varphi,\varphi)+\varphi\cdot0)$ with $(\varphi,\varphi)\in\Lambda_1$ ($a=\varphi,c=0$); $C=((0,0),(0,-2))$ needs $C'=(0,-2/\varphi)=(0,-1+i)\in\Lambda_1$: $a=0$, $\varphi c=-1+i$, $c=i$. Yes. Squared norm $|\varphi|^2\|u_p\|^2=2$. The depth is exactly 1, matching S45100.
- $n=6$, $p=x_1x_2x_3+x_4x_5x_6$, $j_3(6)=2$. $(-1)^p=1-2x_{123}-2x_{456}+4x_{[6]}$. $c_{[6]}=4=-\varphi^4$ needs $j+4\ge6$; $c_{123},c_{456}=i\varphi^2$ need $j+2\ge3$. So the exact depth is 2 $=j_3(6)$: the bound is attained here.
- $n=4$, $p=x_1x_2x_3+x_1x_2x_4$, $j_3(4)=1$. $(-1)^p=1-2x_{123}-2x_{124}+4x_{1234}$; $c_{1234}=-\varphi^4\in\varphi^4\mathbb Z[i]$ already at $j=0$, but $c_{123}$ needs $j\ge1$. Exact depth 1 $=j_3(4)$. Consistent.

## 6. Summary

Every step checks: Lemma 1 (normalisation $2^{n/2}$, conversion of $(A,A+\varphi C)$ to $A+\varphi x_1C$, both inclusions), the coefficientwise membership test (Möbius uniqueness), the product formula including the constant term (a global sign, handled by the empty monomial), the divisibility $2^{\lceil|T|/r\rceil}\mid c_T$, the identity $2=-i\varphi^2$, and the values of $j_r$. Hand checks at $n=1,3,4,6$ agree with the theorem, and at $n=3$ and $n=6$ the bound is attained.

Minor wording (no effect on the card): the proof file's line 26 and last bullet state $j_r(n)\le n(1-2/r)$ without $r\ge2$, which is needed and is in the card's Statement; the reverse inclusion in Lemma 1 and $j\ge0$ are left implicit.

Verdict: Correct
Every step of the proof in 01-depth.md is valid, the constant term is a harmless global sign, and hand checks at n = 1, 3, 4, 6 confirm the statement.
