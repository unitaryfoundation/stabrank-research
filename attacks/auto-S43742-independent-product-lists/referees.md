# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s44580

## 02 - Referee report on S44580

Referee: independent agent, 2026-12-03. Card: `ledger/cards/S44580-independent-product-stabilizer-lists-can-be-exponentially-ill-conditioned.md`. Proof: `README.md#01-sublist-barrier`. Definitions checked against S0001, S2301, S40887.

### Summary

Every claim of the Statement is proved, and every computation checks. I recomputed the letter identity, the expansion (1), the Gram entries of $(f_j)$, the Poisson-kernel symbol and its minimum, the Parseval step with its sign convention, the cancelling vector $c$, and $\|c\|^2$. I also computed the Gram matrices of $(e_j)$ explicitly for $N=2,3$. Their least eigenvalues are $1-1/\sqrt2\approx0.2929\le1/3$ and $1-\sqrt3/2\approx0.1340\le1/7$. The only defects are cosmetic: the case $N=1$ of one displayed identity, an inaccurate formula for $c$ in the card's Description (not the Statement), and the qubit-0 boundary case in a Remark.

### Step-by-step check

Conventions: $\langle\cdot|\cdot\rangle$ is antilinear in the first slot, $G_{jl}=\langle x_j|x_l\rangle$, so $c^*Gc=\|\sum_lc_lx_l\|^2$.

**1. Letter identity and (1).** $(1-i)(|0\rangle+|1\rangle)+i(|0\rangle+i|1\rangle)=|0\rangle+(1-i-1)|1\rangle=|0\rangle-i|1\rangle$; dividing by $\sqrt2$ gives $|{-}i\rangle=(1-i)|{+}\rangle+i|{+}i\rangle$. Correct.
Qubit roles: in $f_j$, qubits $t<j$ carry $|{+}\rangle$ and $t\ge j$ carry $|{+}i\rangle$. In $f_{j+1}$, qubit $j$ carries $|{+}\rangle$ and all other qubits agree with $f_j$. In $e_j$ ($j\le N-2$), qubits $t<j$ carry $|{+}\rangle$, qubit $j$ carries $|{-}i\rangle$, and qubits $t>j$ carry $|{+}i\rangle$. Expanding qubit $j$ of $e_j$ by the identity gives $(1-i)f_{j+1}+if_j$, with $j+1\le N-1$. So (1) is correct, and only $f_0,\dots,f_{N-1}$ occur. Each $e_j,f_j$ is a tensor product of single-qubit stabilizer states, hence a normalized stabilizer state (S0001), with rays among $|{+}\rangle,|{+}i\rangle,|{-}i\rangle$ on each qubit.

**2. Gram matrix of $(f_j)$.** $\langle{+}i|{+}\rangle=\frac12(1+\bar i)=\frac{1-i}2=\rho$ and $|\rho|^2=\frac12$. For $j<l$ the states $f_j,f_l$ differ exactly on qubits $j,\dots,l-1$ ($|{+}i\rangle$ in $f_j$, $|{+}\rangle$ in $f_l$). So $\langle f_j|f_l\rangle=\rho^{l-j}$, and $\langle f_l|f_j\rangle=\bar\rho^{\,l-j}$. Thus $G_f$ is Toeplitz, $G_{jl}=t_{l-j}$, with $t_m=\rho^m$ and $t_{-m}=\bar\rho^m$ for $m\ge0$.
Symbol: with $z=\rho e^{i\theta}$, $\sum_mt_me^{im\theta}=\frac1{1-z}+\frac{\bar z}{1-\bar z}=\frac{(1-\bar z)+\bar z(1-z)}{|1-z|^2}=\frac{1-|z|^2}{|1-z|^2}$. Correct. Since $|1-z|\le1+|\rho|$, $P\ge\frac{1-|\rho|}{1+|\rho|}=\frac{\sqrt2-1}{\sqrt2+1}=(\sqrt2-1)^2=3-2\sqrt2\approx0.1716$. Correct.
Parseval: $|\sum_jc_je^{-ij\theta}|^2=\sum_{j,l}\bar c_jc_le^{-i(l-j)\theta}$. Multiplying by $\sum_mt_me^{im\theta}$ and averaging over $\theta$ keeps $m=l-j$, which gives $\sum_{j,l}\bar c_jc_lt_{l-j}=c^*G_fc$. The sign convention in the proof is right, and $c^*G_fc\ge(3-2\sqrt2)\|c\|^2$.
Sanity check: for $N=2$, $\lambda_{\min}(G_f)=1-|\rho|=1-1/\sqrt2\approx0.293\ge0.1716$.

**Span.** Writing $e=Mf$, $M$ has $M_{jj}=i$ ($j\le N-2$), $M_{N-1,N-1}=1$, $M_{j,j+1}=1-i$, and is otherwise zero. It is upper bidiagonal with $\det M=i^{N-1}\ne0$. The $f_j$ are independent because $\lambda_{\min}(G_f)>0$. Hence the $e_j$ are independent and $\mathrm{span}\{e_j\}=\mathrm{span}\{f_j\}=V$, with $\dim V=N$. Correct.

**3. The cancelling vector.** In $\sum_jc_je_j$, the coefficient of $f_t$ comes from $e_t$ (factor $i$ if $t\le N-2$, factor $1$ if $t=N-1$) and from $e_{t-1}$ (factor $1-i$ if $t\ge1$).
- $1\le t\le N-2$: $ic_t+(1-i)c_{t-1}=(1+i)^{t-1}(i(1+i)+1-i)=(1+i)^{t-1}(i-1+1-i)=0$. This also holds at $t=1$, where $c_0=1=(1+i)^0$.
- $t=N-1$, $N\ge2$: $(1-i)c_{N-2}+c_{N-1}=0$ by the choice of $c_{N-1}$.
- $t=0$, $N\ge2$: coefficient $ic_0=i$. So $\sum_jc_je_j=if_0$, of norm 1.
- $\|c\|^2=\sum_{t=0}^{N-2}2^t+|1-i|^2 2^{N-2}=(2^{N-1}-1)+2^{N-1}=2^N-1$. Correct.
- $N=1$: $e_0=f_0=|{+}i\rangle$, $c_0=1$, and the sum is $f_0$, not $if_0$; the norm is still 1 and $\|c\|^2=1=2^1-1$. The bound $\lambda_{\min}\le1$ is trivial here. See Issues.
- $N=2$: $c=(1,-(1-i))$, and $e_0-(1-i)e_1=if_0+(1-i)f_1-(1-i)f_1=if_0$, with $\|c\|^2=3$.
- $N=3$: $c=(1,1+i,-2)$, and $e_0+(1+i)e_1-2e_2=if_0+[(1-i)+i(1+i)]f_1+[(1+i)(1-i)-2]f_2=if_0$, with $\|c\|^2=7$.
The Rayleigh quotient then gives $\lambda_{\min}(G_e)\le\|\sum c_je_j\|^2/\|c\|^2=1/(2^N-1)$. Correct.

**Explicit Gram matrices of $(e_j)$.** Single-qubit overlaps, with the bra of $|{-}i\rangle$ equal to $(\langle0|+i\langle1|)/\sqrt2$: $\langle{-}i|{+}\rangle=\frac{1+i}2=\bar\rho$, $\langle{+}i|{+}\rangle=\rho$, $\langle{+}i|{-}i\rangle=\frac12(1+(-i)(-i))=0$.
- $N=2$: $e_0=|{-}i\rangle|{+}i\rangle$ and $e_1=|{+}\rangle|{+}i\rangle$, so $G_e=\begin{pmatrix}1&\bar\rho\\\rho&1\end{pmatrix}$. Its eigenvalues are $1\pm1/\sqrt2$, and $\lambda_{\min}=1-1/\sqrt2\approx0.2929\le1/3$. The Rayleigh check is $c^*G_ec=1+2+2\,\mathrm{Re}(-(1-i)\tfrac{1+i}2)=3-2=1$.
- $N=3$: $e_0=|{-}i,{+}i,{+}i\rangle$, $e_1=|{+},{-}i,{+}i\rangle$, $e_2=|{+},{+},{+}i\rangle$. Then $G_{01}=\bar\rho\cdot\langle{+}i|{-}i\rangle\cdot1=0$, $G_{02}=\bar\rho\rho=\frac12$, and $G_{12}=1\cdot\bar\rho\cdot1=\frac{1+i}2$. As a cross-check, (1) and $\rho^2=-i/2$ give $\langle e_0|e_1\rangle=\rho+(-i)(1-i)\rho^2+(1+i)i+2\rho=\frac{3(1-i)+(i-1)+2(i-1)}2=0$. So
$$G_e=\begin{pmatrix}1&0&\frac12\\0&1&\frac{1+i}2\\\frac12&\frac{1-i}2&1\end{pmatrix}=I+H.$$
Here $H$ is an arrow matrix with eigenvalues $0,\pm\sqrt{|G_{02}|^2+|G_{12}|^2}=\pm\sqrt{3}/2$. So $\lambda_{\min}(G_e)=1-\sqrt3/2\approx0.1340\le1/7\approx0.1429$. The Rayleigh check is $c^*G_ec=7+2\,\mathrm{Re}(-2\cdot\frac12)+2\,\mathrm{Re}((1-i)(-2)\frac{1+i}2)=7-2-4=1$.
Both values are consistent with the claim, and the bound is close to tight already at $N=3$.

**4. Consequences.** S40887 defines $\tau_{\rm stab}(V)$ as the minimum of $\dim W/\lambda_{\min}(G(P))$ over $W\supseteq V$ and normalized stabilizer bases $P$ of $W$. Taking $W=V$ and $P=(f_j)$, which is a normalized stabilizer basis of $V$ by Step 2, gives $\tau_{\rm stab}(V)\le N/(3-2\sqrt2)=(3+2\sqrt2)N$. Correct, since $(3-2\sqrt2)(3+2\sqrt2)=1$.
The extent bound is quoted from the refereed Statement of S40887 ("$\xi(|v\rangle)\le\tau_{\rm stab}(V)\||v\rangle\|^2$"), with $\xi=\Lambda_S^2$ as in S2301. It can also be checked directly: write $v=\sum a_jf_j$. Then $\Lambda_S(v)\le\sum|a_j|\le\sqrt N\|a\|$, and $\|a\|^2\le a^*G_fa/\lambda_{\min}=\|v\|^2/\lambda_{\min}$, so $\xi(v)\le N\|v\|^2/(3-2\sqrt2)$. Correct.

**5. Coverage of the Statement.** The Statement has six claims, and each is proved:
- (a) the $e_j$ are linearly independent product stabilizer states (Steps 1-2);
- (b) $\lambda_{\min}(G_e)\le1/(2^N-1)$ (Step 3);
- (c) $V=\mathrm{span}\{f_j\}$ (Step 2);
- (d) $\lambda_{\min}(G_f)\ge3-2\sqrt2$ (Step 2);
- (e) the bound on $\tau_{\rm stab}$ (Step 4);
- (f) the bound on $\xi$ (Step 4).
The case $N=1$ holds trivially. The title's gloss "sublists are not frames for product lists" is interpretation, not part of the Statement. It is supported, because $(e_j)$ is its own unique maximal independent sublist.


### Issues

**Required fixes:** none. None of the issues below affects the Statement or the validity of the proof.

**Optional fixes (recommended):**
1. Card Description, second bullet. "The coefficients $c_t=(1+i)^t$ make every coefficient of $f_t$ with $t\ge1$ vanish" is inaccurate at $t=N-1$. With $c_{N-1}=(1+i)^{N-1}$, the $f_{N-1}$ coefficient is $(1-i)(1+i)^{N-2}+(1+i)^{N-1}=2(1+i)^{N-2}\ne0$, because $e_{N-1}=f_{N-1}$ has diagonal coefficient 1, not $i$. The proof uses the correct last entry $c_{N-1}=-(1-i)c_{N-2}=i(1+i)^{N-1}$ (for $N\ge2$). Coincidentally $\|c\|^2=2^N-1$ either way. The Description is mutable, so it should be changed to match the proof.
2. Proof, Part 1. For $N=1$ the coefficient of $f_0$ is $c_0=1$, not $ic_0$, so $\sum c_je_j=f_0$ rather than $if_0$. The norm is still 1, so the conclusion stands. Add "(for $N=1$ the sum is $f_0$)".
3. Proof, Remarks, first bullet. Qubit 0 carries only $|{-}i\rangle$ and $|{+}\rangle$, since there is no $e_j$ with $j<0$. Qubit $N-1$ carries only $|{+}i\rangle$. The three-ray description holds for $1\le t\le N-2$, which is still enough for the point being made.
4. Step 4 relies on the extent property quoted in S40887's Statement. A one-line direct derivation ($\Lambda_S(v)\le\sum|a_j|\le\sqrt N\|a\|\le\sqrt{N/\lambda_{\min}}\|v\|$) would make the card independent of that quotation. Optional.

### Verdict

Every step was checked by hand, including the explicit $N=2,3$ Gram matrices. The Statement is fully proved, and only cosmetic, non-statement fixes are suggested.

Verdict: Correct
