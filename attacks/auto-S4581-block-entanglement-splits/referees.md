# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s43900

## Referee report: S43900 (heavy Paulis and orthonormal frames, bounded block entanglement)

Referee: independent agent, 2026-12-03. Proof read: `README.md#01-frame` (lines 35-118).
Cards read: S43900, S0001. The session had no Glob tool and no shell, so I could not find the
files of S2301 and S40887. I checked the $\xi$ and $\tau_{\rm stab}$ consequences against the
standard definitions only (see Issue 4).

### Verdict

**Correct.** Items 1 and 2, the constants $\theta_\ell$, $d_\ell(k)$, $1/(2\cdot4^\ell)$ and the
binomial tail all hold as stated. The $\xi$ and projection consequences hold. The $\tau_{\rm stab}$
consequence still has to be checked against the wording of S40887. No required fix to the
mathematics; the optional items below are one-line clarifications.

### Checked

- **(R)** For a stabilizer state, $|S(s)_A|=2^{|A|-E_s(A)}$ (Fattal et al.), and
  $E_s(A)=E_s(A^c)$ for pure states. It is used in (L1), where rank goes up so $E$ goes down,
  and in (L2), where a non-free block has $E_s(B_j)=u_j$. Both uses are correct.
- **(L1) Heredity.** $\pm P\notin S(s)$ and $S(s)$ maximal abelian, so some element of $S(s)$
  anticommutes with $P$. $C$ has index 2 and $S(s')=\langle\sigma P,C\rangle$ (standard). For
  $A\supseteq B_j$: $\sigma P$ and $C\cap S(s)_A$ are both supported in $A$ and lie in $S(s')$, and
  $\mathrm{rank}(C\cap S(s)_A)\ge\mathrm{rank}\,S(s)_A-1$. $\sigma P$ is independent of $C\cap S(s)_A$
  modulo phase because $\pm P\notin S(s)$. So $\mathrm{rank}\,S(s')_A\ge\mathrm{rank}\,S(s)_A$. Taking
  $A=B_j$ and $A=B_i^c\supseteq B_j$ ($i\ne j$) gives $E_{s'}(B_i)\le E_s(B_i)$ for all $i$. Correct.
- **Nodes.** $F=F_1\cdots F_N$ because every generator lies in one block. Write $f=\prod f_i$ with
  $f_i\in F_i$. If $f$ is supported in $B_j$, then each $f_i$ with $i\ne j$ is a scalar, so
  $f_i=\pm I$, and $-I\notin F$ forces $f_i=I$. So the in-block elements are $F_j$,
  $\mathrm{rank}\,F=\sum r_j$, $m=\sum u_j$, and $u_j\ge0$ (an abelian group with no $-I$ on $|B_j|$
  qubits). A stabilizer state in $\mathcal E_F$ has $F\subseteq S(s)$. All correct (the proof
  asserts the in-block fact without this argument; see Issue 3).
- **(L2) Free blocks, $u$-weighting.** A non-free block has $\mathrm{rank}\,S(s)_{B_j}=r_j$
  (since $F_j\subseteq S(s)_{B_j}$), so $E_s(B_j)=u_j$. Hence
  $\sum_{\text{non-free}}u_j\le W(s)\le W$. Double counting gives
  $\sum_j\frac{u_j}m\#\{s:j\text{ free for }s\}=\frac1m\sum_s\sum_{j\text{ free for }s}u_j\ge k\frac{m-W}m$.
  The weights are a probability vector on $\{u_j>0\}$, so some $j$ with $u_j\ge1$ is free for at
  least $k(1-W/m)\ge k/2$ states when $m\ge\max(2W,1)$. Correct.
- **(L3) Coset count.** $F_j$ maps to an isotropic subspace of $\mathbb F_2^{2|B_j|}$ of dimension
  $r_j$. Its symplectic complement has dimension $2|B_j|-r_j$ and the quotient has dimension
  $2u_j$, so there are $4^{u_j}$ cosets. $S(s)_{B_j}$ lies in $F_j^\perp$ and has rank $>r_j$, so it
  meets a nontrivial coset. There are $4^{u_j}-1\le4^\ell-1$ nontrivial cosets, so one coset is met
  by at least $\frac{k/2}{4^\ell-1}>\frac k{2\cdot4^\ell}$ states. If $g\in S(s)$ and $g\equiv Pf$,
  then $gf\in S(s)$ is a Hermitian multiple of $P$, hence $\pm P$. $P$ commutes with $F$, and
  $\pm P\notin F$ because $P$ is in a nontrivial coset and in-block elements of $F$ are in $F_j$.
  At the root, item 1 follows. Correct.
- **(L4) Split.** $-I\notin F_\pm$, because $fP=-I$ would put $\pm P$ in $F$. $F_\pm$ has rank one
  more than $F$, so $\mathcal E_F=\mathcal E_{F_+}\oplus\mathcal E_{F_-}$ orthogonally, each of
  dimension $2^{m-1}$. $F\subseteq C\subseteq S(s')$, so the projected states lie in
  $\mathcal E_{F_\sigma}$, and by (L1) $W$ is not raised. Deduplicating proportional projections
  only lowers $k_\pm$, so $k_\sigma\le a_\sigma+u$ still holds. This gives $k_++k_-\le2k-f$,
  $\min\le k-f/2\le k(1-4^{-\ell-1})=\theta_\ell k$, and $\max\le f+u=k$. Correct.
- **(L5) Leaves.** For $k\le1$, the normalized ray. For $m<2W$, extend $F$ by $m$ independent
  commuting Paulis to a maximal isotropic group; the $2^m$ sign choices give an orthonormal
  stabilizer basis of $\mathcal E_F$. For $m=0$, $\dim\mathcal E_F=1$, so non-proportional lists
  have $k\le1$. Correct.
- **Induction.** The recursion only reaches (L2)-(L4) when $k\ge2$ and $m\ge\max(2W,1)$, which
  are exactly their hypotheses. Since $\lfloor\theta_\ell k\rfloor\le\theta_\ell k$,
  $d_\ell(\lfloor\theta_\ell k\rfloor)\le\lfloor\log_{1/\theta_\ell}k-1\rfloor=d_\ell(k)-1$. For
  $k\ge2$ we have $\lfloor\theta_\ell k\rfloor\ge1$ ($\theta_\ell\ge15/16$ for $\ell\ge1$) and
  $d_\ell(k)\ge1$. Pascal's rule then gives $\beta(k,m-1)+\beta(\lfloor\theta_\ell k\rfloor,m-1)\le\beta(k,m)$.
  $\beta$ is nondecreasing in $k$, so the child of size $\le\theta_\ell k$ is bounded by
  $\beta(\lfloor\theta_\ell k\rfloor,\cdot)$. The children's families sit in orthogonal
  eigenspaces, so their union is orthonormal. Leaf bounds: $\beta(k,m)\ge\binom m0=1$ for $k\ge1$,
  and $2^m<2^{2W}$. Correct.
- **Tail.** $\binom ni\le n^i/i!\le\binom di n^i$, so $\beta\le(n+1)^d$. Also
  $d\le\ln k/(-\ln\theta_\ell)\le\ln k/(1-\theta_\ell)=4^{\ell+1}\ln k$, and $n+1\ge1$. The
  $\min(d,n)$ in the card's sum matches $\binom ni=0$ for $i>n$. At $k=1$ both sides are $2^{2W}$.
  Correct.
- **Consequences.** $v=\sum_u\langle u|v\rangle u$, so $\xi(v)\le(\sum_u|\langle u|v\rangle|)^2\le|U|\,\|v\|^2$
  by Cauchy-Schwarz (extent is homogeneous of degree 2). $P_V\preceq P_{\mathrm{span}\,U}=\sum_u|u\rangle\langle u|$.
  The $\tau_{\rm stab}$ bound holds if S40887 defines $\tau_{\rm stab}(V)$ as a minimum over
  stabilizer families spanning a superspace of $V$, with a quantity equal to the family size when
  the Gram matrix is $I$. Not checked against the card's text (Issue 4).
- **Edge cases.** $k=1$: $d=0$, $|U|=1\le2^{2W}$. $W=0$: $2W=0$, so only $k\le1$ leaves occur and
  $|U|\le\beta(k,n)$. $n<2W$ at the root: $U$ is a basis of all of $\mathbb C^{2^n}$, of size
  $2^n<2^{2W}$. Non-integer $W$: nothing uses integrality. Floors are handled above.
- **Description.** The converse (no heavy Pauli implies some $W(s_i)>n/2$) is the contrapositive of
  item 1 with $W=\max_iW(s_i)$, valid for $k\ge2$, $n\ge1$. Correct.

### Issues

None is required for correctness. All four are optional.

1. (optional) **Empty children.** If every fixed state has the same sign and $u=0$, one child
   has $k_\sigma=0$. (L5) and the leaf bound only treat $k\ge1$ ("take the ray itself",
   $\beta\ge1$). Add "if $k=0$, take $U=\emptyset$", which matches $\beta(0,m)=0$.
2. (optional) **Root deduplication.** The theorem allows repeated or proportional $s_i$, but
   nodes require pairwise non-proportional lists, and the $m=0\Rightarrow k\le1$ step uses
   this. Say that the root list is deduplicated first ($k$ drops, and $\beta$ is monotone).
   Item 1 counts indices with multiplicity, which is fine.
3. (optional) **In-block elements.** "The elements of $F$ supported in $B_j$ are those of $F_j$"
   is asserted without proof. It needs $-I\notin F$; the one-line argument is under Nodes in
   Checked. It is used for $\pm P\notin F$ and for $\mathrm{rank}\,F=\sum r_j$.
4. (optional, for the coordinator) **S2301 and S40887 not read.** I could not locate these
   files (no Glob, no shell). The $\xi$ bound is checked for the standard extent
   $\min(\sum|c_i|)^2$. The $\tau_{\rm stab}$ bound is checked only under the reading in
   Checked. Someone who reads S40887 should confirm that an orthonormal stabilizer family
   spanning a superspace of $V$ gives $\tau_{\rm stab}(V)\le|U|$.

### Remarks

- Item 1 holds for $k=1$ as well. The pigeonhole gives the slightly better fraction
  $1/(2(4^\ell-1))$, and with $m>2W$ the factor $1-W/m$ is better still. Cosmetic.
- The proof uses no Gram or coefficient data of the list, so the NORM-BASED tag fits.

# 02-referee-s43901

## Referee report on S43901 (capture of T powers by terms of low block entanglement)

Referee: independent agent, 2026-12-03. Read: the card S43901, `README.md#02-capture`,
the cards S0001, S0040, S4550, S43900 (S43900's statement taken as given).

### Verdict

**Correct with minor fixes.** Both claims of the Statement are proved as written. The one
required fix is in an example of the Description (the grid example assumes $a\mid L$).

### Checked

1. *Clifford images.* S43900 is applied to the $s_i$ themselves (whose $W(s_i)\le W$ is the
   hypothesis), not to $Cs_i$, whose block entanglement may be large. It gives an orthonormal
   stabilizer family $U$ with $\mathrm{span}\{s_i\}\subseteq\mathrm{span}\,U$. Then
   $V=C\,\mathrm{span}\{s_i\}\subseteq\mathrm{span}\,CU$, and $CU$ is again orthonormal (C unitary)
   and consists of stabilizer states (C Clifford). Projectors are monotone in the subspace, so
   $\|P_VT^{\otimes n}\|^2\le\|P_{\mathrm{span}\,CU}T^{\otimes n}\|^2=\sum_u|\langle Cu|T^{\otimes n}\rangle|^2$. Correct.
2. *Overlap bound.* For each $u$, $H$ = the stabilizer group of $Cu$ is abelian, signed Hermitian,
   $-I\notin H$, $|H|=2^n$, and $P_H=|Cu\rangle\langle Cu|$, so S4550 with $\ell=n$ gives
   $|\langle Cu|T^{\otimes n}\rangle|^2\le F_T^n$. With $|T\rangle$ from S0001 the Bloch vector is
   $(2^{-1/2},2^{-1/2},0)$, so $F_T=\frac12(1+2^{-1/2})=\cos^2(\pi/8)=(2+\sqrt2)/4=1/(4-2\sqrt2)$. Correct.
3. *Chain and logarithm.* $1-\delta^2\le|U|F^n\le2^{2W}(n+1)^{4^{\ell+1}\ln k}(4-2\sqrt2)^{-n}$ by S43900 item 2.
   Taking $\log_2$ gives exactly
   $2W+4^{\ell+1}\ln k\log_2(n+1)\ge n\log_2(4-2\sqrt2)+\log_2(1-\delta^2)$; $\delta<1$ keeps the log
   finite, and $k=1$ is allowed ($\ln k=0$, $|U|\le2^{2W}$). Correct.
4. *Constants.* $4-2\sqrt2=1.1715729$, $\ln=0.158347$, $\log_2(4-2\sqrt2)=0.228447$, so $0.22844$ is a
   valid lower value. With $2W\le0.2n$ and $\log_2\frac1{1-\delta^2}\le n/120$:
   right side $-\,2W\ge(0.22844-0.2-0.008333)n=0.020107n\ge0.02n$ (margin tight but positive).
   Since this is $>0$, the term $4^{\ell+1}\ln k\log_2(n+1)$ is positive, so $k\ge2$ and the division
   is legitimate. $\log_2(n+1)-\log_2n\le1/(n\ln2)\le0.0226$ at $n\ge64$, while
   $0.01\log_2n\ge0.06$; so $\log_2(n+1)\le1.01\log_2n$. Then
   $\ln k\ge0.02n(\log_2n)^4/(1.01\,n\log_2n)=0.0198(\log_2n)^3\ge(\log_2n)^3/60$. Correct.
   This is $k\ge n^{\Omega(\log^2n)}$, superpolynomial as stated.
5. *Gate fact.* For a stabilizer state $E(A)$ is $\log_2$ of the Schmidt rank (flat spectrum).
   A two-qubit gate with one qubit on each side has operator Schmidt rank at most 4 across
   $A$, so it multiplies the Schmidt rank by at most 4 and, the output being a stabilizer
   state, raises $E(A)$ by at most 2. Gates (and single-qubit gates) on one side are local
   unitaries and leave $E(A)$ unchanged. Correct.
6. *Line (E1).* A block of $\ell$ consecutive qubits has at most 2 boundary edges; in a layer the
   gates act on disjoint pairs, so at most 2 gates per layer cross, $E(B)\le4D$ from $E=0$ on
   $|0^n\rangle$, and with $\lceil n/\ell\rceil$ blocks $W\le4D\lceil n/\ell\rceil$. With $\ell=80D$:
   $W\le n/20+4D\le n/10$ when $D\le n/80$. The hypothesis $4^{80D+1}\le n/(\log_2n)^4$ holds iff
   $160D+2\le\log_2n-4\log_2\log_2n$, i.e. for $D\le c\log_2n$ with any fixed $c<1/160$ and $n\ge n_0(c)$;
   such $D$ also satisfies $D\le n/80$. Correct.
7. *Grid (E2).* For $a\mid L$: an $a\times a$ square has at most $4a$ leaving edges, so
   $E(B)\le2\cdot4a\cdot D=8aD$; $n/a^2$ blocks give $W\le8Dn/a$; $a=80D$ gives $W\le n/10$ and
   $\ell=a^2=6400D^2$; $4^{6400D^2+1}\le n/(\log_2n)^4$ holds for $D\le c\sqrt{\log_2n}$, $c<1/\sqrt{12800}$,
   $n$ large. Correct under $a\mid L$; see Issue 1.
8. *Description, other claims.* $W=0$ is exactly the block-product case. The remark on lists
   without heavy Paulis is the contrapositive of S43900 item 1 ($k\ge2$ and no in-block Pauli
   fixing $k/(2\cdot4^\ell)$ terms forces $n<2\max_iW(s_i)$, i.e. some term has $W>n/2>n/10$), for
   each partition separately. Correct (see Issue 3 on wording).

### Issues

1. **(required, minor; Description, grid example)** "On an $L\times L$ grid with $a\times a$ blocks,
   $W\le8Dn/a$. With $a=80D$ this covers $D\le c\sqrt{\log n}$" needs $a\mid L$ (the README says so,
   the card does not), and $80D\mid L$ fails for many $L$ (e.g. $L$ prime). Fix either by stating
   $80D\mid L$, or by rounding: tile by rectangles of sides at most $a$, $\lceil L/a\rceil^2$ blocks, each
   with at most $4a$ leaving edges, so $W\le8aD\lceil L/a\rceil^2\le8Dn/a+16DL+8aD$. With $a=100D$ this
   is $0.08n+O(\sqrt{n\log n})\le n/10$ for $D\le c\sqrt{\log n}$ and $n$ large, with $\ell\le10^4D^2$; the
   conclusion is unchanged up to $c$.
2. **(optional)** In both examples say "for a suitable absolute $c>0$ and $n\ge n_0$" (e.g.
   $c<1/160$ for the line with $\log_2$), since $4^{80D+1}\le n/(\log_2n)^4$ also needs $n$ large.
3. **(optional)** "The general case needs terms with $W(s)>n/10$ for every partition into small
   blocks": the quantifiers should read "for every partition into blocks of at most $\ell$
   qubits, some term has $W(s)>n/10$" (the term may depend on the partition). S43900 item 1
   gives $W>n/2$ in exactly that form.
4. **(optional)** The hypothesis $n\ge64$ is redundant: $16\le4^{\ell+1}\le n/(\log_2n)^4$ already
   forces $n\ge2^{22}$ or so. Harmless.
5. **(optional)** The examples tacitly use that gates within one layer act on disjoint pairs
   (so at most one gate per boundary edge per layer). Worth one word ("depth").
6. **(optional)** The proof could note that the second clause forces $k\ge2$ (the right side
   minus $2W$ is positive), so dividing by $\ln k$ is legitimate.

### Remarks

- No fatal error. The main inequality is a direct consequence of S43900 item 2 and S4550 at
  $\ell=n$; Clifford invariance is handled correctly by transporting the frame $U$ to $CU$ rather
  than by applying S43900 to the $Cs_i$.
- The constant margin in the second clause is thin ($0.020107n$ against $0.02n$); any
  strengthening of $W\le n/10$ or $120$ in the hypotheses would need recomputation.
- The card does not move S41800, as it says; it is a restricted model whose assumption is
  one shared partition with total cross-block entanglement at most $n/10$ for every term.
