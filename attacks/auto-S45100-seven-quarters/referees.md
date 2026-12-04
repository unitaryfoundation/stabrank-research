# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 05-referee-s46020

## Referee report: S46020 (Barnes-Wall vectors of norm 7/4)

Fresh-context referee of card S46020 against `attacks/auto-S45100-seven-quarters/README.md`, sections 01, 03, 04, 05 (02 is numerics, not checked as proof). Used cards read: S45900, S45901 (and its proof file `attacks/auto-S45100-short-vectors/README.md`), S45101, S45740, S45741. External inputs taken as given: Nebe Thm 3.3, Cao–Hu–Huang–Yang Thm 1.1. Every step below was redone by hand.

### Steps checked

**1. Split list (01).** $t_\pm\in\{0\}\cup\mathcal N_n$, $t_++t_-=7/2$, and $\mathcal N_n\cap(0,2)=\{1\}\cup\{2-2^{-k}:k\ge1\}$ (S45101(1) and CHHY). Cases for $t_+$: $0\to t_-=7/2$; $1\to5/2$; $3/2\to2$; $7/4\to7/4$; $2-2^{-k}$ with $k\ge3$ gives $t_-=3/2+2^{-k}\in(3/2,7/4)$, not a norm; $t_+\in(2,5/2)$ gives $t_-\in(1,3/2)$, excluded; $t_+\in(5/2,7/2)$ gives $t_-\in(0,1)$, excluded; $t_+\in\{2,5/2,7/2\}$ are the reverses. $q_Q=(t_+-t_-)/2\in\{\mp7/4,\mp3/4,\mp1/4,0\}$. **Correct.**

**2. Convention (01): Cliffords map $L_n$ onto $\omega^jL_n$.** Not proved in the file (asserted in 1.3 of the S45901 round). I checked the generators with the Möbius form of $M_n=2^{n/2}L_n$: permutations of qubits and $X$ obvious; CNOT substitutes $x_2\mapsto x_1+x_2-2x_1x_2$, which only lowers degree or adds a monomial of degree $+1$ with an extra factor $2$ ($v_\varphi=2$); CZ multiplies by $1-2x_1x_2$; $S$ multiplies by $1+(i-1)x_1$ with $v_\varphi(i-1)=1$; all keep $v_\varphi(\mu_T)\ge|T|$. For $H$ on qubit 1: $H(a,a+\varphi c)/\sqrt2=(2a+\varphi c,-\varphi c)/2=\omega(\bar\varphi a+c,-c)/\sqrt2$, and $-c-(\bar\varphi a+c)=-\varphi(\bar\varphi c-ia)\in\varphi L_{n-1}$ (using $\bar\varphi=-i\varphi$), so $HL_n\subseteq\omega L_n$. Hence the convention is sound, and $q_Q(\omega^jUb)=q_{U^\dagger QU}(b)$, so the Pauli spectrum is permuted with signs. Two-term-ness transfers since $V^{-1}$ maps stabilizer vectors of $L_n$ to stabilizer vectors of $V^{-1}L_n=L_n$. **Correct** (optional fix 1: add this check).

**3. Frame (01).** $|q_Q|=3/4$; choosing the sign, $(t_+,t_-)=(5/2,1)$; a Clifford sends $Q$ to $Z_1$ exactly. With $b=(a,a')/\sqrt2$: $t_+=\|a\|^2=5/2$, $t_-=\|a'\|^2=1$, $a'-a\in\varphi L_m$. $a'$ is a stabilizer vector by S45901(1). A Clifford $I\otimes V$ commutes with $Z_1$, and $(I\otimes V)L_n=\omega^jL_n$ via the recursion. The phases $\lambda$ with $\lambda|0^m\rangle\in L_m$ form $\mathbb Z[i]$ ($m$ even) or $\omega\mathbb Z[i]$ ($m$ odd): $2^{m/2}\delta_0$ resp. $2^{(m-1)/2}\varphi\,\delta_0$ have Möbius coefficients $\pm$ that scalar, of valuation $m\ge|T|$; and not both $1$ and $\omega$, since $|\omega-1|^2<1$. A unit multiple normalizes $\theta$. **Correct.**

**4. Lemma 1.1.** Anticommuting $R$ are $X_1\otimes P$, $Y_1\otimes P$ up to sign; $RP_-b=(\lambda Pa',0)/\sqrt2$, so $p=(u,a')/\sqrt2$, $u=i^j\theta|x\rangle$ for every $x,j$; $p\in L_n$, $\|p\|^2=1$ by S45900(2). $\|b-p\|^2=\tfrac12(\|a\|^2+1-2\mathrm{Re}\langle u,a\rangle)=\tfrac74-\mathrm{Re}(i^{-j}\bar\theta a(x))$, agreeing with S45900(2). The four $j$ give $r=\pm\mathrm{Re}\,w,\pm\mathrm{Im}\,w$, $w=\bar\theta a(x)$. Since $\|b\|^2\ne1=\|p\|^2$, $b-p\ne0$, so $\tfrac74-|r|\ge1$, i.e. $|r|\le3/4$, and $\tfrac74-|r|\in[1,7/4]\cap\mathcal N_n=\{1,3/2,7/4\}$ gives $|r|\in\{0,1/4,3/4\}$. If $r=3/4$ then $\|b-p\|^2=1$ and S45901(1) makes $p,b-p$ stabilizer vectors. **Correct** (optional fix 2: the text says "every such value is 0 or a norm" and skips the $b\ne p$ and $|r|\le3/4$ steps).

**5. Lemma 1.2.** $\|a\|^2=1+2\|c\|^2+2\mathrm{Re}(\varphi\bar\theta c(0))=5/2$; $\mathrm{Re}(\bar\theta a(0))=7/4-\|c\|^2$; values as stated. **Correct**, but it is not used by Theorem C (Lemma B covers all cases).

**6. Lemma A, $n\le5$.** If every $|q_Q|\in\{0,1/4\}$, Parseval (S45900(4)) gives $\#\{|q_Q|=1/4\}=(2^n-1)(49/16)/(1/16)=49(2^n-1)$, which is at most $4^n-1=(2^n-1)(2^n+1)$ only if $2^n\ge48$, i.e. $n\ge6$. **Correct.**

**7. Lemma A, $n\ge6$.** A $Q$ with $|q_Q|=1/4$ exists (the count is positive); sign so $(t_+,t_-)=(3/2,2)$; after a Clifford $Q=Z_1$, $b=(A,A')/\sqrt2$, $\|A\|^2=3/2$, $A\in L_{n-1}$. S45901(2) in dimension $n-1$: $UA=\theta v\otimes|0^{n-1-k}\rangle$, $k\in\{3,4\}$, so $n-1-k\ge1$ idle qubits. $b'=(I\otimes U)b$ need not be in $L_n$, but only its Pauli spectrum is used, and that is the spectrum of $b$ permuted with signs. For $P=Z_j$ on an idle qubit, $PUA=UA$ and
$q_{I\otimes P}(b')=\tfrac12(\langle UA,PUA\rangle+\langle UA',PUA'\rangle)$, $q_{Z\otimes P}(b')=\tfrac12(\langle UA,PUA\rangle-\langle UA',PUA'\rangle)$; the sum is $\|A\|^2=3/2$. Both Paulis are non-identity, so the sum is at most $1/2$ in modulus. Contradiction. **Correct.**

**8. Eigen case (03).** $|q_Q|=7/4$ means split $(0,7/2)$; sign so $P_-b=0$; Clifford to $Z_1$: $b=(A,0)/\sqrt2$ with $0-A\in\varphi L_{n-1}$, so $A=\varphi C$, $b=|0\rangle\otimes\omega C$ ($\varphi/\sqrt2=\omega$), $\|C\|^2=7/4$, $C\in L_{n-1}$. **Correct.**

**9. Induction step, eigen case (05(1)).** $|0\rangle\otimes\omega p'=(\varphi p',0)/\sqrt2$ is in $L_n$: take $a=\varphi p'\in L_{n-1}$ and $c=-p'$, so $a+\varphi c=0$. It is a unit-modulus multiple of a stabilizer state. So $b=|0\rangle\otimes\omega p'+|0\rangle\otimes\omega r'$ is two-term in $L_n$, and item 2 carries it back. Base $L_0=\mathbb Z[i]$ has no norm $7/4$. **Correct.**

**10. Lemma B (i), Fourier values.** $\hat f(z)=\langle a,Z^za\rangle$. With $P=Z^z$, $z\ne0$, $Pa'=a'$: $q_{I\otimes P}-q_{Z\otimes P}=\langle a',Pa'\rangle=1$ and the sum is $\hat f(z)$. Pairs $(q_1,q_2)$ in $\{0,\pm\frac14,\pm\frac34,\pm\frac74\}$ with $q_1-q_2=1$: $(-\frac34,-\frac74)$, $(\frac14,-\frac34)$, $(\frac34,-\frac14)$, $(\frac74,\frac34)$ (from $q_2=0,\frac14,\frac74$ one gets $1,\frac54,\frac{11}4$, not allowed). Sums: $-\frac52,-\frac12,\frac12,\frac52$. Since $f\ge0$, $|\hat f(z)|=\hat f(0)=\frac52$ iff $z\cdot x$ is constant on $\mathrm{supp}\,f$ iff $z\perp W$, $W$ the direction of the affine span; $2^{m-s}$ such $z$, $z=0$ included. **Correct.**

**11. Lemma B (ii), Parseval.** $\sum_z\hat f(z)^2=2^{m-s}\cdot\frac{25}4+(2^m-2^{m-s})\cdot\frac14=2^m(\frac14+6\cdot2^{-s})$, so $\sum_xf(x)^2=\frac14+6\cdot2^{-s}$. **Correct.**

**12. Lemma B (iii), counting.** Failure means $\mathrm{Re},\mathrm{Im}$ of $w=\bar\theta a(x)$ lie in $\{0,\pm\frac14\}$ (item 4), so $f\in\{0,\frac1{16},\frac18\}$. $u/16+v/8=5/2$ gives $u+2v=40$; $\sum f^2=(u+4v)/256=(40+2v)/256$. Equating: $40+2v=64+1536\cdot2^{-s}$, $v=12+768\cdot2^{-s}$. $v\le20$ forces $2^s\ge96$, $s\ge7$; $768=3\cdot2^8$ and $v\in\mathbb Z$ force $s\le8$. $s=7$: $v=18,u=4$; $s=8$: $v=15,u=10$. **Correct.** (Also $s\le m$ gives $m\ge7$.)

**13. Lemma B (iv), depth and Reed–Muller.** Möbius form: $g=(A,A+\varphi C)$ gives $g(x)=A(x')+x_1\varphi C(x')$, hence $\mu_T=\mu^A_T$, $\mu_{T\cup\{1\}}=\varphi\mu^C_T$, and induction gives $g\in M_m\iff v_\varphi(\mu_T)\ge|T|$ for all $T$. Valuations: $w=\kappa/4$ with $\kappa$ a unit ($f=\frac1{16}$) or $\varphi$ times a unit ($f=\frac18$). For $m$ even, $g(x)=2^{(m-4)/2}\kappa$; for $m$ odd, $a(x)=\omega\kappa/4$ and $g(x)=2^{m/2}\omega\kappa/4=2^{(m-1)/2}\varphi\kappa/4$, i.e. $v_\varphi=m-4+v_\varphi(\kappa)$ in both cases ($v_\varphi(2)=2$). So $d=\min v_\varphi=m-4$ (as $u>0$), $y=g/\varphi^d\in\mathbb Z[i]^{2^m}$ is a unit exactly on $U$ and divisible by $\varphi$ elsewhere, so $y\bmod\varphi=1_U$. Möbius inversion commutes with reduction mod $\varphi$ ($\mathbb Z[i]/(\varphi)=\mathbb F_2$, $-1\equiv1$), and $v_\varphi(\mu_T(y))\ge|T|-d\ge1$ for $|T|>d$. Hence $\deg 1_U\le m-4$, $1_U\in\mathrm{RM}(m-4,m)\setminus\{0\}$, weight $\ge2^4=16>u\in\{4,10\}$. Contradiction. **Correct.**

**14. Frame case of 05(1).** Lemma B gives $w$ with $\mathrm{Re}$ or $\mathrm{Im}$ equal to $\pm\frac34$; $j\in\{0,2,1,3\}$ for $\mathrm{Re}\,w=\frac34,-\frac34$, $\mathrm{Im}\,w=\frac34,-\frac34$ makes $\mathrm{Re}(i^{-j}w)=\frac34$. Item 4 then gives two stabilizer vectors. **Correct.**

**15. Part 2 (normal form).** $z=\langle p,r\rangle\ne0$ because $\mathrm{Re}\,z=-1/8$ ($N=2+2\mathrm{Re}\,z$), so the S45740 normal form applies: $Up=\theta|0^n\rangle$, $Ur=\theta\mu|{+}^k0^{n-k}\rangle$, $\langle Up,Ur\rangle=\mu2^{-k/2}$ (or its conjugate under the other convention; the answer set is closed under conjugation). $z=\epsilon\varphi^{-k}$: $\mathrm{Re}\,z\in\{0,\pm2^{-\lceil k/2\rceil}\}$ (for odd $k$, $\varphi^{-1}=(1-i)/2$). So $\lceil k/2\rceil=3$, $k\in\{5,6\}$. $k=5$: $\varphi^{-5}=-(1-i)/8$, unit multiples $\pm(1-i)/8,\pm(1+i)/8$; $\mathrm{Re}=-\frac18$ gives $z=(-1\pm i)/8$, $\mu=2^{5/2}z=e^{\pm3\pi i/4}$. $k=6$: $\varphi^{-6}=i/8$; $z=-1/8$, $\mu=-1$. $n\ge k$ is automatic. **Correct.**

**16. Part 3.** S45740(4): every two-term vector has $\xi\le4$ (decomposition with $\ell_1$ weight $2$). **Correct.**

**17. Part 4.** A nonzero product has nonzero factors; by S45101(1), CHHY (which already contains Nebe's gap) each $\|b_j\|^2\in\{1,3/2,7/4\}$; S45901(1),(2) and part 1 make each factor stabilizer or two-term; S45741 gives $\xi(b)\le\|b\|^{2C_2}$. **Correct.**

**18. Card vs proof.** Statement parts 1–4 match Theorem C 1–4; the Clifford-plus-$\omega$ convention of the proof is absorbed into $\theta$ in part 2 of the card. `uses` covers every cited card. The remark "a factor of squared norm at least $15/8$" follows from CHHY. **Correct.**

### Errors and gaps

No mathematical error and no gap. Every step of sections 01, 03, 04, 05 that Theorem C uses holds as written or with the small additions noted below. The one fact used without proof in the file, that Cliffords map $L_n$ onto $\omega^jL_n$, is standard (Nebe–Rains–Sloane), already used in the refereed S45901 round, and checked on generators in item 2.

### Required fixes

None.

### Optional fixes

1. Section 01, Convention: add the generator check of item 2 (CNOT, CZ, $S$ through the Möbius form; $H(a,a+\varphi c)/\sqrt2=\omega(\bar\varphi a+c,-c)/\sqrt2$), or cite Nebe–Rains–Sloane for the automorphism group of the complex Barnes–Wall lattice.
2. Lemma 1.1: spell out that $b-p\ne0$ (as $\|b\|^2\ne\|p\|^2$), hence $\frac74-|r|\ge1$, and that $\frac74-|r|\in[1,\frac74]$ is then $1$, $\frac32$ or $\frac74$ by CHHY. "Every such value is 0 or a norm" leaves this to the reader.
3. Lemma A ($n\ge6$): note that $b'=(I\otimes U)b$ need not lie in $L_n$ and that only its Pauli spectrum is used.
4. Lemma 1.2 is not used by Theorem C; say so, or reword "So the 7/4 shell is two-term once (I) ... (II) ...", which describes the plan rather than the proof.
5. Theorem C(2): note $z\ne0$ (from $\mathrm{Re}\,z=-1/8$) before invoking the normal form.
6. Section 01: "stabilizer fidelity $25/56$" is the fidelity with $|0^5\rangle$ ($|1+(-1\pm i)/8|^2/(7/4)=25/56$); that it is the maximum comes from the $n=5$ computation of the S45901 round, not from a proof. It is not in the card, so this is wording only.
7. External inputs: Lemma 1.1 needs only CHHY and S45101(1); Nebe enters through S45901(2) (Lemma A, frame) and is implied by CHHY in part 4.

Verdict: Correct
