# auto-S41800: block-local decompositions of T powers through orthogonal Pauli-split frames

## Card

[[S41800]] (goal): $\chi_\delta(T^{\otimes n})\ge n^{2+\epsilon}$ at fixed error. Agent E, run 27, 2026-12-02.
Reserved ids: S43860-S43899 (PR 123 holds S43820-S43859, PR 116 holds S43780-S43819).

## Why

The rank-extent route stops at lists with no heavy Pauli ([[S4544]], Limit; the
compressed chain [[S40641]]). In the restricted model where every term is a product of
stabilizer states over one fixed partition of the qubits into blocks of at most $b$ qubits
(the shape of every tensor-power construction), a heavy Pauli always exists hereditarily:
on a block of $b$ qubits some Pauli fixes a fraction $1/(2^b+1)$ of the letters.
[[S4544]] uses the number $A$ of letters per block and an $n$-free count, and gets
$s\ge2^{\Omega(\sqrt n)}$ for $A=O(1)$. Counting with the qubit number instead should give
$\exp(\Omega(n/(2^b\log n)))$, superpolynomial up to $b\approx\log_2n-3\log_2\log_2n$.

## Method

1. Orthogonal Pauli split: $V\subseteq\Pi_+V\oplus\Pi_-V$ for a block Pauli $P$; both halves
   are spans of block-product states on $n-1$ qubits; leaves are single rays. The
   frame is orthonormal, of size at most $\sum_{i\le d}\binom ni$ with $d=O(2^b\log k)$.
2. Extent of the span at most the frame size; compare with $F(T^{\otimes n})$.
3. Card the frame theorem and the restricted lower bound; one referee each (neither
   concludes a goal).

## Log

- 2026-12-02 run 27: claimed.
- 2026-12-02 run 27: `#01-frame` (Theorem S43860, orthonormal Pauli-split frames for
  block-product spans) and `#02-block-local-T` (Corollary S43861, block-local capture of
  $T^{\otimes n}$ needs $\exp(\Omega(n/(2^b\log n)))$ terms). Referees requested.
- 2026-12-02 run 27: S43860 refereed Correct, S43861 Correct with minor fixes (the comparison
  with S4544 restricted to fixed $b$); fixes and optional remarks applied; round folded.

# 01-frame

## 01. Orthonormal Pauli-split frames for block-product spans

**Setting.** Fix $b\ge1$, $n\ge0$ and a partition $\mathfrak B$ of $[n]$ into nonempty blocks of
at most $b$ qubits. A *block-product stabilizer state* is $\phi=\bigotimes_{B\in\mathfrak B}w_B$
with each $w_B$ a stabilizer state on the qubits of $B$, its *letter* at $B$. Put
$$\theta_b=1-\frac1{2^{b+1}+2},\qquad d_b(k)=\lfloor\log_{1/\theta_b}k\rfloor\ (k\ge1),\qquad
\beta_b(k,n)=\sum_{i=0}^{d_b(k)}\binom ni,$$
with $\binom ni=0$ for $i>n$, and $\beta_b(0,n)=0$.

**Theorem (S43860).** Let $\phi_1,\dots,\phi_k$ be block-product stabilizer states for
$\mathfrak B$, $k\ge0$. There is an orthonormal family $U$ of block-product stabilizer states for
$\mathfrak B$ with $\mathrm{span}\{\phi_i\}\subseteq\mathrm{span}\,U$ and $|U|\le\beta_b(k,n)$. Since
$-\ln\theta_b\ge1-\theta_b$, $d_b(k)\le(2^{b+1}+2)\ln k$ and $|U|\le\min\big(2^n,(n+1)^{(2^{b+1}+2)\ln k}\big)$.
Consequently, for every $v\in V=\mathrm{span}\{\phi_i\}$ and every $\psi$:
1. $\xi(v)\le|U|\,\|v\|^2$ ([[S2301]]'s extent);
2. $\|P_V\psi\|^2\le\sum_{u\in U}|\langle u|\psi\rangle|^2$;
3. $\tau_{\rm stab}(V)\le|U|$ ($\tau_{\rm stab}$ of [[S40887]]: take $W=\mathrm{span}\,U$, basis $U$).

**Two facts.**
- (F1) Let $w$ be an $m$-qubit stabilizer state with group $S(w)$ and $P$ a nonidentity
  Hermitian Pauli with $\pm P\notin S(w)$. Some $g\in S(w)$ anticommutes with $P$ (otherwise
  $\pm P\in S(w)$, as $S(w)$ is a maximal abelian group not containing $-I$). Then
  $\langle w|P|w\rangle=\langle w|Pg|w\rangle=-\langle w|gP|w\rangle=-\langle w|P|w\rangle=0$, so
  $\Pi_\pm=\frac12(I\pm P)$ give $\|\Pi_\pm w\|^2=\frac12$. The vector $\sqrt2\,\Pi_\pm w$ is fixed by
  $\pm P$ and by the index-2 subgroup $S_0$ of elements of $S(w)$ commuting with $P$; the group
  $\langle\pm P,S_0\rangle$ has $2^m$ elements and does not contain $-I$ (else $\mp P\in S_0$), so
  $\sqrt2\,\Pi_\pm w$ is a stabilizer state.
- (F2) Every nonidentity Hermitian Pauli $P$ on $m$ qubits is $CZ_1C^\dagger$ for some Clifford $C$.
  A stabilizer state in the range of $C(|x\rangle\langle x|\otimes I)C^\dagger$ is
  $C(|x\rangle\otimes w')$ with $w'$ an $(m-1)$-qubit stabilizer state.

**Counting fact (F3).** An $m$-qubit stabilizer state is fixed up to sign by exactly $2^m-1$ of the
$4^m-1$ nonidentity Paulis taken up to sign. So for any $k$ states $w_1,\dots,w_k$ on $m\ge1$
qubits some nonidentity Pauli $P$ fixes at least $k(2^m-1)/(4^m-1)=k/(2^m+1)$ of them up to sign.

**Proof of the Theorem.** We show $N\le\beta_b$ by induction on $n$, for all $k$ at once, where $N$ is the least size
of an orthonormal family as in the Theorem; rays are counted once, so let the $\phi_i$ be pairwise
non-proportional and nonzero. If $k\le1$, take $U=\{\phi_1/\|\phi_1\|\}$ or $U=\emptyset$. If $n=0$,
then $k\le1$. Let $n\ge1$, $k\ge2$, and pick any block $B$, $m=|B|\in[1,b]$. By (F3) pick a
Pauli $P$ on $B$ fixing, up to sign, the letters at $B$ of $f\ge k/(2^b+1)$ of the $\phi_i$: $a_+$ with
sign $+1$ and $a_-$ with sign $-1$, $a_++a_-=f$; let $u=k-f$. Put $\hat P=P\otimes I$ and
$\Pi_\pm=\frac12(I\pm\hat P)$. Then $v=\Pi_+v+\Pi_-v$ for every $v$, the ranges of $\Pi_\pm$ are
orthogonal, and $\Pi_\pm V=\mathrm{span}\{\Pi_\pm\phi_i\}$. A state with letter fixed with sign $\sigma$
has $\Pi_\sigma\phi_i=\phi_i$ and $\Pi_{-\sigma}\phi_i=0$. A state with unfixed letter has, by (F1),
$\Pi_\pm\phi_i$ equal to $2^{-1/2}$ times a block-product stabilizer state.

Take $C$ on $B$ as in (F2) and let $x_+=0$, $x_-=1$. By (F2) each nonzero $\Pi_\pm\phi_i$ is a nonzero
multiple of $(C\otimes I)(|x_\pm\rangle\otimes\phi_i^\pm)$ with $\phi_i^\pm$ a block-product stabilizer state on
$n-1$ qubits for the partition $\mathfrak B'$ in which $B$ loses its first qubit (and is dropped if
empty). Let $L_\pm$ be the set of rays of the $\phi_i^\pm$, of size $k_\pm\le a_\pm+u$. Then
$k_++k_-\le2k-f$, so $\min(k_+,k_-)\le k-\frac f2\le\theta_bk$, and $\max(k_+,k_-)\le k$. By induction
there are orthonormal families $U_\pm$ of block-product stabilizer states for $\mathfrak B'$ with
$\mathrm{span}\,L_\pm\subseteq\mathrm{span}\,U_\pm$ and $|U_\pm|\le\beta_b(k_\pm,n-1)$. Let
$U=\{(C\otimes I)(|x_\sigma\rangle\otimes u):\sigma=\pm,\ u\in U_\sigma\}$. Its members are block-product
stabilizer states for $\mathfrak B$; the two halves lie in the orthogonal ranges of $\Pi_\pm$ and each
is orthonormal, so $U$ is orthonormal; and $V\subseteq\Pi_+V+\Pi_-V\subseteq\mathrm{span}\,U$.

Counting. $\beta_b(\cdot,n-1)$ is nondecreasing in $k$, and for $k\ge2$,
$d_b(\lfloor\theta_bk\rfloor)\le\lfloor\log_{1/\theta_b}(\theta_bk)\rfloor=d_b(k)-1$ (with $\lfloor\theta_bk\rfloor\ge1$ as
$\theta_b\ge\frac56$). Write $d=d_b(k)$. Then
$$|U|\le\beta_b(k,n-1)+\beta_b(\lfloor\theta_bk\rfloor,n-1)\le\sum_{i\le d}\binom{n-1}i+\sum_{i\le d-1}\binom{n-1}i=\sum_{i\le d}\binom ni.$$
The tail bounds: $\sum_{i\le d}\binom ni\le\sum_{i\le d}\frac{n^i}{i!}\le\sum_{i\le d}\binom din^i=(n+1)^d$ (as
$1/i!\le\binom di$), and $\le2^n$.

Items 1-3. With $v=\sum_{u\in U}\langle u|v\rangle u$, $\xi(v)\le(\sum_u|\langle u|v\rangle|)^2\le|U|\,\|v\|^2$ by
Cauchy-Schwarz. Item 2: $P_V\preceq P_{\mathrm{span}U}=\sum_u|u\rangle\langle u|$. Item 3: $U$ is a
normalized stabilizer basis of $W=\mathrm{span}\,U\supseteq V$ with Gram matrix $I$. $\square$

**Remarks.**
- Only the block structure is used, never coefficients or Gram matrices of the list: the
  recursion pays for qubits, not for conditioning, so block lists with exponentially small
  $\lambda_{\min}$ are covered.
- The factor $n$ is the price of orthonormality. On $|0^n\rangle,|{+}^n\rangle$ ($b=1$, $k=2$) the
  recursion uses $n+1$ leaves (the orthogonal telescoping of [[S40887]](1)), while the pair is its
  own frame with $\lambda_{\min}=1-2^{-n/2}$. No $n$-free bound is claimed here.
- [[S4544]] runs the same kind of recursion on the most frequent letter, with an $n$-free count
  of active blocks. Its fraction is $1/A$ for $A$ letters per block; (F3) gives $1/(2^b+1)$ for
  any number of letters.

# 02-block-local-T

## 02. Block-local capture of $T^{\otimes n}$

**Corollary (S43861).** Let $n,b\ge1$, $0\le\delta<1$, $\mathfrak B$ a partition of $[n]$ into blocks
of at most $b$ qubits, $C$ an $n$-qubit Clifford unitary, and $\phi_1,\dots,\phi_k$ ($k\ge1$)
block-product stabilizer states for $\mathfrak B$. If $V=\mathrm{span}\{C\phi_1,\dots,C\phi_k\}$ captures
$\|P_VT^{\otimes n}\|^2\ge1-\delta^2$ ([[S0040]]), then
$$(2^{b+1}+2)\,\ln k\,\log_2(n+1)\ \ge\ n\log_2(4-2\sqrt2)+\log_2(1-\delta^2),\qquad\log_2(4-2\sqrt2)=0.22844\ldots$$
In particular:
1. for fixed $b$ and $\delta$, $k\ge\exp(c_{b,\delta}\,n/\log_2n)$ for $n\ge n_0(b,\delta)$;
2. if $n\ge4096$, $n\ge36\log_2\frac1{1-\delta^2}$ and $2^b\le n/(\log_2n)^3$, then $\ln k\ge(\log_2n)^2/16$, so
   $k\ge n^{\log_2n/(16\ln2)}$, superpolynomial;
3. capture $2^{-\eta n}$ with $\eta<\log_2(4-2\sqrt2)$ gives
   $(2^{b+1}+2)\ln k\log_2(n+1)\ge(\log_2(4-2\sqrt2)-\eta)n$.

**Proof.** Let $V_0=\mathrm{span}\{\phi_i\}$, so $P_V=CP_{V_0}C^\dagger$. Take $U$ from S43860. Then
$$1-\delta^2\le\|P_{V_0}C^\dagger T^{\otimes n}\|^2\le\sum_{u\in U}|\langle Cu|T^{\otimes n}\rangle|^2\le|U|\,F^n,$$
since each $Cu$ is a stabilizer state and $\max_s|\langle s|T^{\otimes n}\rangle|^2=F^n$ with
$F=\cos^2(\pi/8)=1/(4-2\sqrt2)$ ([[S4550]] at $\ell=n$, with $H$ the stabilizer group of $s$, so that
$P_H=|s\rangle\langle s|$). With $|U|\le(n+1)^{(2^{b+1}+2)\ln k}$, take
$\log_2$. Item 1 follows. Item 2: $36\log_2\frac1{1-\delta^2}\le n$ makes the right side at least
$0.2n$ (as $0.2284-\frac1{36}>0.2$); $n/(\log_2n)^3\ge2$ for $n\ge4096$ gives
$2^{b+1}+2\le3n/(\log_2n)^3$; and $\log_2(n+1)\le1.01\log_2n$. So
$\ln k\ge0.2n(\log_2n)^3/(3.03\,n\log_2n)\ge(\log_2n)^2/16$. Item 3 is the same computation. $\square$

**What it says.**
- The model holds every tensor-power construction $C\bigotimes_j(\sum_ic_i\phi_{i})$ over blocks of
  size $b$, and its global Clifford images. In it, at fixed error, $\log k$ lies between
  $\Omega(n/\log n)$ (here) and $\lceil\frac n6\rceil\log_26$ for $b\ge6$ (tensor powers of $\chi(T^{\otimes6})=6$,
  [[S0011]]; a leftover block of $r<6$ qubits costs $\chi(T^{\otimes r})\le6$, by projecting extra qubits).
- For fixed $b$ (where a block carries $O_b(1)$ letters, so [[S4544]] applies with $A=O(1)$) this
  improves S4544's capture bound $2^{\Omega(\sqrt n)}$ to $2^{\Omega(n/\log n)}$. The two models are
  otherwise incomparable: S4544 covers large blocks with few letters, this card covers small
  blocks with many letters, up to $b=\log_2n-3\log_2\log_2n$, where a block can carry
  $n^{\Theta(\log n)}$ letters.
- Nothing is specific to $T$ beyond $F_T<1$: by [[S4550]] the same bound holds for $\phi^{\otimes n}$,
  $\phi$ any non-stabilizer qubit state, with $\log_2(1/F_\phi)$ in place of $\log_2(4-2\sqrt2)$.
- It does not reach [[S41800]]. The proof needs one partition for all terms. For general
  lists the heavy Pauli fails ([[S4544]], Limit: on a rank-two chain every Pauli fixes about
  $s^{-1/2}$ of the list). A union of two block-local lists with different partitions has no
  common block to split on, and blocks of $b\ge\log_2n$ qubits give a fraction $1/(2^b+1)\le1/n$.
