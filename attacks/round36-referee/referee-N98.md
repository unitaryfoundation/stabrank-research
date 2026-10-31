# Referee N98

Cards: S1700, S1701, S1705. Proof pointer for all three: `attacks/round30-structure/05-approx-degree-linear.md`, Sections 0, 1.1, 1.2, 1.4. Judged before opening any History or referee file. All arithmetic done by hand; no script run.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S1700 | Minor | yes | Every constant and the Lucas degree count check; $2^j\le101L_\mu/\epsilon$ holds. Only slip: "$\deg_\epsilon f=0$" in the small case; where the bound is negative, $p=0$ needs $\deg0=-\infty$, as the Description says. |
| S1701 | Minor | yes | Slice induction verified: six vectors, $\theta$ split with $\ell_1$ weight $1.0731<\sqrt{2F}$ for all four $c$. Pointer skips $s_0=0$ (symmetric, one line); equality clause is the $n=1$ value and multiplicativity. |
| S1705 | Minor | yes | Reduction mod $\varpi$ and truncation check; dropped measure $\le\epsilon/2$. Only slip: $f=0$ gives $\rho_2=\chi_R=0$ and $\log_20$; with $\deg0=-\infty$ that case is trivial. |

## Clauses that stand

Not needed: all three cards hold as sealed.

## `uses` corrections

- S1700: S1483 is listed but never invoked. The proof of Proposition 1.1 is self-contained and S1483 appears only as a comparison; move it to `related`. S1421 is invoked only for the normal form, which sits in its Description, not its Statement (see flags). Nothing missing.
- S1701: none. S0373 (2) is what the card's Description cites; the route also re-derives it inline. S0001 is the definition.
- S1705: none. S0821 (ii) is cited in the Description, but the proof re-derives it in one line, so `related` is the right place. The normalisation comes through S0820 and S0100 ($\tau$ is $\mu_4$-valued).

## Notes

**S1700.**
- Estimator: $\mathbb EY(x)=\sum_i\mathrm{Re}(c_is_i(x))=f(x)$, since $f$ is real; $\mathbb E_x\mathbb EY^2=\Lambda\sum_i|c_i|w_i2^{-\kappa_i}\le\sqrt2\Lambda L_\mu\le\sqrt2L_\mu^2$, using $w_i\le\sqrt2\,2^{\kappa_i/2}$ and $\Lambda\le L_\mu$. Chebyshev at $\frac14$ with $k=\lceil16\sqrt2L_\mu^2/\epsilon\rceil$ gives the bad fraction $\le\epsilon$.
- Residues: on good $x$, $S$ lies in an open interval of length $\frac{3k}{2\Lambda}\le2^j$, so distinct integers there have distinct residues. Also $\frac{3k}{2\Lambda}\ge24\sqrt2L_\mu/\epsilon>48$ when $L_\mu^2>\epsilon$, so $j\ge6$ and $2^{j}<3k/\Lambda\le96L_\mu/\epsilon+3\sqrt2/L_\mu\le101L_\mu/\epsilon$.
- Degree: bits $e_{2^a}$ with $a<j-h$ on two signs give $2\sum_{h<j}(2^{j-h}-1)=2(2^{j+1}-2-j)<2^{j+2}$ in the $\beta$'s; a sample of weight $2^h$, $h\le j-1$, has $\kappa\le2j-2$ and $\deg\beta\le\kappa+3\le2j+1$. Product and $2^j\le101L_\mu/\epsilon$ give the sealed bound with both factors positive.
- Normal form checked directly: $i^{\sum_ty_t}=i^{\oplus_ty_t}(-1)^{e_2(y)}$, so $\tau=i^\ell(-1)^q$ with $\ell$ affine, $q$ quadratic, and constants in $\mu_4$ are absorbed. Extension off the flat is by an affine retraction, so $\deg\ell\le1$, $\deg q\le2$.
- Small case: $\delta\le L_\mu^2$ follows from $\|f\|_2\le\sum_i|c_i|\|s_i\|_2$. The bound is negative exactly for $L_\mu<\epsilon/(101\sqrt2)$, which occurs (one point on many qubits, $L_\mu=2^{-n/2}$); then only $p=0$ with $\deg0=-\infty$ qualifies, and the pointer's "$=0$" does not meet the bound. The Statement says "a polynomial of degree at most", so the standard convention suffices. $L_\mu=0$ forces $f=0$ and the log is undefined: same reading. Terms with $c_i=0$ are dropped.

**S1701.**
- $n=1$: the six values $\frac12,\frac12,\frac14,\frac34,\frac{2\pm\sqrt3}4$ are right; the maximum is at $|0\rangle+i|1\rangle$ since $\bar\zeta i=e^{-i\pi/6}$.
- Slice: $v=\mu X^\alpha Z^zu$ with $\mu\in\mu_4$ (S0373 (2)); if $\alpha\cdot z$ is odd, $iX^\alpha Z^z$ is the Hermitian choice and $c$ stays in $\mu_4$. If $Ps_0\notin\mathbb Cs_0$ then $\pm P$ is outside the maximal stabilizer group, so $P$ anticommutes with some $g$ in it, and $\langle s_0,Ps_0\rangle=0$, which gives the norms of all six vectors.
- Six vectors: $m$ odd gives $e^{\pm i\pi P/4}s_0$, Clifford; $m$ even gives $\sqrt2\cdot\frac{I\pm P}2s_0$, a Pauli outcome with norm $\|s_0\|$.
- Weight: $\theta=2^{-1/2}(1,c\bar\zeta)$ has relative phase in $\{-120^\circ,-30^\circ,60^\circ,150^\circ\}$, always $30^\circ$ from one axis and $60^\circ$ from the next. For $(1,\zeta)=\alpha(1,i)+\beta(1,-1)$: $\alpha=\frac{1+\zeta}{1+i}=e^{i\pi/12}/\sqrt2$, $|\beta|^2=\frac32-\sqrt2\cos15^\circ=1-\frac{\sqrt3}2$, so $|\beta|=\frac{\sqrt3-1}2$. Other $c$ follow by $S$ powers and conjugation, which keep the form $(1,i^m)$.
- Close: $\|s_0\|=\|s\|/\sqrt2$, and $1.0732/\sqrt2=0.759<0.966=\sqrt F$.
- Pointer slip: it treats $s_1=0$ and then says "otherwise both slices are nonzero", missing $s_0=0$. Same line with the factor $|\bar\zeta|/\sqrt2$; the card's Description says "if a slice vanishes".
- Equality clause is not in Lemma 1.2 as written. It follows from the $n=1$ value and multiplicativity of $\langle\cdot,\cdot\rangle$ on products; hand-back item 1 states it. I read `attacks/round30-structure/logs/r30_05_fid.log`: ratio $1.000000$ at $n\le4$, and $36720$ is the right count at $n=4$. Not rerun.

**S1705.**
- $\rho_2\le\chi_R$: for $f=\sum_{i\le K}r_is_i$, entries of $s_i$ are in $\mu_4\equiv1$ mod $\varpi$ (S0100), $R/\varpi R=\mathbb F_2$, and $f$ is $0/1$, so $f=\sum_{r_i\notin\varpi R}\mathbf 1_{A_i}$ over $\mathbb F_2$ with at most $K$ flats. Second inequality is monotonicity of $\lceil\log_2\cdot\rceil$.
- First inequality: with $K'=\rho_2(f)\ge1$ and $s=\lceil\log_2(K'/\epsilon)\rceil$ (so $s\ge2$), the dropped flats have measure $\le K'2^{-s-1}\le\epsilon/2$; each surviving $\mathbf 1_A$ has degree $\mathrm{codim}A\le s$; an empty survivor set gives $p=0$. Both fine.
- Edge: $f=0$ gives $\rho_2(0)=\chi_R(0)=0$ (empty sums), so the sealed expression is $\log_20$. The pointer assumes $K'\ge1$. Read with $\log_20=-\infty=\deg0$ the claim is trivial. This is the only case not covered.

## Flags outside the batch

- S1421: its Statement does not contain the normal form $s_i=\mathbf 1_{A_i}i^{\ell_i}(-1)^{q_i}$; only its Description does, while S1700 and others cite it for that. True as checked above; a user citing the Statement alone gets nothing.
