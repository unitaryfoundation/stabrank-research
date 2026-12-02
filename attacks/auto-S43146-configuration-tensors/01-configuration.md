# 01 Pauli-configuration tensors: the rate of a degeneration target

Notation as in `attacks/auto-S41810-rectangular-exponent/README.md#01-proof`: $\phi$ is a spectral point on $\{A,B,C\}$ ([[S41561]]), $t_A=d_\phi(B,C)$, $t_B=d_\phi(A,C)$, $t_C=d_\phi(A,B)$, $\Sigma=t_A+t_B+t_C$, and $a=\log_2\frac43$. $E_{XY}(m)$ is the EPR tensor of dimension $m$ between $X$ and $Y$ (product vector at the third party), with $\phi(E_{XY}(m))=m^{d_\phi(X,Y)}$.

## 1. The configuration map

Fix $b\ge1$ and a set $G$ of $b$-qubit Pauli operators, distinct modulo phase. For $\psi\in(\mathbb C^2)^{\otimes b}$ put
$$\Lambda_G\psi=\sum_{g\in G}(P_g\psi)_A\otimes|g\rangle_B\otimes|g\rangle_C .$$
For $n=bm$ qubits put $\Lambda=\Lambda_G^{\otimes m}$ (Pauli set $G^m$). $\mathcal L_1$ of [[S43102]] is $b=1$, $G=\{I,X,Z\}$.

**Proposition 1 (configuration bound).** If $W$ is a degeneration of $\Lambda_G\psi$, then
$$\tfrac1{bm}\log_2\chi(\psi^{\otimes m})\ \ge\ \tfrac1b\Big(\log_2\phi(W)-b(1-t_A)-t_A\log_2|G|\Big)=:\tfrac1bJ_G(W).$$

Proof. This is the proof of S43102 with $G$ in place of $\{0,1,2\}$.
- **Stabilizer side.** Lemma 1 there uses only that $P_gs$ and $P_hs$ are parallel or orthogonal. So $\phi(\Lambda s)=\sum_xm_x^{t_A}\le2^{n(1-t_A)}|G|^{mt_A}$ for every $n$-qubit stabilizer state $s$: there are at most $2^n$ classes, and $\sum m_x=|G|^m$.
- **The power side.** Multiplicativity and monotonicity give $\phi(\Lambda\psi^{\otimes m})=\phi(\Lambda_G\psi)^m\ge\phi(W)^m$.
- **Combining.** Subadditivity over a stabilizer decomposition with $r$ terms gives $\phi(W)^m\le r\,2^{n(1-t_A)}|G|^{mt_A}$. $\square$

For $\mathcal L_1$ with $W=E_{AB}(2)\oplus_AE_{AC}(2)$ (Lemma 2 of S43102) this is the rate $a\,t_A+\frac{t_B+t_C}2-1$.

**Constraint.** Since $\Lambda_G\psi$ has rank at most $|G|$, every degeneration $W$ has border rank $\underline R(W)\le|G|$. In particular $|G|$ is at least each flattening rank of $W$.

## 2. What the lower-bound tools give

The only lower bound available on $\phi(W)$ for a general spectral point is Li's inequality ([[S43100]]):
$$\phi\Big(\textstyle\sum_iU_i\Big)\ \ge\ \Big(\textstyle\sum_i\phi(U_i)^{1/t_A}\Big)^{t_A}$$
for a semidirect sum along $A$ (shared $A$, disjoint supports at $B$ and $C$), with each piece $U_i$ of known value. Take $t_B=t_C=\tau$ in what follows; the point of [[S43101]] that S43103 uses is of this kind up to the symmetry $B\leftrightarrow C$.

**(a) EPR pieces.** Let $d=2^b$, and let $W$ have $k_1$ pieces $E_{AB}(d)$ and $k_2$ pieces $E_{AC}(d)$, with $k=k_1+k_2$.
- Li gives $\phi(W)\ge k^{t_A}d^{\tau}$.
- The $B$ and $C$ flattenings give $|G|\ge k_1d+k_2$ and $|G|\ge k_2d+k_1$, hence $|G|\ge k(d+1)/2$.
- So
$$\tfrac1bJ_G(W)\ \le\ \tau-1+t_A\Big(1-\tfrac1b\log_2\tfrac{2^b+1}2\Big).$$
The bracket is $a$ at $b=1$, and $1-\frac1b\log_2\frac{2^b+1}2$ decreases in $b$ (0.415, 0.339, 0.277, ...). With EPR pieces, blocks of more than one qubit lose. Li's gain $k^{t_A}$ is paid back by the flattening count $|G|^{t_A}$, and the overhead $\frac{d+1}2$ per piece grows with $d$.

**(b) Matrix-multiplication pieces.** Take pieces $\langle p,q,r_i\rangle=E_{AB}(p)\otimes E_{AC}(q)\otimes E_{BC}(r_i)$ with $pq=d$, and put $R=\sum r_i$.
- The value is $\phi(W)\ge d^\tau R^{t_A}$ at $p=q$.
- The flattenings give only $|G|\ge\sqrt d\,R$. That would give $\frac1bJ=\tau-1+\frac{t_A}2=\frac12(\Sigma-2)$, exactly the cap of [[S43104]], beating $\mathcal L_1$ by $(\frac12-a)t_A$.
- **Strassen kills it** (worked out at $b=2$, $p=q=2$):
  - The $A$-slices of the semidirect sum are $\alpha\mapsto\bigoplus_i\alpha\otimes I_{r_i}$, so $W$ is $1_A$-generic.
  - Restrict $A$ to $\langle I,E_{12},E_{21}\rangle$. The commutator $[E_{12},E_{21}]=\mathrm{diag}(1,-1)$ has full rank, so Strassen's equations give $\underline R(W)\ge2R+\frac12\cdot2R=3R$.
  - With $|G|\ge3R$: $\frac1bJ\le\tau-1+\frac a2t_A$, half the gain of $\mathcal L_1$.
  - This matches the known border rank $3n$ of $\langle2,2,n\rangle$.

**(c) Why $\mathcal L_1$ escapes.** $E_{AB}(2)\oplus_AE_{AC}(2)$ is $1_A$-degenerate: the slice $xa_0+ya_1$ has rank 2 on $\mathbb C^3$. Its border rank 3 equals its $B$ and $C$ flattening ranks.

## 3. What a gain needs

A target $W$ beating $\mathcal L_1$ at $t_B=t_C=\tau$, $b\ge2$, must have Li value above $d^{\tau}(\underline R(W))^{t_A}\cdot2^{-b(1-a)t_A}$ (by Proposition 1). EPR pieces cannot reach it ((a)), and $1_A$-generic matrix-multiplication sums cannot either ((b)). The candidates left are $1_A$-degenerate semidirect sums with pieces of value above $d^\tau$, whose border rank stays at their flattening rank.
