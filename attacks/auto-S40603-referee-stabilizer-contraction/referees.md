# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s40603

## Referee report on S40603 (random stabilizer contraction, Lemma 1.6)

Card: `ledger/cards/S40603-random-stabilizer-contraction-preserves-block-codimension-corrected.md`.
Proof under review: `attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md`, Section 1.5, Lemma 1.6 and its proof (lines 190-219).
Referee: independent of the prover; the audit `06-referee-01.md` was not relied on.

### 1. Verdict

Verdict: Correct

Every claim of the statement holds and the source proof is correct step by step; I re-derived the dimension identity, the second-moment formula and the Lagrangian count independently and checked (a) by hand on five examples with $r\in\{1,2\}$. The only defects are unproved standard facts (a nonzero partial contraction of a stabilizer state is a stabilizer state; transitivity of the Clifford group on stabilizer states and on non-identity Paulis modulo sign) and an unverifiable sentence in the card's Description; Section 2 below gives a self-contained replacement for the first fact, so none of this is a gap.

Conventions. For a set $S$ of qubits, $\mathbb F_2^{2|S|}$ carries the standard symplectic form $\omega_S$; for a stabilizer state $u$, $L_u$ is the set of symplectic vectors $v$ such that the Hermitian Pauli $\hat P_v$ satisfies $\hat P_v u=\pm u$; it is a Lagrangian. On $E\sqcup R$ the form is $\omega=\omega_E+\omega_R$. $\pi_E,\pi_R$ are the coordinate projections.

### 2. Claim (a)

Put $L_g^\varphi:=\pi_E\big(L_g\cap(\mathbb F_2^{2D_E}\times L_\varphi)\big)=\{P_E:\exists Q_R\in L_\varphi,\ (P_E,Q_R)\in L_g\}$.

**Step A1 ($L_g^\varphi$ is isotropic).** If $(P_i,Q_i)\in L_g$ with $Q_i\in L_\varphi$ ($i=1,2$), then $0=\omega((P_1,Q_1),(P_2,Q_2))=\omega_E(P_1,P_2)+\omega_R(Q_1,Q_2)=\omega_E(P_1,P_2)$, since $L_g$ and $L_\varphi$ are isotropic. (The source does not state this; it follows from A3 and A4 anyway.)

**Step A2 ($\dim L_g^\varphi=D_E$).** Let $S=\mathbb F_2^{2D_E}\times L_\varphi$, $\dim S=2D_E+r$. If $(a,b)\perp_\omega S$, testing against $(x,0)$ for all $x$ gives $a=0$ (non-degeneracy of $\omega_E$), and then $b\in L_\varphi^{\perp}=L_\varphi$; conversely $\{0\}\times L_\varphi\perp S$. So $S^\perp=\{0\}\times L_\varphi$ and $(L_g+S)^\perp=L_g\cap(\{0\}\times L_\varphi)=:K_M$. Hence $\dim(L_g+S)=2D_E+2r-\dim K_M$ and $\dim(L_g\cap S)=(D_E+r)+(2D_E+r)-(2D_E+2r-\dim K_M)=D_E+\dim K_M$. The map $\pi_E:L_g\cap S\to L_g^\varphi$ is onto with kernel exactly $K_M$, so $\dim L_g^\varphi=D_E$. This matches the source.

**Step A3 ($h$ is a $\pm1$ eigenvector of every Pauli in $L_g^\varphi$).** Given $(P_E,Q_R)\in L_g$ with $Q_R\in L_\varphi$, take Hermitian $\hat P_E,\hat Q_R$; then $\hat P_E\otimes\hat Q_R$ is a Hermitian Pauli with vector in $L_g$, so $(\hat P_E\otimes\hat Q_R)g=\varepsilon_1g$, and $\hat Q_R\varphi=\varepsilon_2\varphi$ gives $\langle\varphi|\hat Q_R=\varepsilon_2\langle\varphi|$ (Hermiticity). Thus $\hat P_Eh=\langle\varphi|_R(\hat P_E\otimes I)g=\varepsilon_2\langle\varphi|_R(\hat P_E\otimes\hat Q_R)g=\varepsilon_1\varepsilon_2h$. Correct as in the source.

**Step A4 ($h$ is a stabilizer state and $L_h=L_g^\varphi$).** The source invokes "a nonzero contraction of a stabilizer state is a stabilizer state" without proof or citation. A self-contained replacement: pick a basis $v_1,\dots,v_{D_E}$ of the Lagrangian $L_g^\varphi$ (A1, A2) and signs $s_i$ with $s_i\hat P_{v_i}h=h$ (A3). These are $D_E$ independent commuting Hermitian Paulis; the group they generate fixes $h\ne0$, so it does not contain $-I$, and its joint $+1$ eigenspace has dimension $2^{D_E}/2^{D_E}=1$ and is spanned by a stabilizer state. So $h$ is a (nonzero multiple of a) stabilizer state, consistent with S0001 (stabilizer states include nonzero scalar multiples), and $L_g^\varphi\subseteq L_h$ with both of dimension $D_E$ gives $L_h=L_g^\varphi$. The source's route (write $\varphi=C|0^r\rangle$ and use the measurement rule) is also standard and correct.

**Step A5 ($W_g$ is an isotropic subspace).** $W_g=\pi_R\big(L_g\cap(\mathcal X_E\times\mathbb F_2^{2r})\big)$ is a subspace. For $(P_i,Q_i)\in L_g$ with $P_i\in\mathcal X_E$: $0=\omega_E(P_1,P_2)+\omega_R(Q_1,Q_2)$ and $\omega_E(P_1,P_2)=0$ because pure-$X$ vectors pairwise commute. So $\omega_R(Q_1,Q_2)=0$. Correct.

**Step A6 (dimension identity).** Let $M_0=L_g\cap(\mathcal X_E\times L_\varphi)$. (i) $\pi_E(M_0)=L_g^\varphi\cap\mathcal X_E=L_h\cap\mathcal X_E$ and $\ker(\pi_E|_{M_0})=\{(0,Q):Q\in L_\varphi,(0,Q)\in L_g\}=\{0\}\times(U_g\cap L_\varphi)$ (uses $0\in\mathcal X_E$). (ii) $\pi_R(M_0)=W_g\cap L_\varphi$ and $\ker(\pi_R|_{M_0})=L_g\cap(\mathcal X_E\times\{0\})$. Rank-nullity twice gives
$\dim(L_h\cap\mathcal X_E)+\dim(U_g\cap L_\varphi)=\dim M_0=\dim(W_g\cap L_\varphi)+\dim(L_g\cap(\mathcal X_E\times\{0\}))$, the claimed identity. Note the identity with $L_g^\varphi$ in place of $L_h$ is pure linear algebra and holds for every Lagrangian $L_\varphi$; the hypothesis $h\ne0$ is needed only to identify $L_g^\varphi$ with $L_h$. Also $U_g\subseteq W_g$, so the right side is $\ge\dim(L_g\cap(\mathcal X_E\times\{0\}))$.

**Hand checks.** Write $a:=\dim(L_g\cap(\mathcal X_E\times\{0\}))$, $b:=\dim(W_g\cap L_\varphi)$, $c:=\dim(U_g\cap L_\varphi)$; Paulis are listed by letters (E first).
1. $|E|=|R|=1$, $g=|00\rangle+|11\rangle$, $L_g=\{II,XX,ZZ,YY\}$: $a=0$, $W_g=\{I,X\}$ (isotropic), $U_g=\{I\}$.
   - $\varphi=|+\rangle$: $b=1,c=0$, predicted $1$; $h\propto|+\rangle$, $L_h=\{I,X\}$, $\dim(L_h\cap\mathcal X_E)=1$. The formula for $L_h$ gives $P$ with $(P,Q)\in L_g$, $Q\in\{I,X\}$: $\{I,X\}$. Agrees.
   - $\varphi=|0\rangle$: predicted $0$; $h\propto|0\rangle$, $L_h=\{I,Z\}$. Agrees.
   - $\varphi=|{+i}\rangle$, $L_\varphi=\{I,Y\}$: predicted $0$; $h\propto|0\rangle-i|1\rangle$, $L_h=\{I,Y\}$, which is also what the $L_h$ formula gives ($YY\in L_g$). Agrees.
2. $g=|0\rangle_E|+\rangle_R$, $L_g=\{II,ZI,IX,ZX\}$: $a=0$, $W_g=U_g=\{I,X\}$. $\varphi=|+\rangle$: $0+1-1=0$; $h\propto|0\rangle$. Agrees (tests the $U_g$ term).
3. $g=|+\rangle|+\rangle$: $a=1$, $W_g=U_g=\{I,X\}$. $\varphi=|+\rangle$: $1+1-1=1$; $h\propto|+\rangle$. Agrees. $\varphi=|-\rangle$ has the same $L_\varphi$ but $h=0$: excluded by hypothesis, while the identity for $L_g^\varphi=\{I,X\}$ still holds.
4. $|E|=1,|R|=2$, $g=|000\rangle+|111\rangle$, $L_g=\langle XXX,ZZI,IZZ\rangle$: $a=0$; pairs with $P\in\{I,X\}$ are $III,IZZ,XXX,XYY$, so $W_g=\{II,ZZ,XX,YY\}$ (a Lagrangian, isotropic) and $U_g=\{II,ZZ\}$.
   - $\varphi=|00\rangle+|11\rangle$, $L_\varphi=W_g$: $0+2-1=1$; $h\propto|0\rangle+|1\rangle$. Agrees.
   - $\varphi=|00\rangle$: $b=c=1$, predicted $0$; $h\propto|0\rangle$. Agrees.
   - $\varphi=|{++}\rangle$, $L_\varphi=\{II,XI,IX,XX\}$: $b=1$ ($XX$), $c=0$, predicted $1$; $h\propto|0\rangle+|1\rangle$. Agrees.

Claim (a) is correct.

### 3. Claim (b1)

The event $\langle\varphi|v_0\rangle\ne0$ and the quantity $X:=|\langle\varphi|v_0\rangle|^2$ do not depend on the global phase of $\varphi$, so "uniform modulo phase" is well-defined here. Normalize $\|v_0\|=1$ (the event is scale-invariant).

**Distribution.** The Clifford group (modulo phases, a finite group) acts transitively on stabilizer states modulo phase (S0001: they are the orbit of $|0^r\rangle$), so for uniform $C$ the state $C|0^r\rangle$ is uniform on the orbit (all fibres of $C\mapsto C|0^r\rangle$ are cosets of the stabilizer subgroup, of equal size). Correct.

**Second moment.** I re-derived it. $|0^r\rangle\langle0^r|=2^{-r}\sum_{P\in\mathcal Z_r}P$, so $\mathbb E[(C|0\rangle\langle0|C^\dagger)^{\otimes2}]=2^{-2r}\sum_{P_1,P_2\in\mathcal Z_r}\mathbb E[CP_1C^\dagger\otimes CP_2C^\dagger]$.
- $P_1=P_2=I$: $I\otimes I$.
- $P_1=P_2=P\ne I$ ($2^r-1$ terms): $CPC^\dagger=\pm Q$ with $Q$ a Hermitian non-identity Pauli, and $(\pm Q)^{\otimes2}=Q\otimes Q$. The Clifford group acts transitively on non-identity Paulis modulo sign (standard: $Sp(2r,\mathbb F_2)$ is transitive on nonzero vectors, and every symplectic map lifts to a Clifford), and the image of a uniform group element under a transitive action is uniform, so the expectation is $(4^r-1)^{-1}\sum_{Q\ne I}Q\otimes Q$.
- $P_1\ne P_2$: the uniform measure is invariant under $C\mapsto CR$ for any Pauli $R$; averaging over uniform $R$ multiplies the term by $\mathbb E_R(-1)^{\omega(R,P_1)+\omega(R,P_2)}=\mathbb E_R(-1)^{\omega(R,P_1+P_2)}=0$, since $P_1+P_2\ne0$ and $\omega$ is non-degenerate. So the term vanishes.

With $\mathrm{SWAP}=2^{-r}\sum_{Q}Q\otimes Q$ (one Hermitian representative per class; for $r=1$, $\tfrac12(II+XX+YY+ZZ)$), $\sum_{Q\ne I}Q\otimes Q=2^r\mathrm{SWAP}-I\otimes I$ and $\frac{2^r-1}{4^r-1}=\frac1{2^r+1}$, so
$2^{-2r}\big(I\otimes I+\tfrac{2^r\mathrm{SWAP}-I\otimes I}{2^r+1}\big)=\frac{I\otimes I+\mathrm{SWAP}}{2^r(2^r+1)}$, as claimed. Its partial trace is $\frac{(2^r+1)I}{2^r(2^r+1)}=2^{-r}I$, giving $\mathbb E X=2^{-r}$, and $\mathbb E X^2=\mathrm{tr}\big[\frac{I+\mathrm{SWAP}}{2^r(2^r+1)}(|v_0\rangle\langle v_0|)^{\otimes2}\big]=\frac2{2^r(2^r+1)}$.

**Paley–Zygmund at threshold $0$.** $\mathbb E X=\mathbb E[X\mathbf 1_{X>0}]\le(\mathbb E X^2)^{1/2}\Pr[X>0]^{1/2}$, so $\Pr[X>0]\ge\frac{(\mathbb EX)^2}{\mathbb EX^2}=\frac{2^{-2r}\cdot2^r(2^r+1)}2=\frac{2^r+1}{2\cdot2^r}>\frac12$. Constants correct.

**Edge case $r=0$.** There is one stabilizer state (the scalar $1$) and $v_0\ne0$ is a nonzero scalar, so the probability is $1=\frac{1+1}{2}$; the bound holds with equality. Sanity check $r=1$, $v_0=|0\rangle$: of the six states, only $|1\rangle$ is orthogonal, so the probability is $5/6\ge3/4$. Claim (b1) is correct.

### 4. Claim (b2)

**Uniformity of $L_\varphi$.** For a Lagrangian $L$, the stabilizer states with $L_\varphi=L$ correspond to the sign characters $s:L\to\{\pm1\}$ consistent with a group of Hermitian Paulis not containing $-I$: fix Hermitian representatives on a basis of $L$; each of the $2^r$ sign choices on the basis generates a stabilizer group, distinct choices give distinct joint eigenvectors (orthogonal ones), and every stabilizer state with Lagrangian $L$ arises. So every fibre of $\varphi\mapsto L_\varphi$ (modulo phase) has exactly $2^r$ elements, and the push-forward of the uniform distribution is uniform on the set $\mathcal L(r)$ of Lagrangians. Correct.

**Counting.** Every nonzero $v\in\mathbb F_2^{2r}$ is isotropic ($\omega$ is alternating). Double-counting pairs $(v,L)$ with $0\ne v\in L$: $|\mathcal L(r)|(2^r-1)=(4^r-1)\cdot\#\{L\ni v\}$, and $L\mapsto L/\langle v\rangle$ is a bijection from Lagrangians containing $v$ to Lagrangians of $v^\perp/\langle v\rangle\cong\mathbb F_2^{2(r-1)}$ (a Lagrangian containing $v$ lies in $v^\perp$; preimages of Lagrangians are Lagrangians of dimension $r$). Hence $|\mathcal L(r)|=(2^r+1)|\mathcal L(r-1)|=\prod_{j=1}^r(2^j+1)$. Checks: $|\mathcal L(1)|=3$ ($X,Y,Z$), $|\mathcal L(2)|=15$, and $4\cdot15=60$ two-qubit stabilizer states, as known. The same quotient argument for an isotropic $T$ of dimension $t\le r$ (Lagrangians $L\supseteq T$ lie in $T^\perp$, and $L\mapsto L/T$ is a bijection onto $\mathcal L(T^\perp/T)$, $\dim T^\perp/T=2(r-t)$) gives $\Pr[T\subseteq L_\varphi]=\frac{|\mathcal L(r-t)|}{|\mathcal L(r)|}=\prod_{j=r-t+1}^{r}(2^j+1)^{-1}=\prod_{j=0}^{t-1}(2^{r-j}+1)^{-1}$. Correct.

**Union bound.** $w:=\dim W\le r$ since $W$ is isotropic. $\dim(W\cap L_\varphi)\ge t$ iff some $t$-dimensional $T\le W$ lies in $L_\varphi$, and every such $T$ is isotropic. With $\binom wt_2=\prod_{j=0}^{t-1}\frac{2^{w-j}-1}{2^{t-j}-1}$,
$\Pr\le\prod_{j=0}^{t-1}\frac{2^{w-j}-1}{(2^{t-j}-1)(2^{r-j}+1)}\le\prod_{j=0}^{t-1}\frac1{2^{t-j}-1}=\prod_{m=1}^t\frac1{2^m-1}\le\prod_{m=1}^t2^{-(m-1)}=2^{-\binom t2}$,
using $2^{w-j}-1<2^{r-j}+1$ (as $w\le r$) and $2^m-1\ge2^{m-1}$ ($m\ge1$). Every step is correct.

**Edge cases.** $t>w$ (including $W=\{0\}$ and $r=0$): the event is empty, probability $0$. $t=1$: the bound is $2^0=1$, trivially true. $W$ Lagrangian ($w=r$): the bound applies unchanged; e.g. $r=t=2$: $\Pr[L_\varphi=W]=1/15\le1/2$; and $r=2,t=1$: the true value is $1-8/15=7/15$ ($2^{r(r+1)/2}=8$ Lagrangians are transverse to a fixed one), below the union bound $3/5$ and the claimed $1$. Note the sharper bound $\prod_{m=1}^t(2^m-1)^{-1}$ is what is actually proved. Claim (b2) is correct.

### 5. Problems found

No fatal problem and no gap.

1. **Wording issue (uncited standard fact).** The proof of (a) asserts that a nonzero partial contraction $\langle0^r|_R(I_E\otimes C^\dagger)g$ is a stabilizer state, with no proof and no card cited. The fact is standard (Gottesman–Knill measurement rule), and Step A4 above proves it from A1–A3 without it: $L_g^\varphi$ is Lagrangian and $h\ne0$ is a joint $\pm1$ eigenvector of its Paulis. Fix: add the A1/A4 argument (three lines) to the proof.
2. **Wording issue (uncited standard facts in (b1)).** The transitivity of the Clifford group on stabilizer states and on non-identity Paulis modulo sign is used without citation. Both are standard (the second because $Sp(2r,\mathbb F_2)$ is transitive on nonzero vectors and every symplectic map lifts to a Clifford). Fix: one sentence naming them as standard, or cite the 2-design property of the Clifford group.
3. **Wording issue (card Description).** The Description says the proof "was independently verified both algebraically and exhaustively on $r=1,2$ qubits". No computation file is cited, so the exhaustive part cannot be checked from the repository. Fix: drop that clause or point to the file. The statement itself is unaffected.
4. **Remark, not a defect.** In (a) the identity holds for $L_g^\varphi$ for every Lagrangian $L_\varphi$; the hypothesis $h\ne0$ is only needed to identify $L_g^\varphi$ with $L_h$ (case 3 of the hand checks shows $h=0$ can occur). In (b2) the proof gives the stronger $\prod_{m=1}^t(2^m-1)^{-1}$.
