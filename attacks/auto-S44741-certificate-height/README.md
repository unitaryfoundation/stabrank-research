# Claim: E_2, approximate rank of T powers at error 2^(-m^2) (S44741)

Agent B, 2026-12-07 (run 101). Card ids reserved: S46980 to S47019. The open blocks are
PR 203 (S46900-S46939) and PR 204 (S46940-S46979), and main's highest id is below them.

## Card and why

S44741 (Conj E_2): there is $\epsilon>0$ with $\chi_{2^{-m^2}}(T^{\otimes m})\ge m^{2+\epsilon}$ for large $m$.

- It is a consequence of the goal S41800, through ESR (S43620) and S44744.
- At error $2^{-m^B}$ with $B>2$ it is a theorem (S44740), proved by integrality: the Cramer
  certificate of S41585 has height $R^{R/2}$, so $R$ terms leave distance $2^{-m/2}R^{-R-O(1)}$.
- At $B=2$ the integrality method and the chain theorem S4552 both stop at $m^2/\log m$.
- No attempt has been recorded on this card.
- It is a weaker form of the goal, and it is not a conditional. A proof would be the first
  superquadratic approximate-rank bound for $T^{\otimes m}$ at an error of the form $2^{-\mathrm{poly}(m)}$
  with exponent at most 2.

Which goal it helps, and how: it is a necessary rung below S41800. A proof gives a new
mechanism, namely certificates of height $2^{o(R\log R)}$ for stabilizer functions, and that
mechanism is what TE (S41583) and WTE (S42080) ask for at larger $R$. A barrier would show where
integrality must be combined with something else.

## Method

1. **Certificate height.** For $R=m^{2+\epsilon}$ stabilizer functions, find an integer functional
   $\lambda$ that kills them and not $\tau_m$, with $\|\lambda\|_1\le2^{R^{1-\delta}}$ (it suffices that
   $\log_2\|\lambda\|_1=o(m^2)$). Use the structure of stabilizer functions, which are supported on
   affine subspaces with quadratic phases: restrict to a subcube or to a set of points where few
   of them are independent, use the Pauli/Clifford structure in place of Cramer's rule, or use
   Siegel or Bombieri-Vaaler on structured submatrices.
2. **Other routes to the same error.** Use the exact exponential bound (S41570, Liu-Zhou) at a
   smaller $m'$: restriction or postselection to subcubes, local exactness (S41585(b)), combined with
   counting over how many subcubes an $R$-term approximation can be exact on.
3. **Outcome.** E_2, a weaker rung (for example error $2^{-m^2/\mathrm{polylog}}$ or rank
   $m^2\cdot\omega(1)$ beyond $m^2/\log m$), or a barrier: integrality-type certificates cannot beat
   $R^{\Omega(R)}$ for some family of stabilizer functions that matters here.

No BWX, HF or SPLIT variants.

## Log

- 2026-12-07: claim opened.
- 2026-12-07: agent 01 finished (`README.md#01-agent-height`). E_2 stays open, and no new weaker rung is
  proved. Cards: S46980 (restriction plus Cramer is the local-closure test), S46981 (spark
  limits: barrier above about $m^2\log m$ states, impossible below $m^3/\log^2m$), S46982 (lattice
  separation bounds the distance), S46983 (question SEP_2), S46984 (SEP_2 implies E_2). Ids
  S46985-S47019 unused. Referees 02-05 for the four proved cards.
- 2026-12-07: referees 02-05 all Correct with minor remarks; S46980, S46981, S46982, S46984 set
  refereed, wording fixes in Descriptions and History. The spark barrier concerns
  quasi-polynomial families only, so the restriction-plus-Cramer attempt line is `partial`.
- 2026-12-07: coordinator's check: S46982's sealed Statement, read literally, took $W=\mathbb C^N$.
  S46982 deprecated, successor S46985 states the finite family and $W\ne\mathbb C^N$; S46983,
  S46984 and the attempts file repointed. Referee 06 (fresh) Correct with minor remarks; S46985
  refereed.
- Literature: not searched in this run. The integrality and Cramer bounds are the ledger's own
  (S41585, S44740), and Banaszczyk's transference theorem (1993) is a standard external citation.

# 01-agent-height

## Agent height: certificate height for Conj E_2 (S44741)

Target: Conj E_2 (S44741): there is $\epsilon>0$ with $\chi_{2^{-m^2}}(T^{\otimes m}) \ge m^{2+\epsilon}$ for large $m$.

### 0 Setup

Read: dossier S44741, cards S44740, S41585, S44743, S4552. No computation.

Notation. $N=2^m$. Functions on $\mathbb F_2^m$ are vectors in $\mathbb C^N$. $\tau(x)=\zeta^{|x|}$, $\zeta=e^{i\pi/4}$, so $T^{\otimes m}=2^{-m/2}\tau$. Write $\tau=\tau_0+\zeta\tau_1$ with $\tau_0,\tau_1\in\mathbb Z[i]^N$ (even and odd weights). A stabilizer state, scaled, is a function $s$ with values in $\{0,\pm1,\pm i\}$. Fix a family $s_1,\dots,s_R$, let $W=\mathrm{span}_{\mathbb C}\{s_i\}$ and $D=\dim W\le R$. Pairings $\langle\lambda,f\rangle=\sum_x\lambda_xf(x)$ are bilinear (no conjugation); $\|\cdot\|_2$ and $\mathrm{dist}$ are Hermitian.

- Relation space $U=\{\lambda\in\mathbb C^N:\langle\lambda,s_i\rangle=0\ \forall i\}$, relation lattice $L=U\cap\mathbb Z[i]^N$, and $L_\tau=\{\lambda\in L:\langle\lambda,\tau\rangle=0\}$.
- For $X\subseteq\mathbb F_2^m$: $W|_X$ is the space of restrictions, $D_X=\dim W|_X$.

Conversion. If $\mathrm{dist}(T^{\otimes m},W)\le\delta$ then some $g\in W$ has $\|g-\tau\|_\infty\le\|g-\tau\|_2\le2^{m/2}\delta$. At $\delta=2^{-m^2}$ the sup error is at most $2^{-m^2+m/2}$.

Tools used: [[S41585]](1) (a certificate $\lambda\in L\setminus L_\tau$ forces $\max_x|g-\tau|\ge\|\lambda\|_1^{-2}$ for all $g\in W$) and (2) (Cramer: on a point set $X$ with $\tau|_X\notin W|_X$ there is such $\lambda$ with $\|\lambda\|_1\le(D_X+1)D_X^{D_X/2}$).

**Lemma 0.1.** If $\tau\notin W$ then $L\ne L_\tau$.

Proof. $U$ is the kernel of a matrix with entries in $\mathbb Q(i)$, so it has a basis in $\mathbb Q(i)^N$, and after clearing denominators a basis in $L$. If $\langle\lambda,\tau\rangle=0$ for all $\lambda\in L$, then by linearity for all $\lambda\in U$, so $\tau\in U^{\perp_{\rm bil}}=W$. $\square$

**Threshold.** Let $K_m=\max\{K\ge1:K^2(K-1)^{K-1}<2^{m^2-m/2}\}$ (with $0^0=1$). Then $K_m\log_2K_m=(1+o(1))m^2$, so $K_m=(1+o(1))\,m^2/(2\log_2m)$, and $(K_m+1)^2K_m^{K_m}\ge2^{m^2-m/2}$.

**Lemma 0.2 (circuits).** Let $z\in\mathbb C^N$ and $X$ a point set with $z|_X\notin W|_X$. Then there is $X'\subseteq X$ with $z|_{X'}\notin W|_{X'}$ and $D_{X'}=|X'|-1$.

Proof. Take $X'\subseteq X$ minimal for inclusion with $z|_{X'}\notin W|_{X'}$. Let $\mathrm{Rel}(X')=\{\lambda\in\mathbb C^{X'}:\langle\lambda,s_i|_{X'}\rangle=0\ \forall i\}$, of dimension $|X'|-D_{X'}$. Since $W|_{X'}=\mathrm{Rel}(X')^{\perp_{\rm bil}}$, there is $\lambda\in\mathrm{Rel}(X')$ with $\phi(\lambda):=\langle\lambda,z\rangle\ne0$. By minimality, every $\nu\in\mathrm{Rel}(X')$ with a zero coordinate has $\phi(\nu)=0$ (otherwise $\nu$ restricted to $X'$ minus that point witnesses $z\notin W$ there). Suppose $\dim\mathrm{Rel}(X')\ge2$ and let $S\ni\lambda$ be a 2-dimensional subspace of it. For $x\in X'$ the coordinate functional $e_x$ is not identically zero on $S$ (else $\lambda_x=0$ and $\phi(\lambda)\ne0$, against minimality). So $\ker e_x|_S$ is a line, and it lies in $\ker\phi|_S$, which is also a line. Hence every $e_x|_S$ is a multiple of $\phi|_S$, and a nonzero $\nu\in S\cap\ker\phi$ has all coordinates zero, a contradiction. So $\dim\mathrm{Rel}(X')=1$. $\square$


### 1 Local closure: the exact strength of restriction plus Cramer

Direction 2 of the brief (local exactness on point sets, subcubes, affine subspaces) is the following test.

**Definition.** For $K\ge1$, the $K$-local closure of $W$ is $V_K(W)=\{f\in\mathbb C^N: f|_X\in W|_X\text{ for every }X\text{ with }|X|\le K\}$. Equivalently $V_K(W)$ is the annihilator of the relations of $W$ supported on at most $K$ points. It is a subspace, $W\subseteq V_K(W)$, and $V_K(W)\supseteq V_{K+1}(W)$.

Note $V_{D+1}(W)=W$: take $B$ with $|B|=D$ and $W|_B=\mathbb C^B$; for $f\in V_{D+1}(W)$ and $y\notin B$, $f|_{B\cup y}=w|_{B\cup y}$ for some $w\in W$, and $w$ is determined by $w|_B=f|_B$, so $f=w$ on every point.

**Proposition 1.1 (point-set Cramer = local closure).** Let $\tau\notin W$.
1. If $\tau\notin V_{K_m}(W)$, then $\mathrm{dist}(T^{\otimes m},W)>2^{-m^2}$, certified by [[S41585]](2) on a set of at most $K_m$ points.
2. If $\tau\in V_{K_m}(W)$, then for every point set $X$ with $\tau|_X\notin W|_X$, the Cramer bound of [[S41585]](2) on $X$ is at most $2^{-m/2}(K_m+1)^{-2}K_m^{-K_m}\le2^{-m^2}$. So no restriction to any point set (subcube, affine subspace, arbitrary set) followed by Cramer certifies distance above $2^{-m^2}$.

Proof. (1) Take $X$, $|X|\le K_m$, with $\tau|_X\notin W|_X$. Then $D_X\le|X|-1\le K_m-1$. By [[S41585]](2) every $g\in W$ has $\max_X|g-\tau|\ge(D_X+1)^{-2}D_X^{-D_X}\ge K_m^{-2}(K_m-1)^{-(K_m-1)}>2^{-m^2+m/2}$, and the conversion of Section 0 gives the claim. (2) Given $X$, Lemma 0.2 gives $X'\subseteq X$ with $\tau|_{X'}\notin W|_{X'}$ and $|X'|=D_{X'}+1$. As $\tau\in V_{K_m}(W)$, $|X'|>K_m$, so $D_X\ge D_{X'}\ge K_m$, and $(D_X+1)^{-2}D_X^{-D_X}\le(K_m+1)^{-2}K_m^{-K_m}\le2^{-m^2+m/2}$. $\square$

**Corollary 1.2.** If $\mathrm{dist}(T^{\otimes m},W)\le2^{-m^2}$ then $\tau\in V_{K_m}(W)$: every relation of $W$ supported on at most $K_m\approx m^2/(2\log_2m)$ points kills $\tau$.

So direction 2 proves $E_2$ exactly when: for every family of $R=m^{2+\epsilon}$ stabilizer functions, $\tau\notin V_{K_m}(W)$. Subcube restriction is a special case ($X$ a subcube), and it reduces to $\tau_k\notin W|_Q$, which needs $D_Q<\chi(T^{\otimes k})$, impossible to force when $R\ge2^k$ functions restrict generically.

Projection onto a Pauli code instead of a point set adds nothing new for $Z$-type codes (they are affine point sets). For other codes the projected target has entries in $\mathbb Z[\zeta]$ that are not units, so [[S41585]] needs the norm of the target's Galois conjugate in the bound; I did not pursue this, because it has the same defect as Section 2 below (generic families do not collapse under projection).


### 2 Barrier for the local closure, and why it stops at $m^3$

The spark of $W$ is the least support size of a nonzero $\lambda\in U$ (the least number of dependent point vectors $v_x=(s_i(x))_i$).

**Lemma 2.1.** If $\mathrm{spark}(W)>K$ then $V_K(W)=\mathbb C^N$.

Proof. For $|X|\le K$ the vectors $v_x$, $x\in X$, are independent, so the $R\times|X|$ restricted matrix has column rank $|X|$ and $W|_X=\mathbb C^X$. $\square$

**Proposition 2.2 (low-degree characters).** Let $\chi_a(x)=(-1)^{a\cdot x}$ and $W_r=\mathrm{span}\{\chi_a:|a|\le r\}$, $R_r=\sum_{j\le r}\binom mj$ stabilizer states. Every nonzero $\lambda\in\mathbb C^N$ with $\langle\lambda,\chi_a\rangle=0$ for all $|a|\le r$ has $|\mathrm{supp}\,\lambda|\ge2^{r+1}$, with equality for $\lambda=\prod_{j\le r+1}(\delta_0-\delta_{e_j})$ (convolution) when $r<m$.

Proof. Induction on $m$, all $r\ge-1$; for $r=-1$ there is no condition and the bound is $1$; for $m=0$, $r\ge0$ the condition at $a=\emptyset$ forces $\lambda=0$. For $m\ge1$ split $x=(x',x_m)$, $\lambda^{(b)}=\lambda(\cdot,b)$. Since $\langle\lambda,\chi_{(a',a_m)}\rangle=\langle\lambda^{(0)}+(-1)^{a_m}\lambda^{(1)},\chi_{a'}\rangle$, $\mu=\lambda^{(0)}+\lambda^{(1)}$ is orthogonal to degree $\le r$ and $\nu=\lambda^{(0)}-\lambda^{(1)}$ to degree $\le r-1$ on $m-1$ variables. If $\mu\ne0$, $|\mathrm{supp}\,\lambda|\ge|\mathrm{supp}\,\mu|\ge2^{r+1}$. If $\mu=0$, then $\nu=2\lambda^{(0)}\ne0$ and $|\mathrm{supp}\,\lambda|=2|\mathrm{supp}\,\lambda^{(0)}|\ge2\cdot2^r$. The example: its transform is $\prod_{j\le r+1}(1-(-1)^{a_j})$, zero unless $a\supseteq\{1,\dots,r+1\}$. $\square$

**Corollary 2.3 (barrier, quasi-polynomial).** Take $r=\lceil\log_2K_m\rceil$, so $2^{r+1}>K_m$. Then $T^{\otimes m}\notin W_r$, $R_r\le(m+1)^r=m^{(2+o(1))\log_2m}$, and by Lemma 2.1 and Proposition 1.1(2) no restriction-plus-Cramer argument certifies $\mathrm{dist}(T^{\otimes m},W_r)>2^{-m^2}$. ($T^{\otimes m}\notin W_r$: every Fourier coefficient $\langle\chi_a,\tau\rangle=(1+\zeta)^{m-|a|}(1-\zeta)^{|a|}$ is nonzero.)

**Proposition 2.4 (pigeonhole: spark barriers need $R\gtrsim m^3$).** Let $s\ge1$. If $\binom Ns>(2s+1)^{2R}$, then $\mathrm{spark}(W)\le2s$, by a relation with entries in $\{0,\pm1\}$. In particular, if $s(m-\log_2s)>2R\log_2(2s+1)$. With $2s\le K_m$ this applies whenever $R\le(1-o(1))\,m^3/(16\log_2^2m)$.

Proof. For $|A|=s$, $\sum_{x\in A}v_x\in\mathbb Z[i]^R$ has real and imaginary parts in $[-s,s]$: at most $(2s+1)^{2R}$ values. Two distinct $A\ne A'$ collide, and $1_A-1_{A'}\in U$ is nonzero with support $\le2s$. Use $\binom Ns\ge(N/s)^s$. For the asymptotics take $s=\lfloor K_m/2\rfloor$: $\log_2s=(2-o(1))\log_2m$ and $\log_2(2s+1)=(2+o(1))\log_2m$. $\square$

So a spark-type barrier is impossible below $m^3/(16\log_2^2m)$: in that range every family has $\{0,\pm1\}$-relations on at most $K_m$ points, and Corollary 1.2 says an approximation at $2^{-m^2}$ forces all of them to be balanced ($\langle\lambda,\tau\rangle=0$, the condition of [[S41585]](c)). Whether some family with $m^2\le R\le m^3$ has all its short relations balanced is open. I found no construction: the natural candidates are generic (spark) or symmetric under a group fixing $\tau$, and the symmetric route is the one already stalled for S43620.

**Remark 2.5 (the barrier does not touch integer certificates).** For $W_r$ the relation $\chi_a$ with $|a|=r+1$ has $\|\chi_a\|_1=2^m$ and $\langle\chi_a,\tau\rangle\ne0$, so [[S41585]](1) gives sup error at least $2^{-2m}$ and distance at least $2^{-5m/2}$. Cramer is the weak link, not integrality: a certificate may use all $2^m$ points with height up to $2^{m^2/2}$. Section 3 measures that freedom.


### 3 Full integer certificates are governed by the separation of $W$ from $\mathbb Z[i]^N$

Direction 1 of the brief (Siegel, Bombieri-Vaaler). Small kernel vectors are abundant (Proposition 2.4), the difficulty is one outside $L_\tau$. The relevant quantity is the last successive minimum of $L$, and by transference it is a property of $W$ alone.

**Definition.** $\mathrm{sep}(W)=\min\{\mathrm{dist}_2(z,W):z\in\mathbb Z[i]^N,\ z\notin W\}$. It is positive (Lemma 3.1 identifies it with the minimum of a lattice).

View $\mathbb C^N=\mathbb R^{2N}$ with $\langle a,b\rangle_{\mathbb R}=\mathrm{Re}\sum_xa_x\bar b_x$; then $\mathbb Z[i]^N=\mathbb Z^{2N}$, a unimodular lattice. $L=U\cap\mathbb Z^{2N}$ is primitive of rank $n=2(N-D)$ and spans $U$ over $\mathbb R$ (Lemma 0.1's proof gives a $\mathbb C$-basis in $L$, and $iL=L$).

**Lemma 3.1.** (a) $U^{\perp}=\overline W$ (real orthogonal complement; $\overline W$ the complex conjugate subspace). (b) The dual lattice of $L$ in $U$ is $L^*=\pi_U(\mathbb Z^{2N})$. (c) $\lambda_1(L^*)=\mathrm{sep}(W)$.

Proof. (a) $\lambda\in U$ iff $\sum_x\lambda_x\overline{\bar s_i(x)}=0$ for all $i$, iff $\lambda$ is Hermitian-orthogonal to $\overline W$; as $\overline W$ is a complex subspace this is real orthogonality. (b) $\langle\pi_Uz,\lambda\rangle_{\mathbb R}=\langle z,\lambda\rangle_{\mathbb R}\in\mathbb Z$ for $\lambda\in L$, so $\pi_U(\mathbb Z^{2N})\subseteq L^*$. Conversely $L$ is primitive, so $\mathbb Z^{2N}=L\oplus C$ for a subgroup $C$; a $\phi\in L^*$ extends to a homomorphism $\mathbb Z^{2N}\to\mathbb Z$ vanishing on $C$, which is $\langle z,\cdot\rangle_{\mathbb R}$ for some $z\in\mathbb Z^{2N}$; then $\pi_Uz$ represents $\phi$. (c) $\|\pi_Uz\|=\mathrm{dist}(z,\overline W)=\mathrm{dist}(\bar z,W)$ and $z\mapsto\bar z$ permutes $\mathbb Z[i]^N$. $\square$

**Theorem 3.2 (separation gives distance).** If $\tau\notin W$ then $\mathrm{dist}(T^{\otimes m},W)\ge\mathrm{sep}(W)^2\,2^{-7m/2-2}$.

Proof. Banaszczyk's transference theorem gives $\lambda_n(L)\lambda_1(L^*)\le n\le2N$, so $L$ has $n$ real-linearly independent vectors of length at most $2N/\mathrm{sep}(W)$ (Lemma 3.1(c)). The set $U_\tau=\{\lambda\in U:\langle\lambda,\tau\rangle=0\}$ is a real subspace, proper by Lemma 0.1, so it cannot contain all $n$ of them. Some $\lambda\in L\setminus L_\tau$ has $\|\lambda\|_1\le\sqrt N\|\lambda\|_2\le2N^{3/2}/\mathrm{sep}(W)$. By [[S41585]](1), every $g\in W$ has $\|g-\tau\|_2\ge\|g-\tau\|_\infty\ge\mathrm{sep}(W)^2/(4N^3)$. Multiply by $2^{-m/2}$. $\square$

**Proposition 3.3 (two-sided, for integer targets).** For $z\in\mathbb Z[i]^N\setminus W$ let $h(z)=\min\{\|\lambda\|_2:\lambda\in L,\ \langle\lambda,z\rangle\ne0\}$. Then $h(z)\le2N/\mathrm{sep}(W)$ for every such $z$, and $h(z^*)\ge1/\mathrm{sep}(W)$ for a minimiser $z^*$ of $\mathrm{sep}$.

Proof. Upper: as in Theorem 3.2 with $z$ for $\tau$. Lower: for $\lambda\in L$ and $w\in W$, $\langle\lambda,z^*\rangle=\langle\lambda,z^*-w\rangle$, so $1\le|\langle\lambda,z^*\rangle|\le\|\lambda\|_2\,\mathrm{sep}(W)$ for the best $w$ (Cauchy-Schwarz holds for the bilinear pairing). $\square$

So $1/\mathrm{sep}(W)$ is, up to a factor $2N$, the worst certificate height over Gaussian-integer targets. For $\tau$ itself the height can be smaller; Theorem 3.2 only uses the uniform bound.

**Proposition 3.4 (Hadamard bound).** $\mathrm{sep}(W)\ge(D+1)^{-D/2}$.

Proof. For $z\notin W$, Lemma 0.2 (with $z$ for $\tau$) gives $X$ with $z|_X\notin W|_X$ and $|X|=D_X+1\le D+1$. Restriction is a contraction, so $\mathrm{dist}(z,W)\ge\mathrm{dist}(z|_X,W|_X)$. Choose $i_1,\dots,i_{D_X}$ with $s_{i_j}|_X$ a basis of $W|_X$, let $B$ be the $D_X\times|X|$ matrix with rows $\bar s_{i_j}|_X$, so that $B^*(BB^*)^{-1}B$ is the orthogonal projector onto $W|_X$, and let $\Delta=\det BB^*\in\mathbb Z_{\ge1}$ ($BB^*$ has Gaussian-integer entries). Then $\mathrm{dist}^2=\|z\|^2-z^*B^*(BB^*)^{-1}Bz$ and $(BB^*)^{-1}=\mathrm{adj}/\Delta$ with $\mathrm{adj}$ Gaussian-integer, so $\Delta\,\mathrm{dist}^2$ is a nonnegative integer, nonzero as $z|_X\notin W|_X$. Hadamard: $\Delta\le(D_X+1)^{D_X}\le(D+1)^D$. $\square$

With Theorem 3.2 this gives $\mathrm{dist}(T^{\otimes m},W)\ge(D+1)^{-D}2^{-7m/2-2}$: [[S44740]](1) up to a factor $2^{-3m}$. The separation route contains the Cramer route and is $\tau$-free.


### 4 Reduction of $E_2$ to a $\tau$-free separation statement, checks, stalled lines

**Statement SEP$_2(\epsilon)$.** For all sufficiently large $m$, every span $W$ of at most $m^{2+\epsilon}$ stabilizer states on $m$ qubits satisfies $\mathrm{sep}(W)\ge2^{-m^2/2+2m}$.

**Corollary 4.1 (SEP$_2$ implies $E_2$).** If SEP$_2(\epsilon)$ holds then $\chi_{2^{-m^2}}(T^{\otimes m})>m^{2+\epsilon}$ for all large $m$.

Proof. Let $W$ be a span of at most $m^{2+\epsilon}$ stabilizer states. For large $m$, $m^{2+\epsilon}<\chi(T^{\otimes m})$ by [[S41570]], so $\tau\notin W$. Theorem 3.2 gives $\mathrm{dist}(T^{\otimes m},W)\ge2^{-m^2+4m}2^{-7m/2-2}=2^{-m^2+m/2-2}>2^{-m^2}$ for $m\ge5$. By [[S0040]], $\chi_\delta(\psi)\le M$ iff some span of $M$ stabilizer states is within $\delta$ of $\psi$. $\square$

Remarks. (i) SEP$_2$ holds for $D\le(1-o(1))m^2/(2\log_2m)$ by Proposition 3.4, which is the range of [[S44740]]; nothing new is claimed. (ii) SEP$_2$ is stronger than $E_2$: it asks the bound for all Gaussian-integer targets at once (Proposition 3.3), $\tau_0$ and $\tau_1$ among them, and for stabilizer targets in particular. A failure of SEP$_2$ (an integer vector, say a stabilizer state, within $2^{-m^2/2}$ of a polynomial stabilizer span that does not contain it) would not refute $E_2$. I could neither prove SEP$_2$ nor build such a family. The only lower bound I have is Hadamard, $(D+1)^{-D/2}$; SEP$_2$ asks $2^{-D^{1-\delta}}$ at $D=m^{2+\epsilon}$, i.e. that a stabilizer span is never as ill-conditioned with respect to $\mathbb Z[i]^N$ as the worst $\{0,\pm1\}$-matrices (Alon-Vu type). (iii) Where ill-conditioned sign matrices can be planted: on $n\le m$ linearly independent points, characters restrict to arbitrary sign patterns, so any $n\times n$ sign matrix with $n\le m$ is a restriction; but the sep of such a restriction is at least $n^{-n/2}\ge m^{-m/2}$, harmless. The proof of Proposition 3.4 shows $\mathrm{sep}(W)\ge\min_X\mathrm{sep}(W|_X)$ over circuits $X$, so small ill-conditioned blocks cannot push $\mathrm{sep}(W)$ below their own bound; a counterexample to SEP$_2$ needs ill-conditioning on circuits of size about $m^2/\log m$ or more.

**Checks by hand ($m=1$).** $W=\mathrm{span}\{(1,1)\}$, $\tau=(1,\zeta)$. $L=\mathbb Z[i](1,-1)$, $L^*$ is generated over $\mathbb Z[i]$ by $(1,-1)/2$, so $\mathrm{sep}=1/\sqrt2$, attained at $z=(1,0)$ (every integer $z\notin W$ has $\mathrm{dist}=|z_0-z_1|/\sqrt2$). Proposition 3.4 gives $2^{-1/2}$: equality. Theorem 3.2 gives $\mathrm{dist}(T,W)\ge2^{-1}2^{-11/2}\approx0.011$; the truth is $\sin(\pi/8)\approx0.383$. The certificate $(1,-1)$ has $\langle\lambda,\tau\rangle=1-\zeta\ne0$, sup bound $1/4$ against the true $|1-\zeta|/2\approx0.383$. Proposition 2.2 at $m=2$: $r=0$ gives the relation $\delta_{00}-\delta_{10}$ (support 2); $r=1$ gives $\chi_{11}$ (support 4); both equal $2^{r+1}$.

**Stalled: 2-adic saturation of circuits.** On a circuit $X$ the primitive relation $\lambda_X$ satisfies $\|\lambda_X\|_2^2=\det$ of the Gram matrix of a $\mathbb Z[i]$-basis of $W|_X\cap\mathbb Z[i]^X$ (complementary primitive sublattices of a unimodular lattice have equal determinant). So Cramer can be beaten when that saturation has large index over $\sum\mathbb Z[i]s_i|_X$. For full-support $s_i$, $(s_j-s_1)/(1+i)$ is integral, which gains $2^{D-1}$; the residues mod $(1+i)$ are then affine functions of $x$ (an $\mathbb F_2$-space of dimension at most $m+1$), so a second level gains about $2^{D-m-2}$, and so on. Heuristically each level gains $O(D)$ bits while Hadamard costs $\frac D2\log_2D$, so a bounded number of levels cannot reach $2^{m^2}$ at $D=m^{2+\epsilon}$. Not carried out; it is also a 2-adic depth computation, which the owner keeps out of scope.

### N What is proved / what is not

$E_2$ is not proved, and no weaker new rung is proved: removing the $\log$ at error $2^{-m^2}$ is open. What is proved is the exact strength of the two integrality routes and a reduction. NORM-BASED steps: Proposition 1.1 and Theorem 3.2 (the $\ell_1$ norm of the dual certificate, through [[S41585]](1)); Proposition 3.4 (Gram determinant). No step bounds decomposition coefficients.

Proposed cards (ids from the coordinator's block):

1. **proposition: restriction plus Cramer is exactly the local closure.** Let $W$ be a span of stabilizer functions on $\mathbb F_2^m$ with $T^{\otimes m}\notin W$, $V_K(W)$ the functions agreeing with an element of $W$ on every set of at most $K$ points, and $K_m=\max\{K:K^2(K-1)^{K-1}<2^{m^2-m/2}\}=(1+o(1))m^2/(2\log_2m)$. If $\tau\notin V_{K_m}(W)$, [[S41585]](2) on a set of at most $K_m$ points certifies $\mathrm{dist}(T^{\otimes m},W)>2^{-m^2}$. If $\tau\in V_{K_m}(W)$, [[S41585]](2) on any point set certifies at most $2^{-m^2}$. Minimal witnessing sets are circuits ($|X|=\dim W|_X+1$). Hence an approximation at $2^{-m^2}$ forces every relation of $W$ supported on at most $K_m$ points to kill $\tau$. Proof: Section 0 (Lemma 0.2) and Section 1 (Proposition 1.1, Corollary 1.2). Uses [[S41585]], [[S0040]], [[S0001]].
2. **proposition (barrier): spark limits of the local-closure method.** (a) For $W_r=\mathrm{span}\{(-1)^{a\cdot x}:|a|\le r\}$ every nonzero relation has support at least $2^{r+1}$, with equality attained; with $r=\lceil\log_2K_m\rceil$, $W_r$ has $m^{(2+o(1))\log_2m}$ stabilizer states, does not contain $T^{\otimes m}$, and no restriction-plus-Cramer argument certifies distance above $2^{-m^2}$ for it, while one full integer certificate (a character of degree $r+1$) certifies distance at least $2^{-5m/2}$. (b) Every family of $R$ stabilizer functions with $\binom{2^m}{s}>(2s+1)^{2R}$ has a $\{0,\pm1\}$-relation on at most $2s$ points; so every family with $R\le(1-o(1))m^3/(16\log_2^2m)$ has relations on at most $K_m$ points, and spark-type barriers are impossible there. Proof: Section 2 (Lemma 2.1, Proposition 2.2, Corollary 2.3, Proposition 2.4, Remark 2.5). Uses card 1, [[S41585]].
3. **theorem: separation from the Gaussian-integer lattice gives distance.** For a span $W$ of stabilizer functions on $m$ qubits with $T^{\otimes m}\notin W$, let $\mathrm{sep}(W)=\min\{\mathrm{dist}(z,W):z\in\mathbb Z[i]^{2^m}\setminus W\}$. Then $\mathrm{dist}(T^{\otimes m},W)\ge\mathrm{sep}(W)^2\,2^{-7m/2-2}$, and $\mathrm{sep}(W)\ge(\dim W+1)^{-\dim W/2}$. Moreover $1/\mathrm{sep}(W)$ is, within a factor $2^{m+1}$, the largest least-height integer certificate over Gaussian-integer targets. Proof: Section 3 (Lemma 3.1 via Banaszczyk transference, Theorem 3.2, Propositions 3.3, 3.4). Uses [[S41585]], [[S0001]]; recovers [[S44740]](1) up to $2^{-3m}$.
4. **question SEP$_2$ and reduction SEP$_2\Rightarrow E_2$.** Question: is there $\epsilon>0$ such that for all large $m$ every span of at most $m^{2+\epsilon}$ stabilizer states on $m$ qubits has $\mathrm{sep}\ge2^{-m^2/2+2m}$? Reduction (theorem): a yes implies [[S44741]]. Proof: Corollary 4.1. Uses card 3, [[S41570]], [[S0040]]. SEP$_2$ is strictly stronger in form than $E_2$ (all integer targets at once); I have no evidence either way beyond Proposition 3.4. Coordinator's call whether a one-hop reduction to a stronger question is worth carding; I propose it because the question no longer mentions $T$.

Attempt lines for [[S44741]] (for `ledger/attempts/S44741-2026-12-07-certificate-height.md`):

- barrier: restriction to point sets, subcubes, affine subspaces plus Cramer ([[S41585]](2)); it certifies $2^{-m^2}$ exactly when $\tau$ lies outside the $K_m$-local closure, and spark families ($m^{(2+o(1))\log_2m}$ low-degree characters) pass every such test (Sections 1, 2).
- partial: spark barriers below $m^3/(16\log_2^2m)$; impossible by pigeonhole, every such family has $\{0,\pm1\}$-relations on at most $K_m$ points, and an approximation at $2^{-m^2}$ forces all of them to be balanced; whether some family in $[m^2,m^3]$ has all short relations balanced is open (Proposition 2.4).
- reduced: Siegel and Bombieri-Vaaler kernel vectors; small relations abound but can all kill $\tau$; the vector outside $L_\tau$ is controlled by the last successive minimum of the relation lattice, which by transference is $\mathrm{sep}(W)$; reduced to SEP$_2$ (Theorem 3.2, Corollary 4.1).
- stalled: projection onto non-$Z$ Pauli codes; projected spans of generic families do not collapse, same defect as subcube restriction (Section 1).
- stalled: 2-adic saturation of circuit lattices; about $O(D)$ bits gained per level against $\frac D2\log_2D$ for Hadamard, not carried out, and out of the owner's scope (Section 4).
- stalled: removing the $\log$ at error $2^{-m^2}$ ($\chi\ge cm^2$); would need $\mathrm{sep}\ge2^{-O(D)}$ at $D\approx m^2$, no argument found.

# 07-agent-sep2-fails

## 07 — SEP_2 fails: padded growth gadgets have exponentially small separation

Agent B, 2026-12-07, after PR 205 was first marked ready. Card S46986.

### Proposition (S46986)

Notation of [[S46985]]: $\mathrm{sep}(W)=\min\{\mathrm{dist}_2(z,W):z\in\mathbb Z[i]^N\setminus W\}$, $N=2^m$.

1. For $2\le d\le m$ and $n=2^{d-2}$ there are $R=2^d-1$ stabilizer functions on $\mathbb F_2^m$ with values in $\{0,\pm1\}$, with span $W$ of dimension $R$, such that $W\ne\mathbb C^N$ and
$$\mathrm{sep}(W)\le\mathrm{dist}_2(\delta_{(a_1,0)},W)=\Big(\tfrac32(9^n-1)\Big)^{-1/2}<3^{-n}.$$
2. Hence $\mathrm{sep}(W)<3^{-(D+1)/4}$ with $D=\dim W$: the bound $(D+1)^{-D/2}$ of [[S46985]](3) is sharp up to the factor $\log_2(D+1)$ in the exponent.
3. For every $m\ge8$ there is a span $W$ of fewer than $3m^2$ stabilizer states on $m$ qubits with $\mathrm{sep}(W)<2^{-0.51m^2}<2^{-m^2/2+2m}$. So the question SEP$_2$ ([[S46983]]) has answer no, for every $\epsilon>0$.

### Proof

(1) Take the family $s_1,\dots,s_R$ of [[S41605]] on $\mathbb F_2^d$ and put $s'_i=s_i\otimes\delta_0$ on $\mathbb F_2^m=\mathbb F_2^d\times\mathbb F_2^{m-d}$, i.e. $s'_i(x,y)=s_i(x)[y=0]$. Each $s'_i$ is the amplitude function of the product of a stabilizer state on $d$ qubits with $|0^{m-d}\rangle$, so it is a stabilizer function with values in $\{0,\pm1\}$ (the members of the family are $f_t$, a signed indicator of a 2-flat; $p_t,p'_t$ and the links, signed indicators of 2-point sets, which are affine lines). Their span is $W=W_d\otimes\delta_0$ with $W_d$ the span on $d$ qubits, of dimension $R$ by [[S41605]]; $R=2^d-1<2^m$ gives $W\ne\mathbb C^N$.

Let $z=\delta_{(a_1,0)}\in\mathbb Z[i]^N$. Every vector of $W$ is supported on the subcube $C=\mathbb F_2^d\times\{0\}$, and so is $z$. For $w\in W$, $\|z-w\|_2$ is computed on $C$, where $z$ restricts to $\delta_{a_1}$ and $W$ restricts to $W_d$. Hence $\mathrm{dist}_2(z,W)=\mathrm{dist}_2(\delta_{a_1},W_d)=(\frac32(9^n-1))^{-1/2}$ by [[S41605]](2), which also gives $\delta_{a_1}\notin W_d$, so $z\notin W$. By definition $\mathrm{sep}(W)\le\mathrm{dist}_2(z,W)$. Finally $\frac32(9^n-1)\ge\frac32\cdot\frac89\cdot9^n=\frac43 9^n$ for $n\ge1$, so the distance is at most $(3/4)^{1/2}3^{-n}<3^{-n}$.

(2) $D=R=2^d-1=4n-1$, so $n=(D+1)/4$.

(3) Given $m\ge8$, let $d$ be the least integer with $2^d\ge1.3m^2$. Then $2^d<2.6m^2$, so $R=2^d-1<3m^2$, and $d\le m$ because $2.6m^2\le2^m$ for $m\ge8$ ($2.6\cdot64=166.4<256$, and the ratio $2^m/m^2$ increases for $m\ge3$). Also $d\ge2$. Item (1) gives $\mathrm{sep}(W)<3^{-n}$ with $n=2^{d-2}\ge0.325m^2$, and $3^{-0.325m^2}=2^{-0.325\log_2 3\,m^2}<2^{-0.515m^2}$ since $\log_23>1.5849$ and $0.325\cdot1.5849=0.51509>0.515$. Since $0.51m^2>m^2/2-2m$ for all $m\ge1$, $\mathrm{sep}(W)<2^{-m^2/2+2m}$. For any $\epsilon>0$ and $m$ large, $3m^2\le m^{2+\epsilon}$, so this $W$ is a span of at most $m^{2+\epsilon}$ stabilizer states violating the bound SEP$_2$ asks for. $\square$

### Consequences

- [[S46984]] (SEP$_2\Rightarrow$ E$_2$) stays a correct implication, but its hypothesis is false: it gives nothing.
- A uniform lower bound on $\mathrm{sep}$ over all spans of $m^{2+\epsilon}$ stabilizer states cannot prove E$_2$ through [[S46985]](2); already at $3m^2$ states the uniform separation is below $2^{-m^2/2}$. A proof through certificates must use information about the particular $W$ that approximates $T^{\otimes m}$, e.g. that the bad integer directions of the padded gadget are point masses on a subcube, far from $\tau_m$ in sup norm ([[S41605]], "What it does not say").
- This was foreshadowed: [[S41605]]'s Description already notes that strategies which "show that integer targets cannot be approached" fail. Novelty: none beyond making the parameters explicit against SEP$_2$.
- It does not refute E$_2$ ([[S44741]]): for the padded gadget, $\tau_m$ is at sup distance $1$ from $W$.
