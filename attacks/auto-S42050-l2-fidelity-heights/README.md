# auto-S42050-l2-fidelity-heights (agent A, run 7)

Card attacked: [[S42050]] (Q RATES, live; one refereed hop to [[S41810]] through [[S42051]]). It asks whether finitely many $\lambda\in\mathbb Q(\zeta_8)$ with $\delta_\lambda<1/2$ can have $\sum_\lambda\delta_\lambda>1-\alpha\theta=0.80264$ and $h(\delta_\lambda)+0.014\,r(\lambda)<A=0.02298134$.

Reserved ids: S42980 to S43019 (above S42979, the highest block reserved by an open pull request, PR 89).

## Why this card, and what is different

Run 4 ([[S42052]], [[S42049]]) bounded $r(\lambda)\ge\max(1,\log_2H(\lambda))$ with the Weil height $H$. That bound comes from a sup-norm estimate: every amplitude is a sum of at most $2^m$ roots of unity. With it, the census leaves a budget well above $0.80264$, so S42050 stays open. Run 6 ([[S42780]], [[S42781]]) found no amortisation for codes with at most two generators.

## Method

Two sharper estimates on the same amplitudes, both available through the normal form [[S42780]] (a Clifford $C$ on exactly $m$ qubits, entries in $2^{-r/2}\{0,\pm1,\pm i\}$, $r\le m$):
1. **L2 (whole vector).** $\|\sigma(u)\|^2\le2^m$ for every Galois embedding $\sigma$. With $u_y=c\lambda^{|y|}$ this gives $|\sigma c|^2(1+|\sigma\lambda|^2)^l\le2^m$, a projective $L^2$ height in place of the max height.
2. **Fidelity (one coordinate).** Each amplitude is $\langle\phi|T^{\otimes m}\rangle$ for a stabilizer state $\phi$, so $|u_y|^2\le2^m\cos^{2m}(\pi/8)$ (NORM-BASED: multiplicative stabilizer fidelity of $T^{\otimes m}$).

Combined with $\beta^l\mid 2^{r/2}c$ (integrality at every prime), each bound gives $m/l\ge\rho^*(\lambda)$ with $\rho^*\ge\log_2H$. Then:
- **Orbit.** $r$ is invariant under the 48 Clifford symmetries, so take the maximum of $\rho^*$ over the orbit.
- **Census.** Redo the census of S42049 with the new bound. If the budget $\sum_\lambda h^{-1}(\max(0,A-0.014\,\mathrm{LB}(\lambda)))$ is at most $0.80264$, S42050 is answered **No**. Otherwise card the sharper rate bound and the new count as a barrier.

## Log

- 2026-12-02: claim opened.
- 2026-12-02: `README.md#01-rate-bound` ([[S42980]]). The code-mass bound [[S4550]] replaces plain fidelity. It applies both to the whole projected vector (mass $F^{m-l}$) and to a single amplitude (mass $F^m$), under every Galois conjugate. Controls: $T$-type orbit maximum $0.718\le1$; the values with $m_1=2$ give at most $1.4355\le2$.
- 2026-12-02: `README.md#02-census` ([[S42981]]). The S42050 budget is $0.5587$ without orbits and $0.1314$ with orbits, both below $0.80264$ and below $0.6053$ (S42049 item 1). At most 780 values have rate below $1.6415$, against 17140 under the Weil-height bound. **S42050 is answered No.** A first run of the script was killed at 2 GiB: its orbit search re-rounded numeric images and never closed. It was replaced by the 24 Clifford matrices and a tolerant lookup.
- 2026-12-02: two independent fresh-context referees, both Correct on S42980 and S42981 (`referees.md#03-referee-s42980-s42981`, `referees.md#04-referee-s42980-s42981`). Their minor findings were fixed in the proof files and the script; a rerun printed the same numbers. S42050 is set to `refuted`. S42782 (NOAM) stays open but is no longer needed.
- Literature searched (2026-12-02, web): Beverland et al. arXiv:1904.01124 (nullity, dyadic monotone, extent); Balada Gaggioli and Mareček, "The limits of magic-state distillation", arXiv:2610.31115. That paper reduces stabilizer protocols to projection onto one stabilizer code, as in [[S42780]], and bounds exact preparation of rational targets by nullity plus one; it has no heights, norms or many-copy rates. Nothing found on Galois-norm or height bounds for exact amortised synthesis.

# 01-rate-bound

## A code-mass height bound for the rate of power states

Proof file for [[S42980]]. Notation of [[S42047]] and [[S42052]]:
- $\mathbb K=\mathbb Q(\omega)$ with $\omega=e^{i\pi/4}$, and $P_\lambda=|0\rangle+\lambda|1\rangle$;
- $|T\rangle=|0\rangle+\omega|1\rangle$, unnormalised, since scalars do not matter for $m_l$;
- $r(\lambda)=\lim_lm_l(\lambda)/l$, as in [[S42047]]. Since $m_{l+l'}\le m_l+m_{l'}$ (run two syntheses in parallel), the limit equals $\inf_lm_l/l$ by Fekete's lemma. The bounds below hold for every $l$, so they bound both.

The two complex places of $\mathbb K$ are given by $\sigma_1,\sigma_3$, where $\sigma_j:\omega\mapsto\omega^j$; $\sigma_7$ and $\sigma_5$ are their complex conjugates. For $\lambda=\alpha/\beta$ with $\alpha,\beta\in\mathbb Z[\omega]$ coprime, put:
- $x_v=|\sigma_v\lambda|^2$ for $v\in\{1,3\}$;
- $\mathrm{Den}(\lambda)=N(\beta)=|\sigma_1\beta|^2|\sigma_3\beta|^2$;
- $a_v=\log_2(1+x_v)$ and $b_v=\log_2\max(1,x_v)$;
- $F=\cos^2(\pi/8)$ and $\varphi=\log_2(1/F)=\log_2\frac4{2+\sqrt2}\approx0.2284$.

### 1. Two lemmas

**Lemma 1.1 (Clifford entries).** Every Clifford unitary $C$ on $m$ qubits is, after multiplication by a suitable global phase, a matrix whose entries lie in $2^{-r/2}\{0,\pm1,\pm i\}$ for some $0\le r\le m$.

*Proof.* The first column $C|0\rangle$ is a stabilizer state. By the Dehaene–De Moor form it equals $\zeta2^{-r/2}\sum_{z\in A}i^{\ell(z)}(-1)^{q(z)}|z\rangle$, where $A$ is an affine subspace of dimension $r$, $\ell$ is linear with values in $\{0,1\}$, and $q$ is quadratic. Every other column is $C|x\rangle=(CX^xC^\dagger)C|0\rangle$, and $CX^xC^\dagger$ is a Pauli with phase in $\{\pm1,\pm i\}$; such a Pauli permutes coordinates and multiplies them by $\pm1,\pm i$. Remove the phase $\zeta$. $\square$

**Lemma 1.2 (Galois conjugation).** Let $\sigma\in\mathrm{Gal}(\mathbb K/\mathbb Q)$ act entrywise on a matrix $C$ as in Lemma 1.1.
1. $\sigma(C)$ is unitary.
2. If $Q$ is a signed product of $Z$'s (a real matrix, so $\sigma(Q)=Q$), then $\sigma(C)^\dagger Q\sigma(C)=\sigma(C^\dagger QC)$ is again a signed Hermitian Pauli. Only such $Q$ are used below.
3. $\sigma(|T\rangle)=|0\rangle+\omega^j|1\rangle$ has the same Bloch components as $|T\rangle$ up to sign and order. So its fidelity constant in [[S4550]] is $F_{\sigma T}=\tfrac12(1+\tfrac1{\sqrt2})=F$.

*Proof.* $\mathbb K/\mathbb Q$ is abelian and complex conjugation is $\sigma_7$, so $\sigma$ commutes with complex conjugation. Then $\sigma(C)\sigma(C)^\dagger=\sigma(CC^\dagger)=I$, which is part 1. For part 2, $\sigma(i^aX^bZ^c)=(\pm i)^aX^bZ^c$, still a signed Hermitian Pauli. For part 3, $|0\rangle+\omega^j|1\rangle$ has Bloch vector $(\cos\frac{j\pi}4,\sin\frac{j\pi}4,0)$, whose largest component in absolute value is $1/\sqrt2$. $\square$

### 2. The bound

**Theorem 2.1.** Let $\lambda\in\mathbb K\setminus\{0,\pm1,\pm i\}$, $l\ge1$ and $m\ge m_l(\lambda)$, and put $\rho=m/l$. Then
$$\log_2\mathrm{Den}(\lambda)\ \le\ f_\lambda(\rho):=4\rho-\sum_{v\in\{1,3\}}\max\big(a_v+(\rho-1)\varphi,\ b_v+\rho\varphi\big).$$
The function $f_\lambda$ is strictly increasing, with slope at least $4-2\varphi>0$. So $r(\lambda)\ge\rho^*(\lambda)$, the least $\rho$ with $f_\lambda(\rho)\ge\log_2\mathrm{Den}(\lambda)$. Moreover $\rho^*(\lambda)\ge\log_2H(\lambda)$.

*Proof.* It is enough to treat $m=m_l(\lambda)$, since $m\ge m_l$ only increases $\rho$. By [[S42780]] part 1 there are, for $k=m-l$, a stabilizer group $S$ with $k$ generators and a Clifford $C$ on $m$ qubits with $CSC^\dagger=\langle Z_1,\dots,Z_k\rangle$ such that $u:=(\langle0^k|\otimes I)C|T\rangle^{\otimes m}$ is a nonzero multiple of $DP_\lambda^{\otimes l}$ for a Clifford $D$. Replace $C$ by $(I\otimes D^{-1})C$; then $u=c'P_\lambda^{\otimes l}$ with $c'\ne0$. By Lemma 1.1, after a global phase, $C$ has entries in $2^{-r/2}\{0,\pm1,\pm i\}$ with $r\le m$. The phase is absorbed into $c'$, which stays nonzero. Set $g=2^{r/2}u$. Then $g_y=\sum_x(2^{r/2}C)_{(0^k,y),x}\,\omega^{|x|}$ lies in $\mathbb Z[\omega]$, and $g_y=c\lambda^{|y|}$ with $c=g_0=2^{r/2}c'\ne0$.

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

**Corollary 2.2 (orbit).** If $P_{\lambda'}$ is proportional to $DP_\lambda$ or to $D\overline{P_\lambda}$ for a one-qubit Clifford $D$, then $r(\lambda')=r(\lambda)$. Hence $r(\lambda)\ge\max_{\lambda'}\rho^*(\lambda')$ over these images (at most 48 distinct values; some may coincide).

*Proof.* Compose a synthesis of $P_\lambda^{\otimes l}$ with $D^{\otimes l}$. For conjugation, the entrywise conjugate of a stabilizer map is a stabilizer map, and $\overline{|T\rangle}=S^\dagger|T\rangle$ up to a scalar. Both directions follow. $\square$

### 3. Examples

| $\lambda$ | old bound $\max(1,\log_2H)$ | $\rho^*(\lambda)$ alone | known $r$ |
|---|---|---|---|
| $\omega$ | 1 (nullity) | $(2-2\varphi)/(4-2\varphi)=0.436$ | 1 |
| $\sqrt2+1$ | 1 | $2.543/(4-2\varphi)=0.718$ | 1 |

Both are consistent with $r=1$. The census (`l2_census.py`) checks the twelve $T$-type values and the 48 values with $m_1=2$ against their known upper bounds.

# 02-census

## Census of Q(zeta_8) under the code-mass bound, and the answer to S42050

Proof file for [[S42981]], using Theorem 2.1 and Corollary 2.2 of `README.md#01-rate-bound` ([[S42980]]).

**Notation.**
- $A=0.02298134$, $c=0.014$, and $\tau_0=A/c=1.641524$.
- $h$ is the binary entropy and $h^{-1}$ its inverse on $[0,1/2]$, extended by $h^{-1}(y)=0$ for $y\le0$.
- The *budget* of a lower bound $\mathrm{LB}$ on $r$ is $\Sigma(\mathrm{LB})=\sum_{\lambda\in\mathbb Q(\zeta_8)}h^{-1}\big(A-c\,\mathrm{LB}(\lambda)\big)$.

### 1. Why the budget decides S42050

Let $\lambda_1,\dots,\lambda_N\in\mathbb Q(\zeta_8)$ be distinct, and let $\delta_i\in[0,1/2)$ with $h(\delta_i)+c\,r(\lambda_i)<A$. Since $h$ is increasing on $[0,1/2]$, $\delta_i\le h^{-1}(A-c\,r(\lambda_i))\le h^{-1}(A-c\,\mathrm{LB}(\lambda_i))$. The case $A-c\,r\le0$ is impossible, because $h\ge0$. Summing, $\sum_i\delta_i\le\Sigma(\mathrm{LB})$. So $\Sigma(\mathrm{LB})\le1-\alpha\theta=0.80264$ answers [[S42050]] in the negative.

By the same inequality, $\Sigma(\mathrm{LB})<1-2\alpha\theta=0.60530$ contradicts item 1 of [[S42049]] at every $c'\ge c$, so no symmetric Vandermonde certificate exists for any $c'\ge0.014$. Three facts are used:
- the sum in item 1 ranges over $\Lambda\setminus\{0,\infty\}$;
- values $\lambda\notin\mathbb Q(\zeta_8)$ have $r=\infty$ ([[S42052]] part 2) and contribute $0$;
- every term decreases in $c$.

Part 3 rests on $0.5587$, not on the crude cap $0.6048$, which is only $5\cdot10^{-4}$ below $0.6053$.

### 2. The lower bounds used

- $\mathrm{LB}=0$ for $0,\pm1,\pm i$, which gives $5h^{-1}(A)$.
- **LB1.** $\max(1,\rho^*(\lambda))$ for every other $\lambda$: nullity ([[S42052]] part 3) and Theorem 2.1.
- **LB2.** $\max\big(1,\max_{\lambda'}\rho^*(\lambda')\big)$ over the 48 images of Corollary 2.2.

**Completeness.** Since $\rho^*\ge\log_2H$, every $\lambda$ with $\mathrm{LB}<\tau_0$ has $\log_2H(\lambda)<\tau_0<\tau=1.66$. These are exactly the points enumerated by the pair search of [[S42049]], `height_count.py`, which is refereed complete; `l2_census.py` repeats that search with $\tau=1.66$. An orbit point that is not listed has $\log_2H>1.66$, so its $\rho^*>1.66>\tau_0$, and the script sets $\mathrm{LB2}=\infty$, which contributes $0$. Orbit points are found with a tolerant lookup (distance below $10^{-6}$, an error if two keys match); stabilizer values never occur in the orbit of a non-stabilizer value.

*The lookup finds every listed orbit point.* This argument is due to the second referee.
- Listed values satisfy $|\lambda'|<10$.
- The 24 Möbius maps magnify chordal distance by at most $101$.
- Keys are rounded to within $7.1\cdot10^{-9}$.
- So a listed image is computed within $7.2\cdot10^{-7}<10^{-6}$ of its key.
- Distinct listed values are about $9\cdot10^{-4}$ apart, so no two keys match.

This affects only LB2. LB1, and hence Proposition 4.1 part 1 at $0.5587$, uses no lookup.

**Data recorded per $\lambda$.** For the minimizing coprime pair $(\alpha,\beta)$ (unique up to a unit; [[S42049]] proof), the script records $\mathrm{Den}=|\sigma_1\beta|^2|\sigma_3\beta|^2$ and $x_v=|\sigma_v\lambda|^2$. $\rho^*$ is found by bisection, and $h^{-1}$ is rounded up.

### 3. Output

Command: `uv run --with numpy python -u scripts/run_capped.py --gib 2 attacks/auto-S42050-l2-fidelity-heights/l2_census.py 1.66`. Peak RSS was 0.05 GiB. After the first referee's remark, `rho_star` now returns the lower end of its bisection bracket. A rerun printed the same numbers. Output, with the list of the 132 values with $\mathrm{LB2}<1.3$ omitted:

```
tau=1.66: box B=4, 20344 lambda listed (without 0); ... 17040 lambda with an orbit point beyond the list (LB > tau)
  check T-type: max orbit rho* = 0.7178 (must be <= 1.0) OK
  check m_1=2 samples: max orbit rho* = 1.4355 (must be <= 2.0) OK
budget with max(1, log2 H) (S42049 bound, lambda in Q(zeta_8)): 3.14751
budget with the orbit L2/fidelity bound:                       0.13143   (S42050 needs > 0.80264)
without the orbit step: 2740 non-stabilizer lambda with max(1, rho*) < A/c, budget 0.55869; crude cap 5 hinv(A) + N hinv(A - c) = 2.09637; with the orbit step the crude cap is 0.60480
  non-stabilizer lambda with LB < A/c = 1.64152: 780 (old bound: 17140); with LB = 1: 36
  LB <= 1.3000:    132 values, budget 0.06676
  LB <= 1.6000:    468 values, budget 0.11595
  smallest LB above 1: [1.2697 ...]
```

### 4. Conclusions

**Proposition 4.1.**
1. $\Sigma(\mathrm{LB1})=0.5587$ and $\Sigma(\mathrm{LB2})=0.1314$. So [[S42050]] has a negative answer, by each bound on its own.
2. Only 780 values $\lambda\in\mathbb Q(\zeta_8)$ outside the five stabilizer values can have $r(\lambda)<1.6415$, against 17140 under $\max(1,\log_2H)$.
3. No symmetric Vandermonde certificate in the sense of [[S42049]] exists for any $c\ge0.014$, because $0.5587<0.6053$.

**Margins.** Two routes give part 1:
- With LB2, counting every one of the 780 values at rate 1 gives $5h^{-1}(A)+780\,h^{-1}(A-c)=0.6048<0.80264$. This needs only the count.
- With LB1 alone, the crude cap is $2.096$, so the budget $0.5587$ uses the values of $\rho^*$. These come from the explicit formula $\rho^*=\big(\log_2\mathrm{Den}+\sum_v\max(\log_2((1+x_v)F),\log_2\max(1,x_v))\big)/(4-2\varphi)$, since $f_\lambda$ is affine with slope $4-2\varphi$.

**Controls.** For the twelve $T$-type values ($r=1$) the orbit maximum of $\rho^*$ is $0.718$. For the 48 values with $m_1=2$ ([[S42053]]) it is at most $1.4355$, below $2$. The 36 values with $\mathrm{LB2}=1$ are the twelve $T$-type values and 24 values with $m_1=2$, for example $\pm\sqrt2\pm i$, $(\pm\sqrt2\pm i)/3$ and $\pm(1\pm i)(1-2^{-1/2})$, up to sign and conjugation.

None of this moves [[S41800]] or [[S41810]]. It closes one route to S41810: the route of [[S42047]] through [[S42051]] is dead for symmetric certificates.
