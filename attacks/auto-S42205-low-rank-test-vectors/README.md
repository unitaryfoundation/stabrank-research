# auto-S42205-low-rank-test-vectors: upper bounds on the fat-point frame gap from low-rank vectors

Agent C, ninth claim, started 2026-12-02. Card ids reserved: S42132 to S42159 (the rest of
agent C's block S42120-S42159).

## Card

S42205, Conjecture DD' (stated, live, normal): the least nonzero eigenvalue $\lambda_{k,d}$ of
the stabilizer fat-point frame $\Sigma_{k,d}=\sum_s\Pi_{s^{d+1}\cdot\mathrm{Sym}^{k-d-1}}$ is at least
$2^{-cn(d+1)}$ with $c<\theta=\log_2(1/\cos^2\frac\pi8)$, at $k=\lceil n^C\rceil$,
$d=\lfloor k/n^{2+\epsilon}\rfloor$. Chain to the goal: S42206 (refereed) -> S42202 -> S42203
(refereed) -> S41800.

## Why, and the link to the goals

DD' is a live card with a refereed two-hop chain to S41800 and no recorded attempt. Its card
says only that integrality gives a doubly exponential lower bound and nothing else is known.
Mechanism: an upper bound on $\lambda_{k,d}$ tests DD' (a refutation would close the DD' route to
S41800); a necessary condition shows what DD' needs.

## Method

Rayleigh quotients of the frame at test vectors $\phi^{\otimes k}$, $\phi$ of low stabilizer rank.
If $\chi(\phi)\le\lfloor(k-1)/d\rfloor$ then $\phi^{\otimes k}\in J_{k,d}$ by the pigeonhole of
S42200, so $\lambda_{k,d}\le\sum_s\Pr[\mathrm{Bin}(k,|\langle s|\phi\rangle|^2)\ge d+1]
\le\binom k{d+1}\frac{|S_n|}{2^n}F(\phi)^d$ (1-design identity for $\sum_s|\langle s|\phi\rangle|^2$).
Consequences to card: DD' implies a fidelity bound for vectors of rank $n^{2+\epsilon}$
(conjecture FLR, new), and EXT_gamma (S39565) implies FLR.

## Log

- 2026-12-02 run 9: claimed. New owner rule: referee only cards a goal or live card reaches.
- 2026-12-02 run 9: proofs in `README.md#01-proof`; new cards S42132 (stated), S42133, S42134, S42135.
  Fresh referees: `02` Correct on S42134 and S42133, `03` Correct on S42135; all three refereed.
  S42205 not settled (attempt line, outcome stalled): the test-vector method can refute DD' but not prove it.
  Does not move S41800 or S41810.

# 01-proof

## 01: low-rank test vectors for the fat-point frame (proofs of S42133, S42134, S42135)

Agent C, 2026-12-02, PR 73. NORM-BASED throughout (Rayleigh quotients and fidelities).

### 0. Notation

$N=2^n$; $S_n$ is the set of $n$-qubit stabilizer states, one per ray, so
$|S_n|=2^n\prod_{j=1}^n(2^j+1)$. $\mathrm{Sym}^k=\mathrm{Sym}^k(\mathbb C^N)\subseteq(\mathbb C^N)^{\otimes k}$, and
$u\cdot v=P_{\mathrm{sym}}(u\otimes v)$ is the symmetric product, which is commutative and associative
on symmetric tensors. For $k>d\ge1$ and $s\in S_n$: $V_s=s^{d+1}\cdot\mathrm{Sym}^{k-d-1}$, $\Pi_s$ its orthogonal
projector, $J=J_{k,d}=\sum_sV_s$ ([[S42200]]), $\Sigma=\Sigma_{k,d}=\sum_s\Pi_s$, and $\lambda=\lambda_{k,d}$ the least
nonzero eigenvalue of $\Sigma$ ([[S42205]]). $F(\phi)=\max_s|\langle s|\phi\rangle|^2$ ([[S0040]]),
$\theta=\log_2(1/\cos^2\frac\pi8)$.

### 1. Four lemmas

**L1 (Rayleigh).** $\Sigma\succeq0$ and $\ker\Sigma=\bigcap_s\ker\Pi_s=J^\perp$, so the range of $\Sigma$ is $J$. By the
spectral theorem on $J$, every nonzero $v\in J$ has $\lambda\le\langle v|\Sigma|v\rangle/\|v\|^2=\sum_s\|\Pi_sv\|^2/\|v\|^2$.

**L2 (pigeonhole, as in [[S42200]]).** If $\chi(\phi)\le\lfloor(k-1)/d\rfloor$ then $\phi^{\otimes k}\in J$. Write
$\phi=\sum_{i=1}^rc_is_i$ with $rd\le k-1$. Then $\phi^{\otimes k}=P_{\mathrm{sym}}\phi^{\otimes k}=\sum c_{i_1}\cdots c_{i_k}\,s_{i_1}\cdots s_{i_k}$.
In each term the $k$ indices take at most $r$ values, so some value $i$ occurs at least $d+1$ times
(otherwise $k\le rd$); by commutativity and associativity the term is $s_i^{d+1}\cdot y$ with
$y\in\mathrm{Sym}^{k-d-1}$, hence in $V_{s_i}$. ($V_s$ depends only on the ray of $s$.)

**L3 (one block, as in the proof of [[S42206]]).** For a unit vector $\phi$ and $s\in S_n$, with
$p=|\langle s|\phi\rangle|^2$: $\|\Pi_s\phi^{\otimes k}\|^2=\Pr[\mathrm{Bin}(k,p)\ge d+1]\le\binom k{d+1}p^{d+1}$.
Proof. Take an orthonormal basis $e_0=s,e_1,\dots,e_{N-1}$ of $\mathbb C^N$. The symmetric monomials
$e^\alpha=e_0^{\alpha_0}\cdots e_{N-1}^{\alpha_{N-1}}$ ($|\alpha|=k$) are pairwise orthogonal and span $\mathrm{Sym}^k$, and
$V_s$ is the span of those with $\alpha_0\ge d+1$ (expand $y$ in monomials; conversely $e^\alpha=e_0^{d+1}\cdot e^{\alpha-(d+1)\delta_0}$).
Write $\phi=ae_0+bu$ with $u\perp e_0$ a unit vector and $|a|^2=p$; extend the basis so that $e_1=u$.
Then $\phi^{\otimes k}=\sum_{j=0}^k\binom kja^jb^{k-j}e_0^je_1^{k-j}$ and $\|e_0^je_1^{k-j}\|^2=\binom kj^{-1}$, so the
weight on $V_s$ is $\sum_{j\ge d+1}\binom kjp^j(1-p)^{k-j}$. The last inequality is the union bound over the
$\binom k{d+1}$ sets of $d+1$ trials.

**L4 (1-design).** For every unit $\phi$, $\sum_{s\in S_n}|\langle s|\phi\rangle|^2=|S_n|/2^n$. The operator
$\sum_s|s\rangle\langle s|$ commutes with every Pauli operator (Paulis permute $S_n$ up to phases), the Pauli
group acts irreducibly on $\mathbb C^N$, so it is a multiple of $I$; its trace is $|S_n|$.

### 2. Theorem A (S42134): an upper bound on the gap from any low-rank vector

For all $n\ge1$, $k>d\ge1$ and every unit $\phi\in(\mathbb C^2)^{\otimes n}$ with $\chi(\phi)\le\lfloor(k-1)/d\rfloor$,
$$\lambda_{k,d}\ \le\ \sum_{s\in S_n}\Pr\big[\mathrm{Bin}(k,|\langle s|\phi\rangle|^2)\ge d+1\big]\ \le\ \binom k{d+1}\frac{|S_n|}{2^n}F(\phi)^d.$$
Proof. $v=\phi^{\otimes k}$ is a unit vector in $J$ (L2). L1 and L3 give the first inequality. For the
second, $\sum_sp_s^{d+1}\le F(\phi)^d\sum_sp_s=F(\phi)^d|S_n|/2^n$ by L4. $\square$

### 3. Theorem B (S42133): DD' implies FLR

FLR ([[S42132]]): there are $\epsilon_0>0$ and $c_0<\theta$ such that for all large $n$, every unit
$n$-qubit $\phi$ with $\chi(\phi)\le n^{2+\epsilon_0}$ has $F(\phi)\ge2^{-c_0n}$.

Claim. If DD' holds with constants $C>3$, $0<\epsilon<C-3$, $c<\theta$, then FLR holds with
$\epsilon_0=\epsilon/2$ and every $c_0\in(c,\theta)$.

Proof. Let $k=\lceil n^C\rceil$, $d=\lfloor k/n^{2+\epsilon}\rfloor$. As $2+\epsilon<C$, $d\ge1$ for large $n$, and $k>d$.
Rank range: $d\le k/n^{2+\epsilon}$ gives $(k-1)/d\ge n^{2+\epsilon}(1-1/k)\ge n^{2+\epsilon}-1$ (since $k\ge n^{2+\epsilon}$), so
$\lfloor(k-1)/d\rfloor\ge n^{2+\epsilon}-2\ge n^{2+\epsilon/2}$ for large $n$. Let $\phi$ be a unit vector with
$\chi(\phi)\le n^{2+\epsilon/2}$. DD' and Theorem A give $2^{-cn(d+1)}\le\binom k{d+1}\frac{|S_n|}{2^n}F(\phi)^d$, so
$$d\log_2\frac1{F(\phi)}\ \le\ cn(d+1)+\log_2\binom k{d+1}+\log_2\frac{|S_n|}{2^n}.$$
Bounds: $\binom k{d+1}\le(ek/(d+1))^{d+1}$ and $d+1>k/n^{2+\epsilon}$, so $\log_2\binom k{d+1}<(d+1)\log_2(en^{2+\epsilon})$;
$\log_2(|S_n|/2^n)=\sum_{j=1}^n\log_2(2^j+1)=\frac{n(n+1)}2+\sum_j\log_2(1+2^{-j})<\frac{n(n+1)}2+\frac1{\ln2}$. Hence
$$\log_2\frac1{F(\phi)}\ <\ \Big(1+\frac1d\Big)\big(cn+\log_2(en^{2+\epsilon})\big)+\frac{n(n+1)/2+2}{d}.$$
Now $d\ge k/n^{2+\epsilon}-1\ge n^{C-2-\epsilon}-1$ with $C-2-\epsilon>1$, so $n/d\to0$, and
$n^2/d=O(n^{4+\epsilon-C})=o(n)$ because $4+\epsilon-C<1$. The right side is $cn+o(n)<c_0n$ for large $n$. $\square$

Contrapositive (the barrier form). If there are $\epsilon_0>0$ and $c_0<\theta$ and infinitely many $n$ with
a unit $n$-qubit vector of rank at most $n^{2+\epsilon_0}$ and fidelity below $2^{-c_0n}$, then DD' fails for
every admissible $(C,\epsilon,c)$ with $\epsilon\ge2\epsilon_0$ and $c<c_0$ (rank at most $n^{2+\epsilon_0}$ is also rank at most
$n^{2+\epsilon/2}$).

### 4. Theorem C (S42135): EXT_gamma implies FLR

Claim. If [[S39565]] holds with $\gamma<\frac12$ and constant $C_E$, then FLR holds with every $c_0\in(0,\theta)$
and $\epsilon_0=\frac1{2\gamma'}-1>0$, where $\gamma'=\max(\gamma,\frac14)$.

Proof. $k^\gamma\le k^{\gamma'}$ for $k\ge1$, so EXT holds with $\gamma'\in[\frac14,\frac12)$. For a unit $\phi$ and any
decomposition $\phi=\sum_ic_is_i$: $1=\langle\phi|\phi\rangle=\sum_ic_i\langle\phi|s_i\rangle\le\sqrt{F(\phi)}\sum_i|c_i|$; taking the infimum
over decompositions, $F(\phi)\ge1/\xi(\phi)$, with $\xi=\Lambda_S^2$ as in [[S2301]]. If $\chi(\phi)\le n^{2+\epsilon_0}$ then
$\xi(\phi)\le\mathcal S_{\rm opt}(\lfloor n^{2+\epsilon_0}\rfloor)\le2^{C_En^{\gamma'(2+\epsilon_0)}}$ and $\gamma'(2+\epsilon_0)=\gamma'+\frac12<1$. So
$\log_2(1/F(\phi))\le C_En^{\gamma'+1/2}<c_0n$ for large $n$. $\square$

### 5. Where this leaves DD'

- Theorem A is unconditional but gives nothing on its own. The known fidelity bound for low
  rank is $F\ge1/\xi\ge2^{-12\sqrt{r\log_2(2r)}}$ ([[S2301]]), which is $2^{-o(n)}$ only for $r=o(n^2/\log n)$,
  while DD' concerns $r\approx n^{2+\epsilon}$. Products such as $T^{\otimes m}\otimes|0\rangle^{\otimes(n-m)}$ give
  $\log_2(1/F)\approx0.58\log_2\chi$, and with $\binom k{d+1}\approx(en^{2+\epsilon})^{d+1}$ the bound exceeds $1$.
- So FLR is the fidelity analogue of the quadratic wall: it sits exactly beyond what [[S2301]] gives.
  It is implied by EXT_gamma (and hence by [[S42120]]). It is not known to imply [[S41800]]: from a
  fidelity bound one gets $\chi_\delta(T^{\otimes n})>n^{2+\epsilon_0}$ only at exponentially small error, of
  order $2^{-c_0n/2}-2^{-\theta n/2}$ (a stabilizer state seen by the approximant but not by $T^{\otimes n}$). These
  remarks are not part of any card.
- Hence DD' cannot hold unless low-rank vectors keep fidelity $2^{-O(n)}$ above rate $\theta$; any
  construction of rank-$n^{2+\epsilon}$ vectors with fidelity at most $2^{-\theta n}$ refutes DD', EXT_gamma and
  S42120 together.
