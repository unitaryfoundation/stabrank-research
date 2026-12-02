# 03: the check-pair case, and HALF_gen (notes, run 20)

Notation of `02-full-hull.md`. Case 3: $E\beta=e_i+e_j$ for some $\beta\in\mathbb F_2^d$ (unique, since $E$ is injective). Change basis in $u$ so that $\beta$ is the first basis vector, $u=t\beta+u''$ with $u''$ in a complement $W$. A change of basis keeps the form $i^{l\cdot u}(-1)^{q(u)}$, so
$$i^{l\cdot u}(-1)^{q(u)+\nu\cdot u}=\phi(u'')\,\tau(u'')^t,\qquad \tau(u'')=i^{l_\beta}(-1)^{\nu_\beta+L(u'')},\quad L(u'')=B_q(\beta,u''),$$
with $\phi$ a stabilizer phase on $W$. Put $s_1=a_i+E_iu''$, $s_2=a_j+E_ju''$. Only the coordinates $i,j$ of $y=a+Eu$ depend on $t$, and the sum over $t$ is
$$P_\tau(s_1,s_2)=\omega^{s_1+s_2}+\tau\,\omega^{2-s_1-s_2}=\big((I+\tau X\otimes X)\,|T\rangle^{\otimes2}\big)(s_1,s_2).$$

| $\tau$ | $P_\tau$ on $(00,01,10,11)$ | the two-qubit state |
|---|---|---|
| $-1$ | $(1-i)\cdot(1,0,0,-1)$ | stabilizer $\lvert00\rangle-\lvert11\rangle$ |
| $+1$ | $(1+i)\cdot(1,\sqrt2,\sqrt2,1)$ | $\mathrm{CNOT}\,(H\otimes H)$ maps it to $\propto(\lvert0\rangle+\sqrt2\lvert1\rangle)\otimes\lvert0\rangle$ up to $H$ |
| $+i$ | $i\cdot(0,\sqrt2,\sqrt2,2)$ | $(I+iXX)/\sqrt2$ is a Clifford unitary |
| $-i$ | $(2,\sqrt2,\sqrt2,0)$ | the same |

(Check of the $+1$ row: the matrix $\begin{pmatrix}1&\sqrt2\\\sqrt2&1\end{pmatrix}$ has eigenvectors $(1,\pm1)$ with eigenvalues $1\pm\sqrt2$, so the state is $(1+\sqrt2)|{+}{+}\rangle+(1-\sqrt2)|{-}{-}\rangle$; and $H(|0\rangle+\sqrt2|1\rangle)\propto(1+\sqrt2)|0\rangle+(1-\sqrt2)|1\rangle$.)

## Correction (run 23): the two branches share one function

$\tau$ contains $(-1)^{\nu_\beta}$, and $\nu_\beta$ is a coordinate of the point $(a,\nu)$, not a parameter. For $l_\beta$ even and $L\equiv0$:
$$F(a,\nu)=G(a,\nu'')+\tau_0(-1)^{\nu_\beta}G(a+e_i+e_j,\nu''),$$
with $G$ a $(k,d-1)$-function. So the check branch ($\tau=-1$) and the fusion branch ($\tau=+1$) are the two halves $\nu_\beta=0,1$ of one support. The quotient translation by $\beta$ changes $\nu_\beta$ by $l_\beta\equiv0$ and does not merge the halves. The bound below, $c^*(k-2)+1$, holds inside the hyperplane $\{\nu_\beta=c\}$. In the ambient space it gives $c^*(k-2)+2$, one too many, unless the subspace extends into the other half. **So 3a is not done.** It needs the check half's subspace to lie also in the fusion half's support. The text below is kept as the computation within one half.

## 3a. $L\equiv0$ and $\tau=-1$, within the half $\{\nu_\beta=c\}$

$F(a,\nu)=(1-i)\sum_{u''}[a_i+a_j+(E_i+E_j)u''=0]\,(-1)^{s_1}\,\omega^{|a_R+E_Ru''|}\phi(u'')(-1)^{\nu''\cdot u''}$, with $R$ the other $k-2$ coordinates. $E_R|_W$ is injective: $E_Rw=0$ gives $Ew\in\{0,e_i+e_j\}$, and $Ew=E\beta$ is impossible for $w\in W$. Also $(E_i+E_j)\beta=0$.
- If $(E_i+E_j)|_W=0$: $F=(1-i)(-1)^{a_i}[a_i+a_j=0]\,G(a_R,\nu''+E_i|_W)$, with $G$ a $(k-2)$-function. By Lemma 8 for $G$, the cost is at most $c^*(k-2)+1$.
- Otherwise pick $w_0\in W$ with $(E_i+E_j)w_0=1$ and $W=W_0\oplus\langle w_0\rangle$. The constraint fixes $u''=(a_i+a_j)w_0+w$, $w\in W_0$. The coefficient of $w_0$ enters only as shifts of $a_R$ and $\nu$ and as unit prefactors, so $F$ is a unit times a pull-back of a $(k-2)$-function along a surjective affine map. The cost is at most $c^*(k-2)$.

Either way the cost within the half is at most $c^*(k-2)+1$. By the correction above, this is not yet a bound in $\mathbb F_2^{k+d}$.

## 3b. $L\equiv0$ and $\tau=+1$: reduces to HALF_gen

$F$ is the same sum with $P_{+1}$ in place of the pair, so $F$ is a postselected-Clifford image of $|T\rangle^{\otimes(k-2)}\otimes|R\rangle$, with $|R\rangle=|0\rangle+\sqrt2|1\rangle$. The general form $\sum_u\Psi(a+Eu)\,i^{l\cdot u}(-1)^{q(u)+\nu\cdot u}$ and the quotient reduction hold for any product state $\Psi$: the derivation uses only the Choi state of the Clifford, and the substitution $u\mapsto u+v$. So the needed bound is a statement about images of $T^{\otimes(k-2)}\otimes R$, one factor fewer.

**HALF_gen (conjecture).** Let $\Psi_n\propto(1+\omega)^n|{+}\rangle+(1-\omega)^n|{-}\rangle$, the fusion of $n$ $T$ states ($\Psi_1\sim T$, $\Psi_2\sim R$). Every postselected-Clifford image of $\Psi_{n_1}\otimes\dots\otimes\Psi_{n_m}$ has cost at most $\lfloor m/2\rfloor$.

Fusing $\Psi_n$ with $\Psi_{n'}$ at $\tau=+1$ gives $\Psi_{n+n'}$ (amplitudes in the $\pm$ basis multiply). At $\tau=-1$ it gives $\Psi_{|n-n'|}$, with $\Psi_0$ a stabilizer state. So cases 3a and 3b for HALF_gen stay inside the class, with $m$ dropping by 1 or 2. Counting $\Psi_n$ with weight $n$ only re-states HALF, so the content is the count by factors.

Data (`half_gen.py`, factors $T$ and $R$ only): for $m\le4$, every $(a,b)$ with $a+b=m$ has maximal cost at most $\lfloor m/2\rfloor$, with equality at $(4,0)$, $(2,2)$ and $(0,4)$. Runs for $m=5,6$ and for $\Psi_3,\Psi_4$ factors: see the README log.

## 3c. $\tau=\pm i$ with $L\equiv0$, and $L\not\equiv0$: open

- For $\tau=\pm i$ the pair is a Clifford image of $T\otimes T$, not a fusion, and the count does not drop. Re-expanding gives the original sum, so this is circular. One needs another presentation of $F$ with smaller $d$, or a direct argument.
- For $L\not\equiv0$, splitting $u=(t,u'')$ gives $F(a,\nu)=G(a,\nu'')+\tau_0\,G(a+e_i+e_j,\nu''+\lambda)$, where $G$ is a $(k,d-1)$-function, $\tau_0=i^{l_\beta}(-1)^{\nu_\beta}$ and $\lambda=B_q(\beta,\cdot)$. The branches of $\tau=\pm\tau_0$ mix along $L$. This is the same obstacle as case 4: a sum of two shifted copies of one function.

Status (corrected in run 23): case 3 is open. The halves 3a and 3b are bounded separately within $\{\nu_\beta=c\}$, 3b conditionally on HALF_gen. Combining them across the halves is missing, and 3c and case 4 are open.
