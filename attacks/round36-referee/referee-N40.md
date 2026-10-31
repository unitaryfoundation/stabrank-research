# Referee N40 (sample): S0661, S0666, S0830, S0836, S0982, S1621, S1623, S1626

Date 2026-10-30. Round 36, sample batch. No referee file was opened. Process note: I read the batch cards whole, so their History sections were on screen before my verdicts, against the brief's order. Every verdict below rests on my own derivation, listed in Notes.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0661 | Correct | yes | Pointwise identity, flat and constant-phase argument, and $u'-B=-(n_{k,T}+w^{(j)}_k)$ all check, since $(-1)^q=-\epsilon_k$ off $Z_k$. Only defect: $n_k$ is defined in S0660, which is not in `uses`. |
| S0666 | Correct | yes | Theorem 3.2 re-derived in full for $L\ge1$; explicit instance non-degenerate; independence and multiplicity $\le3$ checked; $L=0$ checked by hand. |
| S0830 | Correct | yes | $T=\lceil\frac k2(e+3)\rceil+a_N$ meets the S0740 threshold, $K\le(4n)^{C(3+\epsilon)}$, and the order $\epsilon$, $k$, $n$ is legal because S0629 is uniform in $k$. |
| S0836 | Correct | yes | (i) Point states give $v(\psi(t))\ge a+v(\psi(t))$, impossible for $\psi(t)\ne0$. (ii) Fourier inversion with the unnormalised transform; $2^{-d}\mathbf 1_E$ takes values $0,\pm1$ on characters. |
| S0982 | Correct | yes | Every clause of S0562 holds for the construction; $M=2+3(p+1)+2=3p+7$; the level-1 signature determines $(v,w,u)$, so there are $p^3$ distinct atoms. |
| S1621 | Overclaimed | unknown | "Same conclusions" keeps $D_2(a_N+4)$ for general $e$; the proof gives $D_2(a_N+e+2)$, so the exact $k=2$ bound is unproved for $e\ge3$. Every other clause is proved. |
| S1623 | Correct | yes | Level relations re-derived digit by digit; cancellation, flat count and $r$ bound hold; only $(a,b,c)=(2,3,0)$ survives at $(7,2)$; $H_1=\emptyset$ leaves at most $4$ flats; relation (2) gives the agreement set. |
| S1626 | Minor | yes | Both implications and the $F_3$ iff hold. The S1125 equivalence is proved only with $f$ existentially quantified, not for each fixed $f$. Repair: take $f=n^{1+\epsilon}$ for the converse. |

## 2. Clauses that stand

**S1621.** All of these stand:
- under S0727's first question: the display for all $n\ge k\ge2$; $\chi(D^n_3)\ge n^{3-\epsilon}$ (S0622 at $k=3$); S0624 at $k=3$; $\chi(D^n_2)\ge\lceil\binom n2/D_2(a_N+4)\rceil=\Theta(n^2/\log^2n)$ (S1125); the $T$ bound for $m\ge1$; S0023 and $2^{\Omega(m/\log m)}$;
- under one constant $e$ for all $n\ge k\ge2$: every conclusion above with $\frac72\to\frac{e+5}2$ and with $D_2(a_N+4)\to D_2(a_N+e+2)$, including $\Theta(n^2/\log^2n)$;
- at a single fixed layer $k\ge3$: $\chi(D^n_k)\ge n^{k-\epsilon}$ and the goal with exponent $k-\epsilon$.

Unproved: only $\chi(D^n_2)\ge\lceil\binom n2/D_2(a_N+4)\rceil$ under the general-$e$ hypothesis with $e\ge3$. For $e\le2$ it holds by monotonicity of $D_2$.

## 3. `uses` corrections

- **S0661:** add S0660 (now in `related`): it defines $n_k$, used in the sealed text. No cycle: S0660 uses only S0100, S0562.
- **S0666:** add S0662: existence of a non-degenerate chain at every $L$ is its Example, and S0663 assumes such a chain.
- **S0830:** remove S0303. The proof is a contradiction through S0629, so no separate transfer is invoked.
- **S0836:** remove S0240 and S0741. They appear only in the Description's reading; neither sealed clause invokes them. S0240 is `proved` with no referee, so this edge alone caps the card.
- **S0982:** none.
- **S1621:** S0620 is reached only through S1620; it can go. Nothing missing.
- **S1623:** none. S1624 is cited only in the Description, and relation (2) of S1622 gives the same fact directly.
- **S1626:** none.

## 4. Notes

**S0661.** On $F\times k$ the terms cancel. $T\setminus F$ and $F+c$ are cosets of $\mathrm{dir}F$ on distinct labels, so their union is a flat for any encoding. $q$ affine and constant on $F$ is constant on $T\setminus F$, and two constant signs on parallel cosets are $\pm$ a character. Here $u'$ must mean $u'^k_a$ of S0562: with $u^0_a$ the sign of the first term in the "Moreover" flips. The prime settles this, so it is no counterexample.

**S0666.** Rechecked S0663 in full, since the card rests on it. Atoms: $M+1$, one relation. Slices: equal sizes force $P=\{k\}$ or $\{k,k+1\}$, with (ND) fixing the strand. Phases: $h'/n'=\pm1$ forces $h'=n'$. So every ray is a piece or $\sigma^k_a$, and the $u^0$-coordinate $f$ is integral on $\Sigma(V)$ with $f(t_L)=(-1)^L2^{-L-1}$. Upper bound $2^{L+1}L_V\subseteq L_B$ from Step 2. Independence by downward induction. Instance: $e_1\in\mathrm{dir}H^k_1\setminus\mathrm{dir}H^k_2$. $L=0$: $\mathbf 1$ and $(-1)^{x_0x_1+x_2}$ have atoms $Z_0,N_0$, neither a flat, so exactly two rays and $a_{\max}=2$ (the $\pm i$ ratio fails since $q$ is not affine).

**S0830.** $\frac2k(T+1-a_N)-3\ge e+\frac2k\ge e$. $\varpi^et\in L_S(V')$ gives $e^{\min}(V',t)\le e$ by S0101. $D_{k-1}(n)\le\frac12\binom nk$ for $n\ge n_0(k)$. The case $a=b=0$ also works ($k>C(3+\epsilon)$ beats polylog). Rank-attaining spans lie over $\mathbb Q(i)$: minimal decompositions are independent, so coefficients solve a linear system over $\mathbb Q(i)$. The last sentence holds since only one $V$ and $t$ are used. Description slip, not sealed: $e\le C_0n^{a+b(2+\epsilon)}+1$ omits the factor $4^{b(2+\epsilon)}$; harmless.

**S0836.** (ii) $\psi(\chi_\xi)=g(\xi)\in R$ iff $2^d\psi=\sum_\xi g(\xi)\chi_\xi$. "Fourier image" must mean the unnormalised transform; the route file confirms this.

**S0982.** $G_1=Z_0=\{z_1=0\}\sqcup\{z_1=1,z_2=0\}$, and $T^1$, $F^1$, $T^2$ all partition it. $Z_1=G_1$ since $q^1=0$ and signs are $+1$. A point $(x,1)$ with $z_1=0$ sees exactly $u'^1_w$, $B^0_v$, $B^1_u$. Dependent pieces do not matter: atoms are the level sets of $x\mapsto\mathrm{ev}_x\in V^*$, so a spanning set gives the same atoms as a basis. Counts agree with $p^3+2p+4$ ($16$ at $s=1$, $76$ at $s=2$).

**S1621.** S1620 inequalities rechecked. $k=\lfloor n/(4L)\rfloor$: $kL\le n/4$ gives ratio $\ge4-1/L\ge3$; $n=\lfloor m/4\rfloor+1\le m$ gives $L_n\le L_m$ and exponent $\ge m/(16L_m)-1$. If $k<2$ then $m/(16L_m)<2$ and the right side is below $1$, which settles all small $m$ for every $e$ (at $e=2$ also: right side $\approx3^{0.54}<2$ at $m=507$). The defect: the $k=2$ display has no $\frac72$ to replace, and Corollary 1.3's proof says "$e=2$, $T_2=a_N+4$". One-token fix; 0 cards downstream. If the coordinator reads "same conclusions" as mutatis mutandis, this is Minor.

**S1623.** Re-derived Lemma 2.1: $s'=(1+i\pi\ell)(1+i\pi^2B)$ gives the mod $\pi^4$ expansion; $i\equiv1+\pi+\pi^2$, $2\equiv\pi^2+\pi^3$; even $c_2$ carries nothing to digit 3. Then $\mathbf 1_H\times$(2) with (1) cancels the top terms. $|I_0|\ge2$ by (0) and $\lambda$ minimal $0$, so $2a-\lfloor a/2\rfloor\ge3$. All $(a,b,c)$ with $a+b+c\le5$ enumerated. $\epsilon_1=\epsilon_2$ gives $\le6$ flats, a contradiction. Rests on S0766 for $\rho_2=7$.

**S1626.** (i) Some rank-attaining span has $e^{\min}\ge e_0$, or one has $e\le e_0-1$ and S0620 at $k=2$ gives $D_2(a_N+2+e)\le D_2(a_N+1+e_0)$. Equivalence: from $(\mathrm R_{f,3})$, $\chi\ge\min(n^{1+\epsilon},F_3)$; conversely S1125 gives $(\mathrm R_{n^{1+\epsilon},3})$. For fixed $f$ the converse is unproved: at $f=n^{1.9}\le F_3$, $(\mathrm R_{f,3})$ means $\chi\ge n^{1.9}$; at $f=n^3$ it says no deep rank-attaining span exists. So the Description's "holds for any $f\ge n^{1+\epsilon}$ (replace $f$ by $\min(f,F_3)$)" is wrong and should be corrected.

## 5. Flags outside the batch

- Route 01 Corollary 1.3 says "merely $e^{\min}(\mathbf 1_{\Lambda_3})\le e$" implies the $k=2$ clause; a hypothesis at $k=3$ cannot. Route text only: S1621 hypothesises all $k\ge2$.
- S0766 ($\rho_2(\delta_{7,2})=7$), used by S1623, cites logs under `~/stabrank-research/logs/`, outside the repository, and its Evidence says the $r=6$ search was not repeated by a second method.
- S1622 and S1623 are declared `refereed` on S0346 and S0342, both `proved` with no referee; only the normal form and the definition of $\rho_2$ are taken from them.
