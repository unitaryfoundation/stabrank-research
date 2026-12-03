# auto-S43742-entangled-frames (agent E, run 30, 2026-12-03)

## Card

S43742, Conj HF: frames of $\mathrm{poly}(t)$ unit stabilizer states with Gram
$\lambda_{\min}\ge1/\mathrm{poly}(t)$ for every span of $t$ stabilizer states, independent of $n$.
Chain: S43743 (refereed) → S42120 → S41800 via S42121 (refereed).
Reserved ids: S44180-S44219.

## Why

PR 130 (pending, named only, not used) proves a quasi-polynomial, $n$-independent form of HF for
block-product lists (S44100). It also states HF_qp (S44101) and reduces HF_qp to S39565 (S44102).
The next class up has entangled terms: every term has total entanglement at most $W$ across the
blocks of one fixed partition, as in [[S43900]] (on main). S43900 gives frames of size
$2^{2W}(n+1)^{4^{\ell+1}\ln k}$, which grow with $n$.

## Method

A stabilizer state factors off every block $B$ with $E_s(B)=0$. So a term with $W(s)\le W$ is block
product outside at most $W$ blocks. Treat those blocks as active from the start:
1. Cluster the list as in S44100. Each singleton begins with at most $W$ active blocks.
2. Merge clusters while two of them differ on fewer than $M$ blocks outside both active sets.
3. Apply [[S43900]] only on each cluster's active blocks.
4. Bound the cross-cluster Gram matrix by Gershgorin.

The clustering is reproved here, so that nothing rests on PR 130.

Target: a frame of size $2^{2W+O(4^\ell\log k\log(\ell k(W+1)))}$ with Gram eigenvalues in
$(\frac12,\frac32)$, uniformly in $n$. This is HF_qp for every list with $W=O(\log^2k)$.

## Log

- 2026-12-03 claim opened.
- 2026-12-03 proof written (`README.md#01-entangled-frames`), card S44180 (proved); referee pending.
- 2026-12-03 referee `referees.md#02-referee-s44180`: Correct, no required fixes; optional fixes 1-4 applied. S44180 refereed.

# 01-entangled-frames

## 01 Frames for lists of bounded block entanglement, uniform in n (S44180)

### Setting

$\ell\ge1$, and $\mathfrak B$ is a partition of $[n]$ into nonempty blocks of at most $\ell$ qubits. As in
[[S43900]]: for a stabilizer state $s$, $W(s)=\sum_{B}E_s(B)$, with $E_s(B)\in\mathbb Z_{\ge0}$ the
entanglement in bits of $B$ against the rest; $\theta_\ell=1-4^{-\ell-1}$ and $d_\ell(k)=\lfloor\log_{1/\theta_\ell}k\rfloor$,
so $d_\ell(k)\le4^{\ell+1}\ln k$. Fix an integer $W\ge0$. For $k\ge1$ let $M$ be the least integer $M\ge2$ with
$$M\ \ge\ 2+2\log_2k+4W+2\,d_\ell(k)\log_2\big(\ell k(W+M)+1\big).\qquad(\ast)$$

**Theorem.** Let $s_1,\dots,s_k$ ($k\ge1$) be $n$-qubit stabilizer states with $W(s_i)\le W$, and let
$V=\mathrm{span}\{s_i\}$. There is a family $U$ of unit stabilizer states with $V\subseteq\mathrm{span}\,U$,
every eigenvalue of $G(U)$ in $(\frac12,\frac32)$, and
$$|U|\le k\,2^{2W}\big(\ell k(W+M)+1\big)^{d_\ell(k)}\le2^{M/2-1}.$$
Moreover $M\le4W+\lceil8XY\rceil$, where $X=4^{\ell+1}\log_2(2k)$ and $Y=\log_2(\ell k(W+1)X)$. So
$\log_2|U|\le2W+4XY$, with no dependence on $n$. Every $v\in V$ has $\xi(v)\le2|U|\,\|v\|^2$, and
$\tau_{\rm stab}(V)\le2|U|$. The same bounds hold for the list $Cs_1,\dots,Cs_k$ for any $n$-qubit Clifford $C$, using
the frame $CU$.

### Facts used

(F0) If a pure state $s$ has $E_s(B)=0$, then $s=w_B\otimes s'$. If $s$ is a stabilizer state, so are
$w_B$ and $s'$ (the local stabilizer group on $B$ has rank $|B|-E_s(B)=|B|$, Fattal et al., as in
[[S43900]]), and $E_{s'}(B')=E_s(B')$ for every other block $B'$, because the reduced states on $B'$
agree. Entropies of stabilizer states are integers. By induction, a stabilizer state is $\bigotimes_{B\in\mathcal S}w_B\otimes\beta$ for the set $\mathcal S$ of its
blocks with $E=0$, with stabilizer letters $w_B$ and a stabilizer state $\beta$ on the other blocks.
Those other blocks are the entangled blocks $\mathrm{Ent}(s)$, and $|\mathrm{Ent}(s)|\le W(s)$ since each term is $\ge1$.

(F1) Unit stabilizer states on the same qubits that are not proportional have overlap at most
$2^{-1/2}$ (Aaronson-Gottesman; García, Markov and Cross).

(F2) [[S43900]] item 2: a list of $k$ stabilizer states on $m\ge1$ qubits, each with block entanglement
at most $W$ for a partition into blocks of at most $\ell$ qubits, lies in the span of an orthonormal
family of stabilizer states of size at most $2^{2W}\sum_{i\le\min(d_\ell(k),m)}\binom mi\le2^{2W}(m+1)^{d_\ell(k)}$.

### Proof

**Groups.** A group is a nonempty $g\subseteq[k]$ with a reference index $r_g\in g$ and an active set
$A_g$: the blocks on which some member is entangled, or on which two members have non-proportional
letters. By (F0), every member of $g$ is product on each block outside $A_g$, with a letter
proportional to that of $s_{r_g}$. For groups $g\ne h$, let $E(g,h)$ be the set of blocks outside
$A_g\cup A_h$ on which the letters of $s_{r_g}$ and $s_{r_h}$ are not proportional, and $e(g,h)=|E(g,h)|$.

**Merging.** Start from the singletons, with $A_{\{i\}}=\mathrm{Ent}(s_i)$, so $|A_{\{i\}}|\le W$. While two groups have
$e(g,h)\le M-1$, merge them with reference $r_g$. Outside $A_g\cup A_h$ no member is entangled, members of
$g$ carry the letters of $s_{r_g}$, and members of $h$ those of $s_{r_h}$. So $A_{g\cup h}=A_g\cup A_h\cup E(g,h)$, and by
induction
$$|A_g|\le|g|\,W+(|g|-1)(M-1)\le k(W+M).$$
At the end, $e(g,h)\ge M$ for all groups $g\ne h$.

**Frames inside groups.** Fix a final group $g$, and let $\rho_g$ be the tensor product of the letters of
$s_{r_g}$ on the blocks outside $A_g$. By (F0), each member is $s_i=\omega_i\,\beta_i\otimes\rho_g$ with $\omega_i\ne0$ and $\beta_i$ a unit
stabilizer state on the $m_g\le\ell|A_g|\le\ell k(W+M)$ qubits of $A_g$.
- The blocks of $A_g$ partition these qubits, and $E_{\beta_i}(B)=E_{s_i}(B)$ for $B\in A_g$, because $s_i$ is a product
  across $A_g$ and its complement. All entangled blocks of $s_i$ lie in $A_g$, so the block entanglement of $\beta_i$
  is $W(s_i)\le W$.
- If $m_g\ge1$, (F2) gives an orthonormal family $U'_g$ with $\mathrm{span}\{\beta_i\}\subseteq\mathrm{span}\,U'_g$ and
  $|U'_g|\le2^{2W}(\ell k(W+M)+1)^{d_\ell(k)}$. (The group has $|g|\le k$ members and $d_\ell$ is
  nondecreasing, so the bound with $d_\ell(|g|)$ implies the one with $d_\ell(k)$.)
- If $m_g=0$, all members are proportional, and $U'_g=\{1\}$.

Put $U_g=\{x\otimes\rho_g:x\in U'_g\}$ and $U=\bigcup_gU_g$. There are at most $k$ groups, so $|U|$ obeys the bound, and
$(\ast)$ gives $\log_2|U|\le\log_2k+2W+d_\ell(k)\log_2(\ell k(W+M)+1)\le M/2-1$.

**Cross overlaps.** Let $u=x\otimes\rho_g\in U_g$ and $u'=y\otimes\rho_h\in U_h$ with $g\ne h$. The blocks of $E=E(g,h)$ lie
outside $A_g\cup A_h$. On them, $u$ is the product of the letters of $s_{r_g}$ and $u'$ the product of the letters
of $s_{r_h}$, so both vectors are products across $E$ and its complement. Letters are taken as unit
vectors, so the factor of $\langle u|u'\rangle$ off $E$ has modulus at most $1$. By (F1),
$|\langle u|u'\rangle|\le\prod_{B\in E}2^{-1/2}\le2^{-M/2}$.

**Gram matrix.** $G(U)=I+E'$, where $E'$ is zero on each block $U_g\times U_g$ (each $U_g$ is orthonormal) and has
entries of modulus at most $2^{-M/2}$ elsewhere. So $\|E'\|\le(|U|-1)2^{-M/2}\le\frac12-2^{-M/2}<\frac12$, and every eigenvalue lies in
$(\frac12,\frac32)$.

**Consequences.** For $v=\sum_uc_uu\in V$: $\|v\|^2\ge\frac12\|c\|_2^2$ and $\xi(v)\le\|c\|_1^2\le|U|\|c\|_2^2\le2|U|\|v\|^2$
(extent as in [[S2301]]). $U$ is a stabilizer basis of $\mathrm{span}\,U\supseteq V$, so [[S40887]] gives
$\tau_{\rm stab}(V)\le|U|/\lambda_{\min}\le2|U|$. A Clifford $C$ maps stabilizer states to stabilizer states and
preserves Gram matrices, so $CU$ serves for the list $(Cs_i)$. NORM-BASED.

**Size of $M$.** Let $M^*=4W+\lceil8XY\rceil$ and $Z=\ell k(W+1)X$, so $Y=\log_2Z$. Then $X\ge16$, $Z\ge16$ and $Y\ge4$.
- $W+M^*\le5W+8XY+1$. Using $\ell k(W+1)=Z/X\le Z/16$ and $8\ell kXY\le8Z\cdot Y\le8Z^2$, we get
  $\ell k(W+M^*)+1\le\frac5{16}Z+8Z^2+1\le9Z^2$. So $\log_2(\ell k(W+M^*)+1)\le2Y+3.17\le2.8\,Y$, since $Y\ge4$.
- $d_\ell(k)\le4^{\ell+1}\ln k\le0.694\,X$.
- $2+2\log_2k=2X/4^{\ell+1}\le X/8\le0.04\,XY$.

So the right side of $(\ast)$ at $M^*$ is at most $4W+(0.04+2\cdot0.694\cdot2.8)XY\le4W+3.93\,XY\le M^*$. Hence $M\le M^*$,
and $\log_2|U|\le M^*/2-1\le2W+4XY$. $\square$

### Remarks

- Uniformity in $n$ is the gain over [[S43900]], whose frame has size $2^{2W}(n+1)^{4^{\ell+1}\ln k}$.
- **Quasi-polynomial range.** At fixed $\ell$, $\log_2|U|=2W+O(\log k\,\log(kW))$. If every term has
  $W(s_i)=O(\log^2k)$ for one fixed partition into blocks of bounded size, the list has a frame of
  size and inverse conditioning $2^{O(\log^2k)}$. That is the quasi-polynomial frame property
  (HF_qp, stated as S44101 in PR 130, pending) for this class.
- **Examples.** Each term may have its own Clifford circuit, and there may be one global Clifford.
  The class includes outputs of nearest-neighbour Clifford circuits of depth $D$ on a line, with
  $W\le4D\lceil n/\ell\rceil$ ([[S43901]]). That bound grows with $n$, so these lists are covered only while $4D\lceil n/\ell\rceil$
  stays small against $\log^2k$. It also includes terms with at most $g$ two-qubit gates (each gate raises
  $W$ by at most $4$), so $W\le4g$ for any partition.
- With $W=0$ this is the block-product case, with a weaker constant ($4^{\ell+1}$ instead of $2^{\ell+1}+2$)
  than the block-product theorem of PR 130 (S44100, pending, named only).
