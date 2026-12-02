# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s43102

## Referee report: S43102

Referee: independent agent, 2026-12-02, fresh context. Read in full: the card S43102, the note `README.md#01-proof` (Sections 0, 3, 4, 5 are the proof of this card), and the Statements of S0001, S41561, S43100. S43100 (Li's inequality) is taken as given and was not checked; Section 5 below records one consequence of it that the owner should know about.

### 1. What was checked

- The three consequences of the definition quoted from the Description of S41561 (invariance, value $1$ on product vectors, subadditivity), re-derived from the Statement of S41561.
- F1 to F4 of Section 0 of the note, each derived from the definition.
- Lemma 1 (stabilizer states), Lemma 2 (one non-stabilizer qubit) and the theorem of Section 5, every identity expanded term by term.
- That S43100 is applied with its hypotheses met and with the right pair of parties.
- The wording of the Statement against what is proved, including $d_\phi(B,C)=0$ and $n$ small.
- Tests on concrete spectral points: the three flattening ranks and the quantum functionals $F^\theta$.

### 2. Conventions

The note writes $t_A=d_\phi(B,C)$, $t_B=d_\phi(A,C)$, $t_C=d_\phi(A,B)$. The card's right side is $a\,d_\phi(B,C)+\frac12(d_\phi(A,B)+d_\phi(A,C))-1=a\,t_A+\frac12(t_B+t_C)-1$, which is the expression proved in Section 5. S43100 is stated with $A$ the shared party and exponent $1/d_\phi(B,C)=1/t_A$; Lemma 2 uses it with $A$ shared and exponent $1/t_A$. The three places agree.

### 3. The standard facts F1 to F4

Preliminaries, from the Statement of S41561 only ($\phi$ monotone under restriction, $\phi(0)=0$, $\phi(1)=1$, additive under $\oplus$, multiplicative under $\otimes$).

- (P1) If $g=\bigotimes_ag_a$ is invertible then $U\le gU$ and $gU\le U$, so $\phi(gU)=\phi(U)$. A nonzero scalar is a local map at one party. A nonzero product vector $\bigotimes_av_a$ is the image of the scalar tensor $1$ under $1\mapsto v_a$, and $1$ is its image under functionals $f_a$ with $f_a(v_a)=1$; so its value is $\phi(1)=1$.
- (P2) $U+V$ is the image of $U\oplus V$ under $(x,y)\mapsto x+y$ at every party: $U$ sits in the block $\bigotimes_aV_a$ and $V$ in the block $\bigotimes_aV_a'$, and there are no cross terms. So $\phi(U+V)\le\phi(U)+\phi(V)$.

**F1.** $|00\rangle=(|0\rangle\langle0|\otimes1)E_{ab}$, so $1\le\phi(E_{ab})$; $E_{ab}$ is a sum of two product vectors, so $\phi(E_{ab})\le2$ by (P2). Hence $0\le t\le1$. Correct.

**F2.** $E^{(m)}\otimes E^{(m')}=\sum_{i,i'}|ii'\rangle|ii'\rangle\cong E^{(mm')}$, and $E^{(m)}\le E^{(m')}$ for $m\le m'$ by a coordinate projection. So $\phi(E^{(2^p)}_{BC})=\phi(E_{BC})^p=2^{pt_A}$, and with $2^p\le m^N<2^{p+1}$,
$$2^{pt_A}\le\phi(E^{(m)}_{BC})^N\le2^{(p+1)t_A}.$$
Since $p/N\to\log_2m$, $\phi(E^{(m)}_{BC})=m^{t_A}$. The case $t_A=0$ gives $1$, and $m=1$ gives $1$; both agree with the formula. Correct.

**F3.** If the spaces $V_a^{(1)},\dots,V_a^{(k)}$ are independent in $V_a$, the map $\bigoplus_iV_a^{(i)}\to V_a$, $(x_i)\mapsto\sum_ix_i$, is injective, hence has a linear left inverse on $V_a$. Applying these maps party by party sends $\bigoplus_iU_i$ to $\sum_iU_i$ and back. So the two are restrictions of each other and $\phi(\sum_iU_i)=\sum_i\phi(U_i)$ (additivity, induction on $k$). Correct.

**F4.** $(U+\epsilon U')^{\otimes N}=\sum_{j=0}^N\epsilon^jR_j$, where $R_j$ is the sum of the $\binom Nj$ products with $U'$ in $j$ slots; $R_0=U^{\otimes N}$. For distinct nonzero $\epsilon_0,\dots,\epsilon_N$ the matrix $(\epsilon_i^j)$ is invertible, so there are $\lambda_i$ with $\sum_i\lambda_i\epsilon_i^j=\delta_{j0}$, and $\sum_i\lambda_i(U+\epsilon_iU')^{\otimes N}=R_0$. Each $(U+\epsilon_iU')^{\otimes N}\le V^{\otimes N}$, so by (P1), (P2) and $\phi(0)=0$, $\phi(U)^N\le(N+1)\phi(V)^N$; take $N$-th roots. Correct.

### 4. The proof, step by step

#### 4.1 Multiplicativity and linearity of $\mathcal L_n$

$\mathcal L_{n+n'}(\psi\otimes\psi')=\sum_{g,g'}(P_g\psi\otimes P_{g'}\psi')_A|gg'\rangle_B|gg'\rangle_C=\mathcal L_n(\psi)\otimes\mathcal L_{n'}(\psi')$ party by party, and $\psi\mapsto\mathcal L_n(\psi)$ is linear. Correct.

#### 4.2 Lemma 1: $\phi(\mathcal L_n(s))\le2^{n(1-t_A)}3^{nt_A}$ for a stabilizer state $s$

- $P=P_g$ and $Q=P_h$ are real tensor products of $I,X,Z$, so $R=P^\dagger Q$ is a Pauli operator up to sign, and $Q=PR$.
- If $R$ commutes with the stabilizer group $\mathcal S$ of $s$: $MRs=RMs=Rs$ for all $M\in\mathcal S$, so $Rs\propto s$ ($s$ spans the joint $+1$ eigenspace), and $Qs=PRs\propto Ps$.
- Otherwise some $M\in\mathcal S$ anticommutes with $R$; $M$ is Hermitian with $Ms=s$, so $\langle s|Rs\rangle=\langle Ms|Rs\rangle=\langle s|MRs\rangle=-\langle s|RMs\rangle=-\langle s|Rs\rangle=0$, and $\langle Ps|Qs\rangle=\langle s|Rs\rangle=0$.
- So any two of the vectors $P_gs$ are proportional or orthogonal; proportionality classes are mutually orthogonal, hence at most $2^n$ of them. With $P_gs=c_ge_x$ for $g\in G_x$,
$$\mathcal L_n(s)=\sum_xe_x\otimes\sum_{g\in G_x}c_g|g\rangle|g\rangle.$$
- The summand of $x$ lies in $\langle e_x\rangle\otimes\langle|g\rangle:g\in G_x\rangle\otimes\langle|g\rangle:g\in G_x\rangle$. These spaces are independent over $x$ at each party, so F3 applies. After $|g\rangle\mapsto c_g^{-1}|g\rangle$ at $B$ the summand is a product vector at $A$ times $E^{(m_x)}_{BC}$, with value $m_x^{t_A}$ by (P1), multiplicativity and F2.
- $\sum_xm_x^{t_A}\le N(3^n/N)^{t_A}=N^{1-t_A}3^{nt_A}\le2^{n(1-t_A)}3^{nt_A}$ by concavity of $m\mapsto m^{t_A}$ ($0\le t_A\le1$), $\sum_xm_x=3^n$ and $N\le2^n$.

Hand checks. $n=1$, $s=|0\rangle$: $P_gs=|0\rangle,|1\rangle,|0\rangle$, classes of sizes $2,1$, value $2^{t_A}+1$; at $t_A=0,\frac12,1$ this is $2,\,2.414,\,3$ against the bound $2,\,2.449,\,3$. $n=2$, $s=|00\rangle+|11\rangle$ with $\mathcal S=\langle XX,ZZ\rangle$: the nine operators have commutation syndromes $(0,0)$ three times and $(0,1),(1,0),(1,1)$ twice each, so the value is $3^{t_A}+3\cdot2^{t_A}$; at $t_A=\frac12$ it is $5.975\le6$. Lemma 1 is correct.

#### 4.3 Lemma 2: $\phi(\mathcal L_1(\psi))\ge2^{t_A+(t_B+t_C)/2}$

- The single-qubit stabilizer states are the eigenvectors of $X,Y,Z$. $X\psi\propto\psi$ or $Z\psi\propto\psi$ makes $\psi$ an eigenvector of $X$ or $Z$; $X\psi=\lambda Z\psi$ gives $ZX\psi=\lambda\psi$ and $ZX=\begin{pmatrix}0&1\\-1&0\end{pmatrix}=iY$. A multiple of a stabilizer state includes $0$, so $\psi\ne0$. Hence $v_0,v_1,v_2$ are pairwise independent, $v_2=-(\alpha v_0+\beta v_1)$ with $\alpha\beta\ne0$, and with $a_0=\alpha v_0$, $a_1=\beta v_1$:
$$\mathcal L_1(\psi)=\alpha^{-1}a_0|00\rangle+\beta^{-1}a_1|11\rangle-(a_0+a_1)|22\rangle.$$
  (For $\psi=|T\rangle$, $w=e^{i\pi/4}$: $\alpha=-i$, $\beta=w(1+i)$.)
- The degeneration, expanded by me:
  - first term: $a_0(b_0+\epsilon^{-1}b_2)(c_0+\epsilon c_1)=a_0b_0c_0+\epsilon\,a_0b_0c_1+\epsilon^{-1}a_0b_2c_0+a_0b_2c_1$;
  - second term: $a_1(b_1+\epsilon^{-1}b_2)(c_0+\epsilon c_2)=a_1b_1c_0+\epsilon\,a_1b_1c_2+\epsilon^{-1}a_1b_2c_0+a_1b_2c_2$;
  - third term: $-\epsilon^{-1}a_0b_2c_0-\epsilon^{-1}a_1b_2c_0$.

  The sum is $(a_0b_0+a_1b_1)c_0+(a_0c_1+a_1c_2)b_2+\epsilon(a_0b_0c_1+a_1b_1c_2)=W+\epsilon W'$, as in the note. So $W+\epsilon W'\le\mathcal L_1(\psi)$ for all $\epsilon\ne0$ and F4 gives $\phi(W)\le\phi(\mathcal L_1(\psi))$.
- $W=U+V$, $U=(a_0b_0+a_1b_1)c_0\in\mathbb C^2\otimes\langle b_0,b_1\rangle\otimes\langle c_0\rangle$, $V=(a_0c_1+a_1c_2)b_2\in\mathbb C^2\otimes\langle b_2\rangle\otimes\langle c_1,c_2\rangle$. The $B$-spaces are independent and the $C$-spaces are independent, and $A$ is shared: this is the sum of S43100 (with $V_B=\langle b_0,b_1\rangle$, $W_B=\langle b_2\rangle$, $V_C=\langle c_0\rangle$, $W_C=\langle c_1,c_2\rangle$). $U\cong E_{AB}$ times a product vector, so $\phi(U)=2^{d_\phi(A,B)}=2^{t_C}$; $\phi(V)=2^{d_\phi(A,C)}=2^{t_B}$.
- $t_A>0$: S43100 applies (its only hypothesis is $d_\phi(B,C)>0$), giving $\phi(W)\ge(2^{t_C/t_A}+2^{t_B/t_A})^{t_A}\ge(2\cdot2^{(t_B+t_C)/(2t_A)})^{t_A}=2^{t_A+(t_B+t_C)/2}$.
- $t_A=0$: the projection at $B$ onto $\langle b_0,b_1\rangle$ along $b_2$ sends $W$ to $U$, and the one onto $\langle b_2\rangle$ sends it to $V$. So $\phi(W)\ge\max(2^{t_C},2^{t_B})\ge2^{(t_B+t_C)/2}$.

Lemma 2 is correct given S43100.

#### 4.4 The theorem

With $r=\chi(\Psi)$ and $\Psi=\sum_{i\le r}c_is_i$ (S0001; terms with $c_i=0$ contribute $\phi(0)=0$):
$$2^{n(t_A+(t_B+t_C)/2)}\le\prod_j\phi(\mathcal L_1(\psi_j))=\phi(\mathcal L_n(\Psi))\le\sum_i\phi(\mathcal L_n(s_i))\le r\,2^{n(1-t_A)}3^{nt_A}.$$
Taking $\log_2$: $\frac1n\log_2r\ge t_A+\frac{t_B+t_C}2-(1-t_A)-t_A\log_23=(2-\log_23)t_A+\frac{t_B+t_C}2-1$, and $2-\log_23=\log_2(4/3)=a$. Correct. The Statement has no hypothesis $d_\phi(B,C)>0$ and needs none (case $t_A=0$ of Lemma 2). The factors may differ, as the Statement says. $n=0$ is trivial.

### 5. Attempts to break the statement

#### 5.1 Flattening ranks

The rank of the flattening $A\,|\,BC$ is a spectral point $\phi_A$ with $(t_A,t_B,t_C)=(0,1,1)$ ($E_{BC}$ is a product across the cut). The right side of the Statement is $n(0+1-1)=0$: true. Inside the proof: $\phi_A(\mathcal L_n(s))$ is the number of classes $N\le2^n$, equal to the bound of Lemma 1; $\phi_A(\mathcal L_1(\psi))=\dim\langle v_0,v_1,v_2\rangle=2=2^{t_A+(t_B+t_C)/2}$, so Lemma 2 holds with equality (this is the case $t_A=0$).

The rank of $B\,|\,AC$ is a spectral point $\phi_B$ with $(t_A,t_B,t_C)=(1,0,1)$. The right side is $n(a-\frac12)<0$: true. $\phi_B(\mathcal L_n(s))=3^n$, equal to the bound of Lemma 1. $\phi_B(\mathcal L_1(\psi))=3\ge2^{3/2}$. S43100 on $W$: $\phi_B(W)=3=\phi_B(U)+\phi_B(V)=2+1$, equality with $t=1$. $\phi_C$ is the same with $B,C$ exchanged.

#### 5.2 Quantum functionals

For $F^\theta$ (Christandl, Vrana, Zuiddam), $\theta$ a probability vector on $\{A,B,C\}$: $d(a,b)=\theta_a+\theta_b$, so $t_A=1-\theta_A$, $t_B+t_C=1+\theta_A$ and the right side is $n(a-\frac12)(1-\theta_A)\le0$. No contradiction is possible.

I also tested the one place where S43100 enters, on the tensor $W$ itself. In the basis $a_i,b_j,c_k$ the support of $W$ is $\{(0,0,0),(1,1,0),(0,2,1),(1,2,2)\}$, which is free, so $\log_2F^\theta(W)=\max_P\sum_a\theta_aH(P_a)$ over distributions on the support. With weight $p$ on the $U$ part, the marginal entropies are $1$, $h(p)+p$, $h(p)+1-p$, and $\max_p[t_Ah(p)+p\theta_B+(1-p)\theta_C]=t_A\log_2(2^{\theta_B/t_A}+2^{\theta_C/t_A})$. Hence
$$F^\theta(W)=2^{\theta_A}\big(2^{\theta_B/t_A}+2^{\theta_C/t_A}\big)^{t_A}=\big(2^{t_C/t_A}+2^{t_B/t_A}\big)^{t_A},$$
which is the bound of S43100 with equality. So on every spectral point I can evaluate, Lemma 2 and the use of S43100 hold, and are sharp.

#### 5.3 A necessary condition, and what S43100 carries

$\mathcal L_1(\psi)$ is a sum of three product vectors, so $\phi(\mathcal L_1(\psi))\le3$. Lemma 2 therefore forces, for every spectral point,
$$t_A+\tfrac12(t_B+t_C)\le\log_23=1.58496\ldots\qquad(\ast)$$
This passes for the points above (flattenings: $1$ and $\frac32$; $F^\theta$: $\frac32-\frac12\theta_A$). It also passes on the points claimed in S43101: if $\omega_{\mathbb C}(1,k,1)=1+k+\frac1{4k}$ and the extremal points have $t_B=t_C$, the envelope of the lines $k\,t_A+2\tau=1+k+\frac1{4k}$ is $t_B=t_C=\tau=\frac12+\frac1{4k}$, $t_A=4\tau(1-\tau)=1-\frac1{4k^2}$; at $k=1$ the left side of $(\ast)$ is $1.5$, at $k=2a$ it is $1.438$ (and $1.520$ with $B$ in the role of the shared party). So S43100 and S43101 do not collide here.

But $(\ast)$ is a consequence of S43100 alone (through $W$, which is Strassen's tensor $\sum_{i\le q}(x_0y_iz_i+x_iy_0z_i)$ for $q=2$, of border rank $q+1$), and it is strong. For general $q$ the same three lines give $2^{t_A}q^{(t_B+t_C)/2}\le q+1$ for every spectral point; adding the three cyclic versions, $(1+\log_2q)\,(t_A+t_B+t_C)\le3\log_2(q+1)$, and since $\omega_{\mathbb C}$ is the maximum of $t_A+t_B+t_C$ over spectral points,
$$\omega_{\mathbb C}\le\frac{3\log_2(q+1)}{\log_2(2q)}=2.3774\ (q=2),\quad2.3211\ (q=3),\quad2.3219\ (q=4).$$
Also $(\ast)$ itself reads $\omega_{\mathbb C}(1,2,1)\le2\log_23=3.1699$. To my knowledge the best bounds published before the autumn of 2026 were $\omega<2.3714$ and $\omega(1,1,2)<3.2504$. So S43100 by itself is a statement of record strength about matrix multiplication (it replaces Strassen's $4q^\omega\le(q+1)^3$ by $(2q)^\omega\le(q+1)^3$). This is not a contradiction and it does not affect the verdict below, which takes S43100 as given. It does bear on the Description: see Section 6.

#### 5.4 Small $n$

$n=1$: $\chi(\psi)=2$ and the right side is at most $\frac12(\Sigma-2)\le\frac12$ with $\Sigma=t_A+t_B+t_C\le3$. Known values of $\chi(T^{\otimes n})$ ($2,2,3,4,6,6$ for $n\le6$) are far above $2^{\rho n}$ for any $\rho\le\frac12(\omega-2)\le0.19$. No counterexample found.

### 6. Remarks on the Description

None of these changes the verdict on the Statement.

1. "The unconditional part of Proposition A.1." The card is unconditional only relative to S43101. It rests on S43100, which is `proved` on a reading of a source whose Theorem 2.8 has no written proof ("almost identical"), and is not refereed. By Section 5.3, S43100 alone gives $\omega_{\mathbb C}\le6/\log_26=2.3211$ in three lines, and $\omega_{\mathbb C}(1,2,1)\le2\log_23$. The note's sentence (Section 1) "This is ordinary mathematics and does not depend on the $\omega=9/4$ preprints" may be true as a statement about logical dependence, but it undersells the strength: S43100 belongs to the same wave of new claims as S43101, on the upper-bound side. I recommend that the Description say "unconditional given S43100", and that S43100 be refereed before S43102 is relied on. The tests of Sections 5.1 and 5.2 (equality on flattening ranks and on all quantum functionals) are evidence for S43100 on this particular tensor, not a proof.
2. The outline of the proof in the Description (three bullets) matches the note and is correct, including $\phi(\mathcal L_n(s))=\sum_xm_x^{t_A}$ as an equality.
3. "By S43104 the right side is at most $\frac12(\omega_{\mathbb C}-2)$ and is positive only for a spectral point whose three distances sum to more than $2$": correct (see the report on S43104). A sharper remark is available: by Strassen duality the supremum of the right side over spectral points is exactly $n\big(\frac12\omega_{\mathbb C}(1,2a,1)-1\big)$.
4. "Nothing follows for approximate rank ... $\phi$ is not continuous": a fair caution, not a theorem; nothing to check.
5. The comparison with S41568 ("pays $2^{n/3}$", "$0.0134$") and the sentence on Reichardt's reduction were not checked; the files of S41568 and S41809 were not among those given to me. The value $2^{-n/3}\phi(\psi)$ for the bound of S41568 agrees with the Statement of S41572.
6. A corollary worth recording on the card, since it is the first sanity test anyone will make: Lemma 2 with $\phi(\mathcal L_1(\psi))\le3$ gives $(\ast)$ of Section 5.3.

### 7. Verdict

Every step of Sections 0, 3, 4 and 5 of the note was recomputed and holds. S43100 is used as stated, with $A$ the shared party, $t=d_\phi(B,C)$, and only when $t>0$; the case $t=0$ is handled separately and correctly. S0001 and S41561 are used as stated. The Statement is what the proof proves. S43100 itself was not checked.

Verdict: Correct

# 03-referee-s43103

## Referee report: S43103

Referee: independent agent, 2026-12-02, fresh context. Read in full: the card S43103, the note `README.md#01-proof` (Section 6 is the proof of this card), and the Statements of S0001, S0300, S43101, S43102.

**Scope.** The question answered here is whether the Statement of S43103 follows from the Statements of the cards in its `uses`. I did not check S43101 itself: the existence of a spectral point with $k\,d_\phi(B,C)+d_\phi(A,B)+d_\phi(A,C)\ge1+k+\frac1{4k}$ is taken as given, and so is everything behind it (the rectangular-exponent preprint and the manuscript it cites). S43102 was refereed separately (`referees.md#02-referee-s43102`, Correct, given S43100, which I also did not check).

### 1. What was checked

- That $k=2a$ lies in the range of S43101, and that S43101 and S43102 use the same pairs of parties.
- The algebra from the two inequalities to $c_*$, and the numerics, by hand.
- The passage from the bound for all $n$ to $c_T$ in the sense of S0300, and that $|T\rangle$ meets the hypothesis.
- Consistency with known values and with the upper bound on $c_T$.

### 2. Use of the cited cards

- **S43101.** Hypothesis: a real $k$ with $\frac12<k\le1$. Here $k=2a=\log_2(16/9)$. Since $\sqrt2<\frac{16}9\le2$ ($\frac{256}{81}=3.16>2$), $\frac12<k\le1$. The Statement of S43101 covers real $k$, so the irrational value is allowed. Conclusion used: a spectral point $\phi$ on $\{A,B,C\}$ with $k\,d_\phi(B,C)+d_\phi(A,B)+d_\phi(A,C)\ge1+k+\frac1{4k}$. Used exactly as stated.
- **S43102.** Hypotheses: $\phi$ a spectral point on $\{A,B,C\}$; $\psi_j$ single-qubit vectors, none a multiple of a stabilizer state. Both are the hypotheses of S43103 or supplied by S43101. The weight $a$ sits on $d_\phi(B,C)$ and the weight $\frac12$ on $d_\phi(A,B)$ and $d_\phi(A,C)$; in S43101 the weight $k$ sits on $d_\phi(B,C)$ and the weight $1$ on the other two. So the left side of S43101 is twice the bracket of S43102 plus $2$, with $k=2a$. The conventions agree.
- **S0001.** $\chi$ and $|T\rangle=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$. The single-qubit stabilizer states are the multiples of $|0\rangle$, $|1\rangle$, $|0\rangle\pm|1\rangle$, $|0\rangle\pm i|1\rangle$; $e^{i\pi/4}\notin\{\pm1,\pm i\}$ and both amplitudes are nonzero, so $|T\rangle$ is not a multiple of one.
- **S0300.** $c_T=\lim_mm^{-1}\log_2\chi(T^{\otimes m})$, and the limit equals the infimum. Only the definition is used.

### 3. The proof, step by step

With $t_A=d_\phi(B,C)$, $t_B=d_\phi(A,C)$, $t_C=d_\phi(A,B)$ and $k=2a$:
$$a\,t_A+\frac{t_B+t_C}2-1=\frac12\big(k\,t_A+t_B+t_C\big)-1\ \ge\ \frac12\Big(1+k+\frac1{4k}\Big)-1=\frac12\Big(1+2a+\frac1{8a}\Big)-1=a-\frac12+\frac1{16a}=c_*.$$
Each equality is immediate ($\frac1{4k}=\frac1{8a}$). By S43102, $\log_2\chi(\psi_1\otimes\dots\otimes\psi_n)\ge c_*n$, that is $\chi\ge2^{c_*n}$. Direction of every inequality: a lower bound on the left side of S43101 gives a lower bound on the bracket of S43102, which is a lower bound on $\log_2\chi$. Correct.

Last clause. Taking $\psi_j=|T\rangle$ for all $j$: $m^{-1}\log_2\chi(T^{\otimes m})\ge c_*$ for every $m\ge1$, so the limit (and the infimum) is at least $c_*$. Correct. $c_*>\frac1{16}$ is checked in Section 4.

### 4. Numerics recomputed

- $\log_23=1.5849625007$, so $a=2-\log_23=0.4150374993$ and $k=0.8300749986$.
- $16a=6.6405999885$. Reciprocal: $6.6406\times0.1505888=0.99609+0.00391=0.999999985$, so $\frac1{6.6406}=0.15058880226$; correcting for $16a$ being smaller by $1.15\cdot10^{-8}$ adds $2.6\cdot10^{-10}$: $\frac1{16a}=0.1505888025$.
- $c_*=0.4150374993-0.5+0.1505888025=0.0656263018$. The card's $0.065626\ldots$ and the Evidence line agree.
- $c_*-\frac1{16}=0.0031263>0$.
- A check that needs no decimals: $a-\frac12+\frac1{16a}>\frac1{16}$ is $16a^2-9a+1>0$, whose roots are $\frac{9\pm\sqrt{17}}{32}=0.1524,\ 0.4101$; and $a>0.4101$ because $2^{0.4101}=1.3288<\frac43$. The margin is thin ($a$ exceeds the root by $0.005$) but real.

### 5. Attempts to break the statement

- **Small $n$.** $2^{c_*n}<2$ for $n\le15$, and every non-stabilizer product has $\chi\ge2$. The known values $\chi(T^{\otimes n})=2,2,3,4,6,6$ for $n\le6$ are far above $2^{c_*n}\le1.32$.
- **Upper bounds.** $c_T\le\frac14\log_23=0.3962$ (S0006, as quoted on the card) is six times $c_*$. I know of no subexponential upper bound on $\chi(\psi^{\otimes n})$ for a non-stabilizer qubit that would contradict a positive exponent: $\psi^{\otimes n}$ lies in the symmetric subspace of dimension $n+1$, but that subspace is not spanned by $n+1$ stabilizer states.
- **Is the hypothesis sharp?** For a stabilizer factor the bound must fail ($\chi=1$), and it does fail in the proof at the right place: Lemma 2 of the note needs $\psi,X\psi,Z\psi$ pairwise independent.
- **Internal consistency of the two imports.** A possible way to break the card would be to show that S43100 (behind S43102) and S43101 contradict each other. The constraint that S43100 puts on every spectral point through the tensor of Lemma 2 is $t_A+\frac12(t_B+t_C)\le\log_23=1.585$ (report on S43102, Section 5.3). The card needs a point with $a\,t_A+\frac12(t_B+t_C)\ge1+c_*=1.0656$. These are compatible; for instance the triple $t_A=1-\frac1{4k^2}=0.637$, $t_B=t_C=\frac12+\frac1{4k}=0.801$ meets S43101 at $k=2a$ with equality and has $t_A+\frac12(t_B+t_C)=1.438$. With $B$ shared and Strassen's tensor for $q=3$, the constraint is $(3^{t_A/t_B}+3^{t_C/t_B})^{t_B}\le4$; at this triple the left side is $3.86$. I found no collision. This is a consistency check on numbers, not a check of either import.
- **Flattening ranks and quantum functionals** cannot test the card: they have $t_A+t_B+t_C=2$ and give a non-positive rate in S43102 (S43104).

No counterexample found.

### 6. Remarks on the Description

None of these changes the verdict on the Statement.

1. "What it rests on. S43102 is unconditional given Li's inequality S43100. All of the exponent comes from S43101." The second sentence undersells the role of S43100. Without S43100 there is no Lemma 2 and no bound at all, and S43100 is itself a strong, unrefereed import: applied to Strassen's tensor it gives $\omega_{\mathbb C}\le6/\log_26=2.3211$ in three lines (report on S43102, Section 5.3), below every bound published before the autumn of 2026 that I know of. So the card stands on two unrefereed imports from the same wave of claims, one on each side of $\omega$: S43100 (upper-bound technology) and S43101 (lower bound). The Description should name both with equal weight. "If that bound fails, this card falls with it" is more exactly "this proof falls with it".
2. "It is about five times the ledger's previous best $c_T>0.0134620017$": $0.0656263/0.0134620=4.875$. Fair. "exceeds the benchmark $7/500$": $0.014<0.0656$, correct. The attributions to S41816, S41818 ($120/19121=0.006276$) and S0006 were not checked against those cards, which were not given to me; $\frac14\log_23=0.39624$ is computed correctly.
3. "The paper's Theorem 1, $\chi(T^{\otimes n})\ge2^{n/384}$ ... is weaker than S41809": $\frac1{384}=0.0026<0.0134$, consistent with the figure quoted for S41809.
4. "by S43104 the route gives a positive exponent only if $\omega_{\mathbb C}>2$": correct. More precisely, by Strassen duality (as used in the Description of S43101) the best exponent S43102 can give over all spectral points is exactly $\frac12\omega_{\mathbb C}(1,2a,1)-1$, so $c_*$ is the limit of this route if the claimed value of $\omega_{\mathbb C}(1,k,1)$ is right, and the route gives a positive exponent if and only if $\omega_{\mathbb C}(1,2a,1)>2$.
5. S43101 carries the tag `unchecked-import`; S43103 does not, and with status `proved` its title may be read as "$c_T>\frac1{16}$ is a theorem". The card's own text says it is not yet; I agree with the text, and suggest the same tag here. Under the scope fixed above, a verdict of Correct on this card says nothing about S43101 or S43100.

### 7. Verdict

The Statement follows from the Statements of S0001, S0300, S43101 and S43102: $k=2a\in(\frac12,1]$, the conventions for the three distances agree, the algebra and the numerics are right, and $|T\rangle$ satisfies the hypothesis. I did not check S43101 itself, nor S43100 on which S43102 rests.

Verdict: Correct

# 04-referee-s43104

## Referee report: S43104

Referee: independent agent, 2026-12-02, fresh context. Read in full: the card S43104, the note `README.md#01-proof` (Section 7 is the proof of this card; F1 of Section 0 is used), and the Statements of S41561 and S41572.

### 1. What was checked

- The identity for $\rho_\phi$ and both inequalities of the Statement, with their directions.
- That S41572 applies with its hypotheses met.
- $d_\phi(B,C)\ge0$ from the definition in S41561.
- The Statement on the flattening ranks and the quantum functionals, where both sides can be computed.

### 2. The proof, step by step

Write $t_A=d_\phi(B,C)$, $t_B=d_\phi(A,C)$, $t_C=d_\phi(A,B)$, $\Sigma=t_A+t_B+t_C$. Since $E_{CA}$ and $E_{AC}$ are the same tensor, $d_\phi(C,A)=t_B$ and $\Sigma$ is the sum in the Statement.

**First inequality.**
$$\frac12(\Sigma-2)-\rho_\phi=\frac{t_A}2+\frac{t_B+t_C}2-1-a\,t_A-\frac{t_B+t_C}2+1=\Big(\frac12-a\Big)t_A.$$
$a=\log_2\frac43<\frac12$ because $\frac{16}9<2$. $t_A\ge0$: $|00\rangle=(|0\rangle\langle0|\otimes1\otimes1)E_{BC}$ is a nonzero product vector, a product vector has value $1$ (it and the scalar tensor $1$ are restrictions of each other), so $\phi(E_{BC})\ge1$ by monotonicity. Hence $\rho_\phi\le\frac12(\Sigma-2)$. Correct.

**Second inequality.** By multiplicativity, $2^\Sigma=\phi(E_{AB})\phi(E_{BC})\phi(E_{CA})=\phi(E_{AB}\otimes E_{BC}\otimes E_{CA})$. S41572 says $\phi(U)\le\tilde R(U)$ for a spectral point on a finite $S\supseteq\{A,B,C\}$ and a tensor $U$ with one-dimensional factors outside $A,B,C$; here $S=\{A,B,C\}$ and the condition on $U$ is empty. So $2^\Sigma\le\tilde R(E_{AB}\otimes E_{BC}\otimes E_{CA})$, both sides are at least $1$, and $\Sigma\le\log_2\tilde R$. Correct.

**Last clause.** $\rho_\phi>0$ gives $\log_2\tilde R-2>0$, that is $\tilde R>4$. Correct.

The only part of S41572 used is its first sentence; clauses (i) and (ii), and the card S41568 behind them, play no role. S41561 is used for the definitions and for the two axioms named above.

### 3. Attempts to break the statement

- Flattening $A\,|\,BC$: $(t_A,t_B,t_C)=(0,1,1)$, $\rho=0$, $\frac12(\Sigma-2)=0$. Equality in the first inequality, as the identity predicts for $t_A=0$.
- Flattening $B\,|\,AC$: $(1,0,1)$, $\rho=a-\frac12=-0.085$, $\frac12(\Sigma-2)=0$, and the difference is $(\frac12-a)\cdot1$. True.
- Quantum functionals $F^\theta$: $d(a,b)=\theta_a+\theta_b$, $\Sigma=2$, $\rho=(a-\frac12)(1-\theta_A)\le0$. True.
- Second inequality: $E_{AB}\otimes E_{BC}\otimes E_{CA}=\sum_{i,j,k}|ik\rangle_A|ij\rangle_B|jk\rangle_C$ has flattening ranks $4,4,4$, so $\tilde R\ge4$ and $\Sigma=2$ is always allowed; the inequality could only be violated by a point with $2^\Sigma>\tilde R$, which S41572 excludes.
- Extreme values: $\Sigma\le3$ by $t\le1$, so the middle term is at most $\frac12$; the trivial bound $\tilde R\le R\le8$ gives $\frac12$ on the right as well. Nothing to break.

The Statement is an identity plus two one-line inequalities; I found no way for it to fail.

### 4. Remarks on the Description

None of these changes the verdict on the Statement.

1. "$E_{AB}\otimes E_{BC}\otimes E_{CA}$ is $2\times2$ matrix multiplication and its asymptotic rank is $2^{\omega_{\mathbb C}}$." Correct and standard: the tensor is $\sum_{i,j,k}|ik\rangle|ij\rangle|jk\rangle=\langle2,2,2\rangle$, its $N$-th power is $\langle2^N,2^N,2^N\rangle$, and $\omega=\lim_N\frac1N\log_2R(\langle2^N,2^N,2^N\rangle)$. This fact is not on a card; the Statement is worded so as not to need it, which is right. "at most $\frac18$ if $\omega_{\mathbb C}=\frac94$" is $\frac12(\frac94-2)$, correct.
2. "only through a proof that $\omega_{\mathbb C}>2$." Correct as an "only if". It is not an "if and only if", and the Description does not claim one, but the exact criterion is easy and worth stating. By Strassen duality (as used in the Description of S43101), $\sup_\phi\rho_\phi=\frac12\omega_{\mathbb C}(1,2a,1)-1$. So the route gives a positive rate if and only if $\omega_{\mathbb C}(1,2a,1)>2$, that is, if and only if the dual exponent $\alpha$ of matrix multiplication is below $2a=0.830$. This is stronger than $\omega_{\mathbb C}>2$: if $\omega_{\mathbb C}>2$ but $\alpha\ge0.830$, the route gives nothing. The bound $\frac12(\omega_{\mathbb C}-2)$ of the card is strict whenever $\omega_{\mathbb C}>2$: equality needs $\Sigma=\omega_{\mathbb C}$ and $t_A=0$, and $t_A=0$ forces $\Sigma\le2$.
3. "The planar Euclidean points of S41562 on three sites have $\Sigma=2$ (the three distances are the sides divided by half the perimeter)." The arithmetic is right: perimeter divided by half the perimeter is $2$. I did not have the card S41562; the same sentence is in `attacks/round64-spectral-point/01-liu-zhou-analysis.md`, Section 4. "and so do the quantum functionals with $d(a,b)=\theta_a+\theta_b$": correct, $\Sigma=2\sum_a\theta_a=2$.
4. "The inputs behind S41570 therefore cannot be fed into S43102 directly." For points on exactly three sites this follows. The inputs behind S41570 also use points on four sites restricted to $A,B,C$, which by the Description of S41561 need not be three-party spectral points, so S43102 does not apply to them as stated in the first place. If someone extends S43102 to such points, the barrier survives: the first inequality of S43104 is algebra, S41572 is already stated for $S\supseteq\{A,B,C\}$, and for planar Euclidean prices $\Sigma$ is the perimeter of the triangle $ABC$ divided by half the perimeter of the hull of all sites, which is at most $2$. The sentence would be more exact with this said.
5. "The point of S43101 is the optimum for the weights $(a,\frac12,\frac12)$ if the claimed spectrum of matrix multiplication is right." Correct, by item 2: the optimum is $\frac12\omega_{\mathbb C}(1,2a,1)-1$, which is $c_*$ of S43103 if $\omega_{\mathbb C}(1,k,1)=1+k+\frac1{4k}$.
6. "favours points with a short $B$–$C$ distance": this reads the identity $\rho_\phi=\frac12(\Sigma-2)-(\frac12-a)t_A$ at fixed $\Sigma$, and is fine as a heuristic.
7. Housekeeping: S41572 is `priority: archived`, and its History asks that the priority be set back if a card comes to use it. S43104 now does.

### 5. Verdict

The identity and both inequalities were recomputed and hold; S41572 is applied within its hypotheses (only its first sentence is needed); $d_\phi(B,C)\ge0$ follows from the definition in S41561. The Statement is what the proof proves.

Verdict: Correct

# 05-referee-s43102-second

## Second referee report on S43102

### 1. What was checked

Read in full: the card S43102, the proof note `README.md#01-proof`, and the Statements (and cited parts of the Descriptions) of S0001, S0300, S41561, S41572, S43100, S43101. No other referee file was read. No computation was run; everything below is by hand.

Method. I first rebuilt the proof from the definition of a spectral point in S41561 (Sections 3 to 6 below, in my own order: basic facts, stabilizer bound, degeneration, assembly), then compared with Sections 0 and 3 to 5 of the note line by line. S43100 is taken as given and only its use is checked. Section 1 of the note (the source check of S43100) was not refereed.

Result in one line: the Statement follows from the definition S41561, the definition S0001 and the Statement of S43100, with every hypothesis of S43100 met. I found no error and no unjustified step in the note. Remarks that do not affect the verdict are in Sections 7 and 9.

### 2. Conventions

The note writes $t_A=d_\phi(B,C)$, $t_B=d_\phi(A,C)$, $t_C=d_\phi(A,B)$: the index is the party that is *not* in the pair. With this the right side of the Statement is $n\,(a\,t_A+\tfrac12(t_B+t_C)-1)$, which is the displayed formula of Section 5 of the note. Checked against the other cards:

- S43100 (Statement): the shared party is $A$ and the exponent is $1/t$ with $t=d_\phi(B,C)=t_A$. The note uses it in Lemma 2 with $A$ shared and exponent $1/t_A$. Consistent.
- S43101 (Statement): the weight $k$ sits on $d_\phi(B,C)=t_A$. S43103 uses it with $k=2a$ on $t_A$. Consistent.
- S43104 (Statement): $\rho_\phi=a\,d_\phi(B,C)+\tfrac12(d_\phi(A,B)+d_\phi(A,C))-1$, the same expression.
- $d_\phi(a,b)$ is symmetric because $E_{ab}$ and $E_{ba}$ are the same tensor.

In $\mathcal L_n$ the state sits at $A$ and the two copies of the label $g$ sit at $B$ and $C$. So the EPR-type tensors that appear on stabilizer states are between $B$ and $C$ and are priced by $t_A$, and the two EPR pairs that survive the degeneration of $\mathcal L_1$ are $A$–$B$ (price $t_C$) and $A$–$C$ (price $t_B$). This matches the weights $(a,\tfrac12,\tfrac12)$ on $(t_A,t_B,t_C)$ in the Statement.

### 3. Standard facts F1 to F4, derived from S41561

Only the Statement of S41561 is used: $\phi$ is monotone under restriction, $\phi(0)=0$, $\phi(1)=1$, additive under $\oplus$, multiplicative under $\otimes$.

**B1 (isomorphism and scalars).** If $U=(\bigotimes_ag_a)V$ with all $g_a$ invertible, each is a restriction of the other, so $\phi(U)=\phi(V)$. A nonzero scalar is an invertible map at one party. For any scalar $\lambda$, $\lambda U$ is a restriction of $U$, so $\phi(\lambda U)\le\phi(U)$.

**B2 (product vectors).** Let $u=\bigotimes_au_a\ne0$. The maps $\mathbb C\to V_a$, $1\mapsto u_a$, send the scalar tensor $1$ to $u$; functionals $f_a$ with $f_a(u_a)=1$ send $u$ to $1$. So $\phi(u)=\phi(1)=1$, whatever the norm of $u$.

**B3 (subadditivity).** For $U,V$ in the same space $\bigotimes_aV_a$, the maps $L_a:V_a\oplus V_a\to V_a$, $(x,y)\mapsto x+y$, send $U\oplus V$ to $U+V$ (each $L_a$ is the identity on either summand). So $\phi(U+V)\le\phi(U\oplus V)=\phi(U)+\phi(V)$, and by induction for any finite number of terms.

**F1.** $|00\rangle$ is a restriction of $E_{ab}$ (apply $|0\rangle\langle0|$ at $a$), so $1\le\phi(E_{ab})$ by B2. $E_{ab}$ is a sum of two product vectors, so $\phi(E_{ab})\le2$ by B3 and B2. Hence $0\le d_\phi(a,b)\le1$. Correct.

**F2.** Party by party, $E^{(m)}_{BC}\otimes E^{(m')}_{BC}=\sum_{i,i'}|ii'\rangle_B|ii'\rangle_C\cong E^{(mm')}_{BC}$ (the factor at $A$ stays one-dimensional), and $E^{(m)}_{BC}$ is a restriction of $E^{(m')}_{BC}$ for $m\le m'$ (a coordinate projection at $B$). So $\phi(E^{(2^p)}_{BC})=\phi(E_{BC})^p=2^{pt_A}$, and for $2^p\le m^N<2^{p+1}$,
$$2^{pt_A}\le\phi(E^{(m)}_{BC})^N=\phi(E^{(m^N)}_{BC})\le2^{(p+1)t_A}.$$
Since $p/N\to\log_2m$, $\phi(E^{(m)}_{BC})=m^{t_A}$. For $m=1$ this is B2. Correct.

**F3.** Let $U_i\in\bigotimes_aV^{(i)}_a$ with $V^{(1)}_a,\dots,V^{(k)}_a\subseteq V_a$ independent for every party $a$. The sum of the inclusions $\bigoplus_iV^{(i)}_a\to V_a$ sends $\bigoplus_iU_i$ to $\sum_iU_i$. Conversely choose a complement $Z_a$ of $\sum_iV^{(i)}_a$ and let $\pi_a:V_a\to\bigoplus_iV^{(i)}_a$ send $\sum_iv_i+z$ to $(v_1,\dots,v_k)$; it is well defined by independence and sends $\sum_iU_i$ to $\bigoplus_iU_i$. So $\phi(\sum_iU_i)=\phi(\bigoplus_iU_i)=\sum_i\phi(U_i)$. Correct. Independence is needed at all three parties; I check this where F3 is applied (Section 4).

**F4.** Suppose $U+\epsilon U'$ is a restriction of $V$ for every $\epsilon\ne0$. In the fixed space $(\bigotimes_aV_a)^{\otimes N}$, $(U+\epsilon U')^{\otimes N}=\sum_{j=0}^N\epsilon^jR_j$ with $R_0=U^{\otimes N}$. Pick distinct nonzero $\epsilon_0,\dots,\epsilon_N$; the Vandermonde matrix $(\epsilon_i^j)$ is invertible, so there are $\lambda_i$ with $\sum_i\lambda_i\epsilon_i^j=\delta_{j0}$ for $0\le j\le N$, and then $\sum_i\lambda_i(U+\epsilon_iU')^{\otimes N}=R_0$. Each $(U+\epsilon_iU')^{\otimes N}$ is a restriction of $V^{\otimes N}$ (tensor powers of the restricting maps). By B3, B1 and multiplicativity,
$$\phi(U)^N=\phi(U^{\otimes N})\le\sum_{i=0}^N\phi\big(\lambda_i(U+\epsilon_iU')^{\otimes N}\big)\le(N+1)\,\phi(V)^N .$$
Take $N$-th roots and $N\to\infty$: $\phi(U)\le\phi(V)$. Correct. The restricting maps may depend on $\epsilon$, which is the situation in Lemma 2.

### 4. Lemma 1 (stabilizer states)

Claim: for an $n$-qubit stabilizer state $s$, $\phi(\mathcal L_n(s))\le2^{n(1-t_A)}3^{nt_A}$.

Own proof. Let $\mathcal S$ be the stabilizer group of $s$: $2^n$ commuting Pauli operators, each with $M^2=I$ (so $M^\dagger=M$), with joint $+1$ eigenspace $\mathbb Cs$. Each $P_g$ is a tensor product of $I,X,Z$, hence a Hermitian unitary Pauli operator, and $R=P_g^\dagger P_{g'}$ either commutes or anticommutes with each $M\in\mathcal S$.

- If $R$ commutes with all of $\mathcal S$: $MRs=RMs=Rs$ for all $M$, so $Rs\in\mathbb Cs$ and $P_{g'}s=P_gRs\propto P_gs$ (using $P_gP_g^\dagger=I$).
- Otherwise pick $M$ with $MR=-RM$: $\langle s|Rs\rangle=\langle Ms|Rs\rangle=\langle s|MRs\rangle=-\langle s|RMs\rangle=-\langle s|Rs\rangle$, so $\langle P_gs|P_{g'}s\rangle=\langle s|Rs\rangle=0$.

Proportionality is an equivalence relation on the nonzero vectors $P_gs$; vectors in different classes are orthogonal, so there are $N\le2^n$ classes $G_x$, of sizes $m_x\ge1$ with $\sum_xm_x=3^n$. With $e_x$ a unit vector of class $x$ and $P_gs=c_ge_x$, $c_g\ne0$,
$$\mathcal L_n(s)=\sum_xe_x\otimes\sum_{g\in G_x}c_g|g\rangle_B|g\rangle_C .$$
The summand of $x$ lies in $\langle e_x\rangle\otimes\langle|g\rangle:g\in G_x\rangle\otimes\langle|g\rangle:g\in G_x\rangle$. These subspaces are independent at $A$ (the $e_x$ are orthogonal), at $B$ and at $C$ (the $G_x$ are disjoint), so F3 applies at all three parties. The map $|g\rangle\mapsto c_g^{-1}|g\rangle$ at $B$ turns the summand into $e_x\otimes E^{(m_x)}_{BC}$, which is a restriction of $E^{(m_x)}_{BC}$ and conversely, so its value is $m_x^{t_A}$ by F2. Hence $\phi(\mathcal L_n(s))=\sum_xm_x^{t_A}$. By F1, $0\le t_A\le1$, so $m\mapsto m^{t_A}$ is concave and
$$\sum_xm_x^{t_A}\le N\Big(\frac{3^n}N\Big)^{t_A}=N^{1-t_A}3^{nt_A}\le2^{n(1-t_A)}3^{nt_A}.$$
The note's proof is the same argument and every line of it is correct. The scalars $c_g$ are unit scalars only if $s$ is normalised; this is never used.

Hand check, $n=1$. The classes of $(s,Xs,Zs)$:

| $s$ | $Xs$ | $Zs$ | classes of $\{0,1,2\}$ |
|---|---|---|---|
| $\lvert0\rangle$ | $\lvert1\rangle$ | $\lvert0\rangle$ | $\{0,2\},\{1\}$ |
| $\lvert1\rangle$ | $\lvert0\rangle$ | $-\lvert1\rangle$ | $\{0,2\},\{1\}$ |
| $\lvert+\rangle$ | $\lvert+\rangle$ | $\lvert-\rangle$ | $\{0,1\},\{2\}$ |
| $\lvert-\rangle$ | $-\lvert-\rangle$ | $\lvert+\rangle$ | $\{0,1\},\{2\}$ |
| $\lvert{+i}\rangle$ | $i\lvert{-i}\rangle$ | $\lvert{-i}\rangle$ | $\{0\},\{1,2\}$ |
| $\lvert{-i}\rangle$ | $-i\lvert{+i}\rangle$ | $\lvert{+i}\rangle$ | $\{0\},\{1,2\}$ |

(For the fifth row: $X(|0\rangle+i|1\rangle)=|1\rangle+i|0\rangle=i(|0\rangle-i|1\rangle)$.) In all six cases $\phi(\mathcal L_1(s))=1+2^{t_A}$, for instance $\mathcal L_1(|0\rangle)=|0\rangle(|00\rangle+|22\rangle)+|1\rangle|11\rangle$. The lemma claims $1+2^{t}\le2^{1-t}3^{t}=2\,(3/2)^t$: equality at $t=0$ ($2=2$) and $t=1$ ($3=3$); at $t=\tfrac12$, $2.414214\le2.449490$.

Hand check, $n=2$, $s=(|00\rangle+|11\rangle)/\sqrt2$, $\mathcal S=\{II,XX,ZZ,-YY\}$. Signs of commutation of the nine $P_g$ with $(XX,ZZ)$: $II,XX,ZZ\mapsto(+,+)$; $IX,XI\mapsto(+,-)$; $IZ,ZI\mapsto(-,+)$; $XZ,ZX\mapsto(-,-)$. Directly: $IXs=XIs=(|01\rangle+|10\rangle)/\sqrt2$, $IZs=ZIs=(|00\rangle-|11\rangle)/\sqrt2$, $XZs=(|10\rangle-|01\rangle)/\sqrt2=-ZXs$. So four classes of sizes $3,2,2,2$ (sum $9$) and $\phi(\mathcal L_2(s))=3^{t}+3\cdot2^{t}$. The lemma claims this is at most $4\,(9/4)^t$: $t=0$: $4=4$; $t=1$: $9=9$; $t=\tfrac12$: $1.732051+4.242641=5.974692\le6$. For comparison the product state $|00\rangle$ gives $(1+2^t)^2=5.828427$ at $t=\tfrac12$.

### 5. Lemma 2 (degeneration)

Claim: for a single-qubit $\psi$ that is not a multiple of a stabilizer state, $\phi(\mathcal L_1(\psi))\ge2^{t_A+(t_B+t_C)/2}$.

Pairwise independence. $\psi\ne0$ since $0$ is a multiple of a stabilizer state. $X\psi\propto\psi$ makes $\psi$ an eigenvector of $X$, a multiple of $|\pm\rangle$; $Z\psi\propto\psi$ gives $|0\rangle$ or $|1\rangle$; $X\psi\propto Z\psi$ gives $ZX\psi\propto\psi$ and $ZX=iY$, so $|{\pm i}\rangle$. So $v_0=\psi$, $v_1=X\psi$, $v_2=Z\psi$ are pairwise independent in $\mathbb C^2$, and $v_2=-(\alpha v_0+\beta v_1)$ with $\alpha\ne0$ (else $v_2\propto v_1$) and $\beta\ne0$ (else $v_2\propto v_0$). With the basis $a_0=\alpha v_0$, $a_1=\beta v_1$:
$$\mathcal L_1(\psi)=\alpha^{-1}a_0|00\rangle+\beta^{-1}a_1|11\rangle-(a_0+a_1)|22\rangle .$$

Expansion of $(1\otimes g_B\otimes g_C)\mathcal L_1(\psi)$ with the note's maps $g_B:|0\rangle\mapsto\alpha(b_0+\epsilon^{-1}b_2)$, $|1\rangle\mapsto\beta(b_1+\epsilon^{-1}b_2)$, $|2\rangle\mapsto\epsilon^{-1}b_2$ and $g_C:|0\rangle\mapsto c_0+\epsilon c_1$, $|1\rangle\mapsto c_0+\epsilon c_2$, $|2\rangle\mapsto c_0$, term by term:

- first term: $a_0(b_0+\epsilon^{-1}b_2)(c_0+\epsilon c_1)=a_0b_0c_0+\epsilon\,a_0b_0c_1+\epsilon^{-1}a_0b_2c_0+a_0b_2c_1$;
- second term: $a_1(b_1+\epsilon^{-1}b_2)(c_0+\epsilon c_2)=a_1b_1c_0+\epsilon\,a_1b_1c_2+\epsilon^{-1}a_1b_2c_0+a_1b_2c_2$;
- third term: $-\epsilon^{-1}a_0b_2c_0-\epsilon^{-1}a_1b_2c_0$.

The four terms in $\epsilon^{-1}$ cancel, and the rest is
$$\underbrace{(a_0b_0+a_1b_1)c_0}_{U}+\underbrace{(a_0c_1+a_1c_2)b_2}_{V}+\epsilon\,(a_0b_0c_1+a_1b_1c_2)=W+\epsilon W',$$
as in the note. So $W+\epsilon W'$ is a restriction of $\mathcal L_1(\psi)$ for every $\epsilon\ne0$, and F4 gives $\phi(W)\le\phi(\mathcal L_1(\psi))$.

Hypotheses of S43100. $U\in\mathbb C^2\otimes\langle b_0,b_1\rangle\otimes\langle c_0\rangle$ and $V\in\mathbb C^2\otimes\langle b_2\rangle\otimes\langle c_1,c_2\rangle$: the same space at $A$, and $\mathbb C^3_B=\langle b_0,b_1\rangle\oplus\langle b_2\rangle$, $\mathbb C^3_C=\langle c_0\rangle\oplus\langle c_1,c_2\rangle$. So $W=U+V$ is exactly the sum in $V_A\otimes(V_B\oplus W_B)\otimes(V_C\oplus W_C)$ of the Statement of S43100, with shared party $A$. $\phi$ is a spectral point on $\{A,B,C\}$, as S43100 requires, and the remaining hypothesis $t=d_\phi(B,C)=t_A>0$ is the case distinction of the note. $U$ and $E_{AB}$ are restrictions of each other ($a_0,a_1$ is a basis at $A$; $c_0$ against the one-dimensional factor at $C$), so $\phi(U)=2^{d_\phi(A,B)}=2^{t_C}$; likewise $\phi(V)=2^{d_\phi(A,C)}=2^{t_B}$.

Case $t_A>0$. S43100 gives $\phi(W)^{1/t_A}\ge2^{t_C/t_A}+2^{t_B/t_A}\ge2\cdot2^{(t_B+t_C)/(2t_A)}$ (arithmetic and geometric means). Raising to the power $t_A>0$: $\phi(W)\ge2^{t_A}\,2^{(t_B+t_C)/2}$.

Case $t_A=0$. The projection at $B$ onto $\langle b_0,b_1\rangle$ along $b_2$ sends $W$ to $U$, and the projection onto $\langle b_2\rangle$ sends $W$ to $V$. So $\phi(W)\ge\max(2^{t_C},2^{t_B})\ge2^{(t_B+t_C)/2}=2^{t_A+(t_B+t_C)/2}$. No use of S43100.

Both cases are as in the note and are correct. Nothing uses the norm of $\psi$.

### 6. The main inequality

Structure of $\mathcal L_n$. It is linear in $\psi$. For $\Psi=\psi_1\otimes\dots\otimes\psi_n$ and $g=(g_1,\dots,g_n)$, $P_g\Psi=\bigotimes_jP_{g_j}\psi_j$ and $|g\rangle=\bigotimes_j|g_j\rangle$ under $\mathbb C^{3^n}=(\mathbb C^3)^{\otimes n}$, so
$$\mathcal L_n(\Psi)=\sum_{g}\bigotimes_j\big(P_{g_j}\psi_j\otimes|g_j\rangle\otimes|g_j\rangle\big)=\bigotimes_j\mathcal L_1(\psi_j),$$
the tensor product taken party by party as in S41561.

Assembly. Put $r=\chi(\Psi)$; $\Psi\ne0$, so $r\ge1$ and $\Psi=\sum_{i\le r}c_is_i$ with stabilizer states $s_i$ (S0001) and, by minimality, $c_i\ne0$.

- Lower bound: by multiplicativity and Lemma 2, $\phi(\mathcal L_n(\Psi))=\prod_j\phi(\mathcal L_1(\psi_j))\ge2^{n(t_A+(t_B+t_C)/2)}$.
- Upper bound: $\mathcal L_n(\Psi)=\sum_ic_i\mathcal L_n(s_i)$, so by B3, B1 and Lemma 1, $\phi(\mathcal L_n(\Psi))\le\sum_i\phi(\mathcal L_n(s_i))\le r\,2^{n(1-t_A)}3^{nt_A}$.

Taking $\log_2$ and dividing by $n$:
$$\tfrac1n\log_2r\ \ge\ t_A+\tfrac{t_B+t_C}2-(1-t_A)-t_A\log_23=(2-\log_23)\,t_A+\tfrac{t_B+t_C}2-1 ,$$
and $2-\log_23=\log_24-\log_23=\log_2(4/3)=a$. This is the Statement. The direction of every inequality is right: a lower bound on $\phi(\mathcal L_n(\Psi))$ from the product structure, an upper bound from the decomposition. The note's Section 5 is the same and is correct.

### 7. Stress tests

**(a) The three flattening ranks.** $\phi_A(U)=$ rank of the flattening $A|BC$, and likewise $\phi_B,\phi_C$. Each is a spectral point: rank does not increase under $L_A\otimes(L_B\otimes L_C)$, it is $0$ on $0$ and $1$ on the scalar tensor, additive on block-diagonal matrices and multiplicative on Kronecker products. Distances: $\phi_A(E_{AB})=\phi_A(E_{AC})=2$, $\phi_A(E_{BC})=1$, so $(t_A,t_B,t_C)=(0,1,1)$ for $\phi_A$, and $(1,0,1)$ for $\phi_B$, $(1,1,0)$ for $\phi_C$.

| point | Lemma 1: value, bound | Lemma 2: value, bound | S43100 on $W$ | right side of the Statement |
|---|---|---|---|---|
| $\phi_A$ | $N\le2^n$, bound $2^n$ | $\dim\langle\psi,X\psi,Z\psi\rangle=2$, bound $2^{0+1}=2$ | not applicable ($t=0$) | $n(0+1-1)=0$ |
| $\phi_B$ | $3^n$, bound $3^n$ | $3$, bound $2^{1+1/2}=2.828427$ | $3\ge2^{1}+2^{0}=3$ | $n(a-\tfrac12)=-0.084963\,n$ |
| $\phi_C$ | $3^n$, bound $3^n$ | $3$, bound $2.828427$ | $3\ge2^{0}+2^{1}=3$ | $-0.084963\,n$ |

So Lemma 1 is attained at $\phi_B$, $\phi_C$ (and at $\phi_A$ when $N=2^n$), Lemma 2 is attained at $\phi_A$, and S43100 is attained on $W$ at $\phi_B,\phi_C$. The Statement reads $\log_2\chi\ge0$ or weaker at these points: true, and not informative.

**(b) Quantum functionals** (Christandl, Vrana, Zuiddam; taken from the literature, not re-derived): $F^\theta$ with $\theta$ a probability vector on $\{A,B,C\}$ and $d(a,b)=\theta_a+\theta_b$, sandwiched between Strassen's lower and upper support functionals. Then $t_A=1-\theta_A$, $t_B+t_C=1+\theta_A$, and the right side of the Statement is $n\big(a(1-\theta_A)+\tfrac{1+\theta_A}2-1\big)=-n(\tfrac12-a)(1-\theta_A)\le0$. True, not informative.

A sharper use of these points is a test of how S43100 enters. In suitable orders of the bases the support of $W$, namely $(a_0,b_0,c_0),(a_1,b_1,c_0),(a_0,b_2,c_1),(a_1,b_2,c_2)$, is an antichain (order $b_2<b_1<b_0$ and $c_0<c_2<c_1$; I checked the six pairs), so $F^\theta(W)=\max_P2^{\theta_AH(P_A)+\theta_BH(P_B)+\theta_CH(P_C)}$ over distributions $P$ on the support. By concavity and the symmetry $(0\leftrightarrow1)$ the maximum is at weights $(x/2,x/2,(1-x)/2,(1-x)/2)$, where $H(P_A)=1$, $H(P_B)=h(x)+x$, $H(P_C)=h(x)+1-x$. With $\max_x\big(\tau h(x)+\beta x+\gamma(1-x)\big)=\tau\log_2(2^{\beta/\tau}+2^{\gamma/\tau})$ and $\tau=\theta_B+\theta_C=t_A$:
$$F^\theta(W)=2^{\theta_A}\big(2^{\theta_B/t_A}+2^{\theta_C/t_A}\big)^{t_A}=\big(2^{t_C/t_A}+2^{t_B/t_A}\big)^{t_A},$$
using $t_C=\theta_A+\theta_B$, $t_B=\theta_A+\theta_C$. So the inequality of S43100, as it is applied in Lemma 2, holds with equality on the whole family $F^\theta$. Lemma 2 at $F^\theta$ reads $F^\theta(\mathcal L_1(\psi))\ge2^{(3-\theta_A)/2}$, against the upper bound $F^\theta\le2^{\theta_A}3^{1-\theta_A}$ from the local dimensions: $\tfrac32(1-\theta_A)\le(1-\theta_A)\log_23$. Consistent.

**(c) States with known $\chi$, $n=1,2$.** For one non-stabilizer qubit $\chi=2$, and the proof's chain with the exact stabilizer values of Section 4 reads $2^{t_A+(t_B+t_C)/2}\le\phi(\mathcal L_1(\psi))\le2\,(1+2^{t_A})$. For $n=2$, $\chi(T\otimes T)=2$ through
$$|T\rangle|T\rangle=\tfrac12\big(|00\rangle+i|11\rangle\big)+\tfrac{e^{i\pi/4}}2\big(|01\rangle+|10\rangle\big).$$
The first state has stabilizer group $\{II,ZZ,XY,YX\}$ and the nine $P_g$ fall into classes $\{IZ,ZI,XX\}$, $\{II,ZZ\}$, $\{IX,XZ\}$, $\{XI,ZX\}$; the second (group $\{II,XX,-ZZ,YY\}$) has the class sizes of the Bell state. Both give $3^{t_A}+3\cdot2^{t_A}$, so the chain reads $2^{2t_A+t_B+t_C}\le\phi(\mathcal L_2(T\otimes T))\le2\,(3^{t_A}+3\cdot2^{t_A})$.

| point | $n=1$: left, true value, right | $n=2$: left, true value, right |
|---|---|---|
| $\phi_A$, $(0,1,1)$ | $2,\ 2,\ 4$ | $4,\ 4,\ 8$ |
| $\phi_B$, $(1,0,1)$ | $2.828,\ 3,\ 6$ | $8,\ 9,\ 18$ |
| $F^\theta$, $\theta_A=\tfrac12$ | $2.378,\ \le2.449,\ 4.828$ | $5.657,\ \le6,\ 11.95$ |

Both chains hold with room. More than that: for *any* triple in $[0,1]^3$ the left side is at most $2\cdot2^{t_A}$ (for $n=1$) and $4\cdot4^{t_A}\le2\cdot3^{t_A}+6\cdot2^{t_A}$ (for $n=2$; $16\le18$ at $t_A=1$), so at $n\le2$ the theorem cannot be contradicted by any spectral point whatsoever. On every spectral point I can compute, the right side of the Statement is $\le0$. So the stress tests confirm the lemmas (several with equality) and the bookkeeping, but they cannot test the Statement in the regime where it has content. That regime needs a point with $t_A+t_B+t_C>2$ (S43104), and none is known outside S43101.

**(d) Against the upper bound on $c_T$.** For $\psi_j=|T\rangle$ the Statement forces $a\,t_A+\tfrac12(t_B+t_C)-1\le c_T\le\tfrac14\log_23=0.396241$ for every spectral point. With only $t\le1$ the left side could reach $a=0.415037$; with $t_A+t_B+t_C\le\omega_{\mathbb C}$ (S43104) and the published $\omega_{\mathbb C}<2.3714$ (from memory) it is below $0.186$. No contradiction.

**(e) What the chain forces on all spectral points.** $\mathcal L_1(\psi)$ is a sum of three product vectors, so $\phi(\mathcal L_1(\psi))\le3$, and Lemma 2 gives, for every spectral point,
$$t_A+\tfrac12(t_B+t_C)\le\log_23=1.584963 .$$
F1 alone allows $2$. By Strassen's duality this says $\tilde R(E_{BC}^{\otimes2}\otimes E_{AB}\otimes E_{AC})\le9$, that is $\omega_{\mathbb C}(1,2,1)\le2\log_23=3.169925$. The constraint comes entirely from S43100 (the degeneration and the rank bound are elementary). It is consistent with the value $3+\tfrac18$ claimed in the preprint behind S43101, and with the frontier $t_B+t_C\le1+\sqrt{1-t_A}$ that the preprint's formula amounts to (maximum of $t_A+\tfrac12(1+\sqrt{1-t_A})$ is $\tfrac{15}{16}+\tfrac58=1.5625$). But, as far as I remember the literature before November 2026, the best published bound on this exponent was about $3.25$. If that is right, S43100 applied to a three-term tensor already improves a long-standing record. This is not an error in S43102. It does mean S43100 is a strong new theorem and not a routine import; see Section 9.

### 8. Statement versus proof

- Quantifiers. The Statement is for every spectral point on $\{A,B,C\}$, every $n$ and every choice of $\psi_1,\dots,\psi_n$, possibly different. The proof uses multiplicativity factor by factor and Lemma 2 for each $\psi_j$ separately, so different factors are covered. $n=0$ is trivially true ($\chi=1$).
- "None of them a multiple of a stabilizer state." This excludes the zero vector (zero times a stabilizer state) and the multiples of the six eigenvectors of $X,Y,Z$; it is exactly the hypothesis of Lemma 2. The vectors need not be normalised: $\mathcal L_1(c\psi)=c\,\mathcal L_1(\psi)$, $\phi$ is scale invariant (B1), and $\chi$ is scale invariant by its definition in S0001 (the $c_i$ are arbitrary).
- $\chi$ as in S0001: decompositions into $n$-qubit stabilizer states with complex coefficients. Lemma 1 is applied to each such state. It uses only that a stabilizer state has a stabilizer group with one-dimensional fixed space, which is the standard meaning of the term in S0001.
- The case $d_\phi(B,C)=0$ is treated separately and does not use S43100, whose Statement requires $t>0$.
- Party set. S43100 is stated for a spectral point on exactly $\{A,B,C\}$, and so is S43102. No point on a larger party set is used.
- Use of S43100: exactly as stated, hypotheses verified in Section 5. Use of S41561 and S0001: definitions only. The facts quoted from the Description of S41561 are re-derived in Section 3.
- The right side may be negative; the Statement is then trivially true. No sign assumption is hidden.

### 9. Remarks on the Description

None of these affects the Statement.

1. "The unconditional part of Proposition A.1." The card depends on S43100, which is `proved` on a reading of the source, is not refereed, and whose source states the needed Theorem 2.8 with "the proof is almost identical" (Evidence of S43100). By stress test (e), S43100 has consequences of the strength of new upper bounds on rectangular matrix multiplication exponents. "Unconditional" should read "depends only on S43100, not on S43101". The same remark applies to the sentence "this theorem is ordinary tensor mathematics" in S43100: it may well be correct, but it is not a routine fact, and S43102 is exactly as reliable as S43100. I recommend a referee for S43100 before S43102 is relied on.
2. "$\phi(\mathcal L_n(s))=\sum_xm_x^{t_A}$", "pairwise independent", "degenerates to the semidirect sum of $E_{AB}$ and $E_{AC}$ sharing $A$", and the three-line outline: all correct as written.
3. "Limits. By S43104 the right side is at most $\frac12(\omega_{\mathbb C}-2)$": this is the rate, so the right side is at most $\frac n2(\omega_{\mathbb C}-2)$. Harmless.
4. "Nothing follows for approximate rank ... $\phi$ is not continuous": correct as a caveat (the flattening ranks are spectral points and are not continuous).
5. The comparison with S41568 and S41809, the reference to S0307, and the remarks on the paper (Reichardt's reduction, what was fetched) were not checked: those cards and the paper were not among the files given to me.
6. In the proof note, the remark after Section 5 ("the only way to connect the displayed inequalities") is about the source, not about the mathematics; the proof in the note is complete without it.

### 10. Verdict

The Statement of S43102 follows from the definitions S0001 and S41561 and from the Statement of S43100, used with its hypotheses met. Every identity and inequality of Sections 0 and 3 to 5 of the note was recomputed and is correct. I did not check S43100 itself.

Verdict: Correct

# 06-referee-s43103-second

## Second referee report on S43103

### 1. What was checked

Read in full: the card S43103, Section 6 of `README.md#01-proof`, and the Statements of the cards in its `uses`: S0001, S0300, S43101, S43102. No other referee file was read. No computation was run; the numerics are by hand.

Scope. The question refereed is whether the Statement of S43103 follows from the Statements of the cards in its `uses`. **I did not check S43101 itself.** S43101 is the lower bound $\omega_{\mathbb C}(1,k,1)\ge1+k+\frac1{4k}$ in spectral form; it is an unchecked import from a November 2026 preprint, and at $k=1$ it asserts $\omega_{\mathbb C}\ge\frac94$. Nothing in this report is evidence for it. S43102 was refereed separately (`referees.md#05-referee-s43102-second`, Correct given S43100); here it is taken as given, and through it S43103 also rests on S43100, which I did not check either.

### 2. Derivation from the used cards

Own derivation, before reading Section 6 of the note.

Step 1, the parameter. $a=\log_2(4/3)$, $k=2a=\log_2(16/9)$. Since $\sqrt2<\frac{16}9\le2$ ($\frac{256}{81}=3.16>2$), $\frac12<k\le1$, so $k$ is in the range of S43101.

Step 2, the point. S43101 at this $k$ gives a spectral point $\phi$ on $\{A,B,C\}$ with
$$k\,d_\phi(B,C)+d_\phi(A,B)+d_\phi(A,C)\ \ge\ 1+k+\frac1{4k}.$$
The weight $k$ is on $d_\phi(B,C)$, the same distance that carries the weight $a$ in S43102. The conventions agree.

Step 3, the rate. With $t_A=d_\phi(B,C)$ and $s=d_\phi(A,B)+d_\phi(A,C)$,
$$a\,t_A+\frac s2-1=\frac12\big(2a\,t_A+s\big)-1=\frac12\big(k\,t_A+s\big)-1\ \ge\ \frac12\Big(1+2a+\frac1{8a}\Big)-1=a-\frac12+\frac1{16a}=c_* ,$$
using $\frac1{4k}=\frac1{8a}$. The inequality goes the right way: a lower bound on $k\,t_A+s$ gives a lower bound on the rate.

Step 4, the rank bound. S43102 is stated for every spectral point on $\{A,B,C\}$ and for single-qubit vectors none of which is a multiple of a stabilizer state: the same hypothesis as in S43103. Applied to the $\phi$ of Step 2: $\log_2\chi(\psi_1\otimes\dots\otimes\psi_n)\ge n\,c_*$, that is $\chi\ge2^{c_*n}$. The point $\phi$ does not depend on $n$ or on the $\psi_j$, though this is not needed.

Step 5, the last clause. $|T\rangle=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$ is not a multiple of a stabilizer state: the ratio of its amplitudes is $e^{i\pi/4}$, while the eigenvectors of $X$, $Y$, $Z$ have ratios $\pm1$, $\pm i$, $0$ or $\infty$. So $\frac1m\log_2\chi(T^{\otimes m})\ge c_*$ for every $m\ge1$, and $c_T=\lim_m\frac1m\log_2\chi(T^{\otimes m})\ge c_*$ with $c_T$ as in the Statement of S0300 (which asserts that the limit exists). And $c_*>\frac1{16}$ by Section 3.

Comparison with the note. Section 6 of `README.md#01-proof` is the same derivation and is correct. It writes $c_\psi=\inf_n$; S0300 defines $c_\psi$ as a limit and states it equals the infimum, so either form gives the clause.

### 3. Numerics

By hand, to ten digits.

- $\log_23$: $3^{12}=531441$, $2^{19}=524288$, ratio $1.013643265$; $\ln(1.013643265)=0.0135510336$; divided by $\ln2=0.6931471806$ this is $0.0195500087$; so $12\log_23=19.0195500087$ and $\log_23=1.5849625007$.
- $a=2-\log_23=0.4150374993$.
- $k=2a=0.8300749986$.
- $16a=6.6405999885$; $\frac1{16a}=0.1505888025$ (check: $6.6405999885\times0.1505888025=1.0000000001$).
- $c_*=0.4150374993-0.5+0.1505888025=0.0656263018$.
- Cross-check through Step 3: $1+k+\frac1{4k}=1+0.8300749986+0.3011776050=2.1312526036$; half of it minus $1$ is $0.0656263018$.
- $\frac1{16}=0.0625<c_*$.

These agree with the card ($a=0.4150374993$, $\frac1{16a}=0.1505888025$, $c_*=0.0656263018$, and "$0.065626\ldots$" in the Statement).

### 4. Statement versus proof

- Hypotheses and quantifiers are those of S43102, taken over unchanged. Normalisation is not needed. The zero vector is excluded as a multiple of a stabilizer state.
- $n=0$: $\chi=1=2^0$. Fine.
- "In particular $c_T\ge c_*>\frac1{16}$": follows as in Step 5.
- The Statement does not say that it is conditional on S43101; in this ledger that is carried by the `uses` field, and the Description says it plainly under "What it rests on". I consider this adequate, but see remark 1 below.

### 5. Remarks on the Description

None of these affects the verdict.

1. "S43102 is unconditional given Li's inequality S43100. All of the exponent comes from S43101." The second sentence understates the role of S43100. Without S43100 the proof of S43102 gives only $\phi(\mathcal L_1(\psi))\ge\max(2^{t_B},2^{t_C})$ and no positive rate. Both imports are needed, both are unrefereed, and both come from the same cluster of November 2026 papers. As computed in my report on S43102 (stress test (e)), S43100 by itself implies $\omega_{\mathbb C}(1,2,1)\le2\log_23=3.1699$, which I believe is below every bound published before that cluster. So S43103 rests on one new lower bound (S43101) and one new upper-bound technique (S43100) for matrix multiplication exponents. The two are mutually consistent on the test I could make: the preprint's formula gives $3.125$ at $k=2$.
2. "About five times the ledger's previous best $0.0134620017$": the ratio is $4.875$. Fine.
3. "Exceeds the benchmark $7/500$": $0.014<0.0656$. Correct. "$c_T\le\log_2(3)/4=0.3962$": $0.396241$. Correct.
4. "If that bound fails, this card falls with it": more precisely the proof falls; the Statement could still be true. "By S43104 the route gives a positive exponent only if $\omega_{\mathbb C}>2$": correct (see `referees.md#07-referee-s43104-second`).
5. Title: "in particular $c_T>0.0656$" is right since $c_*=0.06562\ldots$
6. Not checked, because the cards and the paper were not among the files given to me: the figure $120/19121$ attributed to S41818, the content of S41816, S41809, S41570, S41562, and the statement that the paper's Theorem 1 gives $2^{n/384}$.

### 6. Verdict

The Statement of S43103 follows from the Statements of S0001, S0300, S43101 and S43102. I did not check S43101 itself, and a verdict of Correct here says nothing about whether S43101 is true.

Verdict: Correct

# 07-referee-s43104-second

## Second referee report on S43104

### 1. What was checked

Read in full: the card S43104, Section 7 of `README.md#01-proof`, and the Statements of the cards in its `uses`, S41561 and S41572 (S41572 is `refereed`). No other referee file was read. No computation was run.

The Statement is a chain of two inequalities and a consequence. I proved it from the definition first (Section 2), then compared with the note (Section 3), then evaluated both inequalities on the spectral points I can compute.

### 2. Own proof

Write $t_A=d_\phi(B,C)$, $t_B=d_\phi(A,C)$, $t_C=d_\phi(A,B)$ and $\Sigma=t_A+t_B+t_C$. Note $d_\phi(C,A)=d_\phi(A,C)$, since $E_{CA}$ and $E_{AC}$ are the same tensor.

First inequality. Directly,
$$\frac12(\Sigma-2)-\rho_\phi=\frac{t_A+t_B+t_C}2-1-a\,t_A-\frac{t_B+t_C}2+1=\Big(\frac12-a\Big)t_A .$$
Here $a=\log_2(4/3)<\frac12$ because $(4/3)^2=\frac{16}9<2$ (numerically $\frac12-a=0.0849625$). And $t_A\ge0$: the product vector $|00\rangle$ is a restriction of $E_{BC}$, a nonzero product vector and the scalar tensor $1$ are restrictions of each other, so $1=\phi(1)\le\phi(E_{BC})$ by monotonicity. Both facts use only the Statement of S41561. Hence $\rho_\phi\le\frac12(\Sigma-2)$, with equality exactly when $d_\phi(B,C)=0$.

Second inequality. By multiplicativity (S41561), $\phi(E_{AB}\otimes E_{BC}\otimes E_{CA})=\phi(E_{AB})\phi(E_{BC})\phi(E_{CA})=2^{t_C+t_A+t_B}=2^\Sigma$. S41572 applies with $S=\{A,B,C\}$ (its hypothesis "one-dimensional factors outside $A,B,C$" is empty) and $U=E_{AB}\otimes E_{BC}\otimes E_{CA}$: $\phi(U)\le\tilde R(U)$. So $\Sigma\le\log_2\tilde R(U)$, and $\log_2$ is increasing.

Consequence. If $\rho_\phi>0$ then $\log_2\tilde R(U)-2>0$, that is $\tilde R(U)>4$.

### 3. The note's proof, step by step

Section 7 of the note: the identity $a\,t_A+\frac{t_B+t_C}2-1=\frac{\Sigma-2}2-(\frac12-a)t_A$ (recomputed above, correct); "$a<\frac12$ and $t_A\ge0$" (correct; $t_A\ge0$ is F1 of the note, re-derived above); "$2^\Sigma=\phi(E_{AB}\otimes E_{BC}\otimes E_{CA})\le\tilde R$ by S41572" (correct, hypotheses met). The note's proof is complete.

Values on computable points.

| point | $(t_A,t_B,t_C)$ | $\rho_\phi$ | $\frac12(\Sigma-2)$ |
|---|---|---|---|
| flattening rank $A\vert BC$ | $(0,1,1)$ | $0$ | $0$ |
| flattening rank $B\vert AC$ | $(1,0,1)$ | $-0.0849625$ | $0$ |
| flattening rank $C\vert AB$ | $(1,1,0)$ | $-0.0849625$ | $0$ |
| quantum functional $F^\theta$ (literature) | $(1-\theta_A,1-\theta_B,1-\theta_C)$ | $-(\frac12-a)(1-\theta_A)$ | $0$ |

The flattening ranks are spectral points (monotone, additive on block sums, multiplicative on Kronecker products, $1$ on the scalar), and for each of them $\phi(E_{AB}\otimes E_{BC}\otimes E_{CA})=4=2^\Sigma$, in agreement with the multiplicativity step. The third member of the chain is $\ge0$ since $\tilde R\ge4$. The first row shows that the first inequality is sharp.

On the hypothetical point of S43101 at $k=2a$, if the preprint's formula holds with equality: $t_A=1-\frac1{16a^2}=0.63717$, $t_B+t_C=1+\frac1{4a}=1.60236$, $\Sigma=2.23952\le\frac94$, $\frac12(\Sigma-2)=0.11976$, loss term $(\frac12-a)t_A=0.05414$, $\rho_\phi=0.06563$. Consistent with the chain, and with $\rho_\phi\le\frac18$.

### 4. Statement versus proof

- Quantifier: every spectral point on $\{A,B,C\}$. No hypothesis is missing; the case $d_\phi(B,C)=0$ needs no separate treatment.
- Conventions: $\rho_\phi$ is, symbol for symbol, the bracket in the Statement of S43102, with the weight $a$ on $d_\phi(B,C)$.
- Directions: both inequalities are upper bounds on $\rho_\phi$, as the title says.
- "In particular $\rho_\phi>0$ only if $\tilde R>4$": proved. The Statement does not assert the converse.
- S41572 is used exactly as stated. S41561 is used as a definition.
- The Statement mentions neither $\omega_{\mathbb C}$ nor matrix multiplication; those appear only in the title and Description.

### 5. Remarks on the Description

None of these affects the verdict.

1. "$E_{AB}\otimes E_{BC}\otimes E_{CA}$ is $2\times2$ matrix multiplication": correct, $\sum_{i,j,k}|ik\rangle_A|ij\rangle_B|jk\rangle_C$. "Its asymptotic rank is $2^{\omega_{\mathbb C}}$": the standard characterisation of $\omega$; it is not a card in `uses`, which is acceptable for a Description but should not be read as part of the refereed Statement. "At most $\frac18$ if $\omega_{\mathbb C}=\frac94$": correct.
2. "Proves an exponential lower bound on stabilizer rank only through a proof that $\omega_{\mathbb C}>2$": correct in the sense that a spectral point with $\rho_\phi>0$ certifies $\omega_{\mathbb C}\ge2+2\rho_\phi$. In particular S43103 by this route certifies $\omega_{\mathbb C}\ge2+2c_*=2.13125$.
3. "The quantum functionals with $d(a,b)=\theta_a+\theta_b$ have $\Sigma=2$ and give $\rho_\phi\le0$": correct given the literature value of the distances. The claim about the planar Euclidean points of S41562 (sides divided by half the perimeter, hence $\Sigma=2$) is arithmetically consistent but S41562 was not among the files given to me; not checked.
4. "The point of S43101 is the optimum for the weights $(a,\frac12,\frac12)$ if the claimed spectrum is right": $\sup_\phi\rho_\phi=\frac12\sup_\phi(2a\,t_A+t_B+t_C)-1$, and if the supremum of $k\,t_A+t_B+t_C$ equals $1+k+\frac1{4k}$ at $k=2a$, every point satisfying S43101 attains it. Correct as a conditional remark.
5. "The analogue of clause (i) of S41572": a fair description.

### 6. Verdict

The Statement follows from the definition S41561 and the Statement of S41572.

Verdict: Correct

# 08-referee-s43100

## Referee report on S43100 (Li26: semi-superadditivity of spectral points under a semidirect sum)

Referee: independent agent, 2026-12-02. I did not write the card or the carding note, and I did not read any other referee file.

### 1. What I read

- The card `ledger/cards/S43100-...md`, in full.
- The definition card `ledger/cards/S41561-...md`, in full.
- `attacks/auto-S41810-rectangular-exponent/README.md#01-proof`, Sections 0 and 1.
- B. Li, arXiv:2611.04175v1 (PDF copy), pages 1 to 11. Page 2: notation ($\langle n\rangle=\sum_ix_iy_iz_i$, $\langle E,H,L\rangle=\sum x_{ij}y_{jk}z_{ki}$, $\le$ restriction, $\trianglelefteq$ degeneration) and Section 1.1 (semidirect sum). Page 5: asymptotic restriction and Theorem 2.1. Page 6: Lemma 2.3 (statement). Page 7: proof of Lemma 2.3. Page 8: proof of Theorem 2.1, Lemma 2.6 with proof. Page 9: Theorem 2.7 with proof, the definition of spectral points. Page 10: Theorem 2.8 and the sentence "The proof is almost identical ... We omit the details." Pages 3, 4, 11 were read but are not used.

The PDF was treated as a mathematical text. It contains nothing addressed to a reader other than mathematics.

### 2. Translation check: card Statement versus Theorem 2.8 of the paper

**Which mode is shared, which exponent.** In the paper $\langle E,H,L\rangle=\sum_{i\le E,\,j\le H,\,k\le L}x_{ij}y_{jk}z_{ki}$. Hence
- $\langle1,H,1\rangle=\sum_jx_jy_jz$ is a rank-$H$ EPR tensor between modes 1 and 2, so $2^{\theta_2}=\phi(\langle1,2,1\rangle)$ and $\theta_2$ is the spectral distance between modes 1 and 2;
- $\langle E,1,1\rangle=\sum_ix_iyz_i$ lies between modes 1 and 3, so $\theta_1=d(1,3)$;
- $\langle1,1,L\rangle=\sum_kxy_kz_k$ lies between modes 2 and 3, so $\theta_3=d(2,3)$.

Theorem 2.8 has $\boxplus_{\kappa+1}$ (index modulo 3) with exponent $1/\theta_\kappa$:
- $\kappa=2$: mode 3 shared, $\theta_2=d(1,2)$;
- $\kappa=1$: mode 2 shared, $\theta_1=d(1,3)$;
- $\kappa=3$: mode 1 shared, $\theta_3=d(2,3)$.

In all three cases $\theta_\kappa$ is the distance between the two modes that are **not** shared. The card shares $A$ and uses $t=d_\phi(B,C)$. The translation is correct. (A wrong choice is refuted by Section 6, example E7.)

**Semidirect sum.** Paper, Section 1.1: $T_1\in U_1\otimes V_1\otimes W$, $T_2\in U_2\otimes V_2\otimes W$, and $T_1\boxplus_3T_2$ is $T_1+T_2$ in $(U_1\oplus U_2)\otimes(V_1\oplus V_2)\otimes W$, with external direct sums. The card's "$U+V$ in $V_A\otimes(V_B\oplus W_B)\otimes(V_C\oplus W_C)$" is the same object with $A$ in the role of $W$.

**Spectral point.** Paper, page 9: a functional from tensors to nonnegative reals that is monotone under restriction, has $\phi(\langle1\rangle)=1$, and is additive under $\oplus$ and multiplicative under $\otimes$. S41561 on the party set $\{A,B,C\}$ asks the same four properties and in addition $\phi(0)=0$. The extra axiom is a consequence of the others: the zero tensors of any two formats are restrictions of each other, and $0\oplus0$ is a zero tensor, so $\phi(0)=2\phi(0)$. The two notions coincide.

**Field.** The paper works over an unspecified field $\mathbb F$; S41561 fixes $\mathbb C$. The card is the case $\mathbb F=\mathbb C$. My proof in Section 4 uses that $\mathbb C$ is infinite (interpolation, and $p$ distinct scalars).

**Hypothesis.** The paper asks $\theta_\kappa>0$; the card asks $t>0$. Same.

Conclusion of this section: the Statement is a faithful translation of Theorem 2.8.

### 3. Check of the paper's proofs

In this section the shared mode is the third one, as in the paper.

#### 3.1 Lemma 2.3

Claim: for $T_i\in U_i\otimes V_i\otimes W$ ($i\le q$, not necessarily isomorphic) and $p\ge2q$, $\langle\mathbb F[t]/(t^p)\rangle\otimes\boxplus_iT_i\trianglerighteq\langle1,q,1\rangle\otimes\bigoplus_iT_i$, where $\langle\mathbb F[t]/(t^p)\rangle=\sum_{j,k\ge0,\ j+k<p}x_jy_kz_{j+k}$.

Recomputation.

1. Blocks. Mode 1 of the left side is $\mathbb F^p\otimes\bigoplus_iU_i=\bigoplus_{i,j}U_i^{(j)}$ with $U_i^{(j)}=x_j\otimes U_i$; mode 2 is $\bigoplus_{i,k}V_i^{(k)}$; mode 3 is $\mathbb F^p\otimes W=\bigoplus_\ell W^{(\ell)}$. The left side is $\sum_i\sum_{j+k<p}T_i^{(jk)}$ with $T_i^{(jk)}=(x_jy_kz_{j+k})\otimes T_i\in U_i^{(j)}\otimes V_i^{(k)}\otimes W^{(j+k)}$. Correct.

2. Weights. Scale $U_i^{(j)}$ by $\lambda^{c_i^2-2jc_i}$, $V_i^{(k)}$ by $\lambda^{-2kc_i}$, $W^{(\ell)}$ by $\lambda^{\ell^2}$. On the block $T_i^{(jk)}$, where $\ell=j+k$, the total exponent is
$$c_i^2-2jc_i-2kc_i+(j+k)^2=(j+k-c_i)^2.$$
Correct. The weight on $W^{(\ell)}$ does not depend on $i$, as it must because $W$ is common to all $i$; the weights on modes 1 and 2 may depend on $i$ because the $U_i$ (and the $V_i$) are distinct summands. For $\lambda\ne0$ the three scalings are invertible diagonal maps (negative exponents are harmless), so $\sum_{i,j,k}\lambda^{(j+k-c_i)^2}T_i^{(jk)}$ is isomorphic to the left side for every $\lambda\ne0$.

3. Survivors. The exponents $(j+k-c_i)^2$ are nonnegative integers, zero exactly when $j+k=c_i$. So the scaled tensor is $\sum_iT_i^\star+\lambda(\text{polynomial in }\lambda)$ with $T_i^\star=\sum_{j+k=c_i}T_i^{(jk)}$: a degeneration.

4. Count. $c_i=i+q-1\in\{q,\dots,2q-1\}$, pairwise distinct, and $c_i\le2q-1<p$. The pairs $(j,c_i-j)$, $0\le j\le c_i$, all satisfy $j,k\ge0$ and $j+k=c_i<p$, so all $c_i+1$ blocks are present. Then
$$T_i^\star=\Big(\sum_{j=0}^{c_i}x_jy_{c_i-j}\Big)z_{c_i}\otimes T_i\cong\langle1,c_i+1,1\rangle\otimes T_i=\langle1,q+i,1\rangle\otimes T_i\ \ge\ \langle1,q,1\rangle\otimes T_i.$$
Correct. The EPR factor sits between modes 1 and 2, the modes that are not shared.

5. Independence. $T_i^\star\in(\mathbb F^p\otimes U_i)\otimes(\mathbb F^p\otimes V_i)\otimes W^{(c_i)}$. For distinct $i$ these blocks are independent in mode 1 and 2 because the $U_i$, $V_i$ are, and in mode 3 because the $c_i$ are distinct. So $\sum_iT_i^\star\cong\bigoplus_iT_i^\star$. Correct.

Sanity check, $q=1$, $p=2$, $c_1=1$: $x_0y_0z_0+x_0y_1z_1+x_1y_0z_1$ gets the weights $\lambda,1,1$ and degenerates to $(x_0y_1+x_1y_0)z_1$, as it should.

Lemma 2.3 is correct as proved.

#### 3.2 Theorem 2.1 (untwisting)

Claim: if every $T_i$ is isomorphic to $T$, by isomorphisms that may act on $W$, then $\boxplus_{i\le q}T_i\gtrsim\langle1,q,1\rangle\otimes T$.

Steps of the paper's proof.

1. $\langle p\rangle\trianglerighteq\langle\mathbb F[t]/(t^p)\rangle$ (footnote 1). Checked: for $f_\epsilon=\prod_{m\le p}(t-\epsilon a_m)$ with distinct $a_m$, the structure tensor of $\mathbb F[t]/(f_\epsilon)$ in the basis $1,t,\dots,t^{p-1}$ is $\sum_{j,k}x_jy_k\,(t^{j+k}\bmod f_\epsilon)$. Division by the monic $f_\epsilon$ has coefficients polynomial in $\epsilon$, and at $\epsilon=0$ gives $t^{j+k}\bmod t^p$, so the tensor is $\langle\mathbb F[t]/(t^p)\rangle+\epsilon(\dots)$. For $\epsilon\ne0$ the algebra is $\mathbb F^p$ by the Chinese remainder theorem, and its structure tensor in the basis of idempotents is $\langle p\rangle$. Needs $p$ distinct elements of $\mathbb F$; fine over $\mathbb C$.

2. With $p=2q$ and Lemma 2.3: $\langle2q\rangle\otimes\boxplus T_i\trianglerighteq\langle1,q,1\rangle\otimes\bigoplus_iT_i\cong\langle1,q,1\rangle\otimes\langle q\rangle\otimes T$. The last isomorphism is where "isomorphic" is used, and it is legitimate even when the isomorphisms $\alpha_i$ act on $W$: in a direct sum the $i$-th summand has its own copy of $W$, and $\alpha_i$ is applied on that copy. Correct.

3. Cancel $\langle q\rangle$ by Lemma 2.6: $\langle2\rangle\otimes\boxplus T_i\gtrsim\langle1,q,1\rangle\otimes T$. See 3.3.

4. Bootstrap. $(\boxplus_{i\le q}T_i)^{\otimes r}=\boxplus_{w\in[q]^r}T_{w_1}\otimes\dots\otimes T_{w_r}$, a semidirect sum of $q^r$ tensors sharing $W^{\otimes r}$, each isomorphic to $T^{\otimes r}$ by $\bigotimes_m$ of the given isomorphisms. Step 3 for this family gives $\langle2\rangle\otimes(\boxplus T_i)^{\otimes r}\gtrsim(\langle1,q,1\rangle\otimes T)^{\otimes r}$, so the overhead for $\boxplus T_i$ is $2^{n/r+o(n)}$ along multiples of $r$, for every $r$. Passing from "for every $r$" to an overhead $2^{o(n)}$ is a diagonal argument over $r$, with padding for $n$ not a multiple of $r$. The paper says only "letting $r\to\infty$". This is standard and true, but it is not written out.

Theorem 2.1 is correct. Its proof in the paper leans on two standard facts stated without proof (see 3.3 and step 4). Section 4 below does not use them.

#### 3.2 Theorem 2.1 (untwisting)

#### 3.3 Lemma 2.6 (cancellation)

Claim: $C\ne0$ and $C\otimes T\trianglerighteq C\otimes S$ imply $T\gtrsim S$.

1. Induction: $C\otimes T^{\otimes n}=(C\otimes T^{\otimes(n-1)})\otimes T\trianglerighteq(C\otimes S^{\otimes(n-1)})\otimes T=(C\otimes T)\otimes S^{\otimes(n-1)}\trianglerighteq C\otimes S^{\otimes n}$. Uses that degeneration is transitive and compatible with $\otimes$. Both are standard and true (for transitivity, substitute $\epsilon=\delta^M$ with $M$ larger than the order of the second degeneration). Correct.

2. $\langle r\rangle\trianglerighteq C\ge\langle1\rangle$ with $r$ the border rank of $C$, hence $\langle r\rangle\otimes T^{\otimes n}\trianglerighteq S^{\otimes n}$ for every $n$. Correct.

3. "This shows that $T$ asymptotically degenerates to $S$, which we know is equivalent to asymptotic restriction." This sentence carries more than it shows. The degeneration in step 2 is obtained by composing $n$ degenerations through the common factor $C$, and the degree in $\epsilon$ of the composite is not controlled: the substitution in step 1 can make it grow exponentially in $n$. So one cannot convert the degeneration at level $n$ into a restriction with overhead $2^{o(n)}$ by interpolation at that level. The correct argument is: fix $n$; if the degeneration $\langle r\rangle\otimes T^{\otimes n}\trianglerighteq S^{\otimes n}$ has error degree $e_n$, its $m$-th power has error degree $me_n$, so $\langle(me_n+1)r^m\rangle\otimes T^{\otimes nm}\ge S^{\otimes nm}$; the overhead per factor tends to $r^{1/n}$ as $m\to\infty$, and then $n\to\infty$ by a diagonal argument (with padding, using $T\ne0$ or $S=0$). This is Strassen's standard closure argument, and the paper's footnote 2 points to the literature for it. The lemma is true; its written proof skips this.

For a spectral point none of this is needed: from $C\otimes T\trianglerighteq C\otimes S$ one gets $\phi(C)\phi(T)\ge\phi(C)\phi(S)$ directly (Fact P6 below) and divides by $\phi(C)\ge1$.

#### 3.4 Theorem 2.7

Claim: $V_\tau(T\boxplus S)^{1/\tau}\ge V_\tau(T)^{1/\tau}+V_\tau(S)^{1/\tau}$. Only its combinatorial skeleton matters for the card.

1. "$(T\boxplus S)^{\otimes n}$ restricts to a semidirect sum of $\binom nk$ isomorphic copies of $T^{\otimes k}\otimes S^{\otimes(n-k)}$." Correct; proved in Section 4, Step 1, including the isomorphisms.

2. Theorem 2.1, $V_\tau(\langle1,C,1\rangle)\ge C^\tau$ and supermultiplicativity give $V_\tau(T\boxplus S)^n\ge\binom nk^\tau V_\tau(T)^kV_\tau(S)^{n-k}$. This uses that $V_\tau$ is monotone under asymptotic restriction and that $V_\tau(X^{\otimes n})=V_\tau(X)^n$, which the paper asserts ("it is not hard to see", "well known"). I did not check these facts about the value; they are not used for the card.

3. Summation: raising to the power $1/\tau$ and summing over $k=0,\dots,n$ gives $(n+1)V_\tau(T\boxplus S)^{n/\tau}\ge(V_\tau(T)^{1/\tau}+V_\tau(S)^{1/\tau})^n$; take $n$-th roots. Correct.

#### 3.5 Theorem 2.8

The paper gives no proof ("almost identical ... We omit the details"). The adaptation is: replace $V_\tau$ by $\phi$, supermultiplicativity by multiplicativity, $V_\tau(\langle1,C,1\rangle)\ge C^\tau$ by $\phi(\langle1,C,1\rangle)=C^{\theta_2}$, and permute the modes so that the EPR factor produced by Lemma 2.3 lies between the two modes that are not shared. The properties of the value that I did not check in 3.4 are replaced by properties of spectral points that are proved in Section 4. The adaptation is written out in full there, and it is complete.

### 4. Full proof of the card's Statement

Everything is over $\mathbb C$, on the party set $\{A,B,C\}$, with $\phi$ a spectral point in the sense of S41561 and $t=d_\phi(B,C)$. The proof is self-contained from the axioms of S41561. It follows the paper but goes through $\phi$ at every step, so it needs neither the cancellation lemma, nor asymptotic restriction, nor the tensor-power bootstrap, nor any isomorphism between the summands.

#### 4.1 Facts about spectral points

**P1 (invariance).** If $g_A,g_B,g_C$ are injective linear maps then $\phi((g_A\otimes g_B\otimes g_C)X)=\phi(X)$: each of the two tensors is a restriction of the other (use left inverses). In particular $\phi$ does not depend on the ambient spaces, is invariant under invertible local maps, and $\phi(\lambda X)=\phi(X)$ for $\lambda\ne0$ (scale at one party).

**P2.** $\phi(X)\ge1$ for $X\ne0$. Some coordinate of $X$ is nonzero; the three coordinate functionals restrict $X$ to a nonzero multiple of the scalar tensor, so $\phi(X)\ge\phi(1)=1$ by P1. With $\phi(0)=0$: $\phi(X)=0$ if and only if $X=0$.

**P3.** $\phi(\langle m\rangle)=m$ for $\langle m\rangle=\sum_{i<m}|iii\rangle$, the direct sum of $m$ scalar tensors. By additivity and $\phi(1)=1$.

**P4 (subadditivity).** For $X,Y$ in the same space, $\phi(X+Y)\le\phi(X)+\phi(Y)$. The map $(v,w)\mapsto v+w$ at each party sends $X\oplus Y$ to $X+Y$.

**P5 (independent supports).** If $X_i\in A_i\otimes B_i\otimes C_i$ and, at each party, the subspaces indexed by $i$ are independent, then $\phi(\sum_iX_i)=\sum_i\phi(X_i)$. At each party the span of the subspaces is their internal direct sum, so $\sum_iX_i$ and $\bigoplus_iX_i$ differ by injective local maps; use P1 and additivity.

**P6 (degeneration).** If $X_0,\dots,X_d$ lie in one space and $X_0+\epsilon X_1+\dots+\epsilon^dX_d\le Y$ for every $\epsilon\ne0$, then $\phi(X_0)\le\phi(Y)$. Proof: $(\sum_e\epsilon^eX_e)^{\otimes N}=\sum_{s=0}^{dN}\epsilon^sR_s$ with $R_0=X_0^{\otimes N}$. Choose distinct nonzero $\epsilon_0,\dots,\epsilon_{dN}$ and scalars $\mu_i$ with $\sum_i\mu_i\epsilon_i^s=\delta_{s0}$ (Vandermonde). Then $X_0^{\otimes N}=\sum_i\mu_i(\sum_e\epsilon_i^eX_e)^{\otimes N}$. Each summand is zero or a nonzero multiple of a restriction of $Y^{\otimes N}$, so by P4, P1 and multiplicativity $\phi(X_0)^N\le(dN+1)\phi(Y)^N$. Take $N$-th roots and $N\to\infty$.

**P7.** $t\ge0$ and $\phi(E^{(m)}_{BC})=m^t$ for $E^{(m)}_{BC}=\sum_{i<m}|i\rangle_B|i\rangle_C$ (one-dimensional at $A$). $t\ge0$ by P2. $E^{(m)}\otimes E^{(m')}\cong E^{(mm')}$ and $E^{(m)}\le E^{(m')}$ for $m\le m'$. With $2^s\le m^N<2^{s+1}$: $2^{st}=\phi(E_{BC}^{\otimes s})\le\phi(E^{(m)}_{BC})^N\le2^{(s+1)t}$; take $N$-th roots, $N\to\infty$.

#### 4.2 The truncated polynomial tensor

For $p\ge1$ put $P_p=\sum_{j,k\ge0,\ j+k<p}|j+k\rangle_A|j\rangle_B|k\rangle_C\in\mathbb C^p\otimes\mathbb C^p\otimes\mathbb C^p$.

**Lemma A.** For every tensor $X$: $\phi(P_p\otimes X)\le p\,\phi(X)$.

Proof. Let $f_\epsilon(s)=\prod_{m=1}^p(s-\epsilon m)$ and $\mathcal A_\epsilon=\mathbb C[s]/(f_\epsilon)$ with basis $1,s,\dots,s^{p-1}$. Let $\rho_{u,\ell}(\epsilon)$ be the coefficient of $s^\ell$ in $s^u\bmod f_\epsilon$. Since $f_\epsilon$ is monic with coefficients in $\mathbb C[\epsilon]$, each $\rho_{u,\ell}$ is a polynomial in $\epsilon$; $\rho_{u,\ell}=\delta_{u\ell}$ for $u<p$; and $\rho_{u,\ell}(0)=0$ for $u\ge p$ because $f_0=s^p$. So
$$S_\epsilon:=\sum_{j,k<p}\sum_{\ell<p}\rho_{j+k,\ell}(\epsilon)\,|\ell\rangle_A|j\rangle_B|k\rangle_C=P_p+\epsilon Q_1+\dots+\epsilon^dQ_d$$
for fixed tensors $Q_e$. For $\epsilon\ne0$ the roots of $f_\epsilon$ are distinct, so $\mathcal A_\epsilon$ has a basis of orthogonal idempotents $\pi_1,\dots,\pi_p$. $S_\epsilon$ is the multiplication tensor of $\mathcal A_\epsilon$ (dual basis at $B$ and $C$, basis at $A$); in the basis $\pi_m$ the same tensor is $\sum_m|m\rangle|m\rangle|m\rangle$. So $S_\epsilon\cong\langle p\rangle$ for $\epsilon\ne0$, and $S_\epsilon\otimes X=P_p\otimes X+\sum_e\epsilon^e\,Q_e\otimes X\le\langle p\rangle\otimes X$. By P6, multiplicativity and P3, $\phi(P_p\otimes X)\le p\,\phi(X)$. $\square$

#### 4.3 Untwisting for a spectral point

**Lemma U.** Let $q\ge1$, let $B_1,\dots,B_q$ and $C_1,\dots,C_q$ be spaces, $T_i\in V_A\otimes B_i\otimes C_i$, and $X=\sum_iT_i\in V_A\otimes(\bigoplus_iB_i)\otimes(\bigoplus_iC_i)$. Then
$$2q\,\phi(X)\ \ge\ \sum_{i=1}^q(q+i)^t\,\phi(T_i)\ \ge\ q^t\sum_{i=1}^q\phi(T_i).$$

Proof. Put $p=2q$ and $c_i=i+q-1$. Then
$$P_p\otimes X=\sum_{i=1}^q\ \sum_{j,k\ge0,\ j+k<p}T_i^{(jk)},\qquad T_i^{(jk)}=\big(|j+k\rangle_A|j\rangle_B|k\rangle_C\big)\otimes T_i,$$
and $T_i^{(jk)}$ lies in $(|j+k\rangle\otimes V_A)\otimes(|j\rangle\otimes B_i)\otimes(|k\rangle\otimes C_i)$. The party spaces of $P_p\otimes X$ are $\bigoplus_{\ell<p}|\ell\rangle\otimes V_A$, $\bigoplus_{i,j}|j\rangle\otimes B_i$ and $\bigoplus_{i,k}|k\rangle\otimes C_i$. For $\lambda\ne0$ let $g^\lambda_A$ multiply $|\ell\rangle\otimes V_A$ by $\lambda^{\ell^2}$, let $g^\lambda_B$ multiply $|j\rangle\otimes B_i$ by $\lambda^{c_i^2-2jc_i}$, and let $g^\lambda_C$ multiply $|k\rangle\otimes C_i$ by $\lambda^{-2kc_i}$. These are invertible, and
$$(g^\lambda_A\otimes g^\lambda_B\otimes g^\lambda_C)(P_p\otimes X)=\sum_{i,j,k}\lambda^{(j+k)^2+c_i^2-2jc_i-2kc_i}\,T_i^{(jk)}=\sum_{i,j,k}\lambda^{(j+k-c_i)^2}\,T_i^{(jk)}.$$
The exponents are nonnegative integers, so the right side is $X^\star+\lambda X_1+\dots+\lambda^dX_d$ with fixed tensors $X_e$ and
$$X^\star=\sum_iT_i^\star,\qquad T_i^\star=\sum_{j+k=c_i}T_i^{(jk)}=\Big(|c_i\rangle_A\otimes\sum_{j=0}^{c_i}|j\rangle_B|c_i-j\rangle_C\Big)\otimes T_i.$$
All $c_i+1$ terms are present because $c_i\le2q-1<p$. By P6, $\phi(X^\star)\le\phi(P_p\otimes X)$.

The first factor of $T_i^\star$ is $E^{(c_i+1)}_{BC}$ after relabelling the basis at $C$, so by P1, multiplicativity and P7, $\phi(T_i^\star)=(c_i+1)^t\phi(T_i)=(q+i)^t\phi(T_i)$.

$T_i^\star$ lies in $(|c_i\rangle\otimes V_A)\otimes(\mathbb C^p\otimes B_i)\otimes(\mathbb C^p\otimes C_i)$. For distinct $i$ these are independent at $A$ because the $c_i$ are distinct, and at $B$ and $C$ because the $B_i$ and the $C_i$ are. By P5, $\phi(X^\star)=\sum_i(q+i)^t\phi(T_i)$.

With Lemma A: $2q\,\phi(X)\ge\phi(P_{2q}\otimes X)\ge\phi(X^\star)=\sum_i(q+i)^t\phi(T_i)$, and $(q+i)^t\ge q^t$ since $t\ge0$. $\square$

Remarks. (i) No isomorphism between the $T_i$ is used, only the numbers $\phi(T_i)$. (ii) If all $\phi(T_i)$ equal $\phi(T)$, Lemma U gives $\phi(X)\ge\frac12q^t\phi(T)$; applied to $X^{\otimes r}$, which is a sum of the same kind with $q^r$ summands $T_{w_1}\otimes\dots\otimes T_{w_r}$ of value $\phi(T)^r$, it gives $\phi(X)\ge2^{-1/r}q^t\phi(T)$ for all $r$, hence $\phi(X)\ge q^t\phi(T)$. This is the content of Theorem 2.1 for a spectral point. The factor $\frac12$ is harmless below, so (ii) is not used.

#### 4.4 Proof of the Statement

Let $U\in V_A\otimes V_B\otimes V_C$, $V\in V_A\otimes W_B\otimes W_C$, and $Z=U+V\in V_A\otimes(V_B\oplus W_B)\otimes(V_C\oplus W_C)$, with $t>0$.

**Step 1 (words).** Write $Y^U_B=V_B$, $Y^V_B=W_B$, $Y^U_C=V_C$, $Y^V_C=W_C$. For a word $w\in\{U,V\}^n$ put $B_w=\bigotimes_{m\le n}Y^{w_m}_B$ and $C_w=\bigotimes_mY^{w_m}_C$. Then $(V_B\oplus W_B)^{\otimes n}=\bigoplus_wB_w$ and $(V_C\oplus W_C)^{\otimes n}=\bigoplus_wC_w$. Expanding multilinearly,
$$Z^{\otimes n}=\sum_{w\in\{U,V\}^n}T_w,\qquad T_w=w_1\otimes\dots\otimes w_n\in V_A^{\otimes n}\otimes B_w\otimes C_w,$$
the tensor product being taken party by party. Every $T_w$ uses the same space $V_A^{\otimes n}$ at $A$.

**Step 2 (restriction to one weight).** Fix $0\le k\le n$ and let $\Omega_k$ be the set of words with exactly $k$ letters $U$, so $|\Omega_k|=\binom nk$. Let $\pi_k$ be the projection of $\bigoplus_wB_w$ onto $\bigoplus_{w\in\Omega_k}B_w$. Then $(1\otimes\pi_k\otimes1)Z^{\otimes n}=\sum_{w\in\Omega_k}T_w=:X_k$, so $X_k\le Z^{\otimes n}$. After discarding the unused blocks at $C$ (P1), $X_k$ is a sum as in Lemma U with $q=\binom nk$, summands $T_w$, and spaces $B_w$, $C_w$ ($w\in\Omega_k$).

**Step 3 (the summands).** By multiplicativity, $\phi(T_w)=\prod_m\phi(w_m)=\phi(U)^k\phi(V)^{n-k}$ for $w\in\Omega_k$.

**Step 4.** By multiplicativity, monotonicity and Lemma U,
$$\phi(Z)^n=\phi(Z^{\otimes n})\ge\phi(X_k)\ge\frac1{2\binom nk}\binom nk^t\binom nk\,\phi(U)^k\phi(V)^{n-k}=\frac12\binom nk^t\phi(U)^k\phi(V)^{n-k}.$$

**Step 5 (sum and limit).** Since $t>0$, $x\mapsto x^{1/t}$ is increasing on $[0,\infty)$. Raise Step 4 to the power $1/t$ (with $0^0=1$; the cases $k=0$ and $k=n$ are then the true inequalities $\phi(Z)^n\ge\frac12\phi(V)^n$ and $\phi(Z)^n\ge\frac12\phi(U)^n$) and sum over $k=0,\dots,n$:
$$(n+1)\,\phi(Z)^{n/t}\ \ge\ 2^{-1/t}\sum_{k=0}^n\binom nk\phi(U)^{k/t}\phi(V)^{(n-k)/t}=2^{-1/t}\big(\phi(U)^{1/t}+\phi(V)^{1/t}\big)^n.$$
Taking $n$-th roots, $(n+1)^{1/n}\phi(Z)^{1/t}\ge2^{-1/(tn)}\big(\phi(U)^{1/t}+\phi(V)^{1/t}\big)$, and $n\to\infty$ gives
$$\phi(U+V)^{1/t}\ \ge\ \phi(U)^{1/t}+\phi(V)^{1/t}.\qquad\square$$

#### 4.5 The isomorphisms asked for by Theorem 2.1

They are not needed above, but they exist. For $w\in\Omega_k$ let $\sigma_w\in S_n$ move the positions of the letters $U$ to $1,\dots,k$, preserving order. The permutation of tensor factors by $\sigma_w$ is an invertible map $V_A^{\otimes n}\to V_A^{\otimes n}$, an isomorphism $B_w\to V_B^{\otimes k}\otimes W_B^{\otimes(n-k)}$ and an isomorphism $C_w\to V_C^{\otimes k}\otimes W_C^{\otimes(n-k)}$, and the three together send $T_w$ to $U^{\otimes k}\otimes V^{\otimes(n-k)}$. At the shared party $A$ the map depends on $w$ and is not the identity; this is exactly the situation that Theorem 2.1 allows ("the isomorphisms are allowed to act nontrivially on the shared third space"). So the paper's route (Theorem 2.1 applied to $X_k$, then monotonicity of $\phi$ under asymptotic restriction: $\langle f_n\rangle\otimes X^{\otimes n}\ge Y^{\otimes n}$ with $f_n=2^{o(n)}$ gives $f_n\phi(X)^n\ge\phi(Y)^n$, hence $\phi(X)\ge\phi(Y)$) is also valid, and gives Step 4 without the factor $\frac12$.

### 5. Edge cases

**$U=0$ or $V=0$.** If $U=0$ then $U+V$ is $V$ in a larger ambient space, $\phi(U+V)=\phi(V)$ by P1, $\phi(U)=0$, and the Statement is an equality. If both vanish it reads $0\ge0$. The proof of Section 4 covers these cases (Step 5, convention $0^0=1$, justified there).

**$\phi(U)=0$.** By P2 this happens only for $U=0$. There is no nonzero tensor on which a spectral point vanishes, so no separate case arises.

**The hypothesis $t>0$.** It is needed only for the exponent $1/t$ to make sense. Spectral points with $t=0$ exist: the flattening rank $\mathrm{rk}_A$ (Section 6) has $\mathrm{rk}_A(E_{BC})=1$. The statement that survives at $t=0$ is $\phi(U+V)\ge\max(\phi(U),\phi(V))$, which holds because $U$ and $V$ are restrictions of $U+V$ (project at $B$). Always $t\le1$, since $E_{BC}$ is a sum of two product vectors (P4, P2). Hence $(x^{1/t}+y^{1/t})^t\le x+y$ and the Statement never contradicts the upper bound $\phi(U+V)\le\phi(U\oplus V)=\phi(U)+\phi(V)$.

**Must $V_B,W_B$ be distinct spaces?** No. S41561 and the paper use external direct sums, so $W_B=V_B$ and $W_C=V_C$ are allowed, the space being taken twice. The proof never uses anything but the decomposition of the ambient space into the two summands. Equivalently, by P1, $V_B$ and $W_B$ may be independent subspaces of one space, and likewise at $C$.

What is **not** allowed, and the card does not claim:
- a plain sum in one space $V_A\otimes V_B\otimes V_C$. Counterexample to that reading: $U=V$ a product vector, $\phi(U+V)=\phi(2U)=1<2^t$;
- a sum that is direct at $B$ only, with $A$ and $C$ shared. Counterexample: $U=a\otimes b_0\otimes c$, $V=a\otimes b_1\otimes c$, whose sum is a product vector.

The card's wording, "their sum in $V_A\otimes(V_B\oplus W_B)\otimes(V_C\oplus W_C)$", excludes both.

**Zero-dimensional or one-dimensional factors.** Nothing changes; Lemma U holds for $q=1$ trivially.

### 6. Examples

The flattening ranks $\mathrm{rk}_A,\mathrm{rk}_B,\mathrm{rk}_C$ (rank of the tensor as a linear map out of the dual of the product of the other two spaces) are spectral points: they are monotone under restriction, equal $1$ on the scalar tensor, add under $\oplus$ and multiply under $\otimes$. Their distances: for $\mathrm{rk}_B$ and $\mathrm{rk}_C$, $d(B,C)=1$; for $\mathrm{rk}_A$, $d(B,C)=0$ and $d(A,B)=d(A,C)=1$.

**E1 ($\phi=\mathrm{rk}_B$ or $\mathrm{rk}_C$, any $U,V$).** Here $t=1$ and the Statement is $\mathrm{rk}_B(U+V)\ge\mathrm{rk}_B(U)+\mathrm{rk}_B(V)$. The $B$-flattening of $U+V$ maps $V_A^*\otimes V_C^*$ into $V_B$ and $V_A^*\otimes W_C^*$ into $W_B$; it is block diagonal, so its rank is the sum. The Statement holds with equality, for all $U,V$.

**E2 ($U=V=$ product vector, any $\phi$).** $U+V=a\otimes(b_0c_0+b_1c_1)\cong E_{BC}$, $\phi=2^t$, and the right side is $(1+1)^t$. Equality. This is the card's example.

**E3 ($V$ a copy of $U$, any $\phi$).** $U+V\cong U\otimes E_{BC}$, so $\phi(U+V)=2^t\phi(U)=(2\phi(U)^{1/t})^t$. Equality. Covers $U=V=G$ (then $U+V\cong G\otimes E_{BC}$, value $2^{1+t}$), $U=V=E_{AB}$ (value $2^{t+d(A,B)}$), $U=V=E_{AC}$, $U=V=E_{BC}$ (then $U+V\cong E^{(4)}_{BC}$, value $4^t$).

**E4 ($U=a\otimes E^{(m)}_{BC}$, $V=a\otimes E^{(m')}_{BC}$, any $\phi$).** $U+V\cong E^{(m+m')}_{BC}$ and by P7 $(m+m')^t=\big((m^t)^{1/t}+(m'^t)^{1/t}\big)^t$. Equality, with $\phi(U)\ne\phi(V)$ when $m\ne m'$.

**E5 ($U=a_0b_0c_0$, $V=a_1b_1c_1$, any $\phi$).** $U+V=G$, $\phi(G)=2$, right side $2^t\le2$. The Statement holds, strictly whenever $t<1$. So it is not tight in general: it ignores what the shared party may contribute.

**E6 ($U=(a_0b_0+a_1b_1)c_0$, $V=(a_0c_1+a_1c_2)b_2$).** This is $E_{AB}$ plus $E_{AC}$ with $A$ shared, the tensor $W$ of the carding note. $U+V=a_0(b_0c_0+b_2c_1)+a_1(b_1c_0+b_2c_2)$. Directly: the $B$-flattening sends $b_0,b_1,b_2$ to $a_0c_0$, $a_1c_0$, $a_0c_1+a_1c_2$, rank $3=2+1$; the $C$-flattening sends $c_0,c_1,c_2$ to $a_0b_0+a_1b_1$, $a_0b_2$, $a_1b_2$, rank $3=1+2$. Equality in both. $\mathrm{rk}_A=2=\max(2,2)$, consistent with the $t=0$ remark.

**E7 (the exponent cannot be another distance).** Take $\phi=\mathrm{rk}_A$, for which $d(A,B)=d(A,C)=1$, and $U=V$ a product vector. Then $\phi(U+V)=1<2=\phi(U)+\phi(V)$. So the inequality with exponent $1/d(A,B)$ or $1/d(A,C)$ is false when $A$ is shared. Only $d(B,C)$ is possible, in agreement with Section 2.

**Remark (entropy picture; from memory of the literature, not rechecked, not used for the verdict).** For Strassen's support functionals, $\log_2\zeta^\theta(X)$ is a maximum of $\theta_AH(P_A)+\theta_BH(P_B)+\theta_CH(P_C)$ over probability distributions $P$ on the support of $X$, and $d(B,C)=\theta_B+\theta_C=:s$. A distribution on the support of $U+V$ is a mixture $xP_U+(1-x)P_V$; the marginals at $B$ and $C$ have disjoint supports, so $H_B=h(x)+xH_B(P_U)+(1-x)H_B(P_V)$, the same at $C$, and $H_A\ge xH_A(P_U)+(1-x)H_A(P_V)$ by concavity. Maximising $s\,h(x)+xu+(1-x)v$ over $x$ gives $s\log_2(2^{u/s}+2^{v/s})$, which is the Statement with $t=s$. For E6 with $P$ symmetric the value is $2^{\theta_A}(2^{\theta_B/s}+2^{\theta_C/s})^s$, equal to the right side of the Statement. So the exponent $1/t$ is the one produced by the entropy of the choice between the two summands, visible at the two parties that are not shared.

### 7. Remarks on Description and Evidence (separate from the verdict)

Description, sentence by sentence:
- "a direct sum at $B$ and $C$, with the space at $A$ shared": correct.
- "sharing $A$ can only lower the value": correct, $U+V\le U\oplus V$ (add the two copies of $V_A$).
- "The exponent is the price of an EPR pair between the two parties that are not shared": correct (Section 2, E7).
- "Example: $U=V=$ a product vector gives $E_{BC}$ with $\phi=2^t$, so the inequality is sharp": correct (E2). "Sharp" should be read as "attained in this example"; E5 shows it is strict for other pairs.
- The paper's formula and the reading of $\theta_\kappa$: correct (Section 2).
- "a semidirect sum of $q$ isomorphic copies of $T$ asymptotically restricts to $E^{(q)}_{BC}\otimes T$": correct statement of Theorem 2.1 with $A$ shared.
- "an exposition of the technique behind the upper bound $\omega\le9/4$ of the OpenAI preprints": this is what the paper's abstract says. I did not check anything about that bound.
- "this theorem is ordinary tensor mathematics and does not depend on those preprints": confirmed. Section 4 proves the Statement from the axioms of S41561 alone.

Evidence:
- It describes accurately what the carding note contains: a source check and a three-line sketch of the adaptation, not a proof.
- "no gap was found" in Lemma 2.3, Theorem 2.1, Theorem 2.7: for Lemma 2.3 I agree without reservation. The proof of Theorem 2.1 passes through Lemma 2.6 and a limit in $r$, where the paper is terse (3.2 step 4, 3.3 step 3). These are standard and true, so "no gap" is defensible, but the note did not list Lemma 2.6 among the things it read.
- F4 of the note is stated for a first-order family $U+\epsilon U'$. The degenerations behind this card (Lemma 2.3, the border rank of the truncated polynomial algebra) are polynomial in the parameter of higher degree. The version needed is P6; the proof is the same with $dN+1$ interpolation points.

Ledger bookkeeping, for the coordinator:
- The `proofs` field points to the note (a sketch) and to a theorem whose proof the source omits. Before this report, no file in the repository contained a complete proof of the Statement. Section 4 here is one. Since I am the referee and not the prover, whether Section 4 may serve as the proof pointer, or should be copied into the note by the prover, is the coordinator's decision.
- The Statement uses $V$ for a tensor and $V_A,V_B,V_C$ for spaces. Unambiguous, but easy to misread.
- Lemma U (Section 4.3) is slightly more than the card: it needs no isomorphism between the summands, and it gives the constant-free bound $\phi(\sum_iT_i)\ge q^t\phi(T)$ whenever all $\phi(T_i)=\phi(T)$. A card for it would be a natural companion (not proposed here; no ids were assigned to me).

### 8. Problems found

None that affects the Statement. In order of importance:

1. The source gives no proof of Theorem 2.8. The adaptation is routine and is written out in Section 4.
2. Lemma 2.6 of the paper, last sentence: the passage from "$\langle r\rangle\otimes T^{\otimes n}\trianglerighteq S^{\otimes n}$ for all $n$" to asymptotic restriction is asserted. It is true by Strassen's standard argument (3.3). Not used in Section 4.
3. Theorem 2.1 of the paper, "letting $r\to\infty$": a diagonal argument that is not written. True. Not used in Section 4.
4. Theorem 2.7 of the paper uses properties of the value $V_\tau$ (monotone under asymptotic restriction, $V_\tau(X^{\otimes n})=V_\tau(X)^n$) that I did not check. Irrelevant to the card.
5. The note's F4 is weaker than what the import needs (Section 7).
6. The card's proof pointer is a sketch (Section 7).

Checked and found correct: the translation of modes and exponent; the weights $(j+k-c_i)^2$ and their factorisation over the three modes; the survival of exactly the blocks $j+k=c_i$ and their number $c_i+1\ge q+1$; the independence of the surviving blocks at the shared mode; the border rank degeneration of the truncated polynomial tensor; the decomposition of $(U+V)^{\otimes n}$ by words and the isomorphisms between words of equal weight; the value $m^t$ of a rank-$m$ EPR tensor between $B$ and $C$; the summation over $k$ and the limit; the edge cases; the examples E1 to E7 (equality in E1, E2, E3, E4, E6; strict inequality in E5; E7 rules out the other two distances as exponent).

### 9. Verdict

The Statement of S43100 is a correct translation of Theorem 2.8 of arXiv:2611.04175v1 and is proved in full in Section 4 of this report.

Verdict: Correct
