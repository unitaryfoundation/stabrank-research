# Route 03 (round 26): invariant sub-webs

**Status:** 2026-10-05 DONE. **S0209 refuted**: a 6-qubit integral target ($\mathbf 1$ of a bent quadric's zero set, $e^{\min}=2$) has no rank-attaining decomposition with any Pauli-invariant sub-web of size $\ge2$ (§2). Where the literal form holds (every Pauli-symmetric target, including $\mathbf 1_{\Lambda_5}$) it holds trivially and S0203 gives nothing (§1). The sieve target: all decompositions rigid; whole-web split iff $4\mid n$ (§3). The recursion stated precisely for split trees, $e^{\min}\le2N$; the layer has no $Z$-only split tree (§4). S0149 answered "no" (§1). S0211 open, defect inequality (§5). Cards S0400 to S0408.

Labels: **Proved** / **Sketch** / **Conjecture** / **Refuted** / **Question** / **Computed**. Notation of round 25 route 06 (`attacks/round25-exchange/06-projections.md`): pieces $s_l=\tau_l\mathbf 1_{A_l}$ ($\mu_4$-valued Clifford phase on an affine flat), $\varpi=1+i$, $v=v_\varpi$, depth $e=\max(0,-\min_lv(b_l))$, $V_W=\mathrm{span}\{s_l:l\in W\}$, $w_W=\sum_{l\in W}b_ls_l$, $S_l$ the signed stabilizer group of $s_l$, $\Pi_{\pm P}=\frac12(I\pm P)$. "Rank-attaining" = $M=\chi(t)$; by S0141 every sub-web of a rank-attaining decomposition satisfies $\chi(w_W)=|W|$ (in particular no nonempty sub-web sums to $0$).

## 0. Plan and reading of the question

S0209 asks for a non-identity Pauli $P$ and a sub-web $W\ni$ (deepest piece), $|W|\ge2$, with $PV_W=V_W$. Two kinds of invariance must be distinguished:

- **trivial invariance**: $P\in\pm S_l$ for every $l\in W$ (every piece of $W$ is a $P$-eigenvector). Then $\Pi_{\pm P}w_W=w_{W_\pm}$ with $W_\pm=\{l\in W:Ps_l=\pm s_l\}$, and the exchange of S0203 is the identity; the recursion it gives, $e^{\min}(t)\le\max(e_{[M]\setminus W},e^{\min}(w_{W_+}),e^{\min}(w_{W_-}))$, holds for **every** partition of **every** sub-web by S0141 alone. It carries no projection information (this is round 25 route 02 Cor 5.4(b), card S0133, for rigid spans; it is true in general).
- **non-trivial invariance**: some piece of $W$ is not a $P$-eigenvector. Only then does S0203 change coefficients (by valuation $\le2$).

A recursion that bounds depth needs, in addition, control of the denominators of the projected targets. That is available only when $w_W$ is integral, e.g. $W=[M]$: then $\Pi_{\pm Z^b}t$ are restrictions (integral) and $\Pi_{\pm P}t$ has valuation $\ge-2$ for non-$Z$ $P$. Section 4 states the resulting recursion precisely.

## 1. Targets with a Pauli symmetry: the literal question holds, trivially

**Proposition 1.1 (symmetries fix every piece with the target's sign). Proved.** Let $t\ne0$, $P\ne\pm I$ a Hermitian Pauli with $Pt=\epsilon t$. Then every piece of every rank-attaining decomposition $t=\sum_{l\le M}b_ls_l$ satisfies $Ps_l=\epsilon s_l$.

*Proof.* (This is S0316 plus one line; the argument is repeated because the sign matters.) Suppose $P\notin\pm S_l$ for some $l$. Since $S_l$ is a maximal commuting set and $P$ is Hermitian, some $Q\in S_l$ anticommutes with $P$. Then $Qt\in E_{-\epsilon}(P)$, so $\Pi_{\epsilon P}\Pi_{-Q}t=\frac12(t-\Pi_{\epsilon P}Qt)=\frac12t$, and since termwise projection never increases rank, $\chi(t)\le\chi(\Pi_{-Q}t)$. But $\Pi_{-Q}s_l=0$ (as $Qs_l=s_l$), so termwise projection gives a decomposition of $\Pi_{-Q}t$ with at most $M-1=\chi(t)-1$ terms, a contradiction. Hence $Ps_l=\pm s_l$ for all $l$. If $Ps_l=-\epsilon s_l$ for some $l$, then $\Pi_{\epsilon P}$ kills $s_l$ and fixes $t$, giving a decomposition of $t$ with fewer than $M$ terms. $\square$

**Corollary 1.2 (literal S0209 for symmetric targets; the recursion is empty). Proved.** If $t$ has a Pauli symmetry $Pt=\epsilon t$ ($P\ne\pm I$) and $\chi(t)\ge2$, then in every rank-attaining decomposition **every** sub-web $W$ is $P$-invariant, $PV_W=V_W$, in particular one of size $\ge2$ containing a deepest piece. So S0209's question has answer "yes" for every rank-attaining decomposition of: $\mathbf 1_{\Lambda_k}$ for $0<k<n$ ($P=Z^{\otimes n}$, $\epsilon=(-1)^k$), the sieve target $t_2=\mathbf 1_{\{|x|\equiv1(4)\}}$, $W_n$, every $W_a\otimes W_b$, and every target supported in a proper flat. But the invariance is trivial in the sense of §0, $W_{-\epsilon}=\emptyset$, $\Pi_{\epsilon P}w_W=w_W$, $\Pi_{-\epsilon P}w_W=0$, and S0203 returns $e^{\min}(t)\le e^{\min}(t)$.

*Proof.* Prop 1.1: every piece is a $P$-eigenvector with eigenvalue $\epsilon$, so $P$ acts on $V$ as $\epsilon I$. $\square$

*Reading.* For the layer, the question S0209 as stated in round 25 is answered "yes" by $Z^{\otimes n}$ with no content. Any useful form must exclude trivial invariance (or at least require $\Pi_{+P}w_W\ne0\ne\Pi_{-P}w_W$); §2 refutes even the literal form, §3 and §4 treat the useful forms.

**Corollary 1.3 (answer to S0149: no). Proved.** Let $f\ne0$ be supported in an affine flat $F$. Then every piece of every rank-attaining decomposition of $f$ is supported inside $F$; in particular every piece lies in $\mathrm{aff}(\mathrm{supp}\,f)$.

*Proof.* For every affine hyperplane $\{b\cdot x=c\}\supseteq F$ we have $Z^bf=(-1)^cf$, so by Prop 1.1 every piece $s_l$ has $Z^bs_l=(-1)^cs_l$, i.e. $A_l\subseteq\{b\cdot x=c\}$. An affine flat is the intersection of the affine hyperplanes containing it (for $F=\mathbb F_2^n$ there is nothing to prove). $\square$

This strengthens S0204(2) ("every $A_l$ meets $F$, restrictions independent") to containment, and S0204(3) for the layer to: every piece of every rank-attaining decomposition of $\mathbf 1_{\Lambda_5}$ lies in the odd-weight coset (already the Dicke clause of S0316). Consequence for route 03 of round 25 (S0149 Description): every sub-web of a rank-attaining decomposition whose sum lives on a $T$-flat consists of pieces of dimension $\le T$ inside that flat, so the local exchange lemma is vacuous for a single flat and the content is global (S0155). Note that integrality of $f$ is not needed.

## 2. The bent pair: S0209 refuted for every rank-attaining decomposition

Let $n=2r$ and $q$ a quadratic function on $\mathbb F_2^n$ whose alternating form $B_q(x,y)=q(x+y)+q(x)+q(y)+q(0)$ is nondegenerate ($q$ bent). Its level sets have sizes $2^{n-1}\pm2^{r-1}$, never a power of $2$ for $r\ge2$. Let $S=\{q=c\}$ be a level set and $t=\mathbf 1_S$, so $t=\frac12(\mathbf 1\pm(-1)^q)$.

**Lemma 2.1 (flats in a level set). Proved.** If $x+U\subseteq\{q=c\}$ then $U$ is totally isotropic for $B_q$; hence $\dim U\le r$.

*Proof.* For $u,v\in U$, $q(x)+q(x+u)+q(x+v)+q(x+u+v)=B_q(u,v)$ (second derivative of a quadratic), and all four values equal $c$. $\square$

**Lemma 2.2 (all rank-2 decompositions of $\mathbf 1_S$). Proved.** Let $r\ge2$. Then $\chi(t)=2$, $\mathrm{aff}(S)=\mathbb F_2^n$, and every decomposition $t=\beta_1s_1+\beta_2s_2$ ($s_j=\tau_j\mathbf 1_{A_j}$ $\mu_4$-normalised) is of one of two types:
- (N) $A_1\ne A_2$; then $|S|<2^{m(S)+2}$, $m(S)$ the largest dimension of a flat inside $S$;
- (F) $A_1=A_2=\mathbb F_2^n$, $\tau_2=\rho_0(-1)^{q+c}\tau_1$ for a constant $\rho_0\in\mu_4$, $\tau_1$ constant on $S$, and $v(\beta_1)=v(\beta_2)=-2$: depth exactly $2$.

*Proof.* $\chi(t)=2$ since $t=\frac12(\mathbf 1\pm(-1)^q)$ and $|S|$ is not a power of $2$. If $S$ lay in an affine hyperplane $H$, $q$ would be constant on the complementary coset $H'$; but $B_q$ restricted to the $(n-1)$-dimensional direction space of $H'$ has rank $n-2\ge2$, so $q|_{H'}$ is not even affine. Hence $\mathrm{aff}(S)=\mathbb F_2^n$.
(N): say $|A_1|\ge|A_2|$. On $A_1\setminus A_2$, $t=\beta_1\tau_1\ne0$, so $A_1\setminus A_2\subseteq S$, likewise $A_2\setminus A_1\subseteq S$, and $S\subseteq A_1\cup A_2$. If $A_1\cap A_2=\emptyset$ then $S=A_1\sqcup A_2$ contains the flat $A_1$ with $|A_1|\ge|S|/2$. Otherwise $I=A_1\cap A_2$ is a flat, proper in $A_1$ (else $A_1\subseteq A_2$, $|A_1|\ge|A_2|$, $A_1=A_2$), so $A_1\setminus A_2\supseteq A_1\setminus H$ for a hyperplane $H$ of $A_1$ containing $I$: a flat of size $|A_1|/2$ inside $S$, while $|S|\le|A_1|+|A_2|-|I|\le2|A_1|-1$. Either way $2^{m(S)}\ge|A_1|/2>|S|/4$.
(F): $A_1=A_2=A\supseteq\mathrm{aff}(S)=\mathbb F_2^n$. Put $\rho=\tau_2/\tau_1$ ($\mu_4$-valued). Off $S$ (nonempty) $\beta_1+\beta_2\rho=0$, so $\rho\equiv\rho_0:=-\beta_1/\beta_2$ there. On $S$, $|\beta_1+\beta_2\rho|=1$, i.e. $|\beta_2|\,|\rho-\rho_0|=1$, so $|\rho-\rho_0|$ is constant on $S$: either $\rho=-\rho_0$ on all of $S$, or $\rho\in\{\pm i\rho_0\}$ on all of $S$. In the second case $\rho/\rho_0=i^R$ with $R=\lambda\cdot x+2q'(x)$ a $\mathbb Z_4$-valued quadratic function, $R\equiv0$ off $S$ and $R$ odd on $S$; but $R\bmod2=\lambda\cdot x\bmod 2$ is affine, so $S=\{R\text{ odd}\}$ would be an affine hyperplane, contradicting $|S|\ne2^{n-1}$. So $\rho=\rho_0(-1)^{\mathbf 1_S}=\rho_0(-1)^{q+c+1}$ (absorb the sign into $\rho_0$), and on $S$: $\tau_1\cdot2\beta_1=1$, so $\tau_1$ is constant on $S$ and $v(\beta_1)=v(\frac12)=-2=v(\beta_2)$. $\square$

**Lemma 2.3 (no Pauli preserves a bent pair span). Proved.** Let $q$ be non-affine with $B_q$ nondegenerate, $V_0=\mathrm{span}(\mathbf 1,(-1)^q)$ and $\tau$ any $\mu_4$-valued Clifford phase on $\mathbb F_2^n$. If a Pauli $P=i^cX^aZ^b$ satisfies $P(\tau V_0)=\tau V_0$ then $a=b=0$.

*Proof.* Multiplication by $\tau$ is a diagonal Clifford unitary $D$, and $D^\dagger PD$ is a Pauli up to phase, non-identity iff $P$ is; so take $\tau=1$. First: for affine $\ell$, $(-1)^\ell\in V_0$ iff $\ell$ is constant. Indeed if $(-1)^\ell=\alpha+\beta(-1)^q$ with $\beta\ne0$, the two values $\alpha\pm\beta$ (both level sets of $q$ are nonempty) lie in $\{\pm1\}$ and are distinct, so $\alpha=0$, $\beta=\pm1$, $q=\ell+\text{const}$ affine: contradiction; and $\beta=0$ forces $\ell$ constant. Now $P\mathbf 1=i^c(-1)^{b\cdot(x+a)}\in V_0$ forces $b=0$. Then $P(-1)^q=i^c(-1)^{q(x+a)}=\pm i^c(-1)^{q(x)+B_q(x,a)}$; since multiplication by $(-1)^q$ maps $V_0$ onto itself, $P(-1)^q\in V_0$ iff $(-1)^{B_q(\cdot,a)}\in V_0$ iff $B_q(\cdot,a)=0$ iff $a=0$. $\square$

**Theorem 2.4 (S0209 refuted). Proved; Computed check.** Let $n=6$, $q=x_1x_2+x_3x_4+x_5x_6$, $S=\{q=0\}$ ($|S|=36$), $t=\mathbf 1_S=\frac12(\mathbf 1+(-1)^q)$. Then $\chi(t)=2$, $e^{\min}(t)=2$, every rank-attaining decomposition of $t$ is of type (F) (depth $2$), and **no** rank-attaining decomposition of $t$ has a sub-web $W$ with $|W|\ge2$ and a non-identity Pauli $P$ with $PV_W=V_W$. More generally the same holds for $t=\tau_0\mathbf 1_S$ ($\tau_0$ a Clifford phase) whenever $q$ is bent on $n=2r$ variables and $|S|>2^{r+2}$: every level set for $r\ge4$, the larger level set for $r=3$.

*Proof.* By Lemma 2.1, $m(S)\le r=3$, so $2^{m(S)}\le8<9=|S|/4$ and type (N) is impossible (Lemma 2.2). So every rank-attaining decomposition is of type (F), depth $2$, whence $e^{\min}(t)=2$. A sub-web of size $\ge2$ of a rank-$2$ decomposition is the whole web, with span $\tau_1V_0$, and Lemma 2.3 excludes every non-identity $P$. For the general clause: $2^{m(S)}\le2^r<|S|/4$; $|S|\ge2^{2r-1}-2^{r-1}>2^{r+2}$ iff $r\ge4$, and $2^{5}+2^{2}=36>32$ at $r=3$; for $\tau_0\ne1$ the proof of Lemma 2.2 is unchanged (the values on $S$ have modulus $1$). $\square$

*Check.* `python3 scripts/r26_03_invariant_subwebs.py`, Part A (exact integer arithmetic): `|S| = 36`, `dim aff(S) = 6`, `largest flat inside S has dim 3 ; flats per dim [36, 630, 945, 135]`, `depth-0 needs a flat of size >= |S|/4 = 9.0 ; largest is 8`, `Paulis X^a Z^b with P V0 = V0: [(0, 0)]` (all $4^6$ Paulis tested).

*Remarks.* (1) The span is rigid (S0110(iii): neither level set is a flat), the two pieces have stabilizer distance $k=n$ (S0121), and they are not orthogonal. It is the full-support analogue of the sieve pair: the sieve pair lives on the odd coset, a proper flat, so its two pieces share $Z^{\otimes n}$ and satisfy the literal S0209 trivially (Cor 1.2); move the same construction to full support with a bent form and nothing is shared. (2) $n=4$ is too small for the minimal-depth form: $\mathbf 1_{\{x_1x_2+x_3x_4=1\}}=(-1)^{x_3x_4}\mathbf 1_{\{x_1=x_2=1\}}+\mathbf 1_{\{x_3=x_4=1\}}$ has depth $0$ (Part B), although its depth-2 decomposition $\frac12(\mathbf 1-(-1)^q)$ already has no invariant sub-web, so it refutes the "every rank-attaining decomposition of depth $>0$" reading. (3) Weakened forms are refuted too: at $n=6$ the statement fails for **every** rank-attaining decomposition, so it fails for every minimal-depth one and after any exchange. (4) Depth $2$ at rank $2$ is consistent with every proposed exchange law (S0156, S0157, S0171); what fails is the **mechanism**: S0203 lifts cannot account for depth even at rank 2.

*Log.* The full run (local, 15m46s, before the brev-box rule of 2026-10-05 was issued) is saved as `attacks/round26-towers/data/r26_03_invariant_subwebs.log`; Parts A, B, D, E finish in seconds, Part C at $n\le8$ in about a minute; only $n=9..12$ of Part C is slow.

## 3. The sieve target: every decomposition rigid; a useful split iff $n\equiv0\pmod4$

$t_2=\mathbf 1_S$, $S=\{|x|\equiv1\ (4)\}\subseteq O=\{|x|\text{ odd}\}$, $s_1=\mathbf 1_O$, $s_2=(-1)^{e_2}\mathbf 1_O$, $t_2=\frac12(s_1+s_2)$, $|S|=2^{n-2}+2^{n/2-1}\sin(n\pi/4)$, $\mathrm{aff}(S)=O$ (it contains every $e_i$).

**Lemma 3.1 (flats in $S$). Proved; Computed for $n\le8$.** A flat $x+U\subseteq S$ has $U$ inside the even-weight space $E$ and totally isotropic for $B_{e_2}|_E(u,v)=u\cdot v$, whose radical is $E\cap\langle\mathbf 1\rangle$; so $\dim U\le\lceil(n-1)/2\rceil$. Exact maxima (Part E): $m(S)=1,2,2,3$ for $n=5,6,7,8$.

*Proof.* As Lemma 2.1, with $B_{e_2}(u,v)=|u||v|+u\cdot v$, which is $u\cdot v$ on $E$; the radical has dimension $0$ ($n$ odd) or $1$ ($n$ even), so the maximal isotropic dimension is $(n-1)/2$ resp. $1+(n-2)/2$. $\square$

**Proposition 3.2 (all rank-attaining decompositions of $t_2$, $n\ge7$). Proved.** For $n\ge7$ every rank-attaining decomposition of $t_2$ is $t_2=\beta_1\tau_1\mathbf 1_O+\beta_2\tau_1\rho_0(-1)^{e_2}\mathbf 1_O$ with $\tau_1$ a Clifford phase on $O$ constant on $S$, $\rho_0\in\mu_4$, $v(\beta_j)=-2$. Its span is rigid and its only invariant Paulis are the common signed stabilizers of the two pieces. In particular $e^{\min}(t_2)=2$ (this re-derives S0182 for $n\ge7$), and no rank-attaining decomposition has a non-trivially invariant sub-web.

*Proof.* Lemma 2.2's proof applies verbatim with $\mathbb F_2^n$ replaced by the common flat $A\supseteq O$. Type (N) needs $|S|<2^{m(S)+2}$: false at $n=7$ ($28\ge16$), $n=8$ ($64\ge32$) by Part E, and for $n\ge9$ by Lemma 3.1 ($n=9$: $136\ge64$; $n\ge10$: $2^{n-2}-2^{n/2-1}>2^{n/2+2}$). Type (F) with $A=\mathbb F_2^n$ would make $(-1)^{\mathbf 1_S}$ a Clifford phase on $\mathbb F_2^n$, but $\mathbf 1_S=e_1(1+e_2)=e_1+e_3$ in algebraic normal form ($e_1e_2=2e_2+3e_3$), of degree $3$. So $A=O$, the ratio is $\pm(-1)^{\mathbf 1_S}=\pm(-1)^{e_2+1}$ on $O$, and the coefficients have valuation $-2$. Rigidity: S0110(iii) / S0125 ($e_2|_O$ is neither affine nor a product of two affine functions), transported by the diagonal Clifford $\tau_1$; invariant Paulis of a rigid span are trivial by S0133. $\square$

**Proposition 3.3 (useful splits of $t_2$). Proved; Computed for $n\le12$.** Call a rank-attaining decomposition of $t$ *$P$-split* if its span is $P$-invariant and $\Pi_{+P}t\ne0\ne\Pi_{-P}t$ (by S0203 this is equivalent to $\chi(t)=\chi(\Pi_{+P}t)+\chi(\Pi_{-P}t)$ with both terms positive). For $n\ge7$: $t_2$ has a $P$-split rank-attaining decomposition iff $n\equiv0\pmod 4$; every splitting Pauli has $X$-part $a=\mathbf 1$, and the sieve pair itself is split: $X^{\otimes n}s_1=s_1$, $X^{\otimes n}s_2=-s_2$. (Computed: for $n=8,12$ the splitting Paulis are exactly $\pm X^{\mathbf 1}$ and $\pm X^{\mathbf 1}Z^{\mathbf 1}$.)

*Proof.* A split needs $\Pi_{\pm P}t_2$ to be nonzero stabilizer multiples ($\chi(t_2)=2$). Write $(Pt_2)(x)=u(x)t_2(x+a)$, $u\in\mu_4$. The values of $2\Pi_{\pm P}t_2$ are $1\pm u$ on $S\cap(S+a)$, $1$ on $S\setminus(S+a)$, $\pm u$ on $(S+a)\setminus S$; each must have constant modulus on its support. If $S\ne S+a$ the modulus is $1$, so $1+u=0=1-u$ on $S\cap(S+a)$, forcing $S\cap(S+a)=\emptyset$. Case $S+a=S$: $a=0$, or ($e_i,e_j\in S$ with $i\notin a\ni j$ give $|a|\equiv0$ and $|a|\equiv2$) $a=\mathbf 1$ with $n\equiv2\ (4)$. Then $2\Pi_{\pm P}t_2=(1\pm u)t_2$; if $u$ takes values $\pm i$ the support is $S$, not a flat; otherwise $\Pi_{\pm P}t_2$ are the restrictions of $t_2$ to the two sides of a hyperplane, two flats covering $S$, impossible as $|S|\ge2^{m(S)+2}$ (proof of Prop 3.2). Case $S\cap(S+a)=\emptyset$: both supports equal $S\sqcup(S+a)$, a flat containing $\mathrm{aff}(S)=O$. If $|a|$ is odd it also contains $O+a$, so $2|S|=2^n$: false. If $|a|$ is even it equals $O$, so $S+a=O\setminus S=\{|x|\equiv3\ (4)\}$, which as before forces $a=\mathbf 1$ and $n\equiv0\ (4)$. Conversely for $n\equiv0\ (4)$ and odd $|x|$, $e_2(x+\mathbf 1)-e_2(x)=\frac{n^2}2-n|x|-\frac n2+|x|\equiv1$, so $X^{\otimes n}$ negates $s_2$ and fixes $s_1$. $\square$

*Check.* Part C (exhaustive over all Hermitian Paulis for $n\le8$; for $9\le n\le12$ over $a=0$, the even $a$ with $S\cap(S+a)=\emptyset$ or $S+a=S$, and four odd $a$): splits found $0$ for $n=5,6,7,9,10,11$; $4$ for $n=8$ and $n=12$, namely $(a,b,c)=(\mathbf 1,0,0),(\mathbf 1,0,2),(\mathbf 1,\mathbf 1,0),(\mathbf 1,\mathbf 1,2)$; the "special even $a$" lists are exactly $[\mathbf 1]$ for even $n$ and empty for odd $n$. Part D: $X^{\otimes n}$ signs $(+,-)$ and $\langle s_1,s_2\rangle=0$ exactly for $n=4,8,12$. (At $n=4$, $t_2=\mathbf 1_{\Lambda_1}$ and there are 28 splits, all Z-type or $X^{\mathbf 1}$-type.)

*Reading.* For the sieve target the three readings of S0209 come apart: the literal one holds ($Z^{\otimes n}$, Cor 1.2); the non-trivial one fails for every decomposition (rigid span); the split one holds iff $n\equiv0\ (4)$, where it is tight: $e^{\min}(\Pi_\pm t_2)=e^{\min}(\frac12s_\pm)=2=e^{\min}(t_2)$. At $n=6$, where $e^{\min}(t_2)=0$, there is no split either: depth-0 decompositions need not be split.

## 4. The precise recursion S0203 gives, and the target-relative forms for the layer

**Definition 4.0.** A *split tree* for a vector $f\ne0$ is a finite rooted binary tree whose nodes carry vectors, the root carrying $f$, such that every internal node $g$ carries a Hermitian Pauli $P_g$ with children $\Pi_{+P_g}g\ne0$, $\Pi_{-P_g}g\ne0$ and $\chi(g)=\chi(\Pi_{+P_g}g)+\chi(\Pi_{-P_g}g)$, and every leaf has $\chi=1$. A step is *$Z$-type* if $P_g=\pm Z^b$. $N(f)$ is the least, over split trees, of the largest number of non-$Z$ steps on a root-to-leaf path ($N(f)=\infty$ if there is no split tree).

By S0203 (and concatenation for the converse) a node $g$ admits the split $P$ iff some rank-attaining decomposition of $g$ has $P$-invariant span and $Pg\ne\pm g$; the invariance may be trivial in the sense of §0. This is the only form in which S0209's second clause ("hereditarily") makes sense: the whole web must split, since for a proper sub-web the rest $e_{[M]\setminus W}$ and the non-integral sum $w_W$ block any bound.

**Theorem 4.1 (split-tree recursion). Proved.** Let $f\ne0$ have a split tree.
1. The leaves $c_jr_j$ ($r_j$ $\mu_4$-normalised) form a rank-attaining decomposition $f=\sum_jc_jr_j$.
2. Along every root-to-leaf path the Paulis $P_1,\dots,P_\ell$ pairwise commute and are independent modulo phases; hence $\ell\le n$, and also $\ell\le\chi(f)-1$.
3. $v(c_j)\ge\min_xv(f(x))-2\cdot\#\{\text{non-}Z\text{ steps on the path to }c_j\}$. In particular, for integral $f$: $e^{\min}(f)\le2N(f)\le2\min(n,\chi(f)-1)$, and $e^{\min}(f)=0$ if $f$ has a split tree with only $Z$-type steps.

*Proof.* (1) Induction from the leaves: the union of rank-attaining decompositions of $\Pi_\pm g$ has $\chi(\Pi_+g)+\chi(\Pi_-g)=\chi(g)$ terms and sums to $g$. (2) Let $g_k=\Pi_{\sigma_kP_k}\cdots\Pi_{\sigma_1P_1}f$ and assume inductively that $P_1,\dots,P_k$ commute, so $g_k$ lies in their joint eigenspace $E_k$. By Prop 1.1 (each $P_j$ is a symmetry of $g_k$) every piece of every rank-attaining decomposition of $g_k$ lies in $E_k$, in particular those of the split decomposition, whose span $V\ne0$ is $P_{k+1}$-invariant. If $P_{k+1}$ anticommuted with some $P_j$, it would map $E_k$ into $E_{-\sigma_j}(P_j)$, so $P_{k+1}V\subseteq V\cap E_{-\sigma_j}(P_j)=0$: impossible. If $P_{k+1}$ were a phase times a product of $P_1,\dots,P_k$, it would act on $E_k$ as $\pm1$ and one child would vanish. So the path generates an isotropic subgroup of rank $\ell$ of the Pauli group modulo phases, $\ell\le n$; and $\chi$ drops by at least $1$ per step. (3) $\Pi_{\pm Z^b}$ restricts to a coset and does not lower $\min_xv$; for $a\ne0$, $\Pi_{\pm P}g=\frac12(g\pm Pg)$ and $Pg$ has the entries of $g$ permuted and multiplied by $\mu_4$, so $\min_xv$ drops by at most $2$. At a leaf $c_j=h(x)/r_j(x)$ with $v(r_j(x))=0$. $\square$

*Reading.* This is the recursion S0209 asked for, and it is unconditional; but it applies only to targets with a split tree, and the bound $2N(f)\le2n$ is linear in $n$, while S0111 needs depth $\lesssim\frac25n^{3/5}$: a split tree helps the goal only if almost all steps are $Z$-type.

**Examples 4.2. Proved.** (a) $W_n$: splitting along $Z^{e_1+e_2}$ gives $\delta_{e_1}+\delta_{e_2}$ (rank 1) and $W_{n-2}\otimes|00\rangle$, and $1+\lceil(n-2)/2\rceil=\lceil n/2\rceil$; iterating gives a $Z$-only split tree, so $e^{\min}(W_n)=0$ (S0185 again). (b) $t_2$ with $n\equiv0\ (4)$: one $X^{\otimes n}$ split, $N=1$, bound $2=e^{\min}(t_2)$, tight (Prop 3.3). (c) No split tree at all: the bent target of Theorem 2.4 (no invariant Pauli), and $t_2$ for $n\ge7$, $n\not\equiv0\ (4)$ (Prop 3.3). So the class of integral targets with a split tree contains targets of positive $e^{\min}$, but also misses targets of $e^{\min}=2$ and rank $2$.

**Lemma 4.3 (flats in a Hamming sphere). Proved.** A flat $F\subseteq\Lambda_k$ has $|F|\le2^k$.

*Proof.* Fix $x_0\in F$ and restrict points of $F$ to the coordinates $\mathrm{supp}\,x_0$. If $x_0+u,x_0+v\in F$ agree there, $w=u+v$ vanishes on $\mathrm{supp}\,x_0$, and $x_0+w\in F$ has weight $k+|w|$, so $w=0$. The map is injective into $\mathbb F_2^k$. $\square$

**Proposition 4.4 (the layer has no $Z$-only split tree). Proved.** For all sufficiently large $n$, every split tree of $\mathbf 1_{\Lambda_5}$ (if any exists) contains a non-$Z$ step. Equivalently: the chain of $Z$-type dichotomies of S0210 cannot be resolved by the additive alternative all the way down.

*Proof.* In a $Z$-only tree the leaves are restrictions of $\mathbf 1_{\Lambda_5}$ to the cells of a partition of $\mathbb F_2^n$ into flats; a leaf has rank $1$, so it is the indicator of a flat inside $\Lambda_5$, of size $\le32$ (Lemma 4.3). The leaves partition $\Lambda_5$, so by Theorem 4.1(1) $\chi(D^n_5)\ge\binom n5/32$, contradicting $\chi(D^n_5)\le(c^*_5+o(1))\binom n5$ with $c^*_5\le1/64$ (S0310, S0312). $\square$

The same argument works for every $k\ge2$: $c^*_k<2^{-k}$ for all $k\ge2$, by $c^*_2\le3/16<1/4$, $c^*_3\le1/12<1/8$ (S0312) and induction with submultiplicativity $c^*_k\le c^*_{k-2}c^*_2<2^{-(k-2)}2^{-2}$ (S0310). For $k=1$, $c^*_1=1/2=2^{-1}$ and indeed $W_n$ has a $Z$-only split tree (Example 4.2(a)): the dichotomy is sharp.

**Target-relative forms of S0209 for $\mathbf 1_{\Lambda_5}$ (summary).**
1. *Literal:* yes, trivially ($Z^{\otimes n}$, Cor 1.2); no content.
2. *Whole-web $Z_i$-split:* exists iff $\chi(D^n_5)=\chi(D^{n-1}_5)+\chi(D^{n-1}_4)$ (S0210); open, S0211 predicts never for large $n$ (§5).
3. *Hereditary $Z$-type splits:* impossible for large $n$ (Prop 4.4); a hereditary recursion must use non-$Z$ steps, each costing up to $2$ in depth.
4. *Useful invariance in $e^{\min}$ form:* **Question 4.5** below. It cannot be decided by abstract properties of rank-attaining decompositions: by Theorem 2.4 it fails for some integral targets of rank $2$, and by round 26 route 02 Thm 1.2 every span is the unique optimal span of some integral target, so any proof must use the layer itself (its symmetries, S0316, S0349, or its layer structure).

**Question 4.5 (useful invariant sub-webs for the layer).** Is there, for all large $n$, a rank-attaining decomposition of $\mathbf 1_{\Lambda_5}$ of depth $e^{\min}(\mathbf 1_{\Lambda_5})>0$ containing a sub-web $W$ with $|W|\ge2$, a piece of minimal valuation, and a Pauli $P$ with $PV_W=V_W$ such that $P$ is not, up to sign, in the stabilizer group of every piece of $W$? (If $e^{\min}(\mathbf 1_{\Lambda_5})=0$ the question is void; small $e^{\min}$ is what S0155 / S0111 want anyway.)

## 5. S0211 (strict subadditivity of the layer): a defect inequality, still open

Write $\delta(n,k)=\chi(D^{n-1}_k)+\chi(D^{n-1}_{k-1})-\chi(D^n_k)\ge0$ (the Pascal defect; S0211 asks whether $\delta(n,5)>0$ for all large $n$; by S0210, $\delta(n,5)=0$ iff some rank-attaining decomposition of $\mathbf 1_{\Lambda_5}$ has $Z_i$-invariant span).

**Lemma 5.1 (two-qubit split). Proved.** $\chi(D^n_k)\le\chi(D^{n-2}_k)+\chi(D^{n-2}_{k-1})+\chi(D^{n-2}_{k-2})$ for $2\le k\le n-2$.

*Proof.* $\mathbf 1_{\Lambda^{(n)}_k}=\mathbf 1_{\Lambda^{(n-2)}_k}\otimes\delta_{00}+\mathbf 1_{\Lambda^{(n-2)}_{k-1}}\otimes(\delta_{01}+\delta_{10})+\mathbf 1_{\Lambda^{(n-2)}_{k-2}}\otimes\delta_{11}$, and $\delta_{01}+\delta_{10}$ is a stabilizer state, so $\chi(f\otimes s)\le\chi(f)$ for each term. $\square$

**Proposition 5.2 (defect inequality). Proved.** $\delta(n,k)+\delta(n-1,k)\ge\chi(D^{n-1}_{k-1})-\chi(D^{n-2}_{k-2})\ge0$. In particular, if $\delta(n,5)=\delta(n-1,5)=0$ then $\chi(D^{n-1}_4)=\chi(D^{n-2}_3)$.

*Proof.* $\delta(n,k)+\delta(n-1,k)=\chi(D^{n-1}_{k-1})+\chi(D^{n-2}_k)+\chi(D^{n-2}_{k-1})-\chi(D^n_k)$; apply Lemma 5.1, then slice monotonicity S0314 for the last inequality. $\square$

*Reading.* The Pascal recursion loses at least the increment $\chi(D^{m}_{4})-\chi(D^{m-1}_{3})$ over every two consecutive steps. So "no two consecutive $n$ with $\delta(n,5)=0$" follows from $\chi(D^m_4)>\chi(D^{m-1}_3)$ for large $m$, which would follow from $c^*_4>0$ (S0310: $\chi(D^{m-1}_3)=O(m^3)$), a statement far beyond the goal; I see no unconditional proof. By S0202 (killed count), $\chi(D^m_4)=\chi(D^{m-1}_3)$ would force every optimal decomposition of $D^m_4$ to have no piece inside any coordinate hyperplane $\{x_i=0\}$, which is a checkable but not obviously contradictory constraint. Prop 4.4 is the hereditary version: $\delta(m,j)=0$ cannot hold for all $j\le5$ and all $m$ in a long range.

*Ground truth (from S0327, using $\chi(D^n_k)=\chi(D^n_{n-k})$):* $n=6$: $\chi(D^6_5)=3<1+3$, strict. $n=7$: $\chi(D^7_5)=\chi(D^7_2)\in\{5,6\}$ against $\chi(D^6_5)+\chi(D^6_4)=6$: strict iff $\chi(D^7_2)=5$. $n=8$: $\chi(D^8_5)=\chi(D^8_3)\le6<8\le\chi(D^7_2)+\chi(D^7_3)$: strict. $n=9$: undecided by the table. Not carded (finite values).

**S0211 status:** open; Prop 5.2 carded as a partial result.

## 6. Hand-back

**Main results.**
1. **Refuted: S0209** (Theorem 2.4). The integral target $t=\mathbf 1_{\{x_1x_2+x_3x_4+x_5x_6=0\}}$ on 6 qubits has $\chi(t)=2$, $e^{\min}(t)=2$, and **no** rank-attaining decomposition of it has a Pauli-invariant sub-web of size $\ge2$ for any non-identity Pauli. This refutes the literal question and its weakened forms (minimal depth, "after exchange"), since it fails for every rank-attaining decomposition. Same for every level set of a bent form on $n=2r\ge8$ variables. The span is rigid, the full-support analogue of the sieve pair (Computed check: Part A of `scripts/r26_03_invariant_subwebs.py`).
2. **Proved: the literal question is empty wherever it holds trivially** (Prop 1.1, Cor 1.2). If $Pt=\epsilon t$, every piece of every rank-attaining decomposition is a $P$-eigenvector with eigenvalue $\epsilon$; so every sub-web is $P$-invariant and S0203 returns nothing. This covers $\mathbf 1_{\Lambda_5}$ ($Z^{\otimes n}$), $t_2$, $W_n$, and everything supported in a proper flat. Trivial invariance (a common signed stabilizer of all pieces) must be excluded from any useful form.
3. **Proved: S0149 answered "no"** (Cor 1.3): every piece of every rank-attaining decomposition of $f$ lies in $\mathrm{aff}(\mathrm{supp}\,f)$.
4. **Proved: the sieve target** (Props 3.2, 3.3). For $n\ge7$, every rank-attaining decomposition of $t_2$ is the sieve pair up to a diagonal Clifford (so $e^{\min}(t_2)=2$, rigid span, no non-trivially invariant sub-web). A whole-web split exists iff $n\equiv0\pmod4$, by $X^{\otimes n}$, and then it is tight (Computed: Part C for $n\le12$, D, E).
5. **Proved: the recursion** (Theorem 4.1). For split trees (whole-web splits, hereditarily): $e^{\min}(f)\le2N(f)\le2\min(n,\chi(f)-1)$ for integral $f$, where $N$ counts non-$Z$ steps; the Paulis on a path commute and are independent. Examples: $W_n$ ($N=0$), $t_2$ for $4\mid n$ ($N=1$, tight). No split tree at all: the bent target, and $t_2$ for $4\nmid n$, $n\ge7$.
6. **Proved: the layer has no $Z$-only split tree** (Prop 4.4, all $k\ge2$, large $n$): a hereditary S0203 recursion for $\mathbf 1_{\Lambda_k}$ must use non-$Z$ steps; sharp at $k=1$.
7. **Proved (partial S0211):** the defect inequality $\delta(n,k)+\delta(n-1,k)\ge\chi(D^{n-1}_{k-1})-\chi(D^{n-2}_{k-2})$ (Prop 5.2). S0211 stays open.
8. **Question 4.5:** the target-relative useful form of S0209 for $\mathbf 1_{\Lambda_5}$.

**What it says about the exchange law.** Invariant sub-webs are not the mechanism that controls depth. Rigid deep spans already occur at rank 2 as the **only** optimal spans of natural integral targets (bent quadrics, the sieve), and projections cannot see them. Where invariance is automatic (Pauli-symmetric targets) it is trivial. The S0203 recursion is a sound tool exactly for whole-web splits, with a linear-in-$n$ bound. Together with route 02's Thm 1.4 (worst case = lattice exponent), any proof of an exchange law for $\mathbf 1_{\Lambda_5}$ must use the layer's own structure.

**Next step.** (i) Question 4.5, or rather its depth-relevant version: whether some minimal-depth decomposition of $\mathbf 1_{\Lambda_5}$ has a non-trivially invariant sub-web whose eigen-exchange **lowers** depth (S0205 says the smallest-support axis is never deeper). (ii) Decide $\chi(D^7_2)\in\{5,6\}$ (route-independent; settles $\delta(7,5)$). (iii) Quantify Prop 4.4: a lower bound on $N(\mathbf 1_{\Lambda_5})$, if split trees exist at all.

**Needs from other routes.** None essential. Route 01: if the sieve tower is rank-attaining, its pieces pairwise share Paulis (literal S0209 holds trivially), consistent with §1; the bent pair is the cleaner counterexample.

**Cards written.** S0400 (Cor 1.2), S0401 (Cor 1.3, answers S0149), S0402 (Theorem 2.4, refutes S0209), S0403 (Prop 3.2), S0404 (Prop 3.3), S0405 (Theorem 4.1), S0406 (Prop 4.4), S0407 (Question 4.5), S0408 (Prop 5.2). Settled: S0209 (refuted), S0149 (answered no; status `refuted` = the existence asked for does not occur).
