# Claim: Clifford symmetry of the stabilizer fat-point frame (S42205)

Agent B, 2026-12-07 (run 100). Card ids reserved: S46940 to S46979 (open blocks: PR 201 holds
S46820-S46859, PR 202 holds S46860-S46899, PR 203 holds S46900-S46939).

## Card and link to the goals

S42205 (Conj DD') asks for a lower bound $2^{-cn(d+1)}$, $c<\theta=\log_2(1/\cos^2\frac\pi8)$, on
the least nonzero eigenvalue $\lambda_{k,d}$ of the stabilizer fat-point frame
$\Sigma_{k,d}=\sum_s\Pi_{s^{d+1}\cdot\mathrm{Sym}^{k-d-1}}$ on $\mathrm{Sym}^k(\mathbb C^{2^n})$, at
$k=n^C$ and $d=k/n^{2+\epsilon}$. It has two chains to the goal S41800, of 2 and 3 hops.

Earlier attempts:
- DD' is equivalent to a lower bound on a symmetrization constant $\kappa$ (S43540-S43542).
- Near-orthogonality of the $s^{\otimes t}$ does not pass to the frame.
- Low-rank test vectors only give upper bounds on the gap, so DD' implies FLR (S42133, S42134).
- On S42207, the Clifford-commutant expansion is uncontrolled for $k\ge n$.

## Method

$\Sigma_{k,d}$ commutes with the Clifford group acting on $\mathrm{Sym}^k$, so it acts as a scalar
on each Clifford-irreducible piece of its isotypic components.
1. Exact structure for small $k$: decompose $\mathrm{Sym}^k(\mathbb C^{2^n})$ under the Clifford
   group for $k\le4$ (and $k\le n+1$ if possible), and compute $\Sigma_{k,d}$ on each component.
   This gives $\lambda_{k,d}$ exactly, and shows which component carries the least eigenvalue
   and how it scales with $n$ and $d$.
2. Transfer: whether a lower bound on the least component at bounded $k$ propagates to large $k$
   (for example through the occupation-number form of S43540 or through restriction
   $\mathrm{Sym}^k\to\mathrm{Sym}^{k'}\otimes\mathrm{Sym}^{k-k'}$), or a barrier explaining why not.
3. Outcome: theorems for bounded $k$ or a regime of $(k,d,n)$, or a barrier. No BWX, HF or
   SPLIT variants.

## Log

- 2026-12-07: claim opened.
- 2026-12-07: agent 01 finished (`README.md#01-agent-frame`). S42205 stays open. Cards S46940 (exact
  spectra for $k\le4$), S46941 (Pauli charges), S46942 (chain transfer; full $J$ incompatible with
  DD'), S46943 (gap not monotone in $k$ at $n=1$), S46944 (isotypic multiplicity barrier).
  Ids S46945-S46979 unused. Referees 02-06, one per card.
- 2026-12-07: referees 03-06 Correct with minor remarks; S46941-S46944 set refereed. Referee 02
  (S46940) was stopped by a safety classifier mid-report, with no Verdict line. Per the owner's rule
  it was not retried or completed; the partial `02-referee-S46940.md` is left uncommitted, and
  S46940 stays `proved`. Run stopped here pending the owner; the PR stays a draft.
- 2026-12-07: owner's decision ("Ready 204, continue"): the PR is finished as it stands, with
  S46940 `proved` and no referee pointer. Main merged, notes folded, PR marked ready.

# 01-agent-frame

## S42205 agent 01: Clifford isotypic pieces of the stabilizer fat-point frame

Target: card S42205 (Conj DD'). Notation from S42200, S43540.

### 0 Setup

Outcome in one line: exact spectra for $k\le4$ (all $d$, all $n$), a proved chain transfer
inequality, a proof that monotonicity in $k$ fails, and a counting barrier showing the isotypic
method stops at $k\approx3n$; no lower bound on $\lambda_{k,d}$ in the regime of S42205.

Notation as in S43540. $N=2^n$, $S_n$ the stabilizer states (one per ray),
$|S_n|=2^n\prod_{i=1}^n(2^i+1)$, so $\log_2|S_n|=n^2/2+3n/2+O(1)$. $D_k=\binom{N+k-1}{k}=\dim\mathrm{Sym}^k$,
$P_k$ the symmetrizer, $t=d+1$, $1\le t\le k$ (the brief allows $d=0$, i.e. $t=1$).
$\Pi_s=\mathbf 1[n_s\ge t]$ is the projector onto $s^t\cdot\mathrm{Sym}^{k-t}$, $\Sigma_{k,d}=\sum_s\Pi_s$,
$J_{k,d}$ its range, $\lambda_{k,d}=\lambda^+(\Sigma_{k,d})$. $Q_j=\sum_s|s\rangle\langle s|^{\otimes j}$ and
$M_{k,j}=\sum_s\binom{n_s}{j}=\binom kjP_k(Q_j\otimes I)P_k$ (S43540, item 1).

Facts used without proof (external):
- (E1) The $n$-qubit Clifford group is a unitary 3-design (Webb; Zhu), so for $j\le3$,
  $\mathbb E_s|s\rangle\langle s|^{\otimes j}=P_j/D_j$, i.e. $Q_j=\frac{|S_n|}{D_j}P_j$, and $\mathrm{Sym}^j$ is
  Clifford-irreducible for $j\le3$ (its commutant equals that of $U(N)$).
- (E2) Gross-Nezami-Walter (2017, Thm 4.3) / Zhu-Kueng-Grassl-Gross (2016): with
  $\Pi_4=N^{-2}\sum_{P\in\{I,X,Y,Z\}^{\otimes n}}P^{\otimes4}$ (a projector commuting with slot
  permutations), $\mathrm{Sym}^4=V_+\oplus V_-$, $V_+=\mathrm{ran}(P_4\Pi_4)$, two inequivalent
  Clifford irreducibles, for every $n\ge1$.
- (E3) $\mathrm{tr}(P_kA^{\otimes k})=h_k(\text{eigenvalues of }A)$ (complete homogeneous symmetric
  polynomial), the character of $\mathrm{Sym}^k$.

**Lemma 0.1 (trace).** $\mathrm{tr}\,\Pi_s=D_{k-t}$, so $\mathrm{tr}\,\Sigma_{k,d}=|S_n|D_{k-t}$.
*Proof.* Lemma 1.1 of S43540: $\Pi_s$ is spanned by the occupation vectors $|\alpha\rangle$ with
$\alpha_1\ge t$, and $\alpha\mapsto\alpha-t\epsilon_1$ is a bijection onto multi-indices of degree $k-t$. $\square$

**Lemma 0.2 (inclusion-exclusion).** For integers $m\ge0$, $t\ge1$:
$\mathbf 1[m\ge t]=\sum_{j=t}^{m}(-1)^{j-t}\binom{j-1}{t-1}\binom mj$. Hence on $\mathrm{Sym}^k$
$$\Sigma_{k,d}=\sum_{j=t}^{k}(-1)^{j-t}\tbinom{j-1}{t-1}M_{k,j}.$$
*Proof.* Let $f(m)$ be the right side; $f(m)=0$ for $m<t$. Pascal's rule and
$\binom{m-1}{i}\binom{i}{t-1}=\binom{m-1}{t-1}\binom{m-t}{i-t+1}$ give
$f(m)-f(m-1)=\sum_{i}(-1)^{i+1-t}\binom{i}{t-1}\binom{m-1}{i}=\binom{m-1}{t-1}(1-1)^{m-t}=[m=t]$.
So $f(m)=\mathbf 1[m\ge t]$. Apply functional calculus to $n_s$ (spectrum in $\{0,\dots,k\}$) and sum
over $s$. $\square$

**Lemma 0.3 (Haar identity).** $\sum_{j=t}^k(-1)^{j-t}\binom{j-1}{t-1}\binom kj\frac1{D_j}=\frac{D_{k-t}}{D_k}$.
*Proof.* Average Lemma 0.2 for a single Haar-random unit $\psi$ in place of the stabilizer sum. The
left side becomes $\int\mathbf 1[n_\psi\ge t]\,d\psi$, which commutes with $U^{\otimes k}$ for all $U$,
so it is a scalar on the irreducible $\mathrm{Sym}^k$, equal to $D_{k-t}/D_k$ by Lemma 0.1. The right
side is $\sum_j(\dots)\binom kjP_k(\frac{P_j}{D_j}\otimes I)P_k=\sum_j(\dots)\binom kj\frac1{D_j}P_k$. $\square$

Call $H_{k,t}:=|S_n|D_{k-t}/D_k$ the *Haar value*: the eigenvalue $\Sigma$ would have if the
stabilizer states were a $k$-design; it is also the mean eigenvalue of $\Sigma$ on $\mathrm{Sym}^k$.

### 1 Clifford decomposition at small k

$\Sigma_{k,d}$ commutes with $U^{\otimes k}|_{\mathrm{Sym}^k}$ for every Clifford $U$, since
$U^{\otimes k}\Pi_sU^{\dagger\otimes k}=\Pi_{Us}$ and $U$ permutes $S_n$.

**1.1 ($k\le3$).** $\mathrm{Sym}^k$ is irreducible (E1), one component.

**1.2 ($k=4$).** By (E2), $\mathrm{Sym}^4=V_+\oplus V_-$. Dimensions, from (E3): for a Pauli
$P\ne I$ (eigenvalues $\pm1$, each $N/2$ times), $h_4=\frac1{24}(3N^2+6N)=\frac{N(N+2)}8$ (only the
cycle types $(22)$ and $(4)$ survive, as $\mathrm{tr}P=\mathrm{tr}P^3=0$). Hence
$$D_+=\mathrm{tr}(P_4\Pi_4)=N^{-2}\Big[\tbinom{N+3}4+(N^2-1)\tfrac{N(N+2)}8\Big]=\tfrac{(N+1)(N+2)}6,\qquad
D_-=\tfrac{(N-1)(N+1)(N+2)(N+4)}{24}.$$
($n=1$: $D_+=2$, $D_-=3$, the $E\oplus T_2$ split of spin 2 under the octahedral group.)

Weight of a stabilizer fourth power: $\langle s^{\otimes4}|\Pi_4|s^{\otimes4}\rangle=N^{-2}\sum_P\langle s|P|s\rangle^4=N^{-2}\cdot N=1/N$,
since exactly $N$ unsigned Paulis have $\langle P\rangle_s=\pm1$ and the rest have $0$. As $Q_4$ is
Clifford-invariant and $V_\pm$ are inequivalent irreducibles, $Q_4=x_+P_++x_-P_-$ with
$x_\pm D_\pm=|S_n|\langle s^4|P_\pm|s^4\rangle$:
$$Q_4=|S_n|\big(q_+P_++q_-P_-\big),\quad q_+=\tfrac1{ND_+}=\tfrac{N+3}{4}\cdot\tfrac1{D_4},\quad
q_-=\tfrac{1-1/N}{D_-}=\tfrac{N+3}{N+4}\cdot\tfrac1{D_4}.$$
*Check, $n=1$.* Frame potential: $\mathrm{tr}Q_4^2=\sum_{s,s'}|\langle s|s'\rangle|^8=6(1+4\cdot2^{-4})=7.5$;
formula: $q_\pm|S_1|=(1.5,\,1)$, $2\cdot1.5^2+3\cdot1^2=7.5$. Trace: $2\cdot1.5+3=6=|S_1|$. Both agree.

**1.3 (Pauli charges, all $k$).** The Pauli group $\mathcal P_n$ acts on $\mathrm{Sym}^k$ by
$g\mapsto g^{\otimes k}$ (a homomorphism) and $\Sigma$ commutes with it.

*Proposition 1.3.* (a) If $k$ is odd, $\mathrm{Sym}^k\cong\mathbb C^N\otimes M_k$ with $\mathcal P_n$ acting on the
first factor by its defining representation (or its conjugate), $\dim M_k=D_k/N$, and
$\Sigma_{k,d}=I_N\otimes\tilde\Sigma$. Every eigenvalue of $\Sigma_{k,d}$ has multiplicity divisible by $N$.
(b) If $4\mid k$, the operators $P_b^{\otimes k}$ ($b\in\mathbb F_2^{2n}$, $P_b$ the unsigned Hermitian Pauli)
commute and form a representation of $\mathbb F_2^{2n}$, so $\mathrm{Sym}^k=\bigoplus_{a\in\mathbb F_2^{2n}}W_a$,
$W_a=\{v:P_b^{\otimes k}v=(-1)^{[a,b]}v\ \forall b\}$, $[\cdot,\cdot]$ the symplectic form. $\Sigma$ preserves
each $W_a$; a Clifford $U$ with symplectic image $S$ maps $W_a$ onto $W_{Sa}$, so $\Sigma|_{W_a}$ for
$a\ne0$ are all unitarily equivalent. With $h=\binom{N/2+k/2-1}{k/2}$,
$\dim W_0=\frac{D_k+(N^2-1)h}{N^2}$ and $\dim W_a=\frac{D_k-h}{N^2}$ for $a\ne0$.
(c) At $k=4$: $W_0=V_+$ and $V_-=\bigoplus_{a\ne0}W_a$, $\dim W_a=\frac{(N+2)(N+4)}{24}$.

*Proof.* (a) The centre element $iI$ acts as $i^k=\pm i$, a faithful central character. The irreducible
representations of $\mathcal P_n$ with a given faithful central character have squared dimensions
summing to $|\mathcal P_n|/4=4^n$, and the defining representation (or its conjugate) is one of them
with dimension $2^n$; so it is the only one, and $\mathrm{Sym}^k$ is a multiple of it. Schur's lemma gives
the form of $\Sigma$. (b) $P_b^{\otimes k}P_c^{\otimes k}=(P_bP_c)^{\otimes k}=i^{ek}P_{b+c}^{\otimes k}=P_{b+c}^{\otimes k}$
when $4\mid k$ ($P_bP_c=i^eP_{b+c}$). Characters of $\mathbb F_2^{2n}$ are $b\mapsto(-1)^{[a,b]}$.
$UP_cU^\dagger=\pm P_{Sc}$ and the sign disappears in the $k$-th power ($k$ even); for $v\in W_a$,
$P_b^{\otimes k}U^{\otimes k}v=U^{\otimes k}P_{S^{-1}b}^{\otimes k}v=(-1)^{[a,S^{-1}b]}U^{\otimes k}v=(-1)^{[Sa,b]}U^{\otimes k}v$
($S$ symplectic), so $U^{\otimes k}W_a=W_{Sa}$. $\mathrm{Sp}(2n,2)$ is transitive on $\mathbb F_2^{2n}\setminus0$. Dimensions: $\dim W_a=N^{-2}\sum_b(-1)^{[a,b]}
\mathrm{tr}(P_kP_b^{\otimes k})$ with $\mathrm{tr}(P_kP_b^{\otimes k})=[x^k](1-x^2)^{-N/2}=h$ for $b\ne0$ by (E3).
(c) $\Pi_4=N^{-2}\sum_bP_b^{\otimes4}$ is the projector onto $W_0$; $D_-/(N^2-1)=\frac{(N+2)(N+4)}{24}$. $\square$

(For $k\equiv2\bmod4$ the $P_b^{\otimes k}$ commute but carry signs $(-1)^e$; the joint eigenspaces are
labelled by quadratic refinements of $[\cdot,\cdot]$ and fall into two Arf-invariant orbits. Not used.)

### 2 The frame on each component

**Proposition 2.1 ($k\le3$).** For $1\le t\le k\le3$ and every $n\ge1$,
$\Sigma_{k,d}=H_{k,t}P_k=|S_n|\frac{D_{k-t}}{D_k}P_k$, so $J_{k,d}=\mathrm{Sym}^k$ and $\lambda_{k,d}=|S_n|D_{k-t}/D_k$.
*Proof.* Clifford-invariant operator on an irreducible space (1.1) is a scalar; the trace is
$|S_n|D_{k-t}$ (Lemma 0.1). (Equivalently: Lemma 0.2 with $Q_j=\frac{|S_n|}{D_j}P_j$ and Lemma 0.3.) $\square$

*Check, $n=1$.* $k=2$: $t=2$ gives $6/3=2$, and $\mathrm{tr}Q_2^2=6(1+4\cdot\frac14)=12=3\cdot2^2$. $t=1$ gives
$6\cdot2/3=4$; each $\Pi_s$ has rank 2 in the 3-dimensional $\mathrm{Sym}^2$, trace $12=3\cdot4$.
$k=3$, $t=3$: $6/4=1.5$, and $\mathrm{tr}Q_3^2=6(1+4\cdot\frac18)=9=4\cdot1.5^2$.

**Proposition 2.2 ($k=4$).** Let $c_n=\frac{24|S_n|}{N(N+1)(N+2)}$. On $V_\pm$, $\Sigma_{4,d}$ is the scalar $\sigma_\pm(t)$:

| $t=d+1$ | $\sigma_+(t)$ on $V_+$ (charge 0) | $\sigma_-(t)$ on $V_-$ (charges $\ne0$) | least |
|---|---|---|---|
| 4 | $c_n/4$ | $c_n/(N+4)$ | $V_-$ |
| 3 | $c_n/4$ | $c_n(N+1)/(N+4)$ | $V_+$ |
| 2 | $c_n(2N-1)/4$ | $c_n\frac{N^2+2N-2}{2(N+4)}$ | $V_-$ |
| 1 | $c_n(2N^2+1)/12$ | $c_n\frac{N^3+4N^2+2N+2}{6(N+4)}$ | $V_+$ |

So $J_{4,d}=\mathrm{Sym}^4$ and $\lambda_{4,d}=\min(\sigma_+,\sigma_-)$ as marked, for every $n\ge1$.

*Proof.* By Lemma 0.2, $\Sigma_{4,d}=\sum_{j=t}^4(-1)^{j-t}\binom{j-1}{t-1}\binom4jP_4(Q_j\otimes I)P_4$. For $j\le3$,
$P_4(Q_j\otimes I)P_4=\frac{|S_n|}{D_j}P_4$ (E1, and $P_4(P_j\otimes I)P_4=P_4$). Writing $Q_4=\frac{|S_n|}{D_4}P_4+(Q_4-\frac{|S_n|}{D_4}P_4)$
and using Lemma 0.3,
$$\Sigma_{4,d}=H_{4,t}P_4+(-1)^{t}\tbinom3{t-1}\Big(Q_4-\tfrac{|S_n|}{D_4}P_4\Big).$$
By 1.2, $Q_4-\frac{|S_n|}{D_4}P_4$ is $\frac{|S_n|}{D_4}\epsilon_\pm$ on $V_\pm$ with $\epsilon_+=\frac{N-1}4$, $\epsilon_-=-\frac1{N+4}$. So
$\sigma_\pm(t)=\frac{|S_n|}{D_4}\big[D_{4-t}+(-1)^t\binom3{t-1}\epsilon_\pm\big]$, and $\frac{|S_n|}{D_4}=\frac{c_n}{N+3}$. Each bracket has the factor
$N+3$: $1+\frac{N-1}4=\frac{N+3}4$; $1-\frac1{N+4}=\frac{N+3}{N+4}$; $N-\frac{3(N-1)}4=\frac{N+3}4$; $N+\frac3{N+4}=\frac{(N+1)(N+3)}{N+4}$;
$\frac{N(N+1)}2+\frac{3(N-1)}4=\frac{(2N-1)(N+3)}4$; $\frac{N(N+1)}2-\frac3{N+4}=\frac{(N+3)(N^2+2N-2)}{2(N+4)}$;
$\frac{N(N+1)(N+2)}6-\frac{N-1}4=\frac{(N+3)(2N^2+1)}{12}$; $\frac{N(N+1)(N+2)}6+\frac1{N+4}=\frac{(N+3)(N^3+4N^2+2N+2)}{6(N+4)}$.
"Least": $t=4$: $N+4>4$. $t=3$: $4(N+1)>N+4$. $t=2$: $(2N-1)(N+4)-2(N^2+2N-2)=3N>0$.
$t=1$: $2(N^3+4N^2+2N+2)-(2N^2+1)(N+4)=3N>0$. Both $\sigma_\pm>0$, so $J=\mathrm{Sym}^4$. $\square$

*Independent check, $n=1$ ($c_1=6$, $N=2$).* Table: $t=4$: $(1.5,1)$; $t=3$: $(1.5,3)$; $t=2$: $(4.5,3)$; $t=1$:
$(4.5,5)$. Traces $2\sigma_++3\sigma_-=6,12,18,24=6D_{4-t}$ (Lemma 0.1). Second moments by hand: $\mathrm{Sym}^4(\mathbb C^2)$ is
spin 2, and $\Pi_s$ is spanned by $|2,m\rangle_s$ with $m=\alpha_1-2\ge t-2$. Neighbouring
axes differ by a rotation of angle $\pi/2$, antipodal axes by $\pi$ ($|2,m\rangle_{-s}\propto|2,-m\rangle_s$). With the
Wigner values $|d^2_{22}|^2=\frac1{16}$, $|d^2_{21}|^2=|d^2_{11}|^2=\frac14$, $|d^2_{20}|^2=\frac38$, $d^2_{10}=0$, $|d^2_{00}|^2=\frac14$ at $\beta=\frac\pi2$:
- $t=3$: $\mathrm{tr}(\Pi_s\Pi_{s'})=2,\ 0,\ \frac{13}{16}$ (same, antipodal, neighbour), so $\mathrm{tr}\Sigma^2=6(2+4\cdot\frac{13}{16})=31.5$;
  table: $2\cdot1.5^2+3\cdot3^2=31.5$.
- $t=2$: $3,\ 1,\ \frac{29}{16}$, $\mathrm{tr}\Sigma^2=6(4+\frac{29}4)=67.5$; table: $2\cdot4.5^2+3\cdot3^2=67.5$.
- $t=4$: the frame potential of 1.2. Two moments with known multiplicities $(2,3)$ fix the two eigenvalues.

**2.3 Scaling and the carrying component.** For $k\le4$ every eigenvalue is
$\lambda_{k,d}=|S_n|\,\Theta(N^{-t})=2^{n^2/2+3n/2-nt+O(1)}$ (Prop. 2.1, 2.2: leading terms $4|S_n|/N$,
$12|S_n|/N^2$, $6|S_n|/N^3$, $24|S_n|/N^4$ for the least eigenvalue at $k=4$, $t=1,\dots,4$). Against the
target $2^{-\theta nt}$ the ratio is $2^{n^2/2-(1-\theta)nt+O(n)}$: at bounded $k$ the inequality of S42205
holds with room $2^{\Omega(n^2)}$, because the frame has $|S_n|=2^{n^2/2+O(n)}$ members while $t\le4\ll n$.
Relative to the Haar value, $\lambda_{4,d}/H_{4,t}$ equals $\frac{N+3}{N+4}$, $\frac{N+3}{4N}$,
$\frac{(N^2+2N-2)(N+3)}{N(N+1)(N+4)}$, $\frac{(2N^2+1)(N+3)}{2N(N+1)(N+2)}$ for $t=4,3,2,1$, all in $[\frac14,1]$; the largest
eigenvalue, $\sigma_+(4)=\frac{N+3}4H_{4,4}$, is the only exponential deviation. The least eigenvalue sits on
the nonzero-charge part $V_-$ at even $t$ and on the zero-charge part $V_+$ at odd $t$ (the sign
$(-1)^t$ of the $j=4$ term in Lemma 0.2); at $(k,t)=(4,3)$ it equals $\lambda_{3,2}=c_n/4$.

### 3 Transfer to large k or barrier

For $t\le k'\le k$ let $\kappa(k'\to k)=\lambda^+\big(P_k(P_{J_{k',d}}\otimes I^{\otimes(k-k')})P_k|_{\mathrm{Sym}^k}\big)$
(the symmetrization constant of $J_{k',d}\otimes(\mathbb C^N)^{\otimes(k-k')}$ onto $\mathrm{Sym}^k$). For $k'=t$,
$J_{t,d}=V_t$ and $\kappa(t\to k)=\kappa_{k,t}$ of S43542.

**Proposition 3.1 (chain transfer).** For $t\le k'\le k$:
(a) $\Sigma_{k,d}\ \ge\ P_k(\Sigma_{k',d}\otimes I^{\otimes(k-k')})P_k\ \ge\ \lambda_{k',d}\,P_k(P_{J_{k',d}}\otimes I)P_k$ on $\mathrm{Sym}^k$;
(b) the three operators have the same range $J_{k,d}$, so $\lambda_{k,d}\ge\lambda_{k',d}\,\kappa(k'\to k)$;
(c) $\kappa(k_1\to k_3)\ge\kappa(k_1\to k_2)\,\kappa(k_2\to k_3)$ for $t\le k_1\le k_2\le k_3$.

*Proof.* (a) On $(\mathbb C^N)^{\otimes k}$ put $\hat n=\sum_{i\le k}(|s\rangle\langle s|)_i$ and $\hat n'=\sum_{i\le k'}(|s\rangle\langle s|)_i\otimes I$.
They commute and $\hat n-\hat n'\ge0$ is diagonal in the same product basis (any orthonormal basis
starting with $s$); on a common eigenvector with values $m\ge m'$, $\mathbf 1[m\ge t]\ge\mathbf 1[m'\ge t]$. So
$\mathbf 1[\hat n\ge t]\ge\mathbf 1[\hat n'\ge t]$. Both commute with the relevant symmetrizers;
$P_k\mathbf 1[\hat n\ge t]P_k=\Pi_s^{(k)}$, and $P_k(\mathbf 1[\hat n'\ge t])P_k=P_k(P_{k'}\mathbf 1[\cdot]P_{k'}\otimes I)P_k=P_k(\Pi_s^{(k')}\otimes I)P_k$
because $P_k(P_{k'}\otimes I)=P_k$. Compress by $P_k$ and sum over $s$. The second inequality is
$\Sigma_{k',d}\ge\lambda_{k',d}P_{J_{k',d}}$ tensored with $I$ and compressed.
(b) The range of $P_k(P_{J_{k'}}\otimes I)P_k$ is $P_k(J_{k',d}\otimes(\mathbb C^N)^{\otimes(k-k')})$, spanned by
$P_k(s^{\otimes t}\otimes y\otimes w)=s^t\cdot P_{k-t}(y\otimes w)$, which is $J_{k,d}$. Call the three operators $A\ge B\ge C\ge0$,
$C=\lambda_{k',d}C'$. Then $\ker A\subseteq\ker B\subseteq\ker C$, so $\mathrm{ran}A\supseteq\mathrm{ran}B\supseteq\mathrm{ran}C$; the outer two are $J_{k,d}$,
so all agree. For a unit $u\in J_{k,d}$: $\langle u|A|u\rangle\ge\lambda_{k',d}\langle u|C'|u\rangle\ge\lambda_{k',d}\,\kappa(k'\to k)$.
(c) $P_{k_2}(P_{J_{k_1}}\otimes I)P_{k_2}\ge\kappa(k_1\to k_2)P_{J_{k_2}}$; tensor with $I$, compress by $P_{k_3}$, use
$P_{k_3}(P_{k_2}\otimes I)=P_{k_3}$, then apply the definition of $\kappa(k_2\to k_3)$ as in (b). $\square$

**Corollary 3.2 (monotonicity while $J$ is full).** If $J_{k',d}=\mathrm{Sym}^{k'}$, then for every $k\ge k'$,
$J_{k,d}=\mathrm{Sym}^k$ and $\lambda_{k,d}\ge\lambda_{k',d}$. In particular, for $t\le4$ and all $k\ge4$,
$\lambda_{k,t-1}\ge\lambda_{4,t-1}=2^{n^2/2+3n/2-nt+O(1)}$ (Prop. 2.2), and for every $(n,t)$ the set of $k$ with
$J_{k,t-1}$ full is a final segment of $\{t,t+1,\dots\}$.
*Proof.* $P_k(P_{\mathrm{Sym}^{k'}}\otimes I)P_k=P_k$, so $\kappa(k'\to k)=1$ and the range is $\mathrm{Sym}^k$. $\square$

**Remark 3.3 (the regime of S42205 has $J$ proper).** If $J_{k,d}=\mathrm{Sym}^k$ then $\lambda_{k,d}\le H_{k,t}$ (the
mean eigenvalue, Lemma 0.1). $\frac{D_{k-t}}{D_k}=\prod_{i<t}\frac{k-i}{N+k-1-i}\le(k/N)^t$, so at $k=\lceil n^C\rceil$, $t\ge n^{C-2-\epsilon}$:
$H_{k,t}\le2^{n^2/2+3n/2+O(1)}2^{-t(n-C\log_2n)}=2^{-nt(1-o(1))}<2^{-cnt}$ for any $c<\theta<1$. So S42205 forces
$J_{k,d}\ne\mathrm{Sym}^k$, hence (Cor. 3.2) $J_{k',d}\ne\mathrm{Sym}^{k'}$ for all $t\le k'\le k$: the whole chain lies in the
proper regime, where Corollary 3.2 says nothing. Every exact computation of Section 2 is in the full
regime ($J_{k,d}=\mathrm{Sym}^k$ for $k\le4$), and moreover in the design regime $t\le3$ or $t=4$, while
$t\ge n^{C-2-\epsilon}\gg n$ in S42205, where $Q_t\approx P_{V_t}$ (S43541). Bounded-$k$ data cannot be moved
into that regime by Prop. 3.1 without bounds on the constants $\kappa(k'\to k)$ for proper $J$.

**3.4 Single-mode baseline for the chain.** By 3.1(c), $\kappa_{k,t}\ge\prod_{j=t}^{k-1}\kappa(j\to j+1)$. For a frame
with one state $s$ (so $J_j=\{n_s\ge t\}$), the one-step constant is exactly $\frac{j+1-t}{j+1}$: writing $|\alpha\rangle\in\mathrm{Sym}^{j+1}$
as $\sum_i\sqrt{\alpha_i/(j+1)}\,|\alpha-\epsilon_i\rangle\otimes e_i$, the slices outside $J_j$ are those with $(\alpha-\epsilon_i)_1<t$, i.e.
$i=1$, $\alpha_1=t$, of weight $t/(j+1)$; the minimum is at $\alpha_1=t$. The product is $\binom kt^{-1}$, the loss of
S43540, which is $2^{O(t\log n)}=2^{o(nt)}$ at the parameters of S42205. So the chain itself is not lossy
beyond what S42205 tolerates; the open content is the multi-mode correction to each one-step
constant, i.e. exactly the symmetrization constant of S43542 split into steps. No bound on it is
proved here.

**Proposition 3.5 (monotonicity in $k$ fails in the proper regime).** Let $n=1$ and $t\ge11$. Then
$$\lambda_{t+1,t-1}\ \le\ 1-\tfrac{t-1}{2}\,2^{-(t-1)/2}\ <\ 1-4\cdot2^{-t/2}\ \le\ \lambda_{t,t-1}.$$
*Proof.* $\mathrm{Sym}^k(\mathbb C^2)$ is spin $j=k/2$; the six stabilizer states are the coherent directions
$\pm x,\pm y,\pm z$, and in the basis $(s,s^\perp)$ the occupation vector $(k-a,a)$ is $|j,j-a\rangle_s$ up to phase.
Distinct non-antipodal axes are related by a rotation of angle $\pi/2$, antipodal ones by $\pi$
($|j,m\rangle_{-s}\propto|j,-m\rangle_s$).
- Right inequality ($k=t$, $j=t/2$): $\Sigma_{t,t-1}=Q_t$ has the nonzero spectrum of the Gram matrix of
  $\{s^{\otimes t}\}$: unit diagonal, $|\langle s|s'\rangle|^t=2^{-t/2}$ for the 4 neighbours, $0$ for the antipode.
  Gershgorin: all eigenvalues $\ge1-4\cdot2^{-t/2}>0$.
- Left inequality ($k=t+1$, $j=(t+1)/2$): $\Pi_s$ has orthonormal basis $|j,j\rangle_s,|j,j-1\rangle_s$; let $B$ be the
  $(t+2)\times12$ matrix of these 12 vectors, so $\Sigma=BB^\dagger$, $G=B^\dagger B$. Same axis: orthogonal. Antipodal:
  $|j,-m\rangle_s$ with $-m\le1-j<j-1\le m'$ for $j\ge2$, orthogonal. Neighbours: the Wigner values at $\beta=\frac\pi2$,
  $|d^j_{jj}|=2^{-j}$, $|d^j_{j,j-1}|=\sqrt{2j}\,2^{-j}$, $|d^j_{j-1,j-1}|=\cos^{2j-2}\frac\beta2\,|2j\cos^2\frac\beta2-(2j-1)|=(j-1)2^{1-j}$.
  Gershgorin row sums are at most $4(\sqrt{2j}+2j-2)2^{-j}$, which is $0.84<1$ at $j=6$ and decreasing after,
  so $G$ is invertible for $t\ge11$ and $\lambda_{t+1,t-1}=\lambda_{\min}(G)$. The principal $2\times2$ block on
  $|j,j-1\rangle_z,|j,j-1\rangle_x$ has least eigenvalue $1-(j-1)2^{1-j}$; Cauchy interlacing gives the left bound.
- Middle: $\frac{t-1}2 2^{-(t-1)/2}>4\cdot2^{-t/2}$ iff $t-1>4\sqrt2$, true for $t\ge7$. $\square$

Numerical cross-check (S43540 evidence, `attacks/auto-S42205-bosonic-frame/README.md#04-numerics`):
$\lambda_{13,11}=0.8125\le1-11\cdot2^{-6.5}=0.878$ while $\lambda_{12,11}\ge0.9375$; $\lambda_{17,15}=0.875\le0.959$.
So even one step $k\to k+1$ at fixed $d$ can lower $\lambda$; there is no monotone transfer from $k'=t$.

**Proposition 3.6 (multiplicity barrier for the isotypic method).** Let $\mathcal C_n=\langle H,S,\mathrm{CNOT}\rangle$,
acting on $\mathrm{Sym}^k$ by $U^{\otimes k}$, with decomposition $\bigoplus_\tau\tau^{\oplus m_\tau}$. Then
$$\max_\tau m_\tau\ >\ D_k\,2^{-2n^2-3n},\qquad\dim\mathrm{End}_{\mathcal C_n}(\mathrm{Sym}^k)=\textstyle\sum_\tau m_\tau^2\ >\ D_k^2\,2^{-2n^2-3n}.$$
At $k=\lceil n^C\rceil$ both exceed $2^{n^{C+1}(1-o(1))}$; already for $k\ge3n$ and $n$ large the largest
multiplicity is exponential in $n$.
*Proof.* $Z_0=\mathcal C_n\cap U(1)I=\langle e^{i\pi/4}I\rangle$ acts on $\mathrm{Sym}^k$ by the character $\omega\mapsto\omega^k$, so every $\tau$ has
this central character on $Z_0$. The irreducibles of a finite group with a fixed character on a central
subgroup $Z_0$ satisfy $\sum d_\tau^2=|\mathcal C_n|/|Z_0|$ (the corresponding isotypic part of the regular representation).
$\mathcal C_n/Z_0$ is the projective Clifford group, of order $4^n|\mathrm{Sp}(2n,2)|=2^{n^2+2n}\prod_{j=1}^n(4^j-1)<2^{2n^2+3n}$.
Then $D_k=\sum m_\tau d_\tau\le\max m_\tau\sum d_\tau\le\max m_\tau\sum d_\tau^2$, and by Cauchy-Schwarz
$D_k^2\le\sum m_\tau^2\sum d_\tau^2$. Finally $D_k\ge N^k/k!\ge(N/k)^k$, so $\log_2D_k\ge k(n-\log_2k)$. $\square$

On a $\tau$-isotypic part $\tau\otimes\mathbb C^{m_\tau}$, Schur gives $\Sigma=I\otimes X_\tau$ with $X_\tau\ge0$ an $m_\tau\times m_\tau$ matrix
and $\lambda_{k,d}=\min_\tau\lambda^+(X_\tau)$. For $k\le4$ all $m_\tau=1$ and $X_\tau$ is the scalar of Section 2;
beyond $k\approx3n$ the reduction leaves matrices of exponential size, and at the parameters of S42205
of size $2^{\Omega(n^{C+1})}$, larger than $|S_n|$. The Pauli-charge splitting (1.3) only divides by $N$ or $N^2$.
This is the same wall as the commutant count of S42207's attempt
(`attacks/auto-S42207-commutant-relaxation/README.md#02-transfer-over-qubits`), seen from the representation side.

**3.7 Where the transfer stops.** Prop. 3.1 is the only general transfer found; it is lossless
(Cor. 3.2) exactly while $J$ is full, and S42205 lives where $J$ is proper (Rem. 3.3). There the one-step
constants $\kappa(j\to j+1)$ are not 1 in general (in the single-mode model of 3.4 the first one
is $\frac1{t+1}$; for the true frame no value is proved here), $\lambda$ itself can drop in one step (Prop. 3.5), and the isotypic
decomposition does not compute these constants (Prop. 3.6). A proof of S42205 along this
line needs a lower bound $\prod_j\kappa(j\to j+1)\ge2^{-cnt}$ for proper $J$, which is S43542 restated.

### 4 What is proved / what is not

S42205 is not settled. Proposed cards (ids to be assigned by the coordinator from the block
S46940-S46979 of the README; external facts E1-E3 of Section 0 are cited in each proof).

1. **proposition** (`#2-the-frame-on-each-component`, Prop. 2.1). *The fat-point frame is scalar for
   $k\le3$.* For $n\ge1$ and $1\le t=d+1\le k\le3$, $\Sigma_{k,d}=|S_n|\frac{D_{k-t}}{D_k}P_k$ on $\mathrm{Sym}^k(\mathbb C^{2^n})$,
   $D_j=\binom{2^n+j-1}{j}$; so $J_{k,d}=\mathrm{Sym}^k$ and $\lambda_{k,d}=|S_n|D_{k-t}/D_k$. Uses S42200, S43540.
2. **proposition** (Prop. 1.2 and 2.2). *Exact spectrum at $k=4$.* With $N=2^n$, $\Pi_4=N^{-2}\sum_PP^{\otimes4}$,
   $V_+=\mathrm{Sym}^4\cap\mathrm{ran}\Pi_4$ (dim $\frac{(N+1)(N+2)}6$), $V_-$ its complement (dim $\frac{(N-1)(N+1)(N+2)(N+4)}{24}$) and
   $c_n=\frac{24|S_n|}{N(N+1)(N+2)}$: $\Sigma_{4,d}$ is the scalar $\sigma_\pm(t)$ on $V_\pm$ given by the table of Prop. 2.2; in
   particular $\lambda_{4,3}=c_n/(N+4)$, $\lambda_{4,2}=c_n/4$, $\lambda_{4,1}=c_n\frac{N^2+2N-2}{2(N+4)}$, $\lambda_{4,0}=c_n\frac{2N^2+1}{12}$, all
   between $\frac14$ and $1$ times the Haar value $|S_n|D_{4-t}/D_4$, and $=2^{n^2/2+3n/2-nt+O(1)}$. Uses S42200, S43540.
3. **proposition** (Prop. 1.3). *Pauli-charge structure of the frame.* For odd $k$ every eigenvalue of
   $\Sigma_{k,d}$ has multiplicity divisible by $2^n$; for $4\mid k$, $\Sigma_{k,d}$ preserves the $4^n$ charge spaces $W_a$ of
   $\{P^{\otimes k}\}$, with the same spectrum on all $W_a$, $a\ne0$, and the dimensions of Prop. 1.3(b). Uses S42200.
4. **proposition** (Prop. 3.1, Cor. 3.2, `#3-transfer-to-large-k-or-barrier`). *Chain transfer.* For
   $t\le k'\le k$, $\Sigma_{k,d}\ge P_k(\Sigma_{k',d}\otimes I)P_k$, hence $\lambda_{k,d}\ge\lambda_{k',d}\,\kappa(k'\to k)$ with $\kappa(k'\to k)$ the
   least nonzero eigenvalue of $P_k(P_{J_{k',d}}\otimes I)P_k$; $\kappa$ is supermultiplicative along chains; if
   $J_{k',d}=\mathrm{Sym}^{k'}$ then $J_{k,d}=\mathrm{Sym}^k$ and $\lambda_{k,d}\ge\lambda_{k',d}$ for all $k\ge k'$ (so $\lambda_{k,t-1}\ge\lambda_{4,t-1}$ for
   $t\le4$, $k\ge4$). Uses S43540, S43542.
5. **proposition** (Rem. 3.3). *Full $J$ is incompatible with the bound of S42205.* If $J_{k,d}=\mathrm{Sym}^k$ then
   $\lambda_{k,d}\le|S_n|D_{k-t}/D_k\le|S_n|(k/2^n)^t$; at $k=\lceil n^C\rceil$, $d=\lfloor k/n^{2+\epsilon}\rfloor$ this is $2^{-nt(1-o(1))}$, so
   the inequality of S42205 forces $J_{k',d}\ne\mathrm{Sym}^{k'}$ for every $d+1\le k'\le k$. Uses S42200, S43540
   (related S42205). Could be merged into card 4.
6. **proposition** (Prop. 3.5). *$\lambda_{k,d}$ is not monotone in $k$.* At $n=1$, for every $t\ge11$,
   $\lambda_{t+1,t-1}\le1-\frac{t-1}2 2^{-(t-1)/2}<1-4\cdot2^{-t/2}\le\lambda_{t,t-1}$. Uses S43541 (Gershgorin form), S42200.
7. **barrier** (Prop. 3.6). *Clifford isotypic multiplicities.* The largest multiplicity of a Clifford
   irreducible in $\mathrm{Sym}^k(\mathbb C^{2^n})$ exceeds $D_k2^{-2n^2-3n}$ and the commutant dimension exceeds
   $D_k^22^{-2n^2-3n}$; at $k=\lceil n^C\rceil$ both are at least $2^{n^{C+1}(1-o(1))}$ (the commutant is in fact
   $2^{2n^{C+1}(1\pm o(1))}$; referee 06), so Schur's lemma reduces $\lambda_{k,d}$ only to least
   eigenvalues of matrices of that size; exact isotypic computation is confined to $k=O(n)$. Uses S42200.

Stalled methods (one line each, for `ledger/attempts/S42205-2026-12-07-clifford-isotypic.md`):
- stalled: exact Clifford isotypic decomposition of the frame; multiplicity-free only up to $k=4$,
  multiplicities $2^{\Omega(nk)}$ beyond $k\approx3n$ (Prop. 3.6), far below the $k\ge n^3$ of S42205.
- stalled: monotone transfer in $k$ at fixed $d$ from $k'=d+1$ (where $\lambda\ge1-R_t$ by S43541); false at
  $n=1$, $t\ge11$ (Prop. 3.5); lossless only while $J$ is full (Cor. 3.2), and S42205 needs $J$ proper (Rem. 3.3).
- reduced: chain transfer through intermediate $k'$ (Prop. 3.1); it factors the symmetrization constant
  of S43542 into one-step constants $\kappa(j\to j+1)$, single-mode baseline $\prod=\binom kt^{-1}=2^{o(nt)}$ (3.4); no
  lower bound on the multi-mode one-step constants for proper $J$.

Not proved here: any lower bound on $\lambda_{k,d}$ with $J_{k,d}$ proper; the Clifford decomposition of
$\mathrm{Sym}^k$ for $5\le k\le3n$; whether $\lambda_{k,d}\ge c\,\lambda_{k-1,d}$ for a constant $c$ in the proper regime.
