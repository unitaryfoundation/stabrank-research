# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s47140

Verdict: Correct with minor remarks

## Referee report on S47140

Card: `ledger/cards/S47140-spans-of-0-plus-words-capture-is-a-Boolean-lattice-projection-and-tree-families-satisfy-SA-T-with-constant-g2.md`.
Proof: `attacks/auto-S41673-subcube-spans/README.md`, section 06, Steps 1 to 7.
Referee: independent agent, 2026-12-08. Every check below was done by hand, without running code.

### 1. One-qubit data and the identity for $\bar z$

- $\langle0|0\rangle=\langle{+}|{+}\rangle=1$ and $\langle0|{+}\rangle=2^{-1/2}$. A qubit contributes $2^{-1/2}$ to $G_{ij}$ exactly when it lies in $F_i\triangle F_j$, so $G_{ij}=2^{-|F_i\triangle F_j|/2}$. Since $|F_i\triangle F_j|=f_i+f_j-2|F_i\cap F_j|$, this is $2^{-(f_i+f_j)/2}2^{|F_i\cap F_j|}$, and $M_{ij}=2^{|F_i\cap F_j|}$ counts the subsets of $F_i\cap F_j$. So $G=DMD$ with $D=\mathrm{diag}(2^{-f_i/2})$. Checked.
- $\langle0|T\rangle=2^{-1/2}$ and $\langle{+}|T\rangle=(1+\omega)/2$. So $t_i=2^{-f_i/2}c^{\,n-f_i}$ with $c=(1+\omega)/2$, and $(D^{-1}t)_i=c^n(1/c)^{f_i}$.
- $|1+\omega|^2=2+\sqrt2$, so $2/(1+\omega)=2(1+\bar\omega)/(2+\sqrt2)=(2-\sqrt2)(1+\bar\omega)$. Its real part is $(2-\sqrt2)(1+1/\sqrt2)=1$, and its imaginary part is $-(2-\sqrt2)/\sqrt2=-(\sqrt2-1)=-\tau$. So $2/(1+\omega)=1-i\tau=\bar z$. Checked.
- $|c|^2=(2+\sqrt2)/4=(1+\cos\frac\pi4)/2=\cos^2\frac\pi8=F$. Checked.
- $|z|^2=1+\tau^2=4-2\sqrt2=2\theta$, and $F\theta=\frac{(2+\sqrt2)(2-\sqrt2)}4=\frac12$. Both are used below.

### 2. Capture as $t^*G^{-1}t$, and the passage to $\|P_V\ell\|^2$ (item 1)

- Convention. Let $\Psi$ have columns $\psi_{F_i}$. Then $G=\Psi^*\Psi$, so $G_{ij}=\langle\psi_{F_i},\psi_{F_j}\rangle$ (antilinear in the first slot), and $P_W=\Psi G^{-1}\Psi^*$ once $G$ is invertible. With $b=\Psi^*T^{\otimes n}$, $b_i=\langle\psi_{F_i},T^{\otimes n}\rangle=t_i$, we get $\|P_WT^{\otimes n}\|^2=b^*G^{-1}b=t^*G^{-1}t$. The proof uses exactly this $t$. Checked.
- $G^{-1}=D^{-1}M^{-1}D^{-1}$ with $D$ real, so $t^*G^{-1}t=(D^{-1}t)^*M^{-1}(D^{-1}t)=|c|^{2n}\,w^*M^{-1}w$ with $w_i=\bar z^{f_i}=\bar y_i$.
- Conjugation. $w^*M^{-1}w=y^{\mathsf T}M^{-1}\bar y=\overline{y^*M^{-1}y}$ because $M^{-1}$ is real, and $y^*M^{-1}y$ is real because $M^{-1}$ is Hermitian. So the two agree. Checked.
- $(A\ell)_i=\sum_{S\subseteq F_i}(i\tau)^{|S|}=\sum_{s}\binom{f_i}{s}(i\tau)^s=(1+i\tau)^{f_i}=y_i$ (binomial theorem). Checked.
- $A$ is real, so $y^*=\ell^*A^{\mathsf T}$ and $y^*M^{-1}y=\ell^*P\ell$ with $P=A^{\mathsf T}(AA^{\mathsf T})^{-1}A$. $P$ is real symmetric and idempotent, hence a Hermitian projector on $\mathbb C^{2^{[n]}}$. Its range is the complex span of the rows of $A$, which is $V$. So $\ell^*P\ell=\|P_V\ell\|^2$. Checked.
- Min-norm form. Every solution of $Ax=y$ is $P\ell+u$ with $u\in\ker A=V^\perp$ (since $AP\ell=A\ell=y$), so $\|x\|^2=\|P\ell\|^2+\|u\|^2$. The minimum is $\|P_V\ell\|^2$, attained at $x=P_V\ell$. The constraint $\sum_{S\subseteq F_i}x_S=z^{f_i}$ is $Ax=y$. Checked.
- $\dim W=R$: $G=DMD$ with $D$ invertible and $M$ positive definite (section 3 below), so $G$ is positive definite and the $\psi_{F_i}$ are independent. Checked.

### 3. Independence (Step 1)

- Index the family so that $F_j\subsetneq F_i$ implies $j<i$. In the $R\times R$ submatrix of $A$ on the columns $S=F_1,\dots,F_R$, the entry $(i,j)$ is $1[F_j\subseteq F_i]$. For $j\ne i$ it is nonzero only if $F_j\subsetneq F_i$ (the sets are distinct), so only if $j<i$. The diagonal is $1$. So the submatrix is unitriangular, $A$ has rank $R$, $M=AA^{\mathsf T}$ is positive definite, and $\dim V=R$. Checked.
- This reindexing is only for the rank argument. Rank does not depend on the order, so it does not interfere with the different order used in Step 5.

### 4. Fourier bound and down-sets (Step 4, item 2)

- Feasibility. For $x=\ell\cdot1_{\downarrow\mathcal F}$: every $S\subseteq F_i$ lies in $\downarrow\mathcal F$, so $(Ax)_i=\sum_{S\subseteq F_i}\ell(S)=y_i$. By the min-norm form, $\|P_V\ell\|^2\le\|x\|^2=\sum_{S\in\downarrow\mathcal F}|i\tau|^{2|S|}=\sum_{S\in\downarrow\mathcal F}\kappa^{|S|}$. Checked.
- Equality. If $\mathcal F$ is down-closed, then $I_i\subseteq\mathcal F$ for each $i$. So $V$ lies inside the $R$-dimensional space $\mathbb C^{\mathcal F}$ of functions supported on $\mathcal F$, and $\dim V=R$ forces $V=\mathbb C^{\mathcal F}$. The projection onto $\mathbb C^{\mathcal F}$ is restriction, so $P_V\ell=\ell\cdot1_{\mathcal F}=x$, and equality holds. Checked.

### 5. Tree families (Step 5, item 3)

- Claim $I_k\cap U_{k-1}=I_{j(k)}$. "$\supseteq$": $I_{j(k)}\subseteq I_k$ because $F_{j(k)}\subseteq F_k$, and $I_{j(k)}\subseteq U_{k-1}$ because $j(k)\le k-1$. "$\subseteq$": if $S\in I_k\cap I_i$ with $i<k$, then $S\subseteq F_k\cap F_i\subseteq F_{j(k)}$. Checked.
- So $1_{I_k}=1_{I_k\cap U_{k-1}}+1_{I_k\setminus U_{k-1}}=1_{I_{j(k)}}+1_{D_k}$. By induction on $k$, $\mathrm{span}\{1_{I_1},\dots,1_{I_k}\}=\mathrm{span}\{1_{I_1},1_{D_2},\dots,1_{D_k}\}$, because $1_{I_{j(k)}}$ already lies in the earlier span. Checked.
- Disjoint supports. $I_1\subseteq U_1$, $D_m\subseteq U_m\subseteq U_{k-1}$ for $m<k$, and $D_k\cap U_{k-1}=\emptyset$. Checked.
- Nonzero. $|D_k|=|I_k|-|I_{j(k)}|=2^{f_k}-2^{f_{j(k)}}$. Here $F_{j(k)}\subseteq F_k$ and $F_{j(k)}\ne F_k$ (distinct sets), so $f_k>f_{j(k)}$ and $D_k\ne\emptyset$. (Directly: $F_k\in D_k$.) The proof asserts nonzeroness and only justifies it implicitly, through "$d\ge1$" in the last bullet of Step 5; see issue (a).
- With an orthogonal basis $\{e_m\}$ of $V$, $\|P_V\ell\|^2=\sum_m|\langle e_m,\ell\rangle|^2/\|e_m\|^2$. The vectors are real indicators, so there is no conjugation subtlety. $\langle1_{I},\ell\rangle=z^{|F|}$ for $I=2^F$ (binomial theorem), so $\langle1_{D_k},\ell\rangle=z^{f_k}-z^{f_{j(k)}}$ and $\|1_{D_k}\|^2=|D_k|$. Checked.
- Algebra. Write $f_k=f_{j(k)}+d$. Then $|z^{f_k}-z^{f_{j(k)}}|^2=|z|^{2f_{j(k)}}|z^d-1|^2$ and $|D_k|=2^{f_{j(k)}}(2^d-1)$. Since $|z|^2/2=\theta$, the term is $\theta^{f_{j(k)}}g(d)$. The first term is $|z|^{2f_1}/2^{f_1}=\theta^{f_1}$. Checked.
- Well-definedness. $j(k)$ need not be given uniquely by the hypothesis, but it is forced: any valid $j$ satisfies $I_j=I_k\cap U_{k-1}$, so $F_j$ is determined, and distinctness then fixes $j$. So the formula does not depend on a choice. The proof does not say this; it is harmless (issue (b)).

### 6. The constant (Step 6)

Useful identity: $\tau=\sqrt2-1$ is a root of $x^2+2x-1$, so $\kappa=1-2\tau$. Also $\kappa^2=17-12\sqrt2$.

- $z^2=1-\kappa+2i\tau=2\tau+2i\tau=2\tau(1+i)$, because $1-\kappa=2\tau$. Checked.
- $g(1)=|i\tau|^2/1=\kappa=3-2\sqrt2\approx0.17157$. Checked.
- $g(2)=|(2\tau-1)+2i\tau|^2/3=(8\kappa-4\tau+1)/3$. With $8\kappa=24-16\sqrt2$ and $-4\tau=4-4\sqrt2$, this is $(29-20\sqrt2)/3\approx0.238576$. Checked.
- $g(3)$. Expanding, $(1+i\tau)^3-1=-3\kappa+i(3\tau-\tau^3)$, which agrees with the proof. Exactly, $3\tau-\tau^3=4-2\sqrt2$ and $9\kappa^2=153-108\sqrt2$, so $g(3)=(177-124\sqrt2)/7\approx0.233931$. I also cross-checked through $z^3=z^2z=2\tau\big((1-\tau)+i(1+\tau)\big)$, which gives the same real and imaginary parts. Then $g(2)-g(3)=(232\sqrt2-328)/21$, which is positive because $2\cdot232^2=107648>107584=328^2$. The margin is only about $0.0047$, and the proof compares the two numerically, to four digits (issue (c)).
- $g(4)$: $z^4=(2\tau)^2(1+i)^2=8i\kappa$, so $g(4)=(1+64\kappa^2)/15=(1089-768\sqrt2)/15\approx0.19227$. Checked.
- $d\ge5$. $|z^d-1|\le|z|^d+1$, so $g(d)\le h(d)=(|z|^d+1)^2/(2^d-1)$. With $|z|^2=1.171573$ I get $|z|^5\approx1.485673$ and $h(5)\approx6.17857/31\approx0.19931<g(2)$. The ratio step holds: $|z|^{d+1}+1\le|z|(|z|^d+1)$ because $|z|\ge1$, and $(2^d-1)/(2^{d+1}-1)<1/2$. So $h(d+1)/h(d)<|z|^2/2=\theta<1$, $h$ decreases, and $g(d)\le h(5)<g(2)$ for every $d\ge5$. Checked.
- Hence $\max_{d\ge1}g(d)=g(2)$, attained only at $d=2$. Since $g(2)<1$ and $0<\theta<1$, the formula of item 3 gives $\le\theta^{f_1}+g(2)\sum_{k\ge2}\theta^{f_{j(k)}}\le1+g(2)(R-1)\le R=\dim W$. Checked.

### 7. Final inequality and tightness (Step 7, item 4)

- Family: $F_1=\emptyset$ and $F_2,\dots,F_R$ pairwise disjoint $2$-sets. This needs $n\ge2(R-1)=2R-2$, as stated. Take $j(k)=1$: $\emptyset\subseteq F_k$, and $F_k\cap F_i=\emptyset\subseteq F_1$ for all $i<k$ (for $i=1$ trivially, for $1<i<k$ by disjointness). Checked.
- Step 5 gives $\theta^0+\sum_{k\ge2}\theta^0g(2)=1+(R-1)g(2)$, so the bound of item 3 is attained for every $R\ge1$. For $R=1$ it is $\{\emptyset\}$ with capture $F^n$, and any $n\ge0$ works. Checked.
- Direct check of the $R=2$ instance $\{\emptyset,\{1,2\}\}$ at $n=2$, from scratch: $W=\mathrm{span}\{|{+}{+}\rangle,|00\rangle\}$, $G=\begin{pmatrix}1&1/2\\1/2&1\end{pmatrix}$, $t=(c^2,1/2)$ with $c^2=Fe^{i\pi/4}$. Then $t^*G^{-1}t=\frac43\big(F^2+\frac14-\mathrm{Re}(\bar c^2)/2\big)=\frac43\big(F^2+\frac14-\frac F{2\sqrt2}\big)\approx0.902369$, and $F^2(1+g(2))\approx0.728553\cdot1.238576\approx0.902369$. Agrees.

### 8. Small cases by hand

- $n=1$, $\mathcal F=\{\{1\}\}$. Directly, $W=\mathrm{span}\{|0\rangle\}$ and the capture is $|\langle0|T\rangle|^2=\frac12$. Item 1 gives $F\|P_V\ell\|^2$, where $V$ is the constants on $\{\emptyset,\{1\}\}$ and $\ell=(1,i\tau)$, so $\|P_V\ell\|^2=|1+i\tau|^2/2=\theta$. Then $F\theta=\frac12$. Item 3 gives $F\theta^1$, the same. Agrees.
- $n=1$, $\mathcal F=\{\emptyset\}$. The capture is $|\langle{+}|T\rangle|^2=F$, and item 1 gives $F\cdot|\ell(\emptyset)|^2=F$. Agrees.
- $n=1$, $\mathcal F=\{\emptyset,\{1\}\}$. Here $W=\mathbb C^2$, so the capture is $1$. The family is down-closed, so items 2 and 3 give $F(1+\kappa)=F\cdot2\theta=1$, and item 3 gives $F(1+\theta^0g(1))=F(1+\kappa)=1$. Agrees.
- $n=2$, $\{\emptyset,\{1,2\}\}$: see section 7. Agrees.

### 9. Statement against proof

- Item 1: $\dim W=R$ (sections 2 and 3), capture $=F^n\|P_V\ell\|^2$ (section 2), and the min form (section 2). Covered.
- Item 2: bound and equality on down-closed families (section 4). Covered.
- Item 3: the hypothesis is used exactly as stated. $R=1$ is covered: the sum is empty and $\theta^{f_1}\le1$. $f_1=0$ is covered. The hypothesis itself guarantees that $j(k)$ exists, and $j(k)$ is unique (section 5). "In particular $\le F^n\dim W$" uses $\dim W=R$ from item 1 and $g(2)\le1$. Covered.
- Item 4: covered, with $n\ge2R-2$. "Attained" means equality with the bound $F^n(1+g(2)(R-1))$ of item 3, which is what Step 7 shows.
- The Statement claims nothing the proof does not cover. The Description is careful about what is not proved (AFF, general families, the letters $\{0,1,+\}$). Its proof sketch matches section 06.
- The card has `uses: []`, and the proof indeed relies on no other card. Only elementary linear algebra and explicit arithmetic are used.

### 10. Issues

All issues are minor. None affects correctness.

- (a) minor. Step 5 calls the vectors $1_{D_k}$ "nonzero" without an argument at that point. The reason ($F_k\in D_k$, or $f_k>f_{j(k)}$ by distinctness) appears only in the last bullet, as "$d\ge1$". Fix: add "nonzero, since $F_k\in D_k$ (otherwise $F_k\subseteq F_i$ for some $i<k$, hence $F_k\subseteq F_{j(k)}$ and $F_k=F_{j(k)}$)".
- (b) minor. The formula of item 3 is written in terms of $j(k)$, which the hypothesis only asserts exists. It is in fact unique (any valid $j$ has $I_j=I_k\cap U_{k-1}$), so the formula is well defined. Fix: one sentence after the Claim in Step 5.
- (c) minor. In Step 6, $g(3)<g(2)$ is shown only numerically ($0.2339$ against $0.2386$), with a margin of about $0.0047$. The four-digit arithmetic is correct, but an exact comparison is cheap. Fix: state $g(3)=(177-124\sqrt2)/7$ and $g(2)-g(3)=(232\sqrt2-328)/21>0$, since $2\cdot232^2=107648>107584=328^2$. Likewise $h(5)<g(2)$ is shown numerically, but its margin ($0.039$) is comfortable.
- (d) minor, presentation. Step 3 writes $\bar y^*M^{-1}\bar y$. The vector meant is $(\bar z^{f_i})_i$, and the equality with $y^*M^{-1}y$ uses that $M^{-1}$ is real and that $y^*M^{-1}y$ is real. Both facts are true, and the proof cites the first. Fix (optional): say "$=\overline{y^*M^{-1}y}=y^*M^{-1}y$ since $M^{-1}$ is real symmetric positive definite".
- (e) minor, presentation. Step 1 reorders the family by a linear extension of inclusion, while Step 5 uses the tree order. Rank does not depend on the order, but a half-sentence saying so would avoid confusion.

Recommendation: the proof establishes the Statement. The card may be marked refereed once this file is recorded in `referees`.
