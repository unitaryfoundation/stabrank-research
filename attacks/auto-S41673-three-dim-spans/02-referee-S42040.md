# Referee report: S42040 (code capture of $T^{\otimes n}$ is at most $F^{n-D}$)

Referee: independent agent, 2026-12-02. Scope: Lemma C of `01-three-dim.md` only.

## 1. Statement under review

The Statement of S42040: with $F=\cos^2(\pi/8)$, for every $n\ge1$, $0\le D\le n$ and every stabilizer code $C$ of dimension $2^D$ (joint $+1$ eigenspace of a signed abelian Pauli group $G$ of rank $r=n-D$ without $-I$), $\|P_C|T\rangle^{\otimes n}\|^2\le F^{n-D}$, with equality for $C=(\mathbb C^2)^{\otimes D}\otimes|+\rangle^{\otimes(n-D)}$. The equality clause claims only that this code attains the bound (not an "only if").

Proof under review: Lemma C of `attacks/auto-S41673-three-dim-spans/01-three-dim.md` (lines 15-31). Compared with Theorem 1.1 of `attacks/round66-exponent-push/19-exact-capture-S41812-and-seed-compression-routes.md` (lines 54-106).

## 2. Definitions

$|T\rangle=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$ (S0001). A signed abelian Pauli group without $-I$: elements $\epsilon P$, $\epsilon=\pm1$, $P\in\{I,X,Y,Z\}^{\otimes n}$; an element $\pm iP$ would square to $-I$, so all elements are Hermitian involutions and $G\cong\mathbb F_2^r$, $|G|=2^r$. Then $P_C=2^{-r}\sum_{g\in G}g$ is the projector onto the joint $+1$ eigenspace, of dimension $2^{n-r}$. These are the standard conventions and agree with the card text.

## 3. Step-by-step check

**3.1 Capture as a signed weight sum.** $\mathrm{cap}_C=\|P_CT^{\otimes n}\|^2=\langle T^{\otimes n}|P_C|T^{\otimes n}\rangle=2^{-r}\sum_{g}\langle T^{\otimes n}|g|T^{\otimes n}\rangle$. On one qubit $\langle T|X|T\rangle=\cos(\pi/4)=\rho$, $\langle T|Y|T\rangle=\sin(\pi/4)=\rho$, $\langle T|Z|T\rangle=0$, matching $|T\rangle\langle T|=\frac12(I+\rho X+\rho Y)$. The expectation factorises, so $\langle T^{\otimes n}|\epsilon P|T^{\otimes n}\rangle=\epsilon\rho^{|P|}$ for $P$ $Z$-free and $0$ otherwise. Hence $\mathrm{cap}_C=2^{-r}\Phi(G)$. Since $(1+\rho)/2=(1+\cos(\pi/4))/2=\cos^2(\pi/8)=F$, the claim is equivalent to $\Phi(G)\le(1+\rho)^r$. Correct. $\Phi(G)\ge0$ because it is $2^r$ times a squared norm. Correct; this holds for every $n$ and every valid $G$, which is what the induction needs.

**3.2 Induction set-up and base.** The induction is on $r$ over all $n$ at once. Base $r=0$: $G=\{I\}$, $\Phi=1=(1+\rho)^0$. Correct (this is the case $D=n$, capture $1$).

**3.3 No mixed qubit.** Every element of $S$ is $Z$-free, so at each qubit $j$ its factor lies in $\{I,X,Y\}$; with no mixed qubit there is $P_j\in\{X_j,Y_j\}$ with all factors in $\{I,P_j\}$ (arbitrary $P_j$ if all factors are $I$). Closure: the product of two elements of $S$ multiplies, qubit by qubit, factors from $\{I,P_j\}$, which gives a factor in $\{I,P_j\}$ with no phase. So the product, which lies in $G$, is $Z$-free and lies in $S$; $I\in S$. So $S$ is a subgroup of $G$, $|S|=2^m$ with $m\le r$. The unsigned map $S\to\bar S\subseteq\langle P_1,\dots,P_n\rangle\cong\mathbb F_2^n$ is injective because $\pm P\in G$ would put $-I$ in $G$. Triangle inequality: $\Phi(G)\le\sum_{x\in\bar S}\rho^{|x|}$. Row reduction gives $m$ pivot coordinates $J$ with $\pi_J:\bar S\to\mathbb F_2^J$ bijective; $|x|\ge|\pi_J(x)|$ and $0<\rho<1$ give $\sum_{x\in\bar S}\rho^{|x|}\le\sum_{y\in\mathbb F_2^m}\rho^{|y|}=(1+\rho)^m\le(1+\rho)^r$. Correct. (Lemma C does not need the Poisson-summation refinement of Theorem 1.1, Subcase 1b; the plain pivot bound suffices here.)

**3.4 Mixed qubit: the decomposition.** $\pi_1:G\to\{I,X,Y,Z\}$ (Klein four group of unsigned one-qubit Paulis) is a homomorphism; its image contains $X$ and $Y$, hence is everything, so $|G_I|=2^{r-2}$ and the four fibres are cosets of $G_I$. (A mixed qubit forces $r\ge2$, and $n\ge2$ since two commuting elements with $X$ and $Y$ at qubit 1 must also anticommute somewhere else.) $\pm X_1\notin G$ since $X_1$ anticommutes with every element of $G_Y\neq\emptyset$; likewise $\pm Y_1$. Correct.

**3.5 The four reduced groups.** $K=G_I\cup G_X=\pi_1^{-1}\{I,X\}$ is a subgroup of index 2. Deletion $\phi(\epsilon P_1\otimes Q)=\epsilon Q$: for $P_1,P_1'\in\{I,X\}$ the product $P_1P_1'\in\{I,X\}$ carries no phase, so the sign of the product in $G$ is exactly the sign of $QQ'$, and $\phi$ is a homomorphism. Kernel: $\phi(g)=+I$ forces $g\in\{+I,+X_1\}\cap G=\{I\}$; so $\phi$ is injective, $|H_X|=2^{r-1}$, rank $r-1$. Abelian as a homomorphic image of an abelian group. $-I\in H_X$ would need $-I$ or $-X_1$ in $G$, excluded. The primed group is the image of $\chi\phi$ where $\chi:K\to\{\pm1\}$ is the character with kernel $G_I$; $\chi\phi$ is again an injective homomorphism, and $\chi(g)\phi(g)=-I$ would need $\phi(g)=\pm I$, i.e. $g=I$, giving $+I$. So $H_X'$ is valid (the proof asserts this without the character remark; the remark fills it). The same holds for $G_I\cup G_Y$ with $Y_1Y_1=I$ phase-free and $\pm Y_1\notin G$. All four groups are signed abelian of rank $r-1$ on $n-1$ qubits without $-I$. Correct.

**3.6 Identities for $\Phi$.** An element $\epsilon P_1\otimes Q$ is $Z$-free iff $P_1\neq Z$ and $Q$ is $Z$-free, and its weight is $|Q|+[P_1\neq I]$. So $G_Z$ contributes $0$, $G_I$ contributes $a$, and $G_X,G_Y$ contribute $\rho b,\rho c$: $\Phi(G)=a+\rho(b+c)$. The images of $G_I$ and $G_X$ under $\phi$ (resp. $\chi\phi$) contribute $a$ and $+b$ (resp. $-b$): $\Phi(H_X)=a+b$, $\Phi(H_X')=a-b$, and likewise $a\pm c$. Correct, and it agrees with equation (2) of Theorem 1.1 after the normalisation $2^{-(n-1)}$ there.

**3.7 Induction hypothesis and optimisation.** By the hypothesis at rank $r-1$ and 3.1 (nonnegativity), $0\le a\pm b\le M$ and $0\le a\pm c\le M$, $M=(1+\rho)^{r-1}$. These four give $a\in[0,M]$ and $|b|,|c|\le\min(a,M-a)$ (from $a-b\ge0$, $a+b\le M$ and the mirrored pair). Hence $\Phi(G)\le g(a):=a+2\rho\min(a,M-a)$. On $[0,M/2]$, $g=(1+2\rho)a$ increases; on $[M/2,M]$, $g=2\rho M+(1-2\rho)a$ decreases since $2\rho=\sqrt2>1$. So $\Phi(G)\le(\frac12+\rho)M<(1+\rho)M=(1+\rho)^r$. Correct; the mixed case is strict.

**3.8 Equality.** For $G=\langle X_{D+1},\dots,X_n\rangle$, $\Phi=\sum_{x\in\mathbb F_2^r}\rho^{|x|}=(1+\rho)^r$, so the capture is $F^r$. Directly: $|\langle+|T\rangle|^2=|1+e^{i\pi/4}|^2/4=(1+\rho)/2=F$, and $P_C T^{\otimes n}=T^{\otimes D}\otimes(\langle+|T\rangle)^r|+\rangle^{\otimes r}$. Correct.

## 4. Small examples (by hand)

$\rho=2^{-1/2}$, $(1+\rho)\approx1.707$, $(1+\rho)^2\approx2.914$, $(1+\rho)^3\approx4.975$.

- $n=1$: $\langle\pm X\rangle,\langle\pm Y\rangle$: $\Phi=1\pm\rho$, captures $F$ and $1-F$; $\langle\pm Z\rangle$: $\Phi=1$, capture $\frac12$. These are the six one-qubit fidelities; bound $F$ holds, equality at $+X$ and $+Y$.
- $n=2$, rank 1: $\langle\epsilon P\rangle$ gives $\Phi=1+\epsilon\rho^{|P|}$ ($P$ $Z$-free) or $1$; the maximum $1+\rho$ is at weight one, e.g. $\langle -XY\rangle$: $\Phi=\frac12$; $\langle XX\rangle$: $\frac32$. All $\le1+\rho$.
- $n=2$, rank 2, $\langle XY,YX\rangle=\{II,XY,YX,ZZ\}$ (since $XY\cdot YX=(iZ)(-iZ)=ZZ$): $\Phi=1+2\rho^2=2\le2.914$; capture $\frac12=\theta F^2$, matching Theorem 1.1. Mixed qubit 1: $a=1$, $b=c=\rho$, $H_X=\langle Y\rangle$ ($\Phi=1+\rho=a+b$), $H_X'=\langle -Y\rangle$ ($1-\rho=a-b$); $a+\rho(b+c)=2$. Checked.
- $\langle XX,YY\rangle=\{II,XX,YY,-ZZ\}$: $\Phi=2$; $\langle -XX,YY\rangle=\{II,-XX,YY,ZZ\}$: $\Phi=1$. Both $\ge0$ and $\le2.914$.
- $n=2$, $\langle X_1,Y_2\rangle$: $\Phi=(1+\rho)^2$, equality as claimed.
- $n=3$, rank 2, $\langle XXI,YYX\rangle=\{III,XXI,YYX,-ZZX\}$: $\Phi=1+\rho^2+\rho^3\approx1.854\le2.914$. Mixed qubit 1: $a=1$, $b=\rho$, $c=\rho^2$; $H_X=\langle XI\rangle$, $\Phi=1+\rho$; $H_Y=\langle YX\rangle$, $\Phi=1+\rho^2$. Identities hold.
- $n=3$, rank 3, GHZ group $\langle XXX,ZZI,IZZ\rangle$: $Z$-free elements $III,XXX,-YYX,-XYY,-YXY$, so $\Phi=1-2\rho^3=1-\rho\approx0.293$, capture $\approx0.0366$; direct check $|1+e^{3i\pi/4}|^2/16=(2-\sqrt2)/16\approx0.0366$. Mixed qubit 1: $G_I=\{III,IZZ\}$, $a=1$; $G_X=\{XXX,-XYY\}$, $b=0$; $G_Y=\{-YYX,-YXY\}$, $c=-1$. Then $\Phi(H_Y)=a+c=0$ (nonnegativity tight), $\Phi(H_Y')=2$ (the $\hat\sigma_0$ group $\{II,ZZ,YX,XY\}$), and $a+\rho(b+c)=1-\rho$. Checked; a negative-sign case where the lower bound $a+c\ge0$ is attained.
- Flipping the sign of $XXX$ gives $\Phi=1+2\rho^3=1+\rho\le4.975$.

No example violates the bound or any intermediate identity.

## 5. Conclusion

Every step of Lemma C is correct: the weight-sum formula, nonnegativity, the base case, closure of the $Z$-free elements and the pivot bound in the no-mixed case, validity of the four reduced groups (abelian, signed, rank $r-1$, no $-I$), the identities $\Phi(G)=a+\rho(b+c)$ and $\Phi(H)=a\pm b,a\pm c$, the use of the induction hypothesis with nonnegativity, the optimisation $\max_a(a+2\rho\min(a,M-a))=(\frac12+\rho)M$, and the equality example. Minor remarks, none affecting correctness: (i) validity of the sign-flipped groups $H_X',H_Y'$ is asserted, not argued; it follows from the character $\chi$ of 3.5. (ii) The proof could note that a mixed qubit forces $r\ge2$ and $n\ge2$, so the induction is applied to a group on at least one qubit (it would be harmless anyway). (iii) The equality clause is "if", not "iff", as stated; the proof shows the mixed case is strict, so equality forces no mixed qubit, but no characterisation is claimed and none is needed.

Verdict: Correct
