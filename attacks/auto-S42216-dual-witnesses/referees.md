# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s46660

## Referee report on S46660

Referee: fresh-context agent, 2026-12-07. Proof file: `attacks/auto-S42216-dual-witnesses/README.md#01-agent-dual` (Lemma, Theorem 2, Corollary 2a, Proposition 4, proofs P2, P3, P4, P6). Compared with [[S45180]] (card and `attacks/auto-S44101-codimension-merges/README.md#01-codimension`), [[S44620]], [[S1710]], [[S2301]], [[S44180]], and also [[S45300]], [[S45860]].

### What I checked

- **Sector lemma (P2).** Correct. $A=K_1\cap K_2^\perp$, $B=K_2\cap K_1^\perp$ commute with every $P_i,Q_j$ and with each other; $\Pi_A\Pi_B$ is a projector whose range carries $a$ Pauli pairs, and the product is $\bigotimes_i\frac{I+\epsilon_iX}2\frac{I+\delta_iZ}2\otimes I$, of norm $2^{-a/2}$. Dimension: $A+B$ lies in the radical $R_0$ of the form on $K_1+K_2$, $\mathrm{span}\{p_i,q_j\}$ is hyperbolic and meets $R_0$ trivially, so $\dim(K_1+K_2)=\dim R_0+2a$; $R_0+\mathrm{span}\{p_i\}$ is isotropic, so $\dim R_0+a\le n$. Also $a(S,T)=d(S,T)$ for Lagrangians. Agrees with Lemmas A and C of [[S45180]].
- **Class frame.** Correct. $K_Q\subseteq L_s$ puts each list state in one $K_Q$-sector, $s_Q\le$ the number of list states of the class, and the $2^{c_Q}$ states of $M_Q\supseteq K_Q$ with the matching character are an orthonormal basis of the sector. $|U|=\sum_Qs_Q2^{c_Q}\le k2^{c_{\max}}$. No ray lies in two classes: two frames sharing a ray would give a cross block of norm 1, which the Gram bound excludes.
- **Cross blocks and Schur test.** Correct. $\|E_{QQ'}\|=\|P_{A_Q}P_{A_{Q'}}\|\le\sqrt{s_Qs_{Q'}}2^{-\tau/2}$ (block norm at most the Frobenius norm of the block-norm matrix). Row sum at most $2^{-\tau/2}\sqrt{s_Q}\sqrt{|\mathcal Q|k}\le2^{-\tau/2}k^{3/2}$, with $|\mathcal Q|\le k$. And $2^{-\tau/2}k^{3/2}\le\frac12$ is exactly $\tau\ge3\log_2k+2$. Window $[\frac12,\frac32]$ holds.
- **Frame to extent.** Correct: $\|c\|_2^2\le2\|v\|^2$, $\|c\|_1^2\le|U|\|c\|_2^2$, so $\xi(v)\le2k2^{c_{\max}}\|v\|^2$ ([[S1710]]).
- **Greedy recursion.** $c_{Q\cup Q'}\le c_Q+c_{Q'}+a$ is right, and the process terminates. The bound $c_Q\le(m_Q-1)(\tau-1)$ is **only right for integer $\tau$**; see Required fix 1.
- **Part 3.** Correct: $\tau=\lceil3\log_2k\rceil+2$ is an integer $\ge3\log_2k+2$; $m_Q\le1+(\theta'n-\log_2(2k))/(\tau-1)$ gives $c_{\max}\le\theta'n-\log_2(2k)$ and $2k2^{c_{\max}}\le2^{\theta'n}$. The core clause uses the one-class partition (vacuously admissible, Gram $=I$). If $\theta'n<\log_2(2k)$ the class-size hypothesis is never met, so nothing breaks.
- **Part 4 (P4), integer $\tau$.** Correct. A uniform stabilizer state has a uniform Lagrangian. $\Pr[J\subseteq L_t]=\prod_{i<j}(2^{n-i}+1)^{-1}$ by counting ordered isotropic bases ($\prod(2^n-2^i)$ over $\prod(2^{2n-i}-2^i)$). The Gaussian binomial count of $j$-subspaces of $S$ gives $\Pr[\dim(S\cap L_t)\ge j]\le\prod_{m=1}^j(2^m-1)^{-1}\le2^{-j(j-1)/2}$. The union bound over $\binom k2$ pairs even gives $\frac{k^2}22^{-j(j-1)/2}$.
- **Proposition 4 / Description bullets.** (1) From [[S2301]](3), $cn<12\sqrt{k\log_2(2k)}$. Correct. (2) Correct with $\tau=\tau_k$: $c_{\max}>cn-\log_2(2k)$ by part 1, then $m_Q>1+c_Q/(\tau_k-1)$ by part 2. (3) [[S44180]] with $W=W_0$, $C=I$ gives $cn<2W_0+4XY+1$. At fixed $\ell$, $k\le n^3$ and $W_0\le n$: $XY=O(4^\ell\log^2n)$. Correct. The quotient remark ($d(S/K,T/K)=d(S,T)$ in $K^\perp/K$) is right.
- **Small cases.** $k=1$: one class, $U=\{s\}$, $\xi\le2$. $n=1$, $|0\rangle,|+\rangle$, $k=2$: $\tau\ge5>d=1$, so they merge, $c=1\le\min(1,4)$, and $U$ is an orthonormal basis.

### Required fixes

1. **Part 2 of the Statement is false for non-integer $\tau$.** The Statement allows any real $\tau\ge3\log_2k+2$. Merging at $a<\tau$ only gives $a\le\lceil\tau\rceil-1$, not $a\le\tau-1$.
   - Counterexample: $k=2$, $\tau=5.5$ (allowed, since $3\log_22+2=5$), $n=5$, $s_1=|0^5\rangle$, $s_2=|+^5\rangle$. Then $a(L_1,L_2)=d=5<5.5$, so greedy merging must merge. The merged class has $m_Q=2$, $K_Q=0$, $c_Q=5$, while part 2 claims $c_Q\le\min(5,4.5)$.
   - The proof (P3) merges while $a\le\tau-1$ and then asserts that every remaining pair has $a\ge\tau$. That fails when a pair has $\tau-1<a<\tau$, so neither reading of the merge rule proves part 2.
   - Since the Statement is immutable, deprecate S46660 with `superseded_by` and card a successor. Either require $\tau$ to be an integer (then everything is proved as written), or keep $\tau$ real and write $c_Q\le\min(n,(m_Q-1)(\lceil\tau\rceil-1))$.
2. **Part 4 is not proved for non-integer $\tau$, and its $\tau$ is ambiguous.** With $j=n-\tau+1\notin\mathbb Z$, the event $d<\tau$ is $\dim(S\cap L_t)\ge\lfloor j\rfloor$, and P4 bounds $\Pr[\dim\ge j]$ only for integer $j$. The rest of P4 gives the bound with $\lfloor j\rfloor(\lfloor j\rfloor-1)/2$ in the exponent. (A first-moment estimate suggests the stated bound is still true, but nothing proves it.) In the successor, take $\tau$ an integer (or $j=n-\lceil\tau\rceil+1$), and say whether part 4 uses the $\tau$ of part 2 or $\tau=\lceil3\log_2k\rceil+2$ from part 3.
3. **Proof file.** Theorem 2 ("Admissible partitions exist ...") and P3 need the same correction: merge while $a<\tau$ and use $c_{Q\cup Q'}\le c_Q+c_{Q'}+\lceil\tau\rceil-1$. In P4, "$d(S,L_t)<\tau$ means $\dim(S\cap L_t)\ge j$" needs $j$ to be an integer. Corollary 2a and Proposition 4 use the integer $\tau_k$ and need no change.
4. **Description, relation to prior cards.** "the bound is per class" is not a change from [[S45180]]: its proof keeps the invariant $c(C)\le(m(C)-1)\tau$ for every class (I3, from Lemma C), and [[S45860]] already uses "$\mathrm{codim}\,K_Q\le(|Q|-1)T$ for every node". Gluing of far classes framed in their sector sums is Lemma 3 of [[S45300]], at threshold $\log_2(64k^5)$. The successor should say that what is new is the threshold $3\log_2k+2$ with window $[\frac12,\frac32]$, the saving $\tau-1$ per merge at integer $\tau$, and parts 3 and 4. It should also add [[S45300]] to `related`.
5. **Description, counterexample bullet 2.** Say "by parts 1 and 2" (the class size needs part 2), and define $\tau$ there as $\lceil3\log_2k\rceil+2$.

### Optional fixes

- P4: the union bound gives $\frac{k^2}2$, so the factor $k^2$ has a factor 2 to spare.
- P6(3): the inequality is strict, $cn<2W_0+4XY+1$. Say that $W_0\le n$ is used to bound $Y$.
- Proof file: the heading "## Obstruction" appears twice (the second one is empty). Under "Proposed cards", this theorem is suggested as S46661, while the ledger has it as S46660 (and S46661 is the barrier card). Align them when folding.

### Novelty

- Part 1 is the merge scheme of [[S45180]] together with the gluing lemma of [[S45300]]. Each class is framed by the $2^{c_Q}$-element sector bases (Lemma D of [[S45180]]). The threshold improves from $\log_2(16L^2k^2)$, resp. $\log_2(64k^5)$, to $3\log_2k+2$, with window $[\frac12,\frac32]$.
- The per-class codimension bound is in the proof of [[S45180]] and is used in [[S45860]]. No card states it.
- No existing card states parts 3 and 4: EXT_lin on short greedy merge chains, and on random lists with probability $1-k^22^{-j(j-1)/2}$.
- In short, a correct and useful refinement at integer $\tau$, not a new method. The card already says so.

Verdict: Wrong

# 03-referee-s46661

## Referee report: S46661 (Clifford-averaged code restriction loses the codimension in extent)

Referee: fresh-context agent, 2026-12-07. Read: the card, `attacks/auto-S42216-dual-witnesses/README.md#01-agent-dual` (Proposition 3, P2, P4, P5), and [[S2301]] for $\xi=\Lambda_S^2$, the squared least $\ell_1$ weight of a stabilizer decomposition.

### What I checked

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

### Required fixes

None. The Statement is true as written, and the proof in P5 is complete and correct.

### Optional fixes

1. Title: it says the averaging "loses $2^c(1-2^{c-n})^2$". The Statement says "at least". Write "loses at least ...", or better "loses between $2^c(1-2^{c-n})^2$ and $2^c$", using the upper bound above.
2. Proof file, line 8: "loses a factor $2^c$, exactly on every stabilizer state" should read "up to the factor $(1-2^{c-n})^2$".
3. Naming clash. Here "code of codimension $c$" means $\dim K=c$. In the Setting of the proof file and in sibling card S46660, $\mathrm{codim}\,K=n-\dim K$, which is the opposite convention. The card's Statement is unambiguous because it says "isotropic $K$ of dimension $c$". Add one clause to the Description to point out the clash.
4. P5(1): averaging over the signs alone gives $\mathbb E\Pi_C=2^{-c}I$ for every fixed $K$. Neither Clifford invariance nor Schur's lemma is needed. P5(2) can use the one-line trace computation above in place of the sector lemma.
5. Description: for $c=o(n)$ the needed statement is EXT_lin on $n-c$ qubits with a marginally smaller $\theta'$. It is implied by EXT_lin at any $\theta''<\theta'$. So the reduction is circular rather than strictly stronger. One sentence saying so would sharpen the barrier.
6. Proof file: the heading "## Obstruction" appears twice; the second one is empty. Under "Proposed cards" this result is suggested as S46663, but the coordinator carded it as S46661.

### Novelty note

The mechanism is the one in the proof of [[S2301]](1) (Sinha-Lovitz, Lemma 3.4): $v=Pv+2\mathbb E_gQ_gv$ followed by Jensen and Cauchy-Schwarz. An attempt recorded on [[S42216]] (`attacks/auto-S42216-n-aware-conditioning/README.md#04-rebasis`) already observed informally that "the Jensen factor 2 per level cancels the halving of the code". This card makes that observation a theorem, with the exact loss on stabilizer states. The ingredients are standard: $\mathbb E\Pi_C$, the isotropic subspace counts, and $\xi$ of a stabilizer state. No literature claim is needed; the card is a barrier record.

Verdict: Correct

# 04-referee-s46662

## Referee report on S46662 (flat witnesses are short)

Card: `ledger/cards/S46662-flat-witnesses-are-short-stabilizer-fidelity-at-least-3-over-2-to-the-n-plus-2.md`. Proof: `attacks/auto-S42216-dual-witnesses/README.md#01-agent-dual`, Proposition 1 and P1. Cited: [[S2301]] (defines $\xi=\Lambda_S^2$, $\Lambda_S$ the least $\ell_1$ norm of a stabilizer decomposition). Fresh-context referee, no computation.

### What was checked

1. **Design moments.** For a projective $t$-design and any $w$, $\mathbb E_s|\langle s|w\rangle|^{2t}=\|w\|^{2t}\langle e^{\otimes t}|\Pi_{\rm sym}|e^{\otimes t}\rangle/\binom{D+t-1}t=\|w\|^{2t}\binom{D+t-1}t^{-1}$, $e=w/\|w\|$. At $t=2$: $2\|w\|^4/(D(D+1))$; at $t=3$: $6\|w\|^6/(D(D+1)(D+2))$. Both match P1. Multiqubit stabilizer states (uniform over the set, one per ray) are a projective 3-design: the multiqubit Clifford group is a unitary 3-design (Kueng and Gross, Webb, Zhu, 2015), it acts transitively on stabilizer states, and all stabilizers of a state in the Clifford group have the same size, so the uniform measure on the orbit is the pushforward of the uniform measure on the group. A 3-design is a 2-design, so both moments apply. Global phases do not affect $|\langle s|w\rangle|$. Correct.
2. **The inequality chain.** With $x_s=|\langle s|w\rangle|^2\in[0,1]$, $x_s^3\le x_s^2$ pointwise, so $6\|w\|^6/(D(D+1)(D+2))\le2\|w\|^4/(D(D+1))$, and for $w\ne0$ this is $\|w\|^2\le(D+2)/3$. Correct ($w=0$ is trivial).
3. **Fidelity.** $F(\psi)\ge2^{-n}>0$ because the computational basis states are stabilizer states and $\sum_x|\langle x|\psi\rangle|^2=1$. Then $w=\psi/\sqrt{F(\psi)}$ has $|\langle s|w\rangle|=|\langle s|\psi\rangle|/\sqrt{F(\psi)}\le1$ for every $s$ by the definition of $F$ as a maximum, so $w$ is flat, and $\|w\|^2=1/F(\psi)\le(D+2)/3$. Correct. (Directly: $\mathbb E x^3\le F\,\mathbb E x^2$ for unit $\psi$ gives the same bound; the 2-design alone, $\mathbb E x^2\le F\,\mathbb E x$, gives only $F\ge2/(D+1)$.)
4. **Dual form of extent.** $\Lambda_S$ is the gauge of $B=$ the absolutely convex hull (complex coefficients) of $\mathrm{Stab}_n$; $B$ is compact, convex, balanced under complex phases, and absorbing (stabilizer states span). Its dual norm is $\sup_{b\in B}|\langle w|b\rangle|=\max_s|\langle s|w\rangle|$, and by the bipolar theorem in finite dimension $\Lambda_S(v)=\max\{|\langle w|v\rangle|:\max_s|\langle s|w\rangle|\le1\}$. Because $B$ is balanced, the real-part and modulus versions agree. This is the standard dual characterization (Bravyi, Browne, Calpin, Campbell, Gosset, Howard 2019; Regula 2018). [[S2301]] does not state it, so the card relies on it as standard. Then $\xi(v)\le\max_{w\in\mathcal W_n}\|w\|^2\|v\|^2\le\frac{D+2}3\|v\|^2$ by Cauchy-Schwarz. Correct.
5. **The three statements are equivalent.** $\sup_{v\ne0}\xi(v)/\|v\|^2=\max_{w\in\mathcal W_n}\|w\|^2=\max_\psi1/F(\psi)$: the first equality is the duality with the order of the two maxima swapped; for the second, $\psi/\sqrt{F(\psi)}$ is flat, and a flat $w\ne0$ has $F(w/\|w\|)\le1/\|w\|^2$. So "Hence" in the Statement is accurate, and the extent bound carries no information beyond the fidelity bound.
6. **The case $n=1$.** On the Bloch sphere $F(\psi)=(1+\max_i|r_i|)/2$, minimized at a face direction $r=(1,1,1)/\sqrt3$: $\max_\psi1/F=2/(1+3^{-1/2})\approx1.268<4/3$. By item 5 this is also the largest one-qubit $\xi(v)/\|v\|^2$. Directly: with $s_x,s_y,s_z$ the three nearest stabilizer states, $\sum_i|s_i\rangle\langle s_i|$ has top eigenvalue $\lambda=(3+\sqrt3)/2$ with eigenvector the face state, which gives a decomposition of $\ell_1$ norm $3\sqrt F/\lambda=1/\sqrt F$. So $\xi(\text{face})=1/F(\text{face})$. The check in P1 is right.
7. **The rest of the Description.** "A maximizing witness of the span extent has $\|w\|^2\ge\xi_V$" is right: $\xi_V=\|P_Vw_*\|^2\le\|w_*\|^2$, and the maximum exists because $\mathcal W_n$ is compact. That $\mathcal W_n$ is bounded follows from the Proposition itself, or from the fact that stabilizer states span. The comment on moments of order at most 3 is a heuristic and not part of the Statement.

The Statement is true as written, and the proof is complete.

### Required fixes

None.

### Optional fixes

1. In the Description, the sentence on $n=1$ should say what "the true maximum" is the maximum of: "against $\max_\psi1/F(\psi)=\max_v\xi(v)/\|v\|^2=2/(1+3^{-1/2})\approx1.268$, attained at the face state".
2. Cite the dual form of extent (Bravyi et al. 2019, or Regula 2018), or add one line in P1 (the bipolar argument of item 4). [[S2301]] defines $\xi$ but does not give the dual form.
3. Record the equivalence of item 5 in the Description: the three conclusions are one statement, $\sup_v\xi(v)/\|v\|^2=\max_\psi1/F(\psi)\le(2^n+2)/3$.
4. Optional remark on sharpness. Haar-random $\psi$ have $1/F(\psi)\approx2^n/(c\,n^2)$, a union-type heuristic over the $2^{n^2/2+O(n)}$ stabilizer states. So the worst case lies between about $2^n/n^2$ and $(2^n+2)/3$, and the factor $1/3$ is not known to be the truth.

### Novelty

The argument takes two lines from the 3-design property. It is the same move that gives $F\ge2/(D+1)$ from the 2-design property, which is folklore. I recall, with moderate confidence (about 60 to 70 percent, from memory, no search), that Liu and Winter, "Many-body quantum magic" (arXiv:2010.13817, PRX Quantum 2022), prove exactly this upper bound on the min-relative entropy of magic, $D_{\min}(\psi)=-\log_2F(\psi)\le\log_2\frac{2^n+2}3$, using the 3-design property of stabilizer states. They compare it with Haar-random states at about $n-2\log_2n$ to argue it is nearly tight. I do not recall it in Bravyi et al. 2019, Howard and Campbell, or Kueng and Gross, but those papers supply the ingredients: the dual form of extent, $\xi\ge1/F$, and the 3-design property. The bound on the maximal extent then follows by item 5. Recommendation: in the Description, call it known or folklore and cite Liu and Winter as the likely source, to be checked before anyone calls it new. The card's current hedge ("Likely folklore ... not checked") is accurate. Novelty does not affect the verdict.

Verdict: Correct

# 05-referee-s46663

## Referee report on S46663 (fresh context, 2026-12-07)

Card: `ledger/cards/S46663-merge-frames-at-integer-threshold-...md`. Proof: `README.md#01-agent-dual`, sector lemma, Theorem 2, Corollary 2a, Proposition 4, proofs P2, P3, P4, P6. I did not read the other referee files.

### What I checked

- **Sector lemma (P2).** The left and right kernels of the pairing are $A=K_1\cap K_2^\perp$ and $B=K_2\cap K_1^\perp$, so $\dim K_1-\dim A=\dim K_2-\dim B=a$. The dual bases $p_i,q_j$ with $\omega(p_i,q_j)=\delta_{ij}$ exist. $\Pi_A$ and $\Pi_B$ commute with every $P_i,Q_j$ and with each other, so $\Pi_1\Pi_2=\Pi_A\Pi_B\cdot X$ with $X$ commuting with $\Pi_A\Pi_B$. On the range $R\ne0$, the $P_i,Q_i$ generate a Pauli group on $a$ qubits in which $-I$ acts as $-1$. Its unique irreducible representation gives $R\cong(\mathbb C^2)^{\otimes a}\otimes R'$ and norm $\prod_i|\langle\pm|0/1\rangle|=2^{-a/2}$. Dimension: on the spanning set $A\cup B\cup\{p_i\}\cup\{q_j\}$ the form has rank $2a$, so $\dim(K_1+K_2)=\dim R_0+2a$. The $p_i$ are independent modulo $R_0$ (pair with $q_j$), so $R_0+\mathrm{span}\{p_i\}$ is isotropic of dimension $\dim R_0+a\le n$. Hence $\dim(K_1+K_2)\le n+a$. Correct. This agrees with Lemmas A and C of [[S45180]].
- **Class frame.** For a basis of $M_Q$ extending one of $K_Q$, with matching Hermitian representatives, the $M_Q$-states with a fixed character on $K_Q$ number $2^{c_Q}$. They are orthonormal and lie in a sector of dimension $2^{c_Q}$, so they form an orthonormal basis of it. Each list state lies in exactly one sector of its class, so $\sum_Qs_Q\le k$ and $|U|=\sum_Qs_Q2^{c_Q}\le k2^{c_{\max}}$. Correct.
- **Cross blocks and the Schur test.** $\|B_Q^*B_{Q'}\|=\|P_{A_Q}P_{A_{Q'}}\|$. The bound "norm at most the Frobenius norm of the matrix of block norms" is right, and gives $\sqrt{s_Qs_{Q'}}2^{-\tau/2}$. The block Schur test (norm at most that of the symmetric nonnegative matrix of block norms, which is at most its largest row sum) is right. Cauchy-Schwarz with $|\mathcal Q|\le k$ (classes partition the distinct Lagrangians) gives a row sum of at most $2^{-\tau/2}k^{3/2}$. Also $2^{-\tau/2}k^{3/2}\le\frac12$ is equivalent to $\tau\ge3\log_2k+2$, so the hypothesis implies it, with equality possible, e.g. $k=8,\tau=11$. A repeated ray across classes would give an off-diagonal entry of modulus $1>\frac12$, so $U$ is a set without repetitions, as the Statement needs.
- **Frame to extent.** $v=\sum_uc_uu$ with $\|v\|^2=c^*Gc\ge\frac12\|c\|_2^2$, and $\xi(v)\le\|c\|_1^2\le|U|\,\|c\|_2^2\le2|U|\,\|v\|^2$. Correct (this is [[S1710]]).
- **Greedy recursion.** $c_{Q\cup Q'}=n-\dim K_Q-\dim K_{Q'}+\dim(K_Q+K_{Q'})\le c_Q+c_{Q'}+a$. Since $a$ and $\tau$ are integers, $a<\tau$ gives $a\le\tau-1$. Induction gives $(m_Q+m_{Q'}-1)(\tau-1)$; the cap $c_Q\le n$ is trivial. Every merge lowers the number of classes, and the final partition is admissible by the stopping rule. This holds for every merge order. Correct.
- **Part 3.** $\tau=\lceil3\log_2k\rceil+2$ is an admissible integer, and $\tau-1\ge1$. A class bound $m_Q\le1+(\theta'n-\log_2(2k))/(\tau-1)$ gives $c_Q\le\theta'n-\log_2(2k)$, so $2k2^{c_{\max}}\le2^{\theta'n}$. The clause is vacuous when $\theta'n<\log_2(2k)$. The common-core clause is the one-class partition, which is vacuously admissible. Correct.
- **Part 4.** Each Lagrangian carries $2^n$ states, so $L_t$ is uniform. Counting ordered isotropic bases ($\prod_{i<j}(2^{2n-i}-2^i)$) against bases inside a Lagrangian ($\prod_{i<j}(2^n-2^i)$) gives $\prod_{i<j}(2^{n-i}+1)^{-1}$; the double count is valid by transitivity on isotropic $j$-subspaces. The Gaussian binomial gives $\prod_{m=1}^j(2^m-1)^{-1}\le2^{-j(j-1)/2}$, since $2^m-1\ge2^{m-1}$. Also $d<\tau$ is equivalent to $\dim(S\cap L_t)\ge j$, and the union bound over $\binom k2\le k^2/2$ pairs is valid, conditioning on one state of each pair. On the good event, all Lagrangians are distinct and pairwise at $d=a\ge\tau$, so the greedy procedure makes no merge: all classes are singletons, $c_{\max}=0$, and $\xi\le2k$. Hand check at $n=2$, $j=1$: the exact probability is $7/15$, against the bound $3/5$. Correct.
- **Small cases.** At $k=1$: $\tau\ge2$, one class, $|U|=1$, $\xi\le2$; part 4 has no pairs. At $n=1$ with $|0\rangle,|+\rangle$: $k=2$, $\tau\ge5$, $a=1$, merge, $c=1=\min(1,4)$, $U=\{|0\rangle,|1\rangle\}$ with identity Gram matrix, and the bound $8\ge$ the true value. With $\tau$ not tiny ($k=8$, $\tau=11$, $n=20$): two Lagrangians at $d=10$ merge to $c=10=(2-1)(\tau-1)$, so part 2 is tight. At $a=11$ the cross block is at most $4\cdot2^{-5.5}<0.09$.
- **Description: counterexample bullets.** Bullet 1 follows from [[S2301]](3): $cn<12\sqrt{k\log_2(2k)}$. Bullet 2: part 1 gives $c_{\max}>cn-\log_2(2k)$, then part 2 applies. Bullet 3: [[S44180]] with per-state bound $W_0=\max_iW(s_i)$ and $C=I$ gives $\log_2\xi\le1+2W_0+4XY$. At fixed $\ell$ and $k\le n^3$ that is $W_0\ge cn/2-O(4^\ell\log^2n)$. All correct. Quotient remark: $d(S,T)$ for $S,T\supseteq K_Q$ is the same in $K_Q^\perp/K_Q$. True.

### Required fixes

1. Description, "New here", first item. The bound "threshold $3\log_2k+2$ with window $[\frac12,\frac32]$" is not new. It is Lemma 4 of the [[S45860]] proof file (gluing at a general real threshold $T$, window widened by $R=\beta k^{3/2}2^{-T/2}$, by the same Cauchy-Schwarz with $q\le k$), taken at $\beta=1$ (orthonormal class frames) and $T=\tau$. The [[S45860]] card itself shows the factor $\frac32k^{3/2}2^{-T/2}$. Replace the item with: "the instance $\beta=1$, $T=3\log_2k+2$ of the gluing Lemma 4 of [[S45860]] (Lemma 3 of [[S45300]] at a general threshold), stated for an arbitrary admissible partition". Also cite [[S45860]]'s per-node bound (its Lemma 2), not only I3 of [[S45180]], as the source of the per-class codimension invariant.

### Optional fixes

1. Proof file, Corollary 2a: it states failure probability $k^22^{-j(j-1)/2}$, while P4 and the card have $\frac{k^2}22^{-j(j-1)/2}$. Use the latter in both.
2. Proof file, Remark after P3: [[S45180]]'s proof keeps the per-class invariant I3, and [[S45860]] Lemma 2 states $\mathrm{codim}\,K_Q\le(|Q|-1)T$ for every node. "S45180 states only the worst case" is true of its card statement only; say so.
3. Description, counterexample bullet 3: add "at fixed block size $\ell$ and $k\le n^3$", the regime in which P6(3) gives $W_0\ge cn/2-O(4^\ell\log^2n)$.
4. Description, quotient remark: label "merging again at a smaller threshold does not help" as a heuristic. Only the invariance of distances is proved, and a threshold set by the smaller class size $k_Q$ is a different scheme.
5. Statement part 4 says "$\tau$ is as in part 2". It means the integer $\tau$ of the preamble, since part 2 fixes no particular $\tau$. This is harmless; the Statement cannot be changed anyway.

### Novelty note

Every ingredient is in refereed cards: the sector lemma and codimension lemma ([[S45180]] Lemmas A, C), the per-class invariant ([[S45180]] I3, [[S45860]] Lemma 2), and the gluing bound $k^{3/2}2^{-T/2}$ ([[S45860]] Lemma 4, [[S45300]] Lemma 3). New, and correct:
- the saving $\tau-1$ per merge at integer $\tau$ (Lemma 2 of [[S45860]] at real $T$ gives only $c<(m-1)T$);
- the formulation for an arbitrary admissible partition with the cap $c_Q\le n$;
- the application to extent (part 3);
- the random-list statement (part 4), not found in the cited cards.

"A refinement, not a new method" is accurate. The Statement is true as written.

Verdict: Correct with fixes
