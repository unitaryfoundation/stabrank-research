# A code-mass height bound for the rate of power states

Proof file for [[S42980]]. Notation of [[S42047]] and [[S42052]]:
- $\mathbb K=\mathbb Q(\omega)$ with $\omega=e^{i\pi/4}$, and $P_\lambda=|0\rangle+\lambda|1\rangle$;
- $|T\rangle=|0\rangle+\omega|1\rangle$, unnormalised, since scalars do not matter for $m_l$;
- $r(\lambda)=\lim_lm_l(\lambda)/l$, as in [[S42047]]. Since $m_{l+l'}\le m_l+m_{l'}$ (run two syntheses in parallel), the limit equals $\inf_lm_l/l$ by Fekete's lemma. The bounds below hold for every $l$, so they bound both.

The two complex places of $\mathbb K$ are given by $\sigma_1,\sigma_3$, where $\sigma_j:\omega\mapsto\omega^j$; $\sigma_7$ and $\sigma_5$ are their complex conjugates. For $\lambda=\alpha/\beta$ with $\alpha,\beta\in\mathbb Z[\omega]$ coprime, put:
- $x_v=|\sigma_v\lambda|^2$ for $v\in\{1,3\}$;
- $\mathrm{Den}(\lambda)=N(\beta)=|\sigma_1\beta|^2|\sigma_3\beta|^2$;
- $a_v=\log_2(1+x_v)$ and $b_v=\log_2\max(1,x_v)$;
- $F=\cos^2(\pi/8)$ and $\varphi=\log_2(1/F)=\log_2\frac4{2+\sqrt2}\approx0.2284$.

## 1. Two lemmas

**Lemma 1.1 (Clifford entries).** Every Clifford unitary $C$ on $m$ qubits is, after multiplication by a suitable global phase, a matrix whose entries lie in $2^{-r/2}\{0,\pm1,\pm i\}$ for some $0\le r\le m$.

*Proof.* The first column $C|0\rangle$ is a stabilizer state. By the Dehaene–De Moor form it equals $\zeta2^{-r/2}\sum_{z\in A}i^{\ell(z)}(-1)^{q(z)}|z\rangle$, where $A$ is an affine subspace of dimension $r$, $\ell$ is linear with values in $\{0,1\}$, and $q$ is quadratic. Every other column is $C|x\rangle=(CX^xC^\dagger)C|0\rangle$, and $CX^xC^\dagger$ is a Pauli with phase in $\{\pm1,\pm i\}$; such a Pauli permutes coordinates and multiplies them by $\pm1,\pm i$. Remove the phase $\zeta$. $\square$

**Lemma 1.2 (Galois conjugation).** Let $\sigma\in\mathrm{Gal}(\mathbb K/\mathbb Q)$ act entrywise on a matrix $C$ as in Lemma 1.1.
1. $\sigma(C)$ is unitary.
2. If $Q$ is a signed Hermitian Pauli, then $\sigma(C)^\dagger Q\sigma(C)=\sigma(C^\dagger QC)$ is again a signed Hermitian Pauli.
3. $\sigma(|T\rangle)=|0\rangle+\omega^j|1\rangle$ has the same Bloch components as $|T\rangle$ up to sign and order. So its fidelity constant in [[S4550]] is $F_{\sigma T}=\tfrac12(1+\tfrac1{\sqrt2})=F$.

*Proof.* $\mathbb K/\mathbb Q$ is abelian and complex conjugation is $\sigma_7$, so $\sigma$ commutes with complex conjugation. Then $\sigma(C)\sigma(C)^\dagger=\sigma(CC^\dagger)=I$, which is part 1. For part 2, $\sigma(i^aX^bZ^c)=(\pm i)^aX^bZ^c$, still a signed Hermitian Pauli. For part 3, $|0\rangle+\omega^j|1\rangle$ has Bloch vector $(\cos\frac{j\pi}4,\sin\frac{j\pi}4,0)$, whose largest component in absolute value is $1/\sqrt2$. $\square$

## 2. The bound

**Theorem 2.1.** Let $\lambda\in\mathbb K\setminus\{0,\pm1,\pm i\}$, $l\ge1$ and $m\ge m_l(\lambda)$, and put $\rho=m/l$. Then
$$\log_2\mathrm{Den}(\lambda)\ \le\ f_\lambda(\rho):=4\rho-\sum_{v\in\{1,3\}}\max\big(a_v+(\rho-1)\varphi,\ b_v+\rho\varphi\big).$$
The function $f_\lambda$ is strictly increasing, with slope at least $4-2\varphi>0$. So $r(\lambda)\ge\rho^*(\lambda)$, the least $\rho$ with $f_\lambda(\rho)\ge\log_2\mathrm{Den}(\lambda)$. Moreover $\rho^*(\lambda)\ge\log_2H(\lambda)$.

*Proof.* It is enough to treat $m=m_l(\lambda)$, since $m\ge m_l$ only increases $\rho$. By [[S42780]] part 1 there are, for $k=m-l$, a stabilizer group $S$ with $k$ generators and a Clifford $C$ on $m$ qubits with $CSC^\dagger=\langle Z_1,\dots,Z_k\rangle$ such that $u:=(\langle0^k|\otimes I)C|T\rangle^{\otimes m}$ is a nonzero multiple of $DP_\lambda^{\otimes l}$ for a Clifford $D$. Replace $C$ by $(I\otimes D^{-1})C$; then $u=c'P_\lambda^{\otimes l}$ with $c'\ne0$. By Lemma 1.1, after a global phase, $C$ has entries in $2^{-r/2}\{0,\pm1,\pm i\}$ with $r\le m$. Set $g=2^{r/2}u$. Then $g_y=\sum_x(2^{r/2}C)_{(0^k,y),x}\,\omega^{|x|}$ lies in $\mathbb Z[\omega]$, and $g_y=c\lambda^{|y|}$ with $c=g_0=2^{r/2}c'\ne0$.

*Integrality.* $g_{1^l}=c\alpha^l/\beta^l\in\mathbb Z[\omega]$, so $\beta^l\mid c\alpha^l$. Since $\mathbb Z[\omega]$ is a PID and $\gcd(\alpha,\beta)=1$, $\beta^l\mid c$. Hence $|N(c)|\ge N(\beta)^l=\mathrm{Den}(\lambda)^l$.

*Code mass (NORM-BASED).* Fix $v\in\{1,3\}$, $\sigma=\sigma_v$, and a set $J$ of $j$ logical positions with a value $y_J\in\{0,1\}^J$. The operators $\sigma(C)^\dagger Z_i\sigma(C)$ for $i\le k$, together with the signed $\sigma(C)^\dagger(\pm Z_{k+p})\sigma(C)$ for $p\in J$, generate an abelian group $H$ of signed Hermitian Paulis (Lemma 1.2). The group has $2^{k+j}$ elements and $-I\notin H$. Its projector $P_H$ is $\sigma(C)^\dagger\big(|0^k\rangle\langle0^k|\otimes|y_J\rangle\langle y_J|\otimes I\big)\sigma(C)$. By [[S4550]] and Lemma 1.2(3), $\|P_H\,\sigma(|T\rangle)^{\otimes m}\|^2\le2^mF^{k+j}$, where $2^m=\|\sigma(|T\rangle)^{\otimes m}\|^2$. Since $\sigma(g)=\pm2^{r/2}(\langle0^k|\otimes I)\sigma(C)\sigma(|T\rangle)^{\otimes m}$,
$$\sum_{y:\,y|_J=y_J}|\sigma(g_y)|^2\le2^{r+m}F^{k+j}.$$
Two choices of $J$ suffice:
- $J=\emptyset$ gives $|\sigma c|^2(1+x_v)^l\le2^{r+m}F^{m-l}$;
- $J$ all positions, with $y_J=1^l$ if $x_v\ge1$ and $0^l$ otherwise, gives $|\sigma c|^2\max(1,x_v)^l\le2^{r+m}F^m$.

*Combination.* $|N(c)|=|\sigma_1c|^2|\sigma_3c|^2$. Take $\log_2$ of the product of the two places, use $r\le m$, and divide by $l$:
$$\log_2\mathrm{Den}\le\tfrac1l\log_2|N(c)|\le4\rho-\sum_v\max\big(a_v+(\rho-1)\varphi,\ b_v+\rho\varphi\big)=f_\lambda(\rho).$$

*Monotonicity.* Each maximum is a maximum of two functions of slope $\varphi$, so $f_\lambda$ has slope $4-2\varphi$.

*Comparison with the Weil height.* $\log_2H(\lambda)=\frac14(\log_2\mathrm{Den}+b_1+b_3)$ ([[S42052]]). Each maximum is at least $b_v+\rho\varphi\ge b_v$, so $f_\lambda(\log_2H)\le\log_2\mathrm{Den}$, and therefore $\rho^*\ge\log_2H$. $\square$

**Corollary 2.2 (orbit).** If $P_{\lambda'}$ is proportional to $DP_\lambda$ or to $D\overline{P_\lambda}$ for a one-qubit Clifford $D$, then $r(\lambda')=r(\lambda)$. Hence $r(\lambda)\ge\max_{\lambda'}\rho^*(\lambda')$ over these 48 images.

*Proof.* Compose a synthesis of $P_\lambda^{\otimes l}$ with $D^{\otimes l}$. For conjugation, the entrywise conjugate of a stabilizer map is a stabilizer map, and $\overline{|T\rangle}=S^\dagger|T\rangle$ up to a scalar. Both directions follow. $\square$

## 3. Examples

| $\lambda$ | old bound $\max(1,\log_2H)$ | $\rho^*(\lambda)$ alone | known $r$ |
|---|---|---|---|
| $\omega$ | 1 (nullity) | $(2-2\varphi)/(4-2\varphi)=0.436$ | 1 |
| $\sqrt2+1$ | 1 | $2.543/(4-2\varphi)=0.718$ | 1 |

Both are consistent with $r=1$. The census (`l2_census.py`) checks the twelve $T$-type values and the 48 values with $m_1=2$ against their known upper bounds.
