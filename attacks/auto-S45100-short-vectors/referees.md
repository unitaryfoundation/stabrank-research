# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 05-referee-s45900

## Referee report on S45900 (Pauli descent on the Barnes-Wall lattice)

Referee: fresh-context agent, 2026-12-04. Proof checked: `attacks/auto-S45100-short-vectors/README.md`, section "02 Pauli descent" (Lemma 2.1, the Parseval line, Lemma 2.2). Input taken as given: [[S45101]] parts 1-3 (refereed). Every step below was redone by hand.

### Part 1

- $\varphi^2=(1+i)^2=2i$, so $-i\varphi^2=2$. Hence $\varphi/2=\varphi/(-i\varphi^2)=-1/(i\varphi)=i/\varphi$.
- So $\varphi P_-b=\varphi(I-Q)b/2=(i/\varphi)(I-Q)b=-(i/\varphi)(Q-I)b$. The README and the card write $(i/\varphi)(Q-I)b$: the sign is off. Harmless, since $L_n=-L_n$ (Optional fix 1).
- $L_n$ is a $\mathbb Z[i]$-module: $L_0=\mathbb Z[i]$, and if $L_{n-1}$ is one, then $\lambda(a,a+\varphi c)/\sqrt2=(\lambda a,\lambda a+\varphi\lambda c)/\sqrt2$ and sums stay in the recursion form. Not stated in [[S45101]], but a one-line induction (Optional fix 2).
- [[S45101]](2) gives $(Q-I)b=\varphi u$ with $u\in L_n$, so $\varphi P_-b=-iu\in L_n$. For $P_+$ apply this to $-Q$, which [[S45101]](2) covers (sign $\pm1$).
- $t_\pm=2\|P_\pm b\|^2=|\varphi|^2\|P_\pm b\|^2=\|\varphi P_\pm b\|^2$, which is $0$ or a norm of a nonzero lattice vector. $t_++t_-=2(\|P_+b\|^2+\|P_-b\|^2)=2N$ by orthogonality of $V_\pm$, and $q_Q=\|P_+b\|^2-\|P_-b\|^2=(t_+-t_-)/2$. Correct.

### Part 2

- $s=\varphi P_-b\in L_n$ by part 1. $(1+\eta)s+\eta(R-I)s=s+\eta Rs=(I+\eta R)s=\varphi p$. Checked.
- $1+\eta$ for $\eta=1,-1,i,-i$ is $2,0,\varphi,1-i$, and $2=-i\varphi^2$, $1-i=-i\varphi$: all in $\varphi\mathbb Z[i]$. So $(1+\eta)s\in\varphi L_n$ (module), $\eta(R-I)s\in\varphi L_n$ by [[S45101]](2), hence $\varphi p\in\varphi L_n$ and $p\in L_n$. Membership does not even need $RQ=-QR$.
- $RQ=-QR$ gives $RP_-=P_+R$, so $RP_-b\in V_+\perp V_-\ni P_-b$. With $R$ unitary, $\|p\|^2=\|P_-b\|^2+\|RP_-b\|^2=2\|P_-b\|^2=t_-$. Correct.
- $b-p=P_+b-\eta RP_-b$. Expanding, $\|b-p\|^2=\|P_+b\|^2+\|RP_-b\|^2-2\mathrm{Re}\langle P_+b,\eta RP_-b\rangle$. With the inner product linear in the second slot the last term is $2\mathrm{Re}(\eta w_R)$, and $\|P_+b\|^2+\|P_-b\|^2=N$. So $\|b-p\|^2=N-2\mathrm{Re}(\eta w_R)$. Correct. (The README cites "$P_+b\perp P_-b$" for this step; what is used is unitarity of $R$ plus $\|P_+b\|^2+\|P_-b\|^2=N$. Fine.)

### Part 3

- The hypothesis $P_+b\ne0\ne P_-b$ forces $Q\ne\pm I$, so an anticommuting $R_0$ exists.
- If $R$ anticommutes with $Q$, then $C=R_0R$ commutes with $Q$ and is a Pauli up to a phase in $\{\pm1,\pm i\}$; conversely $R_0C$ anticommutes for each commuting $C$, and some phase multiple of it is a Hermitian Pauli. Phases do not change spans or the existence of a nonzero $w_R$.
- Conjugating by any unitary taking $Q$ to $Z_1$ (only linear algebra is used here, so the lattice plays no role): the commuting Paulis are $I\otimes P'$, $Z\otimes P'$, acting on $V_-=|1\rangle\otimes\mathbb C^{2^{n-1}}$ as $\pm P'$. The $4^{n-1}$ Paulis $P'$ span $\mathrm{End}(\mathbb C^{2^{n-1}})$, so $\{CP_-b\}$ spans $V_-$ when $P_-b\ne0$. Then $\{RP_-b\}$ spans $R_0V_-=V_+$ ($R_0$ unitary, $R_0V_-\subseteq V_+$, equal dimensions).
- $0\ne P_+b\in V_+$ is not orthogonal to all of $V_+$, so some $w_R\ne0$.
- Multiplying by $\eta\in\{\pm1,\pm i\}$ rotates $\arg w_R$ by multiples of $\pi/2$; a closed arc of length $\pi/2$ meets every coset, so $\arg(\eta w_R)\in[-\pi/4,\pi/4]$ is attainable, giving $\mathrm{Re}(\eta w_R)\ge|w_R|\cos(\pi/4)=|w_R|/\sqrt2>0$. With part 2, $\|b-p\|^2\le N-\sqrt2|w_R|<N$. Correct.

### Part 4

- The $4^n$ Hermitian Paulis up to sign satisfy $\mathrm{tr}(PP')=2^n\delta_{PP'}$, so $\{P/2^{n/2}\}$ is an orthonormal basis of $M_{2^n}(\mathbb C)$ for $\langle A,B\rangle=\mathrm{tr}(A^*B)$.
- For $A=bb^*$: $\mathrm{tr}(Pbb^*)=b^*Pb=q_P$ (real), and $\|A\|_{HS}^2=\mathrm{tr}((bb^*)^2)=(b^*b)^2=N^2$. Parseval: $\sum_Pq_P^2/2^n=N^2$, i.e. $\sum_Pq_P^2=2^nN^2$, matching the README's $2^n\mathrm{tr}((bb^*)^2)$.
- $q_I=N$, so $\sum_{Q\ne I}q_Q^2=(2^n-1)N^2$. The sign choice of each $Q$ does not affect $q_Q^2$. Correct.

### Part 5

- Eigenvector: $|q_Q|\le\|b\|\|Qb\|=N$, with equality in Cauchy-Schwarz iff $Qb=\lambda b$; $Q$ is Hermitian unitary, so $\lambda=\epsilon_Q\in\{\pm1\}$. Correct.
- Commutation: if $QQ'=-Q'Q$ then $\epsilon\epsilon'b=QQ'b=-Q'Qb=-\epsilon\epsilon'b$, so $b=0$. Correct.
- Maximal stabilizer group. The README's "with $I$, they form $2^n$ commuting Paulis, the stabilizer group of some $\sigma$" is terse about closure and $-I$; here is the complete argument, which uses only what the README states. Let $G$ be the set of Pauli operators (any phase) with $gb=b$. It is a group. Each $g\in G$ is $\pm P$ with $P$ Hermitian (from $i^kPb=b$ and $Pb=i^{-k}b$ with eigenvalues $\pm1$), $G$ is abelian by the commutation step, and $-I\notin G$ since $b\ne0$. Then $\Pi=|G|^{-1}\sum_{g\in G}g$ is the orthogonal projector onto the joint fixed space, and $\mathrm{tr}\,\Pi=2^n/|G|$ because $\mathrm{tr}\,g=0$ for $g\ne I$. Since $b\in\mathrm{range}\,\Pi$, $|G|\le2^n$. The $2^n-1$ given classes give the distinct elements $\epsilon_QQ\in G$, and with $I$ that is $2^n$ elements. So $|G|=2^n$, these elements are all of $G$ (closure is automatic), and $\mathrm{range}\,\Pi$ is one-dimensional: it is spanned by a unit stabilizer state $\sigma$, and $b=\lambda\sigma$.
- Rounding: [[S45101]](3) gives $s=\theta\sigma\in L_n$, $|\theta|=1$, so $b=cs$ with $c=\lambda\theta^{-1}$. For $m\in\mathbb Z[i]$ nearest to $c$, $|c-m|^2\le1/4+1/4=1/2$. Then $(c-m)s=b-ms\in L_n$ (module) has squared norm $|c-m|^2\le1/2<1$, so it is $0$ by [[S45101]](1), and $c=m\in\mathbb Z[i]$ since $s\ne0$. So $N=|c|^2$ is a sum of two integer squares. Correct.
- Reading of "distinct non-identity $Q$". Read as classes up to sign, as part 4 says explicitly, the proof above applies. Read as signed operators other than $\pm I$, it still holds: a non-maximal $G$ has $|G|\le2^{n-1}$ and so at most $2(2^{n-1}-1)=2^n-2<2^n-1$ signed non-identity fixers or anti-fixers. Only the reading that lets $-I$ count as "non-identity" breaks it. Then at $n=1$ the single choice $Q=-I$ qualifies for every $b$, e.g. $b=(1,2+i)/\sqrt2\in L_1$ ($a=1$, $c=1$), which is not a multiple of a stabilizer state. The intended reading is clear from part 4 (Optional fix 3).

### Hand check at $n=1$

- $b=\varphi(1,i)/\sqrt2=(1+i,i-1)/\sqrt2$: $a=1+i$, $\varphi c=-2$, $c=-1+i$, so $b\in L_1$, and $N=2$. With $Q=Z$, $R=X$: $t_+=t_-=2$, $w=\overline{(1+i)}(i-1)/2=i$. $p=(\eta(i-1),i-1)/\sqrt2$ has $c=i(1-\eta)\in\mathbb Z[i]$ and $\|p\|^2=2=t_-$. Formula $\|b-p\|^2=2-2\mathrm{Re}(i\eta)$ gives $0,4,2$ for $\eta=-i,i,1$; direct computation gives $|1+i-\eta(i-1)|^2/2=0,8/2,4/2$. Agrees, and $\eta=-i$ returns $p=b$.
- $b=(1,2+i)/\sqrt2$, $N=3$, $Q=Z$, $R=X$: $t_+=1$, $t_-=5$, $q_Z=-2=(1-5)/2$, $w=(2+i)/2$. $p=(\eta(2+i),2+i)/\sqrt2\in L_1$ since $1-\eta\in\varphi\mathbb Z[i]$; $\|p\|^2=5$. $\|b-p\|^2$: $\eta=1$ gives $|{-1-i}|^2/2=1$ and $3-2=1$; $\eta=-i$ gives $|2i|^2/2=2$ and $3-1=2$. Agrees.
- Part 4 for the same $b$: $q_X=2\mathrm{Re}(\bar b_0b_1)=2$, $q_Y=2\mathrm{Im}(\bar b_0b_1)=1$, $q_Z=-2$; $4+1+4=9=(2^1-1)N^2$. Agrees.

### Fixes

Required: none.

Optional:
1. Sign in part 1 (card Description and README Lemma 2.1(a)): $\varphi P_-b=(i/\varphi)(I-Q)b=-(i/\varphi)(Q-I)b$. Membership is unaffected.
2. Say in one line that $L_n$ is a $\mathbb Z[i]$-module (induction on the recursion); parts 1, 2 and 5 use it.
3. In the Description of part 5, say "distinct up to sign, as in part 4" (the Statement is immutable; the Description is not). Also replace "with $I$, they form $2^n$ commuting Paulis" by the fixer-group argument above ($G$ abelian, $-I\notin G$, $\mathrm{tr}\,\Pi=2^n/|G|\ge1$), which settles closure and maximality in one line.
4. Lemma 2.1(c): cite unitarity of $R$ and $\|P_+b\|^2+\|P_-b\|^2=N$ rather than "$P_+b\perp P_-b$".

### Verdict

All five parts of the Statement are proved by the cited proof, with minor presentation fixes only.

Correct

# 06-referee-s45901

## Referee report: S45901

Card: `ledger/cards/S45901-Barnes-Wall-vectors-of-norm-at-most-3-2-are-stabilizer-or-two-term-and-satisfy-BWX-with-A-1.md`.
Proof: `attacks/auto-S45100-short-vectors/README.md`, sections 02 and 03 (Theorem 3.1, Corollary 3.2).
Taken as given: the Statements of S45900, S45101, S45740, S45741, and Nebe (arXiv:2603.23133, Thm 3.3): no squared norm of $L_n$ in $(1,3/2)$.

### Part 1 ($N=1$)

- By S45900(1), $t_\pm=\|\varphi P_\pm b\|^2$ is $0$ or a norm of $L_n$, hence in $\{0\}\cup[1,\infty)$ by S45101(1), and $t_++t_-=2$. If $t_+\ge1$ and $t_-\ge1$ then both equal $1$. So $(t_+,t_-)\in\{(0,2),(1,1),(2,0)\}$ and $q_Q=(t_+-t_-)/2\in\{0,\pm1\}$. Checked.
- Parseval, S45900(4): $\sum_{Q\ne I}q_Q^2=(2^n-1)N^2=2^n-1$, each term $0$ or $1$, so exactly $2^n-1$ Paulis (up to sign) have $|q_Q|=1=N$. I rechecked the identity: $\{Q/2^{n/2}\}$ is an orthonormal Hilbert–Schmidt basis, so $\sum_Q|\mathrm{tr}(Q\,bb^*)|^2=2^n\|bb^*\|_{HS}^2=2^nN^2$, and $q_I=N$. Checked.
- S45900(5): $b=c\,s$ with $c\in\mathbb Z[i]$ and $s\in L_n$ a lattice phase of a unit stabilizer state, so $|c|^2=N=1$ and $c$ is a unit. Then $b$ is a stabilizer vector in the sense of S45740 ($b\in L_n$, $b=\theta\sigma$, $|\theta|=1$). Checked.
- $n=0$: no Paulis, $L_0=\mathbb Z[i]$, and $b$ is a unit. Trivially fine.
- Nebe's gap is not used here, as the card says. Checked.

### Part 2 ($N=3/2$)

**Split list.** $t_++t_-=3$, each $t_\pm\in\{0,1\}\cup[3/2,\infty)$ by S45101(1) and the gap. Enumerating:
- $t_+=0\Rightarrow t_-=3$; $t_+=1\Rightarrow t_-=2$ (allowed);
- $t_+\ge3/2$: then $t_-=3-t_+\le3/2$, and $t_-\in\{0,1\}\cup\{3/2\}$ gives $t_+\in\{3,2,3/2\}$;
- $t_+\in(0,1)\cup(1,3/2)$ is excluded directly.

So $(t_+,t_-)\in\{(0,3),(1,2),(3/2,3/2),(2,1),(3,0)\}$ and $q_Q\in\{\mp3/2,\mp1/2,0\}$, as stated. The proof file's case check ($t_+\in(3/2,2)$, $(1,3/2)$, $(2,3)$) covers the same ground. Checked.

**Parseval count.** If no $|q_Q|=1/2$, then $q_Q^2\in\{0,9/4\}=\{0,N^2\}$, and $\sum_{Q\ne I}q_Q^2=(2^n-1)\cdot9/4$ forces exactly $2^n-1$ Paulis with $|q_Q|=N$. S45900(5) then makes $N=|c|^2$ with $c\in\mathbb Z[i]$, an integer, but $N=3/2$. Contradiction. Checked.

**Descent.** Some $Q$ has $|q_Q|=1/2$; replacing $Q$ by $-Q$ (still a Hermitian Pauli, it swaps $P_\pm$) gives $q_Q=1/2$, so $(t_+,t_-)=(2,1)$ and both halves are nonzero. S45900(2) gives $p=(I+\eta R)P_-b\in L_n$ with $\|p\|^2=t_-=1$ for every anticommuting $R$ and every $\eta$, and S45900(3) picks $R,\eta$ with $\|b-p\|^2<3/2$. I rechecked the norm formula: $b-p=P_+b-\eta RP_-b$, both terms in $V_+$, with $\|RP_-b\|=\|P_-b\|$, so $\|b-p\|^2=\|P_+b\|^2+\|P_-b\|^2-2\mathrm{Re}(\eta\langle P_+b,RP_-b\rangle)=N-2\mathrm{Re}(\eta w_R)$; and $\eta$ rotates the inner product into $|\arg|\le\pi/4$, so the real part is positive.

**Use of the gap.** $b-p\in L_n$, and $b-p\ne0$ because $\|b\|^2=3/2\ne1=\|p\|^2$. So $\|b-p\|^2\in[1,3/2)$ by S45101(1), hence $=1$ by the gap. The gap is used exactly twice in part 2: in the split list and here. Checked.

**Two-term.** $p$ and $r=b-p$ are lattice vectors of norm $1$; part 1 makes them stabilizer vectors, so $b=p+r$ is two-term in the sense of S45740. Checked.

**Normal form and extent.** S45740(3) applied to $b$ gives $U,\theta,k\in\{3,4\}$ and $v\in\{v_*,\overline{v_*},b_0\}$ with $Ub=\theta\,v\otimes|0^{n-k}\rangle$. S45740(4) gives $\xi(v_*)=\xi(\overline{v_*})=18/5$ and $\xi(b_0)=4$. Transfer to $b$:
- Cliffords permute stabilizer states, and unit phases do not change $\ell_1$ costs, so $\xi(b)=\xi(v\otimes|0^{n-k}\rangle)$.
- $\xi(v\otimes|0\rangle)\le\xi(v)$: tensor a decomposition of $v$ with $|0\rangle$.
- $\xi(v)\le\xi(v\otimes|0\rangle)$: apply $I\otimes\langle0|$ to a decomposition $\sum_ic_i\phi_i$; each $(I\otimes\langle0|)\phi_i$ is $0$ or $\alpha_i\psi_i$ with $\psi_i$ a stabilizer state and $|\alpha_i|\in\{1,1/\sqrt2\}$, so the cost does not grow.

Both values refer to the unnormalized extent of S2301, consistent with $\|v_*\|^2=\|b_0\|^2=3/2$ (I checked $\|v_*\|^2=2+2\mathrm{Re}(e^{3\pi i/4}2^{-3/2})=3/2$). So $\xi(b)\in\{18/5,4\}$. Checked.

### Part 3 (products)

$b\ne0$ forces every $b_j\ne0$, so $\|b_j\|^2\ge1$ by S45101(1), and $\|b_j\|^2\le3/2$ with the gap leaves $\|b_j\|^2\in\{1,3/2\}$. Parts 1 and 2 make each $b_j$ a stabilizer vector or a two-term vector of $L_{n_j}$, which is exactly the hypothesis of S45741, and S45741 gives $\xi(b)\le\|b\|^{2C_2}$. Checked.

So part 3 uses the gap a third time, directly, to exclude factor norms in $(1,3/2)$; it also uses it through part 2. The proof file says this (input paragraph of section 03 and the sentence before the display). The card's Description (3) does not (see Required fixes). The Statement's closing sentence names only part 2 as resting on Nebe; it is not false (part 3 rests on it through part 2), but it is incomplete.

### Description

- (1): matches the proof. Correct.
- (2): correct. Two small omissions: "some $Q$ has $(t_+,t_-)=(2,1)$" is after replacing $Q$ by $-Q$; and "$0<\|b-p\|^2$" needs $b\ne p$, which holds since $\|b\|^2\ne\|p\|^2$. "Hence $=1$ by the gap" also uses the minimum S45101(1).
- (3): "By parts 1 and 2 every factor is a stabilizer vector or a two-term vector" skips the step that a factor of norm at most $3/2$ has norm exactly $1$ or $3/2$ (minimum plus gap). The conclusion is right; the sentence's justification is incomplete.
- "For BWX": part 3 does prove BWX with $A=1$, $C=C_2$ on that class, for every $n$; S45743 ($b_0^{\otimes m}\in L_{4m}$, norm $(3/2)^m$, extent $4^m$) shows $C_2$ cannot be lowered on that class, since $b_0^{\otimes m}$ is a product of lattice vectors of norm $3/2$. Correct.
- "A lattice vector that forces $C^*>C_2$ must have a tensor factor of norm at least $7/4$": the intended meaning is right. By part 3, such a vector is not a product of lattice vectors of norm at most $3/2$, so every factorization into lattice vectors has a factor of squared norm above $3/2$, hence at least $7/4$ by CHHY (norms in $(1,2)$ are $2-2^{-k}$). As worded, "has a tensor factor" is trivially true ($m=1$) and "factor" should be "lattice factor": a tensor factor of a lattice vector need not be a lattice vector. Optional rewording.
- "Part 1 is the known description of the minimal vectors (Nebe–Rains–Sloane; Kliuchnikov–Schönnenbeck)": consistent with what I know; I did not check the citations.
- Novelty and Evidence: consistent with section 04 of the proof file (two classes at norm $3/2$, fidelities $3/8$ and $5/12$). The fidelity values come from S45740(4) and its Evidence, not from part 2 itself; "as part 2 predicts" is slightly loose but harmless.

### Required fixes

1. Description (3): add that every nonzero lattice vector of squared norm at most $3/2$ has squared norm $1$ or $3/2$ (S45101(1) and Nebe's gap), before invoking parts 1 and 2. Also add one Description line saying that part 3, like part 2, rests on Nebe's theorem; the Statement's last paragraph names only part 2 and cannot be edited.

### Optional fixes

1. Description (2): say "replacing $Q$ by $-Q$" before $(t_+,t_-)=(2,1)$, and give the reason $b\ne p$ ($\|b\|^2\ne\|p\|^2$) for $\|b-p\|^2>0$.
2. Description (2): one line for the extent transfer under $v\mapsto v\otimes|0\rangle$ (tensoring a decomposition one way, $I\otimes\langle0|$ the other way), as the proof file's Corollary 3.2 does.
3. "For BWX": reword to "is not a tensor product of lattice vectors of norm at most $3/2$; in every factorization into lattice vectors some factor has squared norm at least $7/4$", and write "squared norm" throughout.
4. Evidence: "with fidelity $3/8$ and $5/12$, the two classes of S45740" instead of "as part 2 predicts".

Correct
