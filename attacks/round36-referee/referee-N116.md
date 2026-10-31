# Referee N116

Batch: S4250, S4251, S4252, S4253, S4254, successors written in round 36. Each verdict was reached before reading that card's History. The referee files opened (N53, N64, N68) are the cards' own proof pointers.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S4250 | Correct | yes | (1), (3) rechecked. (2): $p(r)=\sum_mc_m\binom rm$ gives $p(r)\le\frac rqp(q)$; $q\ge k$ gives $\epsilon_\infty\ge(k-1)!!(2q)^{-k/2}$, so constant $\frac18$. New inequality has the right direction. |
| S4251 | Correct | yes | Squaring $\tau_l=1$ on the cell gives $\lambda_l$ constant on the hull, $\kappa_li^{\lambda_l}=\pm1$ there, and the normalisation is the same function. Item 3 checked for $d\le1$ too. |
| S4252 | Correct | yes | $\epsilon_T(V,t)\le\epsilon_T(V)\le e(B^{\rm cell})$ and $\le\epsilon_T\le s(\rho_T)$ by S2100; monotonicity of $s$ by the $-2$ bordering; pinning, contrapositive and clause 3 all rechecked. |
| S4253 | Correct | yes | In the S2200 setting $N_p$, $F_b$ are genuine cells; items 1-3 are two-point Cramer; identity of item 4 verified cell by cell; $E_c$ is at most one state in each of four cases. |
| S4254 | Correct | yes | Clause 1 by parametrising the support; $\sigma^{-1}$ normalisation gives $\mu_4$ entries; Parseval gives the sealed $\dim U$; $d=0$ gives $\sigma\in\mu_4$. Four test lifts match. |

## 2. Clauses that stand

Not applicable: every card is Correct.

## 3. `uses` corrections

- S4250: none.
- S4251: S0001 is listed for the normal form, but the sealed text assumes that form as a hypothesis, so nothing logical rests on it. Harmless; may stay. The Reed-Muller minimum weight is classical. Nothing missing.
- S4252: S0420 is reached only through S2100(ii), never directly. Harmless. Nothing missing.
- S4253: S0921 is cited for route 16 Lemma 2.1, which is in its Description, not its sealed text. The Description of S4253 proves the fact in a line (four cases below), so the edge may be dropped. Nothing missing.
- S4254: S0373 is listed, but the card's proof does not invoke it: clause 1 is derived directly from the normal form of S0001, and S1680 supplies the Clifford image. May be dropped. Nothing missing.

## 4. Notes

**S4250.**
- (1): pigeonhole on $n+1$ cosets; S1640(b) at $\sigma=1$ gives $D_{k-1}(d)+\binom d{k-1}/k$. At $k=3$ this is $\frac43\binom d2+d+1\sim\frac23d^2$ against $\binom n2/3\sim\frac16n^2$, ratio $\to4$.
- (2): $k=2$ gives $\epsilon_\infty=1/q$; $k=4$ gives $p(r)=\frac{r^2}8-\frac r{12}$, matching the Description. $\binom q{k/2}\ge(q/2)^{k/2}/(k/2)!$ for $q\ge k$, and $k!/(k/2)!=2^{k/2}(k-1)!!$. Then $2q\ge((k-1)!!/\epsilon_\infty)^{2/k}$, and $\epsilon/\epsilon_\infty\to1$ at fixed $k,q$. Codimension equals the number of blocks met: the parity forms have disjoint non-empty supports on $W$.
- Attack: the sealed $k=12$, $q=1$ example no longer applies, since $q\ge k$ fails and the $\frac14q$ clause gives only $\frac14$.
- (3): given the first $k-1$ columns, the last has conditional probability $(d2^{-c}-c_v)/(d-k+1)$ with $0\le c_v\le k-1$; relative error $O(k2^c/d)$ for $k\le d/2$. For $k>d/2$ the $O$ absorbs everything.
- Route 02 Prop 2.2(2) has the reversed inequality and the false "nonnegative coefficients" step. The working proof of (2) is in the card's Description and N53 Sections 2 and 4, and I rechecked it line by line.

**S4251.**
- Item 1: $t(x)=b_l\tau_l(x)\ne0$ on the cell. Item 2: $\tau^2=\kappa^2(-1)^{\lambda}$, so $\lambda$ is constant on the cell, hence on the hull, which lies in $A_l$. $c=\kappa i^\lambda$ is constant there and $c(-1)^{q(x_0)}=1$. The replacement keeps $\tau_l$ as a function and makes $c=1$.
- Item 3: $|C|>\frac34|A_l|$ with $d\ge2$ uses $\mathrm{RM}(2,d)$; $q=x_1x_2$ on $\mathbb F_2^2$ shows $\frac34$ is the exact threshold. For $d\le1$, $C=A_l$.

**S4252.**
- $s(\rho)=\max v_\varpi(d_\rho(N'))$ over nonsingular $\mu_4$ matrices is route 22 Lemma 1.4. Bordering: $N''=\begin{pmatrix}N'&\mathbf 1\\r_1&-1\end{pmatrix}$ has $\mu_4$ entries, reduces to $\begin{pmatrix}N'&\mathbf 1\\0&-2\end{pmatrix}$, and $u\mapsto(u,0)$ injects $\mathrm{coker}N'$. So $s$ is monotone.
- Pinning holds for any presentation $b$, including a dependent tuple. Test: $s_1=(1,1)$, $s_2=(1,-1)$, $s_3=(1,0)$, $t=(1,0)$, $b=(\frac12,\frac12,0)$: $e_{\rm loc}=0$, $e(B,t)=2$, both cells deep, $\sum\delta_T=3\ge2$.
- Clause 3: $e(B,t)>e_{\rm loc}\ge0$ gives a piece attaining the depth; $A_l\ne\emptyset$ gives a realised cell.

**S4253.**
- Only $s^{\rm br}_p,s_p$ meet $N_p$, and only these with $s^{\rm br}_b$ meet $F_b$: each $s^{\rm br}_q$ lives on $F_q\sqcup B_q$ with $F_q\subseteq B_{p(q)}$, and blocks are disjoint. Item 2: two points with $\tau_p$ distinct give $y_p=(t(x_1)-t(x_2))/(\tau_p(x_1)-\tau_p(x_2))$, denominator of valuation at most $2$; then $u=t(x_1)-y_p\tau_p(x_1)$.
- Item 4: on $N_q$ the sum is $\beta_q+(t-\beta_q)$; on $F_c$ it is $\beta_q+(g_c-\beta_q)+(t-g_c)$. Residuals vanish on $V_{\rm cc}$ because $\beta_q=n_q$. Off the blocks both sides vanish since $t\in V$.
- $E_c$: $(a,\beta_c)$ with $a=g_c-\beta_{p(c)}$: $(0,0)$ gives $0$; $(\pm1,0)$ gives $\pm\mathbf 1_{F_c}$; $(0,1)$ gives $\mathbf 1_{B_c}$; $(\pm1,1)$ gives a sign state on $S_c$.
- Worked: $n=3$, root $B_r=\mathbb F_2^2\times0$, child $F_c=\{x_1=1\}$, $B_c=F_c+e_3$, $t=1,0,1$ on $N_r,F_c,B_c$: identity holds with no residual.
- Item 1 sits under "fix a child $b$", so read literally it omits childless blocks; the proof does not need $b$. Not a slip against the sealed text.

**S4254.**
- Clause 1: with $f(a,w)=\tilde s(x_0+\tilde\alpha(a)+w,a)=\lambda i^{\ell}(-1)^Q$, one gets $f(a,w)/f(a_0,w)=\mu_a(-1)^{\beta(a)(w)}$ with $\beta(a)=\ell_1(a-a_0)\,\ell_2+B(a-a_0,\cdot)$ and $\mu_a=f(a,0)/f(a_0,0)$, a restriction of a stabilizer function. So $\beta(a_0)=0$, $\mu_{a_0}=1$.
- Clause 2: $W\tilde s$ is a scalar times a $\mu_4$ state; matching $\sigma r$ at $z=0$ forces $\mu_4$ entries. $|\mathrm{supp}\,s'|=|U|2^{\dim W}$ by parallel slices, Parseval gives the formula, and $\sigma\in\mathbb Z[i]\setminus0$ gives $h\ge0$.
- Tests of $\dim U$: $(-1)^{xy}$ ($1+2-0-2=1$); $(-1)^{xy_1}\mathbf 1_{y_2=0}$, $k=2$ ($2+2-0-2=2$, and $U=\mathbb F_2^2$); $r\otimes(1,1)$, $\varphi=(1,i)$ ($k=1$, support excess $1$, $h=1$, so $\dim U=1$); graph $\delta_{y,x}$ ($1+1-1-0=1$, $Q=Z$).
- $\dim\mathrm{supp}\,\tilde s-\dim W$ is not $d$ in general ($(-1)^{xy}$ has $2$ against $d=1$). Route 31 Section 1.2 equates them; the sealed text does not, so this does not touch the card.

## 5. Flags outside the batch

- S2100's sealed text never defines $s(\rho)$; the definition is only in route 22 Lemma 1.4. S4252 inherits the symbol.
- Route 22 Lemma 1.4's monotonicity proof is garbled: bordering with a $1$ and $0$s leaves $\mu_4$ matrices. The valid bordering is in the Description of S4252.
- S2120 writes $R=\mathbb Z[i]$; S0100 and route 23 use the localisation $\mathbb Z[i]_{(\varpi)}$. Harmless for S4252, but inconsistent.
- Route 31 Section 1.2 calls $\dim\mathrm{supp}\,\tilde s-\dim W$ the vertical fibre dimension $d$; that holds only under the cylinder hypothesis of S3728. Users citing "$\dim U=k+d-h$" without it should be read.
- $\Phi_\varphi$ is not defined in S4254 or S1680's Statement, only implied by $W$; the definition is route 26 Section 0.
