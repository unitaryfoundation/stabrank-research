# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s44180

## 02 Referee report on S44180

Card: `ledger/cards/S44180-n-independent-stabilizer-frames-for-lists-of-bounded-block-entanglement.md`
Proof: `attacks/auto-S43742-entangled-frames/README.md#01-entangled-frames`
Referee: fresh-context referee, 2026-12-03. Read only the card, the proof, and S0001, S2301, S40887, S43900.

### Verdict

**Correct.** No required fixes. A few optional one-line clarifications below.

### Summary

The proof clusters the $k$ terms by a greedy merge: two groups merge while their reference
terms differ, outside both active sets, on at most $M-1$ blocks. Inside a final group every
member is $\beta_i\otimes\rho_g$ with $\beta_i$ on the at most $\ell k(W+M)$ qubits of the active
blocks, and [[S43900]] item 2 applied to the $\beta_i$ gives an orthonormal frame whose size
depends on $\ell,k,W,M$ only. Frame vectors of distinct groups are products, on the at least $M$
blocks of $E(g,h)$, of non-proportional unit stabilizer letters, so they overlap by at most
$2^{-M/2}$, and the self-consistent choice of $M$ in $(\ast)$ makes Gershgorin give
$\|G(U)-I\|<\frac12$. I checked every step and every numerical inequality and found no gap,
no false step and no wrong constant. The Statement matches what is proved, with the same
quantifiers, and the bound is independent of $n$.

### Checks

- **(F0) factoring.** $E_s(B)=0$ means the reduced state of $s$ on $B$ is pure, so $s=w_B\otimes s'$.
  For a stabilizer state, $\mathrm{rank}\,S(s)_B=|B|-E_s(B)=|B|$ (the Fattal et al. formula quoted
  in [[S43900]]), so $w_B$ is the stabilizer state of the local group and $s'$ is stabilizer too.
  The reduced state of $s$ on another block $B'$ equals that of $s'$, so $E_{s'}(B')=E_s(B')$.
  Induction gives $s=\bigotimes_{B\in\mathcal S}w_B\otimes\beta$. Entropies of stabilizer states
  are integers, so each entangled block contributes at least $1$ and $|\mathrm{Ent}(s)|\le W(s)$. Correct.
- **(F1) and its use.** Non-proportional unit stabilizer states have $|\langle a|b\rangle|\in\{0\}\cup\{2^{-j/2}:j\ge1\}$,
  so at most $2^{-1/2}$. On $E=E(g,h)$ both $u$ and $u'$ are $\bigotimes_{B\in E}(\text{letter})\otimes(\text{rest})$
  with letters on the same block $B$, so $\langle u|u'\rangle=\prod_{B\in E}\langle a_B|b_B\rangle\cdot\langle\text{rest}|\text{rest}'\rangle$,
  the last factor of modulus at most $1$ (unit vectors). Correct, with unit letters chosen.
- **Merging invariant.** Outside $A_g\cup A_h$ no member of $g\cup h$ is entangled, members of $g$
  carry letters proportional to $s_{r_g}$, members of $h$ to $s_{r_h}$; off $E(g,h)$ these two
  agree up to scalar. So outside $A_g\cup A_h\cup E(g,h)$ every member is product with letters
  proportional to $s_{r_g}$; this is exactly the invariant used later (only $\supseteq$ is needed,
  and in fact equality with the "definition" of $A_g$ holds by induction). Size:
  $|A_g|+|A_h|+e\le(|g|+|h|)W+(|g|-1+|h|-1+1)(M-1)$, which is the claimed form; at most
  $kW+(k-1)(M-1)\le k(W+M)$. The loop terminates (groups decrease), and at the end $e(g,h)\ge M$
  holds for the final active sets, which are the ones used for $\rho_g$. Correct.
- **S43900 item 2 inside a group.** $s_i=\omega_i\beta_i\otimes\rho_g$; the blocks of $A_g$ are
  nonempty, of at most $\ell$ qubits, and partition the $m_g$ qubits; $E_{\beta_i}(B)=E_{s_i}(B)$ since
  the reduced states on $B\subseteq A_g$ agree; so $W(\beta_i)=W(s_i)\le W$. The group has $|g|\le k$
  members, and $d_\ell(|g|)\le d_\ell(k)$ (monotone), so the S43900 bound with $d_\ell(k)$ holds.
  $\sum_{i\le d}\binom mi\le\sum_{i\le d}m^i\le(m+1)^d$, and $m_g\le\ell|A_g|\le\ell k(W+M)$. For
  $m_g=0$ all members are proportional to $\rho_g$ and $U'_g=\{1\}$ fits the bound. Correct.
- **Cross-group overlap $2^{-M/2}$.** $u=x\otimes\rho_g$, $u'=y\otimes\rho_h$ with $\rho_g,\rho_h$ built
  from the final $A_g,A_h$. Blocks of $E(g,h)$ lie outside both, so $u$ carries the letters of
  $s_{r_g}$ and $u'$ those of $s_{r_h}$ there, non-proportional block by block by the definition of
  $E$, and $e(g,h)\ge M$ at termination. Correct. Consequently distinct groups give
  non-proportional vectors, so $U$ has no duplicates.
- **Gershgorin.** $G(U)=I+E'$, $E'$ Hermitian with zero diagonal blocks; row sums at most
  $(|U|-1)2^{-M/2}\le(2^{M/2-1}-1)2^{-M/2}=\frac12-2^{-M/2}<\frac12$. Eigenvalues in $(\frac12,\frac32)$. Correct.
- **$|U|\le2^{M/2-1}$.** At most $k$ groups; $\log_2|U|\le\log_2k+2W+d\log_2(\ell k(W+M)+1)$, and
  $(\ast)$ is exactly $M/2-1\ge$ this. Correct.
- **Extent and $\tau_{\rm stab}$.** $U$ is linearly independent, $v=\sum c_uu$,
  $\|v\|^2=c^*Gc>\frac12\|c\|_2^2$, $\xi(v)=\Lambda_S(v)^2\le\|c\|_1^2\le|U|\|c\|_2^2<2|U|\|v\|^2$ (S2301
  definition). With $W=\mathrm{span}\,U$ and $P=U$ in the S40887 definition, $\tau_{\rm stab}(V)\le|U|/\lambda_{\min}<2|U|$.
  A Clifford is unitary and maps unit stabilizer states to unit stabilizer states, so $CU$ works
  for $(Cs_i)$. Correct.
- **Size of $M$.** $\ell\ge1$, $k\ge1$ give $4^{\ell+1}\ge16$, $\log_2(2k)\ge1$, so $X\ge16$; $Z=\ell k(W+1)X\ge16$,
  $Y\ge4$. $W+M^*\le5W+8XY+1$. $\ell k(5W+1)\le5\ell k(W+1)=5Z/X\le\frac5{16}Z$, and
  $8\ell kXY\le8(Z/X)XY=8ZY\le8Z^2$ ($Y\le Z$). Then $\frac5{16}Z+1\le Z^2$ for $Z\ge16$, so
  $\ell k(W+M^*)+1\le9Z^2$; $\log_29=3.1699\dots$, so $\log_2(\cdot)\le2Y+3.17\le2.8Y$ iff $Y\ge3.9625$. OK.
  $\ln(1/\theta_\ell)=-\ln(1-4^{-\ell-1})\ge4^{-\ell-1}$, so $d_\ell(k)\le4^{\ell+1}\ln k=4^{\ell+1}(\ln2)\log_2k\le0.6932X\le0.694X$. OK.
  $2+2\log_2k=2\log_2(2k)=2X/4^{\ell+1}\le X/8\le0.04XY$ iff $Y\ge3.125$. OK.
  Right side of $(\ast)$ at $M^*$: $\le4W+(0.04+2\cdot0.694\cdot2.8)XY=4W+3.9264XY\le4W+8XY\le M^*$ (the log
  factor is nonnegative, so multiplying upper bounds is legitimate). $M^*\ge2$. So the set of
  admissible $M$ is nonempty, the least $M$ exists, and $M\le M^*$. Finally
  $M^*/2-1\le2W+(8XY+1)/2-1<2W+4XY$. Correct. (The proof only ever uses that $M$ satisfies
  $(\ast)$, so taking the least is harmless.)
- **Statement versus proof.** Same quantifiers: $\ell,\mathfrak B$, integer $W\ge0$, $k\ge1$, any
  stabilizer $s_i$ with $W(s_i)\le W$, any Clifford $C$; $M$ depends on $\ell,k,W$ only, so every
  bound is $n$-independent. $W(\cdot)$ is the S43900 function and $W$ the integer bound; the
  overload is unambiguous from context. The card Description (clusters, $cW+(c-1)(M-1)$, frame
  size, $2^{-M/2}$, Gershgorin) matches the proof. The side remark $W\le4g$ for $g$ two-qubit gates
  is right (a gate changes $E(B)$ only if it straddles $B$'s cut, by at most $2$ bits, and touches
  at most two blocks) but is not part of the Statement. Quasi-polynomiality for $W=O(\log^2k)$ at
  fixed $\ell$ follows from $X=O(\log k)$, $Y=O(\log k)$ when $W\le\mathrm{poly}(k)$. Correct.
- $k=1$: $d=0$, one group, $|U|=1$; consistent.

### Required fixes

None.

### Optional fixes

1. (F2) / Frames inside groups: add "the group has $|g|\le k$ members and $d_\ell$ is
   nondecreasing, so the bound of [[S43900]] with $d_\ell(|g|)$ implies the one with $d_\ell(k)$".
2. (F0): cite why the factors are stabilizer states, e.g. $\mathrm{rank}\,S(s)_B=|B|-E_s(B)$ (Fattal et al.,
   as in [[S43900]]), and note $E_s(B)\in\mathbb Z$ as the reason each entangled block counts $\ge1$.
3. Cross overlaps: say explicitly that letters are taken unit and that the factor of $\langle u|u'\rangle$
   off $E$ has modulus at most $1$.
4. Gershgorin line: $\le\frac12-2^{-M/2}$ makes the strict inequality visible.
5. Statement: the integer bound could be written $W_0$ to avoid overloading $W(\cdot)$; cosmetic only,
   and changing it would require a new card, so leave it.
