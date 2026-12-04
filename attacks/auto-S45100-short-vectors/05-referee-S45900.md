# Referee report on S45900 (Pauli descent on the Barnes-Wall lattice)

Referee: fresh-context agent, 2026-12-04. Proof checked: `attacks/auto-S45100-short-vectors/README.md`, section "02 Pauli descent" (Lemma 2.1, the Parseval line, Lemma 2.2). Input taken as given: [[S45101]] parts 1-3 (refereed). Every step below was redone by hand.

## Part 1

- $\varphi^2=(1+i)^2=2i$, so $-i\varphi^2=2$. Hence $\varphi/2=\varphi/(-i\varphi^2)=-1/(i\varphi)=i/\varphi$.
- So $\varphi P_-b=\varphi(I-Q)b/2=(i/\varphi)(I-Q)b=-(i/\varphi)(Q-I)b$. The README and the card write $(i/\varphi)(Q-I)b$: the sign is off. Harmless, since $L_n=-L_n$ (Optional fix 1).
- $L_n$ is a $\mathbb Z[i]$-module: $L_0=\mathbb Z[i]$, and if $L_{n-1}$ is one, then $\lambda(a,a+\varphi c)/\sqrt2=(\lambda a,\lambda a+\varphi\lambda c)/\sqrt2$ and sums stay in the recursion form. Not stated in [[S45101]], but a one-line induction (Optional fix 2).
- [[S45101]](2) gives $(Q-I)b=\varphi u$ with $u\in L_n$, so $\varphi P_-b=-iu\in L_n$. For $P_+$ apply this to $-Q$, which [[S45101]](2) covers (sign $\pm1$).
- $t_\pm=2\|P_\pm b\|^2=|\varphi|^2\|P_\pm b\|^2=\|\varphi P_\pm b\|^2$, which is $0$ or a norm of a nonzero lattice vector. $t_++t_-=2(\|P_+b\|^2+\|P_-b\|^2)=2N$ by orthogonality of $V_\pm$, and $q_Q=\|P_+b\|^2-\|P_-b\|^2=(t_+-t_-)/2$. Correct.

## Part 2

- $s=\varphi P_-b\in L_n$ by part 1. $(1+\eta)s+\eta(R-I)s=s+\eta Rs=(I+\eta R)s=\varphi p$. Checked.
- $1+\eta$ for $\eta=1,-1,i,-i$ is $2,0,\varphi,1-i$, and $2=-i\varphi^2$, $1-i=-i\varphi$: all in $\varphi\mathbb Z[i]$. So $(1+\eta)s\in\varphi L_n$ (module), $\eta(R-I)s\in\varphi L_n$ by [[S45101]](2), hence $\varphi p\in\varphi L_n$ and $p\in L_n$. Membership does not even need $RQ=-QR$.
- $RQ=-QR$ gives $RP_-=P_+R$, so $RP_-b\in V_+\perp V_-\ni P_-b$. With $R$ unitary, $\|p\|^2=\|P_-b\|^2+\|RP_-b\|^2=2\|P_-b\|^2=t_-$. Correct.
- $b-p=P_+b-\eta RP_-b$. Expanding, $\|b-p\|^2=\|P_+b\|^2+\|RP_-b\|^2-2\mathrm{Re}\langle P_+b,\eta RP_-b\rangle$. With the inner product linear in the second slot the last term is $2\mathrm{Re}(\eta w_R)$, and $\|P_+b\|^2+\|P_-b\|^2=N$. So $\|b-p\|^2=N-2\mathrm{Re}(\eta w_R)$. Correct. (The README cites "$P_+b\perp P_-b$" for this step; what is used is unitarity of $R$ plus $\|P_+b\|^2+\|P_-b\|^2=N$. Fine.)

## Part 3

- The hypothesis $P_+b\ne0\ne P_-b$ forces $Q\ne\pm I$, so an anticommuting $R_0$ exists.
- If $R$ anticommutes with $Q$, then $C=R_0R$ commutes with $Q$ and is a Pauli up to a phase in $\{\pm1,\pm i\}$; conversely $R_0C$ anticommutes for each commuting $C$, and some phase multiple of it is a Hermitian Pauli. Phases do not change spans or the existence of a nonzero $w_R$.
- Conjugating by any unitary taking $Q$ to $Z_1$ (only linear algebra is used here, so the lattice plays no role): the commuting Paulis are $I\otimes P'$, $Z\otimes P'$, acting on $V_-=|1\rangle\otimes\mathbb C^{2^{n-1}}$ as $\pm P'$. The $4^{n-1}$ Paulis $P'$ span $\mathrm{End}(\mathbb C^{2^{n-1}})$, so $\{CP_-b\}$ spans $V_-$ when $P_-b\ne0$. Then $\{RP_-b\}$ spans $R_0V_-=V_+$ ($R_0$ unitary, $R_0V_-\subseteq V_+$, equal dimensions).
- $0\ne P_+b\in V_+$ is not orthogonal to all of $V_+$, so some $w_R\ne0$.
- Multiplying by $\eta\in\{\pm1,\pm i\}$ rotates $\arg w_R$ by multiples of $\pi/2$; a closed arc of length $\pi/2$ meets every coset, so $\arg(\eta w_R)\in[-\pi/4,\pi/4]$ is attainable, giving $\mathrm{Re}(\eta w_R)\ge|w_R|\cos(\pi/4)=|w_R|/\sqrt2>0$. With part 2, $\|b-p\|^2\le N-\sqrt2|w_R|<N$. Correct.

## Part 4

- The $4^n$ Hermitian Paulis up to sign satisfy $\mathrm{tr}(PP')=2^n\delta_{PP'}$, so $\{P/2^{n/2}\}$ is an orthonormal basis of $M_{2^n}(\mathbb C)$ for $\langle A,B\rangle=\mathrm{tr}(A^*B)$.
- For $A=bb^*$: $\mathrm{tr}(Pbb^*)=b^*Pb=q_P$ (real), and $\|A\|_{HS}^2=\mathrm{tr}((bb^*)^2)=(b^*b)^2=N^2$. Parseval: $\sum_Pq_P^2/2^n=N^2$, i.e. $\sum_Pq_P^2=2^nN^2$, matching the README's $2^n\mathrm{tr}((bb^*)^2)$.
- $q_I=N$, so $\sum_{Q\ne I}q_Q^2=(2^n-1)N^2$. The sign choice of each $Q$ does not affect $q_Q^2$. Correct.

## Part 5

- Eigenvector: $|q_Q|\le\|b\|\|Qb\|=N$, with equality in Cauchy-Schwarz iff $Qb=\lambda b$; $Q$ is Hermitian unitary, so $\lambda=\epsilon_Q\in\{\pm1\}$. Correct.
- Commutation: if $QQ'=-Q'Q$ then $\epsilon\epsilon'b=QQ'b=-Q'Qb=-\epsilon\epsilon'b$, so $b=0$. Correct.
- Maximal stabilizer group. The README's "with $I$, they form $2^n$ commuting Paulis, the stabilizer group of some $\sigma$" is terse about closure and $-I$; here is the complete argument, which uses only what the README states. Let $G$ be the set of Pauli operators (any phase) with $gb=b$. It is a group. Each $g\in G$ is $\pm P$ with $P$ Hermitian (from $i^kPb=b$ and $Pb=i^{-k}b$ with eigenvalues $\pm1$), $G$ is abelian by the commutation step, and $-I\notin G$ since $b\ne0$. Then $\Pi=|G|^{-1}\sum_{g\in G}g$ is the orthogonal projector onto the joint fixed space, and $\mathrm{tr}\,\Pi=2^n/|G|$ because $\mathrm{tr}\,g=0$ for $g\ne I$. Since $b\in\mathrm{range}\,\Pi$, $|G|\le2^n$. The $2^n-1$ given classes give the distinct elements $\epsilon_QQ\in G$, and with $I$ that is $2^n$ elements. So $|G|=2^n$, these elements are all of $G$ (closure is automatic), and $\mathrm{range}\,\Pi$ is one-dimensional: it is spanned by a unit stabilizer state $\sigma$, and $b=\lambda\sigma$.
- Rounding: [[S45101]](3) gives $s=\theta\sigma\in L_n$, $|\theta|=1$, so $b=cs$ with $c=\lambda\theta^{-1}$. For $m\in\mathbb Z[i]$ nearest to $c$, $|c-m|^2\le1/4+1/4=1/2$. Then $(c-m)s=b-ms\in L_n$ (module) has squared norm $|c-m|^2\le1/2<1$, so it is $0$ by [[S45101]](1), and $c=m\in\mathbb Z[i]$ since $s\ne0$. So $N=|c|^2$ is a sum of two integer squares. Correct.
- Reading of "distinct non-identity $Q$". Read as classes up to sign, as part 4 says explicitly, the proof above applies. Read as signed operators other than $\pm I$, it still holds: a non-maximal $G$ has $|G|\le2^{n-1}$ and so at most $2(2^{n-1}-1)=2^n-2<2^n-1$ signed non-identity fixers or anti-fixers. Only the reading that lets $-I$ count as "non-identity" breaks it. Then at $n=1$ the single choice $Q=-I$ qualifies for every $b$, e.g. $b=(1,2+i)/\sqrt2\in L_1$ ($a=1$, $c=1$), which is not a multiple of a stabilizer state. The intended reading is clear from part 4 (Optional fix 3).

## Hand check at $n=1$

- $b=\varphi(1,i)/\sqrt2=(1+i,i-1)/\sqrt2$: $a=1+i$, $\varphi c=-2$, $c=-1+i$, so $b\in L_1$, and $N=2$. With $Q=Z$, $R=X$: $t_+=t_-=2$, $w=\overline{(1+i)}(i-1)/2=i$. $p=(\eta(i-1),i-1)/\sqrt2$ has $c=i(1-\eta)\in\mathbb Z[i]$ and $\|p\|^2=2=t_-$. Formula $\|b-p\|^2=2-2\mathrm{Re}(i\eta)$ gives $0,4,2$ for $\eta=-i,i,1$; direct computation gives $|1+i-\eta(i-1)|^2/2=0,8/2,4/2$. Agrees, and $\eta=-i$ returns $p=b$.
- $b=(1,2+i)/\sqrt2$, $N=3$, $Q=Z$, $R=X$: $t_+=1$, $t_-=5$, $q_Z=-2=(1-5)/2$, $w=(2+i)/2$. $p=(\eta(2+i),2+i)/\sqrt2\in L_1$ since $1-\eta\in\varphi\mathbb Z[i]$; $\|p\|^2=5$. $\|b-p\|^2$: $\eta=1$ gives $|{-1-i}|^2/2=1$ and $3-2=1$; $\eta=-i$ gives $|2i|^2/2=2$ and $3-1=2$. Agrees.
- Part 4 for the same $b$: $q_X=2\mathrm{Re}(\bar b_0b_1)=2$, $q_Y=2\mathrm{Im}(\bar b_0b_1)=1$, $q_Z=-2$; $4+1+4=9=(2^1-1)N^2$. Agrees.

## Fixes

Required: none.

Optional:
1. Sign in part 1 (card Description and README Lemma 2.1(a)): $\varphi P_-b=(i/\varphi)(I-Q)b=-(i/\varphi)(Q-I)b$. Membership is unaffected.
2. Say in one line that $L_n$ is a $\mathbb Z[i]$-module (induction on the recursion); parts 1, 2 and 5 use it.
3. In the Description of part 5, say "distinct up to sign, as in part 4" (the Statement is immutable; the Description is not). Also replace "with $I$, they form $2^n$ commuting Paulis" by the fixer-group argument above ($G$ abelian, $-I\notin G$, $\mathrm{tr}\,\Pi=2^n/|G|\ge1$), which settles closure and maximality in one line.
4. Lemma 2.1(c): cite unitarity of $R$ and $\|P_+b\|^2+\|P_-b\|^2=N$ rather than "$P_+b\perp P_-b$".

## Verdict

All five parts of the Statement are proved by the cited proof, with minor presentation fixes only.

Correct
