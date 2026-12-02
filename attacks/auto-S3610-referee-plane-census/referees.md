# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s3610

## Referee report: S3610 (two-qubit stabilizer plane census)

Referee of the `## Statement` only. Evidence: the round-33 script and log, and the
independent exact re-computation in this directory.

### Statement under review

Card S3610, `## Statement` (sha c60682f2a95ab629): the pairs of the $60$ two-qubit
stabilizer rays span $710$ distinct planes, $360/320/30$ of them holding exactly $2/3/6$
rays; the non-stabilizer single-qubit $\psi$ with $\psi\otimes\psi$ in a plane holding at
least $3$ rays are exactly the eight face-centre states $(\pm1,\pm1,\pm1)/\sqrt3$, each in
exactly one such plane, which holds exactly $3$ rays; $\mathrm{span}(E_2,O_2)$ holds exactly
$2$ rays.

Conventions checked in both scripts: basis order $|00\rangle,|01\rangle,|10\rangle,|11\rangle$,
index $2x_0+x_1$, first tensor factor = first bit (`np.kron` and `idx` agree). A vector
$v\in\mathbb C^4$ is read as the $2\times2$ matrix $M_{x_0x_1}$ (row = first qubit), so
$\psi\otimes\psi\leftrightarrow\psi\psi^T$.

### (a) 60 stabilizer rays

**Original script** (`overcomplete_plane_census.py`): breadth-first orbit of $|00\rangle$
under $H\otimes1$, $1\otimes H$, $S\otimes1$, $1\otimes S$, CNOT. These generate the
two-qubit Clifford group modulo phases, so the orbit is the set of all stabilizer rays.
Rays are keyed by `canon`: normalise, rotate the first nonzero entry to a positive real,
round to 7 decimals. All entries are in $\{0,\pm1,\pm i\}\cdot 2^{-k/2}$, far from a rounding
boundary at the 7th decimal ($1/\sqrt2=0.70710678$, $1/2$), and $\pm0.0$ hash equally, so
`canon` neither splits nor merges rays. Output 60.

**Exact script** (`plane_census_exact.py`): Dehaene-De Moor normal form
$\phi(x_0+Gy)=i^{l\cdot y}(-1)^{q(y)}$ over every affine support $x_0+\mathrm{span}(G)$ of
$\mathbb F_2^2$ (the code takes `e = 2*(lq.y + qq*y0*y1) + lin.y` and the value
`[1, i, -1, -i][e % 4]` $=i^e$; correct). Hand count of what it enumerates:
$d=0$: 4 points, 4 rays; $d=1$: 3 lines $\times$ 2 cosets $\times$ (lin, lq) $=4$ phases,
24 rays; $d=2$: the phases at $(1,0),(0,1)$ are free in $\{\pm1,\pm i\}$ (16) and the phase at
$(1,1)$ has 2 choices through `qq`, 32 rays. Total $4+24+32=60$, all distinct, matching the
known count $2^n\prod_{k=1}^n(2^k+1)=4\cdot3\cdot5=60$. Every DDM vector is a stabilizer
state and every stabilizer state has this form, so the list is complete. `raykey`
(divide by the first nonzero entry, exact) deduplicates anyway. Output 60.

Verdict (a): established, by two independent enumerations and a hand count.

### (b) 710 planes, 360/320/30

**Original script:** for each pair $(i,j)$ the set of $k$ with $\phi_k\in\mathrm{span}(\phi_i,\phi_j)$
(QR residual $<10^{-8}$; a floating-point test, but the exact script below reproduces
every count, so no tolerance question remains). Planes are keyed by the frozenset of member rays. This deduplication is exact: a
member set contains the two independent rays $i,j$, which determine the plane, so two
planes with the same member set coincide, and every pair in a plane's member set produces
the same set.

**Exact script:** `in_plane(a,b,v)` is `rank([a,b,v]) == 2`, which for independent $a,b$
is membership. `rank` is Gauss-Jordan elimination over the field $\mathbb Q(i)[s]/(s^2-3)$
(checked: multiplication $(a+bs)(c+ds)=ac+3bd+(ad+bc)s$; complex product of pairs; inverse
$(a-bs)/(a^2-3b^2)$ with $a^2-3b^2\ne0$ for $a+bs\ne0$ because $\sqrt3\notin\mathbb Q(i)$, and
for $b=0$ the formula returns $a\cdot a^{-2}=a^{-1}$). Each new pair spawns its plane, and all
pairs inside its member set are marked, so each plane is listed once.

Both logs: $\{2:360,\ 3:320,\ 6:30\}$, $710$ planes. Identity:
$360\binom22+320\binom32+30\binom62=360+960+450=1770=\binom{60}2$, which must hold since every
pair of rays lies in exactly one plane; the exact log prints it.

Independent sanity check of the 30: a 2-dimensional stabilizer code on two qubits is the
$+1$ eigenspace of a signed non-identity Pauli $\pm P$ ($15\times2=30$ of them) and contains
the 6 logical Pauli eigenstates, e.g. $\mathrm{span}(|00\rangle,|11\rangle)$ holds
$|00\rangle,|11\rangle,|00\rangle\pm|11\rangle,|00\rangle\pm i|11\rangle$, and
$\mathbb C^2\otimes|0\rangle$ holds exactly the six $a\otimes|0\rangle$. The number 30 agrees.

Verdict (b): established.

### (c) non-stabilizer psi with psi(x)psi in a plane with at least 3 rays

**Reduction to symmetric rank-one rays.** $\psi\otimes\psi\leftrightarrow\psi\psi^T$. A nonzero
symmetric rank-one $M=uv^T$ has column space $\langle u\rangle$ and, being equal to $M^T=vu^T$,
column space $\langle v\rangle$; so $v=cu$, $M=cuu^T=(tu)(tu)^T$ with $t^2=c$. The map
$[\psi]\mapsto[\psi\psi^T]$ is injective (the column space recovers $\psi$). Hence the
non-stabilizer $\psi$ for a plane $V$ are in bijection with the symmetric rank-one rays of $V$
other than the six $\phi\phi^T$, $\phi$ a single-qubit stabilizer state.

**Exact count, `symmetric_rank_one_count`.** With $c(v)=v_{01}-v_{10}$:
(i) if $(c(a),c(b))\ne0$, the symmetric vectors of $V$ form the single ray
$c(b)a-c(a)b$ (nonzero since $a,b$ are independent), counted iff its determinant is $0$;
(ii) if the whole plane is symmetric, $\det(\alpha a+\beta b)=A\alpha^2+B\alpha\beta+C\beta^2$
with $A=\det a$, $C=\det b$, $B=a_{00}b_{11}+b_{00}a_{11}-a_{01}b_{10}-b_{01}a_{10}$ (correct
polarization); a nonzero binary quadratic form over $\mathbb C$ has 2 projective zeros if
$B^2-4AC\ne0$ and 1 otherwise, including the degenerate cases ($A=B=0\ne C$: one root
$\beta=0$; $A=C=0\ne B$: two roots); (iii) $A=B=C=0$ is flagged. Case (iii) cannot occur in
any case: $\det$ on $\mathrm{Sym}_2(\mathbb C)$ is the nondegenerate form $xz-y^2$ on a 3-space,
whose totally isotropic subspaces have dimension $\le1$; the log reports no flags.
All quantities lie in $\mathbb Q(i)$, so the zero tests are exact.

`n_stab` counts the six $\phi\phi^T$ lying in $V$; these are distinct symmetric rank-one rays
of $V$, so `nonstab = cnt - n_stab` $\ge0$ is exactly the number of non-stabilizer $\psi$
for $V$. The log: summed over the 350 planes with $\ge3$ rays ($320+30$, printed), the total
is $8$.

**Face-centre states.** $\psi_s\propto(\sqrt3+s_3,\ s_1+is_2)$. By hand, with $p=\sqrt3+s_3$,
$q=s_1+is_2$: $|p|^2=4+2s_3\sqrt3$, $|q|^2=2$, $N=2(3+s_3\sqrt3)$, so
$z=(1+s_3\sqrt3)/(3+s_3\sqrt3)=s_3/\sqrt3$ and $x+iy=2pq/N=(s_1+is_2)/\sqrt3$. Correct.
Membership is tested exactly over $\mathbb Q(i,\sqrt3)$. The log: each of the 8 lies in
exactly one plane with $\ge3$ rays, 8 incidences in all.

**Closing the "exactly" clause.** The face-centre incidences are among the non-stabilizer
incidences, which number 8 in total; both counts are 8, so every non-stabilizer incidence is
a face-centre one. Hence the set of such $\psi$ is exactly the eight face-centre states.
(The face-centre states are non-stabilizer: their Bloch vectors are not $\pm e_k$.)

**Original script:** same structure in floating point (unique ray $-a_1U_0+a_0U_1$; quadratic
via `np.roots`; $C\approx0$ handled by adding $U_1$ and the linear root). It misses the
$A=B=C=0$ case, which is impossible (above), and is tolerance-dependent, but its output
(eight Bloch vectors $(\pm0.57735)^3$, one plane each) agrees with the exact run.

Verdict (c): established.

### (d) each face-centre state in exactly one such plane, with exactly 3 rays

Exact log: memberships `(583,3)`, `(589,3)`, `(599,3)`, `(605,3)`, each plane shared by an
antipodal pair ($s$ and $-s$, i.e. $\psi$ and $\psi^\perp$), every one of size 3. Original
log: one plane each, and the maximum ray count of a plane containing $F\otimes F$ is 3.

Hand proof for $s=(1,1,1)$, $\psi=(p,q)=(\sqrt3+1,\,1+i)$:
$\psi\otimes\psi=(4+2\sqrt3,\ (1+i)(1+\sqrt3),\ (1+i)(1+\sqrt3),\ 2i)=R+\sqrt3\,W$ with
$R=(4,1+i,1+i,2i)$, $W=(2,1+i,1+i,0)\in\mathbb Q(i)^4$, independent.
*Uniqueness:* any plane spanned by two stabilizer states is cut out by linear equations over
$\mathbb Q(i)$, and $\{1,\sqrt3\}$ is $\mathbb Q(i)$-independent, so it contains $\psi\otimes\psi$ iff
it contains $R$ and $W$, i.e. iff it equals $\mathrm{span}(R,W)$. So there is at most one
such plane, whatever its ray count.
*Rays of $\mathrm{span}(R,W)$:* $R-W=2(1,0,0,i)$, so the plane is
$\{(x+2y,\ (1+i)y,\ (1+i)y,\ ix)\}$. Supports of size 3 are not affine, so a stabilizer ray
has $y=0$ (the ray $|00\rangle+i|11\rangle$), or full support with $|x+2y|=\sqrt2|y|=|x|$; for
$y=1$ this forces $x=-1\pm i$, giving $(1+i)(1,1,1,-1)$ and $(1-i)(1,i,i,1)$. Both are
stabilizer: $|00\rangle+|01\rangle+|10\rangle-|11\rangle=\mathrm{CZ}|{+}{+}\rangle$ and
$|00\rangle+i|01\rangle+i|10\rangle+|11\rangle=(S\otimes S)\mathrm{CZ}|{+}{+}\rangle$ (phase at
$11$: $i\cdot i\cdot(-1)=1$). Exactly 3 rays. Also $\psi^\perp=(-(1-i),\sqrt3+1)$ gives
$W'=(0,-(1-i),-(1-i),2)$ ($y=i$, $x=-2i$) and $R'=(-2i,-(1-i),-(1-i),4)$ ($y=i$, $x=-4i$), both in
the plane, matching the shared plane 583 of the log.
*All eight:* the single-qubit Clifford group (rotation group of the cube) acts transitively on
the eight vertices $(\pm1,\pm1,\pm1)/\sqrt3$, and $C\otimes C$ maps planes to planes and
stabilizer rays to stabilizer rays. So the hand proof covers all eight.

Verdict (d): established (by exact computation and independently by hand).

### (e) span(E_2, O_2) holds exactly 2 rays

From S3601: $E_2=\sum_{|x|\ \mathrm{even}}i^{|x|/2}|x\rangle=|00\rangle+i|11\rangle=(1,0,0,i)$,
$O_2=\sum_{|x|\ \mathrm{odd}}i^{(|x|-1)/2}|x\rangle=|01\rangle+|10\rangle=(0,1,1,0)$; both scripts
use exactly these vectors, and $T^{\otimes2}=(1,\omega,\omega,\omega^2)=E_2+\omega O_2$
($\omega^2=i$), which the original script asserts numerically. The vectors are symmetric
under swapping the qubits, so the basis-order question does not arise.

By hand: the plane is $\{(\alpha,\beta,\beta,i\alpha)\}$. $\beta=0$ gives $|00\rangle+i|11\rangle$,
$\alpha=0$ gives $|01\rangle+|10\rangle$, both stabilizer. If $\alpha\beta\ne0$ the support is full,
so up to scale $(1,b,b,i)$ with $b\in\{\pm1,\pm i\}$; a full-support stabilizer state with
phases $f$ has $f(11)/(f(01)f(10))\in\{\pm1\}$ (DDM form: the ratio is $(-1)^{q_{01}}$), but
here it is $i/b^2=\pm i$. So exactly 2 rays; both logs print 2.

Verdict (e): established.

### Hand checks

Done inline: the count 60 (a), the pair identity and the 30 code planes (b), the Bloch
vectors of $\psi_s$ (c), the face-centre plane and its three rays with uniqueness (d), the
two rays of $\mathrm{span}(E_2,O_2)$ (e). No bug, off-by-one, basis-order or missing-case
error found in either script; the only uncovered branch of the original script ($A=B=C=0$)
is shown impossible above.

### Summary

Every clause is supported by two independent computations whose code I read line by line
and found to compute what the Statement claims (one exact over $\mathbb Q(i,\sqrt3)$, with a
complete case analysis of symmetric rank-one rays), and their logs agree on every number.
Clauses (a), (d), (e) are moreover checked by hand in full, and (b) by the pair identity and
the code-space count of the 30 six-ray planes. The referee did not run code; the logs are
taken as records of the runs of the scripts as written. Remark outside the Statement: the
four face-centre planes each contain two face-centre states ($\psi$ and $\psi^\perp$), which
the Statement allows ("each lying in exactly one such plane").

Verdict: Correct
