# Referee report: S46661 (Clifford-averaged code restriction loses the codimension in extent)

Referee: fresh-context agent, 2026-12-07. Read: the card, `attacks/auto-S42216-dual-witnesses/01-agent-dual.md` (Proposition 3, P2, P4, P5), and [[S2301]] for $\xi=\Lambda_S^2$, the squared least $\ell_1$ weight of a stabilizer decomposition.

## What I checked

**Part 1.**
- $\mathbb E\,\Pi_C=2^{-c}I$. The uniform measure on isotropic $c$-dimensional $K$ is $\mathrm{Sp}(2n,2)$-invariant. A Clifford conjugation sends the $2^c$ sectors of $K$ bijectively onto those of its image, so uniform signs go to uniform signs. In particular $P(\mathbb E\Pi_C)P^\dagger=\mathbb E\Pi_C$ for every Pauli $P$. The Pauli group is irreducible, so Schur's lemma makes $\mathbb E\Pi_C$ a scalar, and the trace $2^{n-c}$ fixes it as $2^{-c}I$. Correct. A shorter proof: for each fixed $K$ the $2^c$ sectors sum to $I$, so averaging over the signs alone already gives $2^{-c}I$.
- The triangle inequality. $\sqrt\xi$ is the gauge of the absolutely convex hull of $\mathrm{Stab}_n$, which spans the space, so it is a norm. The distribution is finite and $v=\sum_Cp_C2^c\Pi_Cv$, which gives $\sqrt{\xi(v)}\le2^c\mathbb E\sqrt{\xi(\Pi_Cv)}$. Correct.
- The reduction to fewer qubits. Some Clifford $U$ maps $C$ onto $|0^c\rangle\otimes(\mathbb C^2)^{\otimes(n-c)}$, because Cliffords act transitively on signed stabilizer groups of rank $c$. $\Pi_C$ sends each stabilizer state to $0$ or to a multiple of a stabilizer state in $C$. A stabilizer state $\phi$ with $Z_j\phi=\phi$ has $Z_j$ in its group: a Pauli that fixes $\phi$ commutes with the stabilizer group, so maximality puts it in the group. Hence $\phi=|0^c\rangle\otimes\phi'$. So $U^\dagger\Pi_Cv=|0^c\rangle\otimes u$ with $\chi(u)\le k$ and $\|u\|=\|\Pi_Cv\|$. Extent is Clifford invariant, and tensoring with $|0^c\rangle$ gives $\xi(|0^c\rangle\otimes u)\le\xi(u)$. Equality in fact holds: $\langle0^c|\otimes I$ sends each stabilizer state to $0$ or to a stabilizer state times a scalar of modulus at most $1$. Only $\le$ is used. The case $u=0$ is harmless. $n-c\ge1$ holds, so $M(k,n-c)$ is defined.
- The last step. Cauchy-Schwarz and $\mathbb E\|\Pi_Cv\|^2=\langle v|\mathbb E\Pi_C|v\rangle=2^{-c}\|v\|^2$ give $\xi(v)\le2^cM(k,n-c)\|v\|^2$. Correct.
- The sector-split remark. For a fixed $K$: $\sqrt{\xi(v)}\le\sum_\sigma\sqrt{\xi_{\Pi_\sigma V}}\|\Pi_\sigma v\|$, then Cauchy-Schwarz gives $\xi_V\le\sum_\sigma\xi_{\Pi_\sigma V}\le2^cM(k,n-c)$. Correct.

**Part 2.**
- The norm $\|\Pi_Cv\|^2$. Directly, $\langle v|\Pi_C|v\rangle=2^{-c}\sum_{g}\langle v|g|v\rangle$, summed over the signed group of $C$. A non-identity $g$ contributes only if its image lies in $L_v$. So $K\cap L_v=0$ gives exactly $2^{-c}$, whatever the signs. This agrees with the sector-lemma route of P5: $A=K\cap L_v^\perp=K\cap L_v=0$, so $a=c$, and $\Pi_B v=v$. I also checked the general sector lemma (P2). The reduction to $a$ qubit pairs with $\|\frac{I\pm X}2\frac{I\pm Z}2\|=2^{-1/2}$ is right.
- The probability. $\mathrm{Sp}(2n,2)$ is transitive on nonzero vectors, so $\Pr[x\in K]=(2^c-1)/(4^n-1)$. A union bound over the $2^n-1$ nonzero vectors of $L_v$ gives $(2^c-1)/(2^n+1)<2^{c-n}$. Correct.
- The extent of a multiple of a stabilizer state. $\xi(s)=1$ for a unit stabilizer state $s$, since $1=\langle s|s\rangle\le\sum|c_i|$ for any decomposition. So $\sqrt{\xi(\lambda s)}=|\lambda|$, and $2^c\mathbb E\|\Pi_Cv\|\ge2^c\,2^{-c/2}\Pr[K\cap L_v=0]>2^{c/2}(1-2^{c-n})$. Correct.
- A matching upper bound holds: $2^c\mathbb E\|\Pi_Cv\|\le2^c(\mathbb E\|\Pi_Cv\|^2)^{1/2}=2^{c/2}$. So on stabilizer states the loss in $\xi$ lies between $2^c(1-2^{c-n})^2$ and $2^c$.

**Part 3.**
- The event. $s_i\in C$ holds exactly when $K\subseteq L_{s_i}$ and the signs select the one sector of $K$ that contains $s_i$. That sector is chosen with probability $2^{-c}$, independently of $K$.
- The count. Counting ordered bases gives $\Pr[K\subseteq L]=\prod_{i<c}\frac{2^n-2^i}{2^{2n-i}-2^i}=\prod_{i<c}(2^{n-i}+1)^{-1}$. This is the middle expression in P4, which is the right probability here: $K$ uniform, $L$ fixed. The formula is correct.

**Small cases, $n=2$, $c=1$, $v=|00\rangle$.**
- There are 15 choices of $K$ and 2 signs each. $L_v$ has 3 nonzero vectors, so $\Pr[K\cap L_v\ne0]=3/15=1/5=(2^1-1)/(2^2+1)$.
- $\mathbb E\|\Pi_Cv\|^2=\frac15\cdot\frac12+\frac45\cdot\frac12=\frac12$.
- $2\mathbb E\|\Pi_Cv\|=2(\frac1{10}+\frac4{5\sqrt2})\approx1.331$. This lies in $[2^{1/2}\cdot\frac12,\,2^{1/2}]$.
- Exactly 3 of the 30 codes contain $|00\rangle$ ($Z_1$, $Z_2$, $Z_1Z_2$ with sign $+$). That matches $k\cdot\frac12\cdot\frac15=k/10$ at $k=1$.
- $M(k,2)\le2M(k,1)$ is consistent with Proposition 1 ($M(k,2)\le2$).

**The Description.**
- The exponent claim: $(\theta'n-c)/(n-c)<\theta'$ holds exactly when $c(1-\theta')>0$, and $\theta'<\theta\approx0.228<1$.
- The needed statement also allows rank $k=n^{2+\epsilon}>(n-c)^{2+\epsilon}$ on $n-c$ qubits. That is a second way in which it is stronger.
- $c\le\theta'n$ follows from $M\ge1$. Correct.
- "Not an artefact of Cauchy-Schwarz": on stabilizer states the Cauchy-Schwarz step is nearly tight. The whole loss comes from the triangle inequality, with every $\xi(\Pi_Cv)$ known exactly. Accurate.

## Required fixes

None. The Statement is true as written, and the proof in P5 is complete and correct.

## Optional fixes

1. Title: it says the averaging "loses $2^c(1-2^{c-n})^2$". The Statement says "at least". Write "loses at least ...", or better "loses between $2^c(1-2^{c-n})^2$ and $2^c$", using the upper bound above.
2. Proof file, line 8: "loses a factor $2^c$, exactly on every stabilizer state" should read "up to the factor $(1-2^{c-n})^2$".
3. Naming clash. Here "code of codimension $c$" means $\dim K=c$. In the Setting of the proof file and in sibling card S46660, $\mathrm{codim}\,K=n-\dim K$, which is the opposite convention. The card's Statement is unambiguous because it says "isotropic $K$ of dimension $c$". Add one clause to the Description to point out the clash.
4. P5(1): averaging over the signs alone gives $\mathbb E\Pi_C=2^{-c}I$ for every fixed $K$. Neither Clifford invariance nor Schur's lemma is needed. P5(2) can use the one-line trace computation above in place of the sector lemma.
5. Description: for $c=o(n)$ the needed statement is EXT_lin on $n-c$ qubits with a marginally smaller $\theta'$. It is implied by EXT_lin at any $\theta''<\theta'$. So the reduction is circular rather than strictly stronger. One sentence saying so would sharpen the barrier.
6. Proof file: the heading "## Obstruction" appears twice; the second one is empty. Under "Proposed cards" this result is suggested as S46663, but the coordinator carded it as S46661.

## Novelty note

The mechanism is the one in the proof of [[S2301]](1) (Sinha-Lovitz, Lemma 3.4): $v=Pv+2\mathbb E_gQ_gv$ followed by Jensen and Cauchy-Schwarz. An attempt recorded on [[S42216]] (`attacks/auto-S42216-n-aware-conditioning/README.md#04-rebasis`) already observed informally that "the Jensen factor 2 per level cancels the halving of the code". This card makes that observation a theorem, with the exact loss on stabilizer states. The ingredients are standard: $\mathbb E\Pi_C$, the isotropic subspace counts, and $\xi$ of a stabilizer state. No literature claim is needed; the card is a barrier record.

Verdict: Correct
