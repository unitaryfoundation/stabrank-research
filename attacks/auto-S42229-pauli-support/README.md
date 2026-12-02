# auto-S42229: Pauli-support counting for SRE_qp (S42226)

Agent E, run 19, 2026-12-02. Card ids from S42229.

## Target

S42226 (SRE_qp): $\Psi_2(f)\ge A^{-1}2^{-c\log_2^2\chi(f)}$ with $c<\frac1{8\log_215}$. A positive
answer gives WTE (S42227) and hence S41800. Note that S42226 is on main only after PR 88;
until then this notes file cites it by id.

## Method

Count the Paulis $P$ with $\langle f|P|f\rangle\ne0$. For a sum of $s$ stabilizer states this
support is covered by the $\binom{s+1}2$ sets $\{P:\langle\phi_i|P|\phi_j\rangle\ne0\}$, of sizes
$2^{n+d_{ij}}$ with $d_{ij}$ the Lagrangian distance of the stabilizer groups. Then Cauchy-Schwarz
against purity $\sum_P\langle P\rangle^2=2^n$ gives a lower bound on $\Psi_2$ in terms of the
distances only.

## Results

<a id="01-pauli-support"></a>
### 01 The Pauli-support bound (S42229)

Conventions. Paulis are taken modulo phases, $\mathcal P_n\cong\mathbb F_2^{2n}$ with the symplectic
form $\omega$; each class has a Hermitian representative, fixed once. $\Psi_q(f)=2^{-n}\sum_P|\langle f|P|f\rangle|^{2q}$
(S41400). For a stabilizer state $\phi$, $G_\phi\subseteq\mathbb F_2^{2n}$ is its stabilizer group modulo
phases (Lagrangian, dimension $n$), and $\sigma_\phi(h)\in\{\pm1\}$ is the eigenvalue of the fixed
representative of $h\in G_\phi$ on $\phi$.

**Clause 1.** Let $H=G_\phi\cap G_{\phi'}$, of dimension $n-d$. Standard fact (Aaronson-Gottesman
2004; also the overlap formula of Garcia-Markov-Cross): $|\langle\phi|\phi'\rangle|^2=2^{-n}|H|=2^{-d}$ if
$\sigma_\phi=\sigma_{\phi'}$ on $H$, and $0$ otherwise. (Proof: $|\langle\phi|\phi'\rangle|^2=\mathrm{tr}(\rho_\phi\rho_{\phi'})=2^{-n}\sum_{P}\mathrm{tr}(P\rho_\phi)\mathrm{tr}(P\rho_{\phi'})
=2^{-n}\sum_{h\in H}\sigma_\phi(h)\sigma_{\phi'}(h)$, since $\mathrm{tr}(P\rho_\phi)$ is $\sigma_\phi(P)$ on $G_\phi$ and $0$ off it.
The product $\sigma_\phi\sigma_{\phi'}$ is a character of $H$ (the phases from multiplying representatives
cancel), so the sum is $|H|$ or $0$.)
Now $P\phi'$ is a stabilizer state with group $G_{\phi'}$ and signs $\sigma_{\phi'}(h)(-1)^{\omega(P,h)}$.
So $\langle\phi|P|\phi'\rangle\ne0$ iff $(-1)^{\omega(P,h)}=\sigma_\phi(h)\sigma_{\phi'}(h)$ for all $h\in H$.
The map $P\mapsto(h\mapsto\omega(P,h))$ from $\mathbb F_2^{2n}$ to $H^*$ is linear and onto ($\omega$ is
nondegenerate), with kernel of size $4^n/2^{n-d}$. The solution set is a coset of the kernel or empty:
$2^{n+d}$ elements. For Hermitian $P$, $\langle\phi_j|P|\phi_i\rangle=\overline{\langle\phi_i|P|\phi_j\rangle}$, so
$\langle f|P|f\rangle=\sum_{i,j}\bar c_ic_j\langle\phi_i|P|\phi_j\rangle$ vanishes unless $P$ lies in one of the
sets for unordered pairs $i\le j$. This gives the bound on $N(f)$.

**Clause 2.** For unit $f$, $\sum_P\langle f|P|f\rangle^2=2^n\mathrm{tr}\rho^2=2^n$ (Pauli expansion of
$\rho=|f\rangle\langle f|$). With $x_P=\langle P\rangle^2\ge0$ supported on $N=N(f)$ Paulis, Hölder gives
$2^n=\sum x_P\le(\sum x_P^q)^{1/q}N^{1-1/q}$, so $\sum_P|\langle P\rangle|^{2q}\ge2^{nq}N^{1-q}$ and
$\Psi_q\ge(2^n/N)^{q-1}$. Insert clause 1.

**Clause 3.** $q=2$; the $s$ diagonal pairs have $d_{ii}=0$ and the $\binom s2$ others $d_{ij}\le D$,
so $\sum_{i\le j}2^{d_{ij}}\le s+\binom s22^D\le s2^D+\frac{s^2-s}22^D\le s^22^D$ (as $D\ge0$, $s\ge1$).

**Clause 4.** As in S42223 and S42227: $v=P_VT^{\otimes k}/\|P_VT^{\otimes k}\|$ is a unit vector in $V$
with $\|v-T^{\otimes k}\|\le\sqrt2\cdot2^{-\lambda k}$, so by S42222, $\Psi_2(v)\le(1+8\sqrt2)2^{-\lambda k}<13\cdot2^{-\lambda k}$.
Write $v=\sum_jc_j\phi_j$ (dropping zero coefficients only lowers $D$ and $s$). If $M=1$ the maximum
over pairs is empty and is read as $D=0$, as in clause 3; this case occurs (one stabilizer state
captures $T^{\otimes k}$ well enough at $k=1,2$), and the inequality below still holds. Clause 3:
$M^{-2}2^{-D}\le\Psi_2(v)<13\cdot2^{-\lambda k}$, so $D>\lambda k-2\log_2M-\log_213$. For an exact
decomposition, $\Psi_2(T^{\otimes k})=2^{-\lambda k}$ directly. $\square$

**Remark (where the hard case is).** Far pairs have small overlaps ($|\langle\phi_i|\phi_j\rangle|\le2^{-d_{ij}/2}$).
A decomposition whose minimum pairwise distance is at least $2\log_2s+O(1)$ is nearly orthogonal,
so $F_S\ge1/(6s)$ and $\Psi_2\ge F_S^4\ge(6s)^{-4}$: degree 4.
Clause 3 covers decompositions all of whose pairs are close. The open case for S42221 and S42226 is
a decomposition that is locally close and globally far (chains), where neither bound applies.
