<a id="01-referee"></a>
### 01 Referee of S42225

Independent referee, 2026-12-02. Card `ledger/cards/S42225-rank-two-stabilizer-renyi-calibration-degree-3.401.md`, proof `README.md#01-rank-two`. Every check below was redone by hand; no code was run.

#### Clause 1 (normal form)

Verdict: **correct**; the proof needs two small wording fixes (F1, F2 below).

- $\chi(f)=1$: $f$ is Clifford equivalent to $|0^n\rangle$, which is (A) with $r=0$ (or $c=0$).
- $\chi(f)=2$, $f=\alpha\phi_1+\beta\phi_2$. Take a Clifford $U$ with $U\phi_1=|0^n\rangle$. Then $U\phi_2=\omega2^{-r/2}\sum_{y\in\mathbb F_2^r}i^{Q(y)}|a+Ly\rangle$ with $L$ injective and $Q$ a $\mathbb Z_4$-valued quadratic form $Q(y)=\sum_jd_jy_j+2q(y)$, where the $y_j\in\{0,1\}$ are read as integers (Dehaene-De Moor).
- If $a\notin\operatorname{im}L$, the columns of $L$ together with $a$ are independent, so some $A\in\mathrm{GL}(n,\mathbb F_2)$ (a CNOT circuit, which fixes $|0^n\rangle$) sends $L$ to the inclusion of the first $r$ coordinates and $a$ to $e_{r+1}$. The diagonal Clifford $\prod_jS^{-d_j}\cdot(\text{Z, CZ for }q)$ on the first $r$ qubits multiplies $|x\rangle$ by $i^{-Q(x_{1..r})}$. That depends only on the first $r$ bits, so it removes the phase from every term of $U\phi_2$ at once and fixes $|0^n\rangle$. Result: (B), with the relative phase absorbed into $\beta$.
- If $a=Ly_0\in\operatorname{im}L$, the support is $\operatorname{im}L$, and the substitution $y\mapsto y+y_0$ gives $|L y\rangle$ with phase $i^{Q(y\oplus y_0)}$. Because $y_j\oplus y_{0,j}=y_j+y_{0,j}-2y_jy_{0,j}$, this is again a $\mathbb Z_4$-quadratic form plus a constant, and the constant goes into $\omega$. The rest is as above and gives $|0^r\rangle+c|+^r\rangle$. If $|c|>1$, $H^{\otimes r}$ maps the state to $c(|0^r\rangle+c^{-1}|+^r\rangle)$. That Hadamard is a Clifford; it need not fix $|0^n\rangle$ because it is the last step.
- Invariance: a Clifford conjugation permutes $\{P_{a,b}\}$ up to sign, so $|\langle f|P|f\rangle|^4$ is permuted. Global phases drop out. Multiplicativity ([[S41400]](1)) together with $\Psi_2(|0\rangle)=\frac12(1+1+0+0)=1$ gives invariance under appending $|0\rangle$ qubits.

F1. The README says that "a CNOT circuit sends ... $a$ to $0$ (if $a\in\operatorname{im}L$)". A linear map cannot send $a\ne0$ to $0$. What actually happens is that $a$ is absorbed by translating the parameter $y$, as in the fourth bullet, and that translation changes the phase only by another $\mathbb Z_4$-quadratic form and a constant.

F2. The README's "$i^{\ell(y)}$, $\ell$ linear" should say that $\ell(y)=\sum_jd_jy_j$ is evaluated in $\mathbb Z_4$, not in $\mathbb F_2$. The class of phases must be the full $\mathbb Z_4$-quadratic class for F1 to work. It is, and it is exactly the class that $S$, $Z$ and $CZ$ produce.

#### Clause 2 (closed form)

Verdict: **correct**.

- Matrix elements. Per qubit, $\langle0|X^{a}Z^{b}|+\rangle=\langle a|Z^b|+\rangle=2^{-1/2}(-1)^{ab}$. Hence $\langle0^r|P_{a,b}|+^r\rangle=i^{w}(-1)^{w}2^{-r/2}=2^{-r/2}(-i)^w$ with $w=a\cdot b$. Check at $r=1$: $Y=iXZ$ and $\langle0|Y|+\rangle=-i/\sqrt2$. Also $\langle0^r|P|0^r\rangle=[a=0]$ and $\langle+^r|P|+^r\rangle=[b=0]$. Since $P$ is Hermitian, $\langle f|P|f\rangle=[a=0]+\rho[b=0]+2^{1-r/2}\mathrm{Re}(c(-i)^w)$, and $\mathrm{Re}(c(-i)^w)=x,y,-x,-y$ for $w\equiv0,1,2,3\pmod4$. The norm is $N=1+\rho+u$.
- Groups. $(0,0)$ gives $N$. The pairs $a=0\ne b$ give $1+u$, and there are $2^r-1$ of them. The pairs $b=0\ne a$ give $\rho+u$, again $2^r-1$ of them. The pairs with $a,b\ne0$ give $(2^{1-r/2})^4x^4$ or $(2^{1-r/2})^4y^4$ according to the parity of $w$.
- Counts. The number of pairs with $w$ even is $\sum_{w\text{ even}}\binom rw3^{r-w}=\frac{4^r+2^r}2$. Removing $a=0$ and $b=0$ (where $w=0$) and adding back $(0,0)$ gives $E_r$. Odd $w$ forces $a,b\ne0$, so $O_r=\frac{4^r-2^r}2$. Equivalently, $E_r=\frac{(2^r-1)(2^r-2)}2$.
- $r=1$: $E_1=0$, $O_1=1$. At $c=1$, where $f\propto|0\rangle+|+\rangle$ is an $H$-type magic state, the formula gives $\frac12[1+2(1+\sqrt2)^4/(2+\sqrt2)^4]=\frac12(1+\frac24)=\frac34$, the known value.
- $r=2$: $E_2=3$, $O_2=6$, confirmed by listing the 9 pairs with $a,b\ne0$ (two with $w=0$, one with $w=2$, six with $w=1$). At $c=-1$ the formula gives $\frac14[1+0+3]=1$. That is right, because $(|00\rangle-|01\rangle-|10\rangle-|11\rangle)/2$ is a stabilizer state. At $c=i$ it gives $\frac1{64}(16+3\cdot2+6)=\frac7{16}=0.4375$, the README's numerical minimum for $r=2$.
- $c=-1$, general $r$. Then $1+u=\rho+u=1-2^{1-r/2}$ and $N=2(1-2^{-r/2})$. The third term is $2^{-3r}E_r/(1-2^{-r/2})^4=\frac{(1-2^{-r})(1-2^{1-r})}{2^{r+1}(1-2^{-r/2})^4}$. Term by term this is the formula of [[S41480]](2). At $r=6$: $(3/4)^4\cdot126+1953$ over $256$ gives $12159/256$. Dividing by $(7/4)^4=2401/256$ and forming $\frac1{64}(1+\frac{12159}{2401})$ gives $\frac{14560}{153664}=\frac{65}{686}$.

#### Clause 3 (tails)

Verdict: **correct**; one notational fix (F3).

- (B), on $n=r+1$ qubits. Take $P_0\in\{I,Z\}$ on the last qubit. Cross terms vanish, so $\langle f|P_0\otimes P'|f\rangle=|\alpha|^2[a=0]\pm|\beta|^2[b=0]$. When exactly one of $a,b$ is $0$, the value is $|\alpha|^2$ or $|\beta|^2$. Each case has $2(2^r-1)$ Paulis. Hence $\Psi_2\ge2^{-r-1}\cdot2(2^r-1)(|\alpha|^8+|\beta|^8)\ge(1-2^{-r})/8$, using $p^4+q^4\ge(p+q)^4/8$ with $p+q=1$. F3: the README writes $\alpha^8+\beta^8$, which should read $|\alpha|^8+|\beta|^8$.
- (A). Keep only the two middle groups and apply the same power-mean inequality, which holds for real $p,q$ of either sign. This gives $\Psi_2\ge\frac{1-2^{-r}}8\big(\frac{N+u}N\big)^4$. Next, $|x|\le|c|\le\frac{1+\rho}2$, so $|u|\le2^{-r/2}(1+\rho)$, $N\ge(1+\rho)(1-2^{-r/2})>0$ and $u/N\ge-t_r$ with $t_r=\frac{2^{-r/2}}{1-2^{-r/2}}$. Raising $1+u/N\ge1-t_r$ to the fourth power needs $1-t_r\ge0$, that is $r\ge2$, so the card's $r\ge3$ is safe. The hypothesis $|c|\le1$ is not used.
- At $r=9$: $2^{-4.5}=0.04419417$, $t_9=0.04623761$, $(1-t_9)^4=0.82748623$ and $(1-2^{-9})/8=0.12475586$. The product is $0.1032338\ge0.1032$. Both factors increase with $r$, so the bound holds for all $r\ge9$.

#### Clause 4 (calibration)

Verdict: **correct**.

- Specialising Clause 2 to $r=6$, $\rho=1$: $u=x/4$, $N=2+x/4$, $2(2^6-1)=126$, $2^{4-12}=2^{-8}$, $E_6=1953$, $O_6=2016$, $y^4=(1-x^2)^2$. This is exactly the README's $\varphi(x)$. Only $y^4$ enters, so the sign of $y$ in $c^*$ does not matter.
- Hand evaluation at $x^*=-0.9767361$, carried to about $10^{-11}$:
  - $x^2=0.95401340904$, $1-x^2=0.04598659096$, $(1-x^2)^2=0.00211476655$, $x^4=0.91014158464$;
  - $1953x^4+2016(1-x^2)^2=1777.50651479+4.26336937=1781.76988417$, which divided by $256$ is $6.96003861$;
  - $1+x/4=0.755815975$, so $(1+x/4)^4=0.32633546043$ and $126(1+x/4)^4=41.11826801$;
  - $2+x/4=1.755815975$, so $(2+x/4)^4=9.50420913705$;
  - the ratio is $48.07830662/9.50420914=5.05863307$, so $\varphi(x^*)=6.05863307/64=0.0946661417$.
  
  This agrees with the README and gives $\Psi_2(g^*)<0.0946662<65/686=0.0947522$.
- $D$: $\ln0.0946662=\ln0.1+\ln(1-0.053338)=-2.302585093-0.054813166=-2.357398259$. Dividing by $\ln2$ gives $D=3.4010068>3.40100$, with margin $6.8\cdot10^{-6}$.
- Tensor powers. $\chi(g^{*\otimes k})\le2^k$, and by multiplicativity $\Psi_2(g^{*\otimes k})<0.0946662^k=2^{-kD}\le\chi^{-D}$. If $\Psi_2(f)\ge A^{-1}\chi(f)^{-C}$ for all $f$, then for $C\ge0$ we get $A^{-1}2^{-kC}\le A^{-1}\chi^{-C}\le2^{-kD}$ for every $k$, so $C\ge D$. For $C<0$ the right side stays at least $A^{-1}$ while $\Psi_2\to0$, which is impossible. So $C\ge3.40100$.

#### Overall verdict

**Correct with minor fixes.** Every clause of the Statement holds as written. The fixes concern the proof text in `README.md#01-rank-two`, not the card:

- F1: replace "a CNOT circuit sends $a$ to $0$ (if $a\in\operatorname{im}L$)" by absorbing $a$ through the translation $y\mapsto y+y_0$, which changes the phase only by another $\mathbb Z_4$-quadratic form and a constant;
- F2: state that the phase $i^{\ell(y)}$ is $i^{Q(y)}$ with $Q$ $\mathbb Z_4$-valued ($\ell(y)=\sum d_jy_j$ evaluated in $\mathbb Z_4$);
- F3: in the (B) tail, write $|\alpha|^8+|\beta|^8$ for $\alpha^8+\beta^8$.

Optional: note that the (A) tail does not use $|c|\le1$ and that $r\ge3$ is what makes $1-t_r>0$.
