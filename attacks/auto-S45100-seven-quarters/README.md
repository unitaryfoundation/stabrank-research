# Claim S45100: the 7/4 shell of the Barnes–Wall lattice

Agent B, run 83 (2026-12-04). Card attacked: [[S45100]] (BWX). Ids reserved: S46020–S46059, above PR 180's block S45980–S46019.

**Why this card.** By [[S45901]], BWX holds with $A=1$ and $C_2=\log4/\log(3/2)$ on all products of lattice vectors of squared norm at most $3/2$, and [[S45743]] shows this exponent is sharp there. The next norm is $7/4$ (Cao–Hu–Huang–Yang, arXiv:2610.15288). Any lattice vector that forces a larger exponent needs a factor of squared norm at least $7/4$. The next class to settle is therefore the $7/4$ shell. This is BWX itself on a larger class, not a variant of it.

**Target.** Every $b\in L_n$ with $\|b\|^2=7/4$, for every $n$, has $\xi(b)\le(7/4)^{C_2}\approx6.79$. The expected route is that every such $b$ is two-term, so $\xi\le4$ by [[S45740]]. The $n=5$ computation of [[S45901]]'s round found every three-term vector of norm $7/4$ in one Pauli class, with two-term representatives.

**Method.** The Pauli descent of [[S45900]], with Parseval and the norm list $2-2^{-k}$:
1. classify the Pauli splits $(t_+,t_-)$ at $N=7/4$ and the Parseval budget;
2. when some split has a half of norm $1$, push the descent to a two-term decomposition, choosing $R$ and $\eta$ with $\mathrm{Re}(\eta w_R)=3/8$;
3. treat the case where every split is balanced or $(3/2,2)$, which Parseval forces only for $n\ge5$;
4. check at $n=5,6$ by computation.

## 01 Splits and the reduction to one coordinate frame

Let $b\in L_n$, $N=\|b\|^2=7/4$, and use $t_\pm,q_Q$ of [[S45900]]. The norms of $L_n$ in $(1,2)$ are $2-2^{-k}$ (Cao–Hu–Huang–Yang), and there are none in $(0,1)$. So $t_++t_-=7/2$ allows only
$$(t_+,t_-)\in\{(0,\tfrac72),(1,\tfrac52),(\tfrac32,2),(\tfrac74,\tfrac74)\}\text{ and reverses},\qquad |q_Q|\in\{\tfrac74,\tfrac34,\tfrac14,0\}.$$
($t_+=2-2^{-k}$ with $k\ge3$ forces $t_-\in(3/2,7/4)$; $t_+\in(2,5/2)$ forces $t_-\in(1,3/2)$.)

**Two-term vectors of norm 7/4.** By [[S45740]], $N=2+2\,\mathrm{Re}\,z$ with $|z|^2=2^{-k}$ forces $k\in\{5,6\}$. In normal form they are $|0^5\rangle+e^{\pm3\pi i/4}|{+}^5\rangle$ (stabilizer fidelity $25/56$) and $|0^6\rangle-|{+}^6\rangle$ (overlap $7/8$ with $|0^6\rangle$), tensored with $|0\rangle$'s. Each has a Pauli ($Z_1$) with $t_-=1$.

**Convention.** "After a Clifford" means: apply a Clifford unitary $U$, then multiply by the power of $\omega=e^{i\pi/4}$ that maps $UL_n=\omega^jL_n$ back to $L_n$. Such maps preserve norms, extent and the Pauli spectrum up to a permutation and signs. They also preserve two-term-ness: if $Vb=p+r$ with $p,r$ stabilizer vectors of $L_n$, then $V^{-1}p,V^{-1}r$ are stabilizer vectors in $V^{-1}L_n=L_n$.

**Frame.** Suppose some $Q$ has $|q_Q|=3/4$; replace $Q$ by $-Q$ and conjugate by a Clifford so that $Q=Z_1$ and $t_-=1$. Then $b=(a,a')/\sqrt2$ with $a,a'\in L_m$, $m=n-1$, $a-a'\in\varphi L_m$, $\|a'\|^2=1$, $\|a\|^2=5/2$. By [[S45901]](1) $a'$ is a stabilizer vector, and a further Clifford on the last $m$ qubits makes $a'=\theta|0^m\rangle$ with $\theta=1$ ($m$ even) or $e^{i\pi/4}$ ($m$ odd).

**Lemma 1.1 (descent in this frame).** The descents of [[S45900]](2) for $Q=Z_1$ are $p=(u,a')/\sqrt2$ with $u=i^jP a'$, $P$ a Pauli on $m$ qubits, i.e. $u=i^j\theta|x\rangle$. Then $b-p=(a-u,0)/\sqrt2$ and $\|b-p\|^2=\tfrac74-\mathrm{Re}\,(i^{-j}\bar\theta a(x))$. Every such value is $0$ or a norm. So for every $x$, $\mathrm{Re}$ and $\mathrm{Im}$ of $\bar\theta a(x)$ lie in $\{0,\pm\frac14,\pm\frac34\}$; the values $\pm\frac74$ would give $b=p$. $b$ is two-term through $Z_1$ iff some entry has real or imaginary part $\pm\frac34$.

**Lemma 1.2.** Write $a=\theta|0^m\rangle+\varphi c$ with $c\in L_m$. Then $\mathrm{Re}(\bar\theta a(0))=\frac74-\|c\|^2$, so $\|c\|^2\in\{1,\frac32,\frac74,2,\frac52\}$. If $\|c\|^2\in\{1,\frac52\}$, the entry at $0$ certifies two-term.
*Proof.* $\|a\|^2=1+2\|c\|^2+2\mathrm{Re}(\varphi\bar\theta c(0))=\frac52$ gives $\mathrm{Re}(\varphi\bar\theta c(0))=\frac34-\|c\|^2$, and $\bar\theta a(0)=1+\varphi\bar\theta c(0)$. Then apply Lemma 1.1. $\square$

So the $7/4$ shell is two-term once (I) every $7/4$ vector has a Pauli with $|q_Q|=3/4$, and (II) in the cases $\|c\|^2\in\{3/2,7/4,2\}$ some entry of $a$ has real or imaginary part $\pm3/4$. (Lemma 1.2 and this plan are not used by Theorem C: Lemma A of 03 replaces (I) up to the eigen case, and Lemma B of 04 settles (II) without Lemma 1.2.)

*Referee notes (referees.md#05-referee-s46020).* That a Clifford maps $L_n$ onto some $\omega^jL_n$ is checked on the generators $H,S,\mathrm{CZ},\mathrm{CNOT}$. In Lemma 1.1, $b\ne p$, so $\|b-p\|^2\in[1,7/4]$ is $1$, $3/2$ or $7/4$.

## 02 Computations

- `bw6_seven_quarters.py` ($n=6$, sums of 3 to 5 correlated stabilizer vectors): 147 distinct vectors of norm $7/4$ in two Pauli-spectrum classes, the two two-term types above. All tested representatives are certified two-term by descent.
- `bw7_lift.py` (the frame of 01 with $\|c\|^2=3/2$, $c$ a random Clifford frame of $v_*,\overline{v_*},b_0$): 514 vectors at $n=6$ and 953 at $n=7$. In every one some entry of $a$ is $\pm3/4$, so (II) holds on all samples with $\|c\|^2=3/2$.
- `bw_balanced.py` ($Z_1$ split $(7/4,7/4)$ or $(3/2,2)$): 90 vectors at $n=6$ and 242 at $n=7$. Every one has a Pauli with $|q|=3/4$ and is certified two-term.

These samples are biased towards near-two-term vectors. They guided the proof in 03 to 05 but are not part of it.

## 03 Lemma A: a Pauli with a half of norm 1, or an eigen-Pauli

**Lemma A.** Let $b\in L_n$ with $\|b\|^2=7/4$. Then some Hermitian Pauli $Q\ne\pm I$ has $|q_Q|\in\{3/4,7/4\}$.

*Proof.* Suppose not. By 01, every $Q\ne I$ then has $|q_Q|\in\{0,1/4\}$, and Parseval ([[S45900]](4)) gives exactly $49(2^n-1)$ Paulis with $|q_Q|=1/4$.
- If $n\le5$: $49(2^n-1)>4^n-1$, a contradiction.
- If $n\ge6$: pick $Q$ with $|q_Q|=1/4$ and fix its sign so that $q_Q=-1/4$, i.e. $(t_+,t_-)=(3/2,2)$. After a Clifford, $Q=Z_1$ and $b=(A,A')/\sqrt2$ with $A\in L_{n-1}$, $\|A\|^2=3/2$. By [[S45901]](2) there is a Clifford $U$ on the last $n-1$ qubits with $UA=\theta\,v\otimes|0^{n-1-k}\rangle$ and $k\le4<n-1$. Conjugating by $I\otimes U$ permutes the Paulis up to sign, so $b'=(I\otimes U)b$ also has $|q|\le1/4$ for all non-identity Paulis. Let $P=Z_j$ act on one of the qubits in $|0\rangle$. Then
$$q_{I\otimes P}(b')+q_{Z\otimes P}(b')=\langle UA,P\,UA\rangle=\|A\|^2=\tfrac32,$$
since $\langle b',(I\otimes P)b'\rangle\pm\langle b',(Z\otimes P)b'\rangle$ are $\langle UA,PUA\rangle$ and $\langle UA',PUA'\rangle$. Both terms are non-identity, so the left side has modulus at most $1/2$, a contradiction. $\square$

**Eigen-Paulis.** If $|q_Q|=7/4=\|b\|^2$, then $Qb=\pm b$; replace $Q$ by $\pm Q$ so that $Qb=b$. After a Clifford, $Q=Z_1$ and $b=(A,0)/\sqrt2$ with $A\in\varphi L_{n-1}$ (because $0-A\in\varphi L_{n-1}$). So $b=|0\rangle\otimes\omega C$ with $C=A/\varphi\in L_{n-1}$, $\|C\|^2=7/4$, $\omega=e^{i\pi/4}$.

## 04 Lemma B: the descent succeeds in the frame of 01

**Lemma B.** In the frame of 01 ($Q=Z_1$, $t_-=1$, $b=(a,\theta|0^m\rangle)/\sqrt2$, $m=n-1$), some $x$ has $\mathrm{Re}(\bar\theta a(x))$ or $\mathrm{Im}(\bar\theta a(x))$ equal to $\pm3/4$.

*Proof.* Let $f(x)=|a(x)|^2$, so $\sum_xf(x)=5/2$, and $\hat f(z)=\sum_x(-1)^{z\cdot x}f(x)$.

(i) *Fourier values.* For $z\ne0$, $P=Z^z$ fixes $|0^m\rangle$. So $q_{I\otimes P}-q_{Z\otimes P}=\langle a',Pa'\rangle=1$ and $q_{I\otimes P}+q_{Z\otimes P}=\langle a,Pa\rangle=\hat f(z)$. Both $q$'s lie in $\{0,\pm\frac14,\pm\frac34,\pm\frac74\}$ (01). The pairs with difference $1$ are $(\frac14,-\frac34)$, $(\frac34,-\frac14)$, $(\frac74,\frac34)$ and $(-\frac34,-\frac74)$, so $\hat f(z)\in\{\pm\frac12,\pm\frac52\}$. Here $|\hat f(z)|=\frac52=\hat f(0)$ exactly when $z\cdot x$ is constant on $\mathrm{supp}\,f$. If $S$ is the affine span of $\mathrm{supp}\,f$ and $s=\dim S$, that happens for $2^{m-s}$ values of $z$, the identity included.

(ii) *Parseval.* $\sum_z\hat f(z)^2=2^m\sum_xf(x)^2$ gives
$$\sum_xf(x)^2=\tfrac14+6\cdot2^{-s}.$$

(iii) *Suppose the lemma fails.* By Lemma 1.1, every $\bar\theta a(x)$ then has real and imaginary parts in $\{0,\pm\frac14\}$, so $f(x)\in\{0,\frac1{16},\frac18\}$. Let $u$ and $v$ count the entries with $f=\frac1{16}$ and $f=\frac18$. Then $u+2v=40$ and $\sum f^2=(u+4v)/256=(40+2v)/256$. With (ii) this gives $v=12+768\cdot2^{-s}$. Since $v\le20$ is an integer, $s\in\{7,8\}$ and $u=16-1536\cdot2^{-s}\in\{4,10\}$.

(iv) *Reed–Muller.* Let $g=2^{m/2}a\in M_m=2^{m/2}L_m\subseteq\mathbb Z[i]^{2^m}$ and let $v_\varphi$ be the $\varphi$-adic valuation. If $\bar\theta a(x)=\kappa/4$ with $\kappa$ a unit, then $v_\varphi(g(x))=m-4$; if $\kappa\in\varphi\cdot$unit, it is $m-3$. (For $m$ even $\theta=1$ and $2^{(m-4)/2}$ is a unit times $\varphi^{m-4}$; for $m$ odd $2^{m/2}\omega=2^{(m-1)/2}\varphi$.) Since $u>0$, the least valuation is $d=m-4$, and $y=g/\varphi^d$ is a unit exactly on the set $U$ of the $u$ entries with $f=\frac1{16}$, and $\equiv0\bmod\varphi$ elsewhere. By the depth lemma (README 1.2 of the round of [[S45901]]: the Möbius coefficients $\mu_T$ of $g\in M_m$ satisfy $v_\varphi(\mu_T)\ge|T|$, so those of $y$ with $|T|>d$ vanish mod $\varphi$), $1_U=y\bmod\varphi\in\mathrm{RM}(m-4,m)$. A nonzero codeword of $\mathrm{RM}(m-4,m)$ has weight at least $2^4=16>u$. Contradiction. ($m<4$ cannot occur: entries of $g$ have nonnegative valuation, so $u=0$.) $\square$

*The Möbius form used in (iv).* $M_m=\{(A,A+\varphi C):A,C\in M_{m-1}\}$, $M_0=\mathbb Z[i]$. Write $g$ as a function $\mathbb F_2^m\to\mathbb Z[i]$, $g(x)=\sum_T\mu_T\prod_{i\in T}x_i$. Then $g\in M_m$ iff $v_\varphi(\mu_T)\ge|T|$ for all $T$. By induction: for $g=(A,A+\varphi C)$ split on $x_1$, the coefficients are $\mu_T=\mu^A_T$ for $1\notin T$ and $\mu_{T\cup\{1\}}=\varphi\mu^C_T$. Mod $\varphi$ the Möbius coefficients of $y$ are the algebraic-normal-form coefficients of $y\bmod\varphi$, since $\mathbb Z[i]/\varphi=\mathbb F_2$ and $-1\equiv1$. So $v_\varphi(\mu_T(y))\ge|T|-d\ge1$ for $|T|>d$ gives $\deg(y\bmod\varphi)\le d$.

## 05 The 7/4 shell

**Theorem C.** For every $n\ge0$ and every $b\in L_n$ with $\|b\|^2=7/4$:
1. $b=p+r$ with $p,r$ stabilizer vectors of $L_n$;
2. after a Clifford, $b=\theta(|0^k\rangle+\mu|{+}^k\rangle)\otimes|0^{n-k}\rangle$ with $|\theta|=1$ and $(k,\mu)\in\{(5,e^{3\pi i/4}),(5,e^{-3\pi i/4}),(6,-1)\}$;
3. $\xi(b)\le4$;
4. every nonzero product $b_1\otimes\cdots\otimes b_r$ of vectors $b_j\in L_{n_j}$ with $\|b_j\|^2\le7/4$ has $\xi\le\|b_1\otimes\cdots\otimes b_r\|^{2C_2}$, $C_2=\log4/\log(3/2)$.

*Proof.* (1) By induction on $n$. For $n=0$, $L_0=\mathbb Z[i]$ has integer norms. For $n\ge1$, Lemma A gives $Q$ with $|q_Q|\in\{3/4,7/4\}$.
- If $|q_Q|=7/4$: by 03, after a Clifford $b=|0\rangle\otimes\omega C$ with $C\in L_{n-1}$ of norm $7/4$. By induction $C=p'+r'$, and $|0\rangle\otimes\omega p'=(\varphi p',0)/\sqrt2\in L_n$ (take $A=\varphi p'$ and $C=-p'$ in [[S45101]]), likewise for $r'$.
- If $|q_Q|=3/4$: take the frame of 01. Lemma B gives $x$ and $j$ with $\mathrm{Re}(i^{-j}\bar\theta a(x))=3/4$, and Lemma 1.1 gives $p\in L_n$, $\|p\|^2=1$, with $\|b-p\|^2=1$. By [[S45901]](1), $p$ and $b-p$ are stabilizer vectors.
The convention of 01 carries two-term-ness back through the Clifford.

(2) By the normal form in the proof of [[S45740]] (`attacks/auto-S45660-second-shell/README.md#01-two-term-vectors`), a Clifford maps $(p,r)$ to $\theta(|0^n\rangle,\mu|{+}^k\rangle|0^{n-k}\rangle)$ ($z\ne0$, since $\|b\|^2\ne2$) with $z=\langle p,r\rangle=\mu2^{-k/2}$ and $|z|^2=2^{-k}$, so $z=\epsilon\varphi^{-k}$ for a unit $\epsilon$. $\|b\|^2=2+2\mathrm{Re}\,z=7/4$ needs $\mathrm{Re}\,z=-1/8$. Since $\mathrm{Re}\,z\in\{0,\pm2^{-\lceil k/2\rceil}\}$, $k\in\{5,6\}$: $k=5$ gives $z=(-1\pm i)/8$, $\mu=e^{\pm3\pi i/4}$; $k=6$ gives $z=-1/8$, $\mu=-1$.

(3) is [[S45740]](4) for two-term vectors.

(4) By [[S45101]](1), Nebe's gap $(1,3/2)$ and the norm list of Cao–Hu–Huang–Yang (no norm in $(3/2,7/4)$), each $\|b_j\|^2\in\{1,3/2,7/4\}$. So each $b_j$ is a stabilizer vector or two-term ([[S45901]](1,2) and part 1), and [[S45741]] applies. $\square$

**External inputs.** Nebe, arXiv:2603.23133, Thm 3.3 (no norm in $(1,3/2)$), used in Lemma 1.1 and part 4. Cao–Hu–Huang–Yang, arXiv:2610.15288, Thm 1.1 (the norms in $(1,2)$ are $2-2^{-k}$), used for the split list of 01, in Lemma 1.1 and in part 4.

**For BWX.** By part 4, BWX ([[S45100]]) holds with $A=1$ and $C=C_2$ on all products of lattice vectors of squared norm at most $7/4$, and [[S45743]] shows $C_2$ is still sharp on this class. A vector that forces $C^*>C_2$ ([[S45660]]) needs, in every factorization, a lattice factor of squared norm at least $15/8$.


## Log

- run 83: claim opened.
- run 83: computations (02) found only two-term vectors at $n=6,7$. Proof: Lemma A (03), Lemma B (04), Theorem C (05). Every vector of squared norm $7/4$ is two-term, so BWX holds with $A=1$, $C_2$ on products of vectors of norm at most $7/4$. Card S46020.
