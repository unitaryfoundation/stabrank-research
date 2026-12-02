# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee-s42980-s42981

Verdict S42980: Correct
Verdict S42981: Correct

## Referee report on S42980 and S42981

Referee: fresh-context agent, 2026-12-02, not the prover. Read: the two cards, `README.md#01-rate-bound`, `README.md#02-census`, `l2_census.py`, the cards S42047 (via the proof file), S42049, S42050, S42052 (proof in `attacks/auto-S42161-vandermonde-heights/README.md`), S42053, S42780, S4550, and `height_count.py`. Code was read, not run; the quoted output was taken as printed.

### S42980 (proof file `README.md#01-rate-bound`), step by step

**Lemma 1.1.** Correct. The first column $C|0\rangle$ has the Dehaene–De Moor form $\zeta2^{-r/2}i^{\ell}(-1)^q$ on an affine space of dimension $r\le m$. Each other column is $Q_xC|0\rangle$ with $Q_x=CX^xC^\dagger$ a Hermitian Pauli, which is monomial with entries in $\{\pm1,\pm i\}$. So the same $\zeta$ and $r$ serve every column.

**Lemma 1.2.**
- (1) is correct: $\mathbb K$ is CM, so complex conjugation ($\sigma_7$) commutes with every $\sigma$, and $\sigma(C)\sigma(C)^\dagger=\sigma(CC^\dagger)=I$. The entries of $\zeta^{-1}C$ lie in $\mathbb K$, because $\sqrt2\in\mathbb K$.
- (3) is correct: $\sigma_j T$ has Bloch vector $(\cos\frac{j\pi}4,\sin\frac{j\pi}4,0)$, and $F=\frac12(1+2^{-1/2})=\cos^2(\pi/8)$.
- (2): see Finding 1. The displayed identity needs $\sigma(Q)=Q$. The proof only applies it to products of $Z$'s, where it holds.

**Use of S42780.** Correct.
- $m_l\ge l$ by nullity, so $k=m-l\ge0$.
- Since $CSC^\dagger=\langle Z_1..Z_k\rangle$, $C\psi_S=(|0^k\rangle\langle0^k|\otimes I)C|T\rangle^{\otimes m}$, so $u=(\langle0^k|\otimes I)C|T\rangle^{\otimes m}$.
- The map $(I\otimes D^{-1})C$ is a Clifford on $m$ qubits that still maps $S$ to $\langle Z_1..Z_k\rangle$, because it acts as the identity on the first $k$ qubits, and it sends $u$ to a nonzero multiple of $P_\lambda^{\otimes l}$.
- Lemma 1.1 is applied after the replacement (the order in the proof is right), and the global phase is absorbed into $c'$.
- So $g=2^{r/2}u$ has entries in $\mathbb Z[\omega]$, and $g_y=c\lambda^{|y|}$.

**Integrality.** Correct. $\beta^l\mid c\alpha^l$, and $\gcd(\alpha^l,\beta^l)=1$ in the PID $\mathbb Z[\omega]$, so $\beta^l\mid c$. Since $c\ne0$, the cofactor has $|N|\ge1$, which gives $|N(c)|\ge N(\beta)^l$. $N(\beta)=|\sigma_1\beta|^2|\sigma_3\beta|^2>0$ does not depend on the coprime representative.

**Code mass.** Correct.
- Conjugation by the unitary $\sigma(C)$ is an isomorphism from $\langle Z_1..Z_k,(-1)^{y_p}Z_{k+p}\rangle$ onto $H$. That group is abelian of order $2^{k+j}$, and $-I$ is not in it, since its generators are independent $Z$'s. Its elements are real diagonal, so $\sigma$ fixes them and $H\subset\sigma(C)^\dagger(\cdot)\sigma(C)$ consists of signed Hermitian Paulis.
- The projector is $\prod(I\pm Z)/2$ conjugated, as stated.
- With $\|\sigma T\|^2=2$, S4550 gives $\|P_H(\sigma T)^{\otimes m}\|^2\le2^mF^{k+j}$.
- $\sigma(2^{r/2})=(\pm\sqrt2)^r$, so the factor is $2^{r}$ in modulus squared.
- $\sigma(g_y)=\sigma(c)\sigma(\lambda)^{|y|}$.
- $J=\emptyset$ gives $|\sigma c|^2(1+x_v)^l\le2^{r+m}F^{m-l}$. $J=[l]$ with $y=1^l$ or $0^l$ gives $|\sigma c|^2\max(1,x_v)^l\le2^{r+m}F^m$. Both are right.

**Combination.** Recomputed:
$$\log_2|\sigma_vc|^2\le r+m-\max\big((m-l)\varphi+la_v,\ m\varphi+lb_v\big).$$
Add the two places, use $r\le m$, and divide by $l$; this gives exactly $f_\lambda(\rho)$, and $l\log_2\mathrm{Den}\le\log_2|N(c)|$.
- Slope $4-2\varphi=3.5431>0$.
- $4\log_2H=\log_2\mathrm{Den}+b_1+b_3$, since $M_v^2=|\sigma_v\beta|^2\max(1,x_v)$. Then $f(\log_2H)\le\log_2\mathrm{Den}-2\varphi\log_2H\le\log_2\mathrm{Den}$, and $\rho^*\ge\log_2H$ follows from strict monotonicity.
- If $m_l=\infty$, the statement is vacuous.

**Corollary 2.2.** Correct.
- Composing with $D^{\otimes l}$ and with $(D^{-1})^{\otimes l}$ gives equality of the $m_l$.
- For conjugation: the entrywise conjugate of a stabilizer map is a stabilizer map, $\overline{P_\lambda}=P_{\bar\lambda}$, and $\overline{T}=|0\rangle+\omega^{-1}|1\rangle=S^\dagger T$.
- The stabilizer set $\{0,\infty,\pm1,\pm i\}$ (the octahedron vertices) is invariant under the orbit action, so the orbit of a non-stabilizer value avoids it.

### Hand checks of the bound

Throughout, $\varphi=0.22845$ and $4-2\varphi=3.5431$.

- **$\lambda=\omega$.** $\mathrm{Den}=1$ and $x_1=x_3=1$. Both maxima equal $1+(\rho-1)\varphi$, so $\rho^*=(2-2\varphi)/(4-2\varphi)=0.4355\le1$.
- **$\lambda=\sqrt2+1$.** $\mathrm{Den}=1$, $x_1=3+2\sqrt2$, $x_3=3-2\sqrt2$.
  - At $v=1$ the two branches tie, because $(1+x_1)F=x_1$ exactly; the maximum is $2.5431+\rho\varphi$.
  - At $v=3$, $a_3=\varphi$, so the maximum is $\rho\varphi$.
  - $\rho^*=2.5431/3.5431=0.7178\le1$. This matches the census T-type control $0.7178$.
- **$\lambda=3+2\sqrt2$** ($m_1=2$). $\mathrm{Den}=1$. The maxima are $b_1+\rho\varphi$ with $b_1=\log_2(17+12\sqrt2)=5.0862$, and $\rho\varphi$. So $\rho^*=1.4355\le2$, which matches the census maximum $1.4355$.
- **$\lambda=\sqrt2$ and $1/\sqrt2$.** $\mathrm{Den}=1$ and $\mathrm{Den}=4$ respectively. Both give $\rho^*=0.7657$, as they must, since $X$ maps $\lambda$ to $1/\lambda$.
- **$\lambda=\sqrt2+i$ and $(\sqrt2+i)/3$.** Here $3=(\sqrt2+i)(\sqrt2-i)$, so the second value is $1/(\sqrt2-i)$ with $\mathrm{Den}=9$, not $81$. Both give $\rho^*=1.0000$.
  - With the non-coprime pair one would wrongly get $1.89$. The script's minimal-height pair avoids this.
  - The result agrees with the 24 values with $m_1=2$ and $\mathrm{LB2}=1$ reported in `README.md#02-census`.
- **Coverage of the 48 values of S42053.** They form two orbits of 24 under the 48 symmetries: the Bloch vectors $(2\sqrt2/3,0,1/3)$ up to sign and order, and $(1/\sqrt2,1/2,1/2)$ up to sign and order. The script's samples $\sqrt2$ and $\sqrt2+i$ hit both orbits, so the claim "orbit maximum at most $1.4355$ on all 48" is covered.

The bound never exceeds a known rate.

### S42981 (`README.md#02-census`, `l2_census.py`)

**Section 1 logic.** Correct.
- Suppose $h(\delta)+c\,r<A$ with $\delta<1/2$. Then $A-c\,r>0$ and $\delta<h^{-1}(A-c\,r)\le h^{-1}(A-c\,\mathrm{LB})$. Summing over distinct $\lambda$ bounds $\sum\delta$ by $\Sigma(\mathrm{LB})$.
- So $\Sigma\le0.5587<0.80264$ answers S42050 exactly as stated.
- Part 3: S42049 Theorem 3.3(a) needs $\sum_{\Lambda\setminus\{0,\infty\}}h^{-1}((A-c'r)_+)\ge0.60528$.
  - Values of $\Lambda$ outside $\mathbb Q(\zeta_8)$ have $r=\infty$ (S42052(a)) and contribute $0$.
  - The rest is at most $\Sigma(\mathrm{LB1})$ at $c=0.014$, because each term decreases in $c'$.
  - $0.5587<0.60528$, so part 3 follows. (See Finding 3 on wording.)
- Part 2 follows because $\mathrm{LB2}\le r$.

**Script.** Checked as follows; no defect found.
- **Enumeration.** It is the same as `height_count.py` (refereed complete). $B=\lfloor2^{1.66}\sqrt{1+\sqrt2}\rfloor=4$, which matches the output.
  - The minimal-$P$ pair is coprime: a common non-unit factor $\gamma$ raises $P$ by $\sqrt{N(\gamma)}\ge\sqrt2$, far more than the $10^{-9}$ tie tolerance.
  - Unit multiples share $\mathrm{Den}$.
  - $x_v=(a_v(\alpha)/a_v(\beta))^2$ and $\mathrm{Den}=(|\sigma_1\beta||\sigma_3\beta|)^2$ are as claimed.
- **$\rho^*$ by bisection on $[0,20]$.**
  - $f(20)>0$ on the list, since $|\lambda|^2\le M_{\max}^4\approx600$ and $\mathrm{Den}\le M_{\max}^4$.
  - $f(0)<0$, since $f(0)\ge0$ would need an integral $\lambda$ with $|N(\lambda)|<1$.
  - It returns `hi`, so $\rho^*$ is over-estimated by floating error only (about $10^{-15}$). See Finding 4.
- **The 24 Cliffords.** BFS from $I$ under left multiplication by $S$, $H$, $X$ modulo phase, with an assert of 24. The Moebius image $(D_{10}+D_{11}w)/(D_{00}+D_{01}w)$ is right. Conjugation is applied as $w\to\bar w$, which matches $D\overline{P_\lambda}=DP_{\bar\lambda}$.
- **Missing orbit points.** A missing point has $P>X^2$, so $\log_2H>1.66$, $r=r(\lambda')\ge\log_2H>1.66>\tau_0$, and the term is $0$. Setting $\mathrm{LB}=\infty$ is therefore valid.
  - The $10^{-5}$ grid with neighbour cells finds every key within $10^{-6}$.
  - The identity element of the orbit guarantees each listed key finds itself. With the "ambiguous" error, this excludes duplicate keys for one $\lambda$, and the run finished.
- **Unlisted $\lambda$.** They have $r\ge\log_2H>1.66$ and contribute $0$.
- **Stabilizer budget.** $5h^{-1}(A)$ for $0,\pm1,\pm i$. $0$ is never listed, and $\pm1,\pm i$ are excluded through the exact keys.
- **`hinv`** returns `hi` with $h(\mathrm{hi})\ge y$, so it rounds up, which is the conservative direction.
- **Margins.** $5h^{-1}(A)+780\,h^{-1}(A-c)=0.0112+0.5936=0.6048$ is consistent with S42049's $0.000761$ per value.

### Numbered findings

1. Lemma 1.2(2), `README.md#01-rate-bound`. **Minor.** The identity $\sigma(C)^\dagger Q\sigma(C)=\sigma(C^\dagger QC)$ is false when $\sigma(Q)\ne Q$. Example: $\sigma_3(Y)=-Y$. The conclusion ("again a signed Hermitian Pauli") still holds, and the proof uses it only for products of $Z$'s, which $\sigma$ fixes. Suggested fix: state it for real $Q$, or write $\sigma(C^\dagger\sigma^{-1}(Q)C)$.
2. Theorem 2.1 proof. **Cosmetic.** The proof says "after a global phase, $C$ has entries ...". It would be clearer to say that the phase is moved into $c'$, and that $\sigma$ acts on the phase-free matrix.
3. `README.md#02-census` §1, second paragraph. **Minor.** Item (a) of S42049 already excludes $0$ and $\infty$, so the parenthetical about them is unnecessary. What is needed and not said is that members of $\Lambda$ outside $\mathbb Q(\zeta_8)$ have $r=\infty$ (S42052(a)) and contribute $0$.
4. `l2_census.py`, `rho_star`. **Minor.** It returns the upper end of the bisection, so $\rho^*$ is rounded up by about $10^{-15}$, which is the non-conservative direction for a lower bound. This is immaterial at margins of $0.24$ (LB1) and $0.67$ (LB2), but the file says only that $h^{-1}$ is rounded up. Suggested fix: return `lo`.
5. `l2_census.py` docstring, line 7. **Cosmetic.** The first branch omits the term $(\rho-1)\varphi$; the code has it.
6. S42980 statement 3 and Corollary 2.2. **Cosmetic.** The "48 images" can coincide; they are at most 48 distinct values.
7. The S42981 card cites $1-2\alpha\theta$ as $0.6053$, which is right ($0.605280$). The S42981 margin $0.6048$ is below $0.60528$ only by $5\cdot10^{-4}$, so part 3 should keep resting on $\Sigma(\mathrm{LB1})=0.5587$, as it does. **Cosmetic** (note only).

No fatal and no serious gap. S42980 can be marked refereed. S42981 can be marked refereed: parts 1 to 3 follow from S42980, S42049 item 1 and S42052, with the script reasoned correct.

# 04-referee-s42980-s42981

Verdict S42980: Correct
Verdict S42981: Correct

## Referee report 04 on S42980 and S42981

Independent referee (did not read `referees.md#03-referee-s42980-s42981`). Read: both cards, `README.md#01-rate-bound`, `README.md#02-census`, `l2_census.py`, `height_count.py`, the S42047/S42052/S42049 proof (`attacks/auto-S42161-vandermonde-heights/README.md`), the S42780 normal form (`attacks/auto-S42050-code-postselection/README.md#01-normal-form`), the S42053 proof (`attacks/auto-S42050-two-copy-rates/README.md`), and card S4550. I could not open the card file of S42050 itself (no directory listing available, and `INDEX.md` predates it); its wording was checked against the restatements in S42981, in the round README, and against Theorem 1.3 of S42047, which it instantiates.

No fatal error and no gap. All findings are minor or cosmetic.

### S42980 (code-mass height bound): what was checked

- **Normal form.** S42780 Theorem 1.3 gives $C$ on exactly $m$ qubits, no ancillas (the Choi step of S42053 Lemma 1.1 absorbs them), and $u=(\langle0^k|\otimes I)C|T\rangle^{\otimes m}=c''DP_\lambda^{\otimes l}$ with $D$ a Clifford on the $l$ output qubits. Replacing $C$ by $(I\otimes D^{-1})C$ keeps $CSC^\dagger=\langle Z_1..Z_k\rangle$, since $I\otimes D^{-1}$ commutes with $Z_i\otimes I$. Correct.
- **Entries.** $C|0\rangle$ has amplitudes $\zeta2^{-r/2}i^{\ell}(-1)^q$ on an affine space of dimension $r\le m$. Each $CX^xC^\dagger$ is a Hermitian Pauli, a monomial matrix with entries in $\{\pm1,\pm i\}$. So $\zeta^{-1}C$ has all entries in $2^{-r/2}\{0,\pm1,\pm i\}\subset\mathbb K$, with one $r$ for all columns. Then $g_y\in\mathbb Z[\omega]$, because $\sqrt2=\omega+\omega^7\in\mathbb Z[\omega]$ covers odd $r$. Correct.
- **Integrality, every prime.** $c\lambda^l\in\mathbb Z[\omega]$, $\gcd(\alpha^l,\beta^l)=1$ in the PID, so $\beta^l\mid c$. Hence $N(c)=N(\beta)^lN(\gamma)$ with $N(\gamma)$ a positive integer. No prime is special. At the prime above 2, the 2-power that a denominator $\beta$ needs is supplied by the factor $2^{r/2}$ in $c$, and it is paid for by the $2^r\le2^m$ in the code-mass bound. The two sides use the same $c$. Correct.
- **Galois conjugate.** $\sigma$ commutes with complex conjugation ($\mathbb K/\mathbb Q$ abelian), so $\sigma(\tilde C)$ is unitary. For $Q$ a $Z$-type Pauli (fixed by $\sigma$), $\sigma(\tilde C)^\dagger Q\sigma(\tilde C)=\sigma(\tilde C^\dagger Q\tilde C)$, which is a signed Hermitian Pauli because $\sigma(Y)=\pm Y$. Conjugation by a unitary is a group isomorphism, so $H$ is abelian, has order $2^{k+j}$ and does not contain $-I$, exactly as S4550 requires. $\sigma(|T\rangle)/\sqrt2$ has Bloch vector $(\cos\frac{v\pi}4,\sin\frac{v\pi}4,0)$, so $F_{\sigma T}=\cos^2(\pi/8)$ for $v=1,3$. Also $\sigma(g)=\pm2^{r/2}(\langle0^k|\otimes I)\sigma(\tilde C)\sigma(|T\rangle)^{\otimes m}$, the sign coming from $\sigma_3(\sqrt2)=-\sqrt2$, and it does not matter. Correct.
- **The two instances.** $J=\emptyset$ gives $|\sigma c|^2(1+x_v)^l\le2^{r+m}F^{m-l}$, and $J$ = all positions gives $|\sigma c|^2\max(1,x_v)^l\le2^{r+m}F^m$. Both are checked.
- **Combining the places.** $N(c)=\prod_{j\in\{1,3,5,7\}}\sigma_jc=|\sigma_1c|^2|\sigma_3c|^2$ and $N(\beta)=|\sigma_1\beta|^2|\sigma_3\beta|^2$. Per place, $\log_2|\sigma_vc|^2\le2m-l\max(a_v+(\rho-1)\varphi,b_v+\rho\varphi)$. Summing over $v\in\{1,3\}$ and dividing by $l$ gives $f_\lambda(\rho)$. Each place is counted once with exponent 2, as the norm requires. Correct.
- **Monotonicity and comparison.** $f_\lambda(\rho)=(4-2\varphi)\rho-\sum_v\max(a_v-\varphi,b_v)$, so $f_\lambda$ is affine and strictly increasing. $4\log_2H=\log_2\mathrm{Den}+b_1+b_3$ checks out from $H^4=N(\beta)\prod_j\max(1,|\sigma_j\lambda|)$. Correct.
- **Orbit (part 3).** $D^{\otimes l}$ is Clifford. The conjugate of a stabilizer map is a stabilizer map. $S^\dagger|T\rangle=|0\rangle+\omega^7|1\rangle=\overline{|T\rangle}$ exactly. Both directions hold. Correct.

### Hand tests of S42980 (closed form, Finding 3)

$\rho^*=\big(\log_2\mathrm{Den}+\sum_v\max(\log_2((1+x_v)F),\log_2\max(1,x_v))\big)/(4-2\varphi)$, with $4-2\varphi=2\log_2(4F)=3.5431$.
- $\lambda=\omega$ ($r=1$): $\mathrm{Den}=1$, $x_v=1$, each max is $\log_2(2F)=0.7716$, so $\rho^*=1.5432/3.5431=0.4355\le1$.
- $\lambda=1+\sqrt2$ ($r=1$): $x_1=3+2\sqrt2$, $x_3=3-2\sqrt2$. Exactly, $(1+x_1)F=x_1$ and $(1+x_3)F=1$, so the maxima are $2.5431$ and $0$, and $\rho^*=0.7178\le1$.
- $\lambda=3+2\sqrt2$ ($m_1=2$): $x_1=33.97$, $x_3=0.0294$, maxima $5.0862$ and $0$, so $\rho^*=1.4355\le2$. This is the census maximum.
- $\lambda=\sqrt2+i$ ($m_1=2$): $x_v=3$, maxima $\log_2(4F)$ each, so $\rho^*=1$ exactly.
- $\lambda=(\sqrt2+i)/3=1/(\sqrt2-i)$ ($m_1=2$): $\mathrm{Den}=9$, coming from the primes above 3. $x_v=1/3$, so $\rho^*=(\log_29+2\log_2(\tfrac43F))/3.5431=1$ exactly. This tests integrality at an odd prime.
- $\lambda=1/\sqrt2$ ($m_1=2$): $\mathrm{Den}=4$, coming from the prime above 2. $x_v=1/2$, so $\rho^*=(2+2\log_2(1.5F))/3.5431=0.7658\le2$.

All are consistent with the known rates. The values with $\rho^*=1$ exactly agree with the 24 values with $m_1=2$ that the census reports at $\mathrm{LB2}=1$.

### S42981 (census): what was checked

- **Logic.** Distinct $\lambda$ with $h(\delta)+cr<A$ give $\delta\le h^{-1}(A-cr)\le h^{-1}(A-c\,\mathrm{LB})$, so $\sum\delta\le\Sigma(\mathrm{LB})$. Distinctness is part of S42047 Theorem 1.3, where $\Lambda$ is a set. Part 3 combines this with S42049 (a). That sum runs over $\Lambda\setminus\{0,\infty\}$, and $\lambda\notin\mathbb K$ have $r=\infty$ (S42052 (a)), so they contribute 0. The bound is $0.5587<0.60528$. Even if S42050 admitted $\lambda=\infty$, it would add only $h^{-1}(A)=0.0022$. Correct.
- **Enumeration.** The box and pair search are identical to `height_count.py`, refereed complete, with $\tau=1.66>\tau_0=1.641524$. A minimising pair is coprime: a common factor $\gamma$ multiplies $P=M_1M_2$ by $\sqrt{N(\gamma)}\ge\sqrt2$, which the $10^{-9}$ tie rule cannot confuse. Unit multiples leave $P$, $\mathrm{Den}$ and $x_v$ unchanged. So $\mathrm{Den}=(a_1a_2)^2$ for the stored pair is $N(\beta)$ of the coprime pair. Correct.
- **Key collisions.** Distinct listed values differ by at least about $1/(2M_{\max}^2\cdot M_{\max}^2)\approx9\cdot10^{-4}$, with $M_{\max}=4.91$. So distinct values never share an 8-decimal key, and a lookup hit within $10^{-6}$ is the true point. A value split across two keys at a rounding boundary would only be counted twice, which is conservative, or raise the "ambiguous" error.
- **Completeness.** $\mathrm{LB2}\ge\rho^*(\lambda)\ge\log_2H(\lambda)$, since $D=I$ is in the orbit. So every $\lambda$ with $\mathrm{LB}<\tau_0$ is listed. An orbit point that is not listed has $\log_2H>1.66$, hence $\rho^*>1.66>\tau_0$, and setting $\mathrm{LB}=\infty$ changes neither the count nor the budget. Correct.
- **Rounding direction.** `hinv` returns the upper end of its bisection, which is conservative. The stabilizer values are counted at $h^{-1}(A)$. A stabilizer key that slipped into `rho` would make the orbit lookup raise, since the orbit then reaches $0$ or $\infty$. The run completed.

### Numbered findings

1. **`README.md#01-rate-bound` Lemma 1.2(2): minor.** The identity $\sigma(C)^\dagger Q\sigma(C)=\sigma(C^\dagger QC)$ is stated for every signed Hermitian Pauli $Q$. It fails up to sign when $Q$ has an odd number of $Y$ factors and $\sigma\in\{\sigma_3,\sigma_5\}$, because $\sigma(Y)=-Y$. The conclusion (a signed Hermitian Pauli) still holds. The proof only uses $Q\in\{\pm Z_i\}$, which $\sigma$ fixes. Suggested fix: state it for $Q$ with $\sigma(Q)=Q$, or write $\sigma(C)^\dagger\sigma(Q)\sigma(C)$.
2. **Theorem 2.1 proof, the line "Set $g=2^{r/2}u$": cosmetic.** $u$ must be taken after the global phase $\zeta$ of Lemma 1.1 is removed, that is, $g=2^{r/2}\zeta^{-1}u$. Only the scalar $c$ changes, and it stays nonzero.
3. **Theorem 2.1: cosmetic (suggestion).** $f_\lambda$ is affine, so $\rho^*$ has the closed form used above, and it gives the stronger $\rho^*\ge4\log_2H/(4-2\varphi)\approx1.129\log_2H$. The bisection in the script is then unnecessary. It returns the upper end, about $10^{-15}$ above $\rho^*$, which is negligible but strictly the non-conservative direction.
4. **S42980 part 3 and Corollary 2.2, "48 images": cosmetic.** These are 48 images counted with multiplicity. The script reports orbit sizes 24 and 48.
5. **`README.md#02-census` §2, orbit lookup tolerance: minor (documentation).** A false miss is dangerous: it sets $\mathrm{LB}=\infty$ for a value whose true bound may be small. The file asserts the $10^{-6}$ tolerance without proving that a listed image is always found. Here is the proof. A listed $\lambda'$ has $|\sigma_1\lambda'|\le M_1M_2=H^2\le2^{3.32}<10$. A unitary Möbius map magnifies errors by $(1+|\lambda'|^2)/(1+|w_0|^2)\le101$. The rounding error of the key $w_0$ is at most $7.1\cdot10^{-9}$. So the computed image lies within $7.2\cdot10^{-7}<10^{-6}$ of the listed key, and the $3\times3$ cell search finds it. The margin is only about 1.4 in the worst case, so please add this bound to the file. It affects only $\mathrm{LB2}$ (part 2: the count 780 and the budget 0.1314). Part 1 ($0.5587$, LB1) and part 3 use no orbit lookup.
6. **S42981 Description, "Margin": minor (wording).** "The answer does not depend on fine values of the bound" is true for LB2 only, where $780$ values at rate 1 give $0.6048$. For LB1 alone the crude cap is $2.096>0.80264$, so the figure $0.5587$ does use the fine values of $\rho^*$. These come from an explicit formula, so this is not a weakness. Also, $0.6048<0.6053$ by only $5\cdot10^{-4}$: the margin route barely reaches part 3, and part 3 should cite $0.5587$, as it does.
7. **S42981 `uses`: cosmetic.** Add S42047, which defines $r(\lambda)$ and is the theorem that S42050 instantiates. Corollary 2.2 is part of S42980, so it is covered.
8. **Wording check against S42050 and S42049 item 1: no issue.** Part 1 negates exactly "finitely many distinct $\lambda\in\mathbb Q(\zeta_8)$, $\delta_\lambda\in[0,1/2)$, $\sum\delta_\lambda>1-\alpha\theta$, $h(\delta_\lambda)+0.014\,r(\lambda)<A$". Part 3 negates S42049 (a) for every $c\ge0.014$, using monotonicity in $c$. One limitation: I verified the S42050 wording through its restatements, not by opening the card file.

### Conclusion

The theorem S42980 is proved as stated. Every amplitude lies in $2^{-r/2}\mathbb Z[\omega]$ with $r\le m$. The conjugated construction satisfies the hypotheses of S4550 with the same $F$. Integrality holds at every prime. The two complex places combine correctly into the norm. The census S42981 is complete for the bound it uses, and the answer "No" to S42050 follows from LB1 alone, $0.5587<0.80264$, with no orbit lookup. Findings 1, 2 and 5 should be fixed in the proof files. None of them touches a Statement.
