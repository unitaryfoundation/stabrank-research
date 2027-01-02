# S43108 on spans of three stabilizer states

## Research log

- 2027-01-01. The rank-three case of S43108 would test the proposed
  uniform inequality behind the reduction to S43105. S46864 isolates a
  gap on eight to eleven effective qubits. I will first compare the
  fourth Pauli moment with probabilities of commuting Pauli measurements,
  looking for a bound uniform in the three complex coefficients.
  If that loses too much, I will split by dimensions of the intersections
  of the three stabilizer groups.
- 2027-01-01. The sharper code floor in S41400(3) covers eight qubits.
  For larger common codes, a pair with large overlap spans part of a
  small code. Its projector and the third line form a well-conditioned
  frame on their sum. The two measured probabilities suffice even when
  cancellation makes the coefficients large. See S48400.

## Scope and literature search

The bound excludes a violation of the degree-five inequality by a
rank-three state using the term count $3^m$ on its tensor powers.
A smaller rank of those powers could give a stronger test. S43108
for unrestricted rank and the exponent in S43105 remain open.

On 2027-01-01 I searched the ledger object index for stabilizer rank
and the literature for stabilizer rank, three-state superpositions,
Pauli fourth moments and stabilizer Renyi entropy. S46864 leaves the
finite interval treated here. The code-merging input also appears in
[Sinha and Lovitz](https://arxiv.org/abs/2610.06819).
[Heath et al.](https://arxiv.org/abs/2610.22476) study typical
superpositions. I found no matching uniform rank-three floor in
the search. The search was limited to those terms.

# 01-proof

## A fourth-moment bound for three stabilizer states

**NORM-BASED.** For every unit vector $f$ in the span of three stabilizer
states on any number of qubits,
$$
\Psi_2(f)=2^{-n}\sum_P |\langle f,Pf\rangle|^4 \ \ge\ 1/180.
$$
Here $P$ ranges over the $4^n$ Hermitian Pauli strings as in S41400.
All three coefficients are arbitrary complex numbers. Repetitions and
zero coefficients are allowed.

### Two facts about projections

For a stabilizer code $C$ of dimension $D$ write $P_C$ for its orthogonal
projector and $p_C=\|P_C f\|^2$. Apply S41400(3) with $q=2$, keep just
the syndrome for $C$, and apply its code bound to the normalized
projection. This gives
$$
\Psi_2(f)\ \ge\ \frac{2p_C^4}{D+1}. \tag{1}
$$
This is also true if $p_C=0$. In particular the fourth power here is
that of a probability.

For a unit stabilizer state $s$, write $C'$ for the smallest stabilizer
code containing $C$ and $s$, and put $r=\|P_C s\|$. Then
$$
r=0 \quad\text{or}\quad r^2=D/\dim C'. \tag{2}
$$
Indeed, let $H$ and $K$ be the signed Pauli stabilizer groups of $C$
and $s$. By S3780, $C'$ is fixed by their intersection and has dimension
$2^n/|H\cap K|$. When $r>0$ the two groups cannot have opposite signs
on a shared label. In the average of $\langle s,hs\rangle$ over $h\in H$,
the terms in $H\cap K$ are one and all others are zero, since
$|s\rangle\langle s|=2^{-n}\sum_{k\in K} k$ and distinct Pauli labels
are trace orthogonal. The average is $r^2$, and $|H|=2^n/D$, proving (2).
This is the code-merging calculation of Sinha and Lovitz specialized
to one line.

We will use the following elementary frame estimate. If the subspaces
$C_1,\ldots,C_m$ have pairwise projector products of operator norm at
most $u$, and $f$ lies in their sum, then
$$
\sum_i p_{C_i}\ \ge\ 1-(m-1)u. \tag{3}
$$
To see this, write $f=\sum_i v_i$ with $v_i\in C_i$. Each cross term
$2\operatorname{Re}\langle v_i,v_j\rangle$ for $i<j$ is at least
$-u(\|v_i\|^2+\|v_j\|^2)$. Thus
$1\ge(1-(m-1)u)\sum_i\|v_i\|^2$. Cauchy-Schwarz applied to
$1=\sum_i\langle P_{C_i}f,v_i\rangle$ now gives (3).

### Proof of the bound

Let $s_1,s_2,s_3$ be the three states. Let $2^N$ be the dimension
of their smallest common stabilizer code, obtained by intersecting
all three signed groups. If $N\le8$, (1) gives $2/257>1/180$.
Suppose henceforth that $N\ge9$. We use $u=5/28$, so $1/32<u^2$.

**Small pair overlaps.** Suppose $|\langle s_i,s_j\rangle|^2\le1/32$
for every distinct pair of indices. By (3) on the three lines,
$\sum_i |\langle s_i,f\rangle|^2\ge 1-2u=9/14$. Also
$S=\sum_{i,j}|\langle s_i,s_j\rangle|^2\le 3+6/32=51/16$.
The frame inequality S44140(1) gives
$$
\Psi_2(f)\ \ge\ \frac{(9/14)^4}{3(51/16)^2}
=\frac{3888}{693889}>\frac1{180}.
$$

**A larger pair overlap.** Relabel so that
$|\langle s_1,s_2\rangle|^2>1/32$. By (2) with the first line and the
second state, their smallest common code $C$ has dimension $D<32$,
hence $D\le16$ since code dimensions are powers of two.
Merging $C$ with $s_3$ gives exactly the common code of dimension $2^N$.
By (2), even allowing for incompatible signs,
$$
\|P_C s_3\|^2\le D/2^N\le16/512=1/32.
$$
Apply (3) to $C$ and the line of $s_3$. Thus
$p_C+|\langle s_3,f\rangle|^2\ge1-u=23/28$.
If $p_C\ge1/2$, (1) gives $\Psi_2(f)\ge 2(1/2)^4/17=1/136$.
Otherwise $|\langle s_3,f\rangle|^2>9/28$, so (1) on the line gives
$\Psi_2(f)>(9/28)^4>1/180$. This exhausts the cases.

In particular, $N=8$ uses the full code bound and $N=9,10,11$ use the
same dichotomy as every larger $N$. The argument puts no restriction
on the relative phases or on the dimension of the ambient space.
