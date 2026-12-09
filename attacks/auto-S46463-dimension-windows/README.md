# S46463 (FF) for lists with a window of support dimensions in each basis

## 01 Claim

- Card: S46463 (Conj FF), the Friedrichs floor between the container $U_r$ and spans of $k$ stabilizer states.
- Date: 2026-12-09, agent E, run 146. Ids reserved: S47620-S47659 (main ends at S47581, and no other pull request is open).
- Method: count the container points that a list can reach.
  - The amplitudes of a vector of the span live on the union of the supports, which are flats.
  - A flat of dimension $\ell$ meets the Hamming ball of radius $r$ in at most $\binom{\ell}{\le r}$ points, by projecting onto an information set.
  - So in each basis, S47581's factor $|K_r|$ can be replaced by $2k\binom{L}{\le r}$, where $L$ is the largest support dimension in that basis.
  - With the peak bound S47580 this gives FF for lists whose support dimensions lie in a window $[m_\sigma,L_\sigma]$ in each basis with $L_\sigma h(r/L_\sigma)<m_\sigma$. For equal dimensions that means every $\ell_\sigma>2r$, i.e. $\ell_\sigma>n/15$ at $r=n/30$, in place of $h(1/30)n=0.211n$.
- Why: the Attempts on S46463 leave open the states with some support dimension between about $0.1n$ and $0.21n$. Fixed-type product lists ($a_X,a_Y,a_Z$ qubits in each eigenbasis, positions free) are a natural family in that range.
- Goal link (exploratory): FF gives mixed LOWCAP (S46465) through S46464.

## Log

- Run 146: claimed. The $k^{1.415}$ check asked by the supervisor came first: the bound is already S43191 part 3 (refereed), so nothing was carded for it.
- Run 146: proved S47620 (`README.md#02-proof-dimension-windows`). In place of S47581's $|K_r|$, the bound counts only the container points on the supports, $2\sum_jV(\ell_\sigma(s_j),r)$, so equal support dimensions above $n/15$ suffice at $r=n/30$. It contains S47581. A fresh referee is checking it.
- Referee (`referees.md#03-referee-s47620`): Correct with minor fixes, Statement untouched. The fixes ($h(1/30)=0.21084\ldots$; S47581 moved into `uses`; Step 2 spelled out) are applied, and S47620 is refereed. The attempts file lists what stays open.
- The first commit on this branch has a stale message from run 144; it contains only this README.

# 02-proof-dimension-windows

### Proof of S47620: container mass counted on the supports (run 146)

**Notation.**
- $K_r,H^\sigma_r,U_r,\epsilon_0$ are as in [[S46460]] ($0\le r<n/6$). $K_r=B_r\cup(\mathbf 1+B_r)$, where $B_r$ is the set of strings of weight at most $r$, and $\epsilon_0=|K_r|2^{-n/2}$. $\mu$ is as in [[S46461]], and $\Lambda$ as in [[S36660]].
- $V(\ell,r)=\sum_{i=0}^{\min(r,\ell)}\binom\ell i$, the size of a Hamming ball of radius $r$ in $\mathbb F_2^\ell$.
- For a stabilizer state $s$ and $\sigma\in\{X,Y,Z\}$, $\ell_\sigma(s)$ is the dimension of its support in the $\sigma$-eigenbasis. That support is an affine flat $A_\sigma(s)\subseteq\mathbb F_2^n$.
- Let $s_1,\dots,s_k$ be stabilizer states, $V=\mathrm{span}\{s_j\}$, $m_\sigma=\min_j\ell_\sigma(s_j)$. Put
$$\rho_\sigma=\min\Big\{|K_r|,\ 2\sum_{j=1}^kV(\ell_\sigma(s_j),r)\Big\},\qquad\theta_W=\frac{\sum_\sigma\rho_\sigma\,2^{\Lambda(k)+6-m_\sigma}}{1-2\epsilon_0}.$$

**Lemma (flats meet balls in few points).** Let $A\subseteq\mathbb F_2^n$ be an affine flat of dimension $\ell$. Then $|A\cap B_r|\le V(\ell,r)$ and $|A\cap K_r|\le2V(\ell,r)$.

*Proof.*
- Write $A=x_0+W$. Put a basis of $W$ in reduced row echelon form, and let $I$ be its set of pivot columns, $|I|=\ell$. The projection $\pi_I:W\to\mathbb F_2^I$ is a bijection.
- Hence $a\mapsto\pi_I(a)=\pi_I(x_0)+\pi_I(a-x_0)$ is a bijection $A\to\mathbb F_2^I$.
- Since $\mathrm{wt}(a)\ge\mathrm{wt}(\pi_I(a))$, it maps $A\cap B_r$ injectively into the ball of radius $r$ in $\mathbb F_2^I$. So $|A\cap B_r|\le V(\ell,r)$.
- Next, $a\in\mathbf 1+B_r$ if and only if $\mathbf 1+a\in B_r$, and $\mathbf 1+A$ is a flat of dimension $\ell$. So $|A\cap(\mathbf 1+B_r)|=|(\mathbf 1+A)\cap B_r|\le V(\ell,r)$.
- Adding the two bounds gives $|A\cap K_r|\le2V(\ell,r)$. $\square$

**Theorem.** Assume $\epsilon_0<\frac12$. Every $a\in V$ has $\|P_{U_r}a\|^2\le\theta_W\|a\|^2$. If $\theta_W<1$, then $U_r\cap V=0$ and $\mu(U_r,V)\ge1-\theta_W$.

*Proof.*

**Step 1 (one basis).** Fix $\sigma$ and $a=\sum_j\alpha_js_j\in V$, and let $g(x)=\langle x|_\sigma a\rangle$, so that $\|g\|^2=\|a\|^2$.
- As in Step 1 of the proof of [[S47581]] (with $C_\sigma$ the product of single-qubit Cliffords taking the $\sigma$-basis to the computational basis), $g=\sum_j\alpha_jg_j$. Here $g_j(x)=\langle x|_\sigma s_j\rangle$ is a stabilizer function on the flat $A_\sigma(s_j)$, of dimension $\ell_\sigma(s_j)\ge m_\sigma$.
- By [[S47580]] with $N=k$ and $d=m_\sigma$, $|g(x)|^2<2^{\Lambda(k)+6-m_\sigma}\|a\|^2$ for every $x$.
- $g$ vanishes outside $S=\bigcup_jA_\sigma(s_j)$. So
$$\|P_{H^\sigma_r}a\|^2=\sum_{x\in K_r\cap S}|g(x)|^2\le|K_r\cap S|\cdot2^{\Lambda(k)+6-m_\sigma}\|a\|^2 .$$
- Finally, $|K_r\cap S|\le|K_r|$, and also $|K_r\cap S|\le\sum_j|K_r\cap A_\sigma(s_j)|\le2\sum_jV(\ell_\sigma(s_j),r)$ by the Lemma. So $|K_r\cap S|\le\rho_\sigma$.

**Step 2 (three bases).** This is Step 2 of the proof of [[S47581]], which uses only $|\langle x|_\sigma|y\rangle_\tau|=2^{-n/2}$ for $\sigma\ne\tau$ and $\epsilon_0<\frac12$:
$$\|P_{U_r}a\|^2\le\frac1{1-2\epsilon_0}\sum_\sigma\|P_{H^\sigma_r}a\|^2\le\theta_W\|a\|^2 .$$
- For completeness: write $u=P_{U_r}a=\sum_\sigma u_\sigma$ with $u_\sigma\in H^\sigma_r$. Then $|\langle u_\sigma|u_\tau\rangle|\le2^{-n/2}\|u_\sigma\|_1\|u_\tau\|_1\le\epsilon_0\|u_\sigma\|\|u_\tau\|$.
- Hence $\|u\|^2\ge(1-2\epsilon_0)\sum\|u_\sigma\|^2$, using $2\sum_{\sigma<\tau}xy\le2\sum x^2$.
- So $\|u\|^2=\langle u|a\rangle=\sum_\sigma\langle u_\sigma|P_{H^\sigma_r}a\rangle\le(\sum\|u_\sigma\|^2)^{1/2}(\sum\|P_{H^\sigma_r}a\|^2)^{1/2}$.
- By the previous bullet, $\sum\|u_\sigma\|^2\le\|u\|^2/(1-2\epsilon_0)$. Dividing by $\|u\|$ and squaring gives the display.

**Step 3 (floor).** If $\theta_W<1$ and $a\in U_r\cap V$, then $\|a\|^2=\|P_{U_r}a\|^2\le\theta_W\|a\|^2$, so $a=0$. So $V\ominus(U_r\cap V)=V$ and $\|P_{U_r^\perp}a\|^2\ge(1-\theta_W)\|a\|^2$ on $V$, which is $\mu(U_r,V)\ge1-\theta_W$ ([[S46461]]). $\square$

**Remark.** $\rho_\sigma\le|K_r|$ gives $\theta_W\le\theta_I$ of [[S47581]] whenever $m_\sigma\ge m$ for all $\sigma$. So S47620 contains S47581.

**Size.** Let $r\le n/30$ and $k\le n^{2-\epsilon}$, so $\Lambda(k)=o(n)$ (as in [[S47581]]). For $\ell\ge2r$, $V(\ell,r)\le2^{\ell h(r/\ell)}$, with $h$ the binary entropy.
1. *Equal dimensions.* If $\ell_\sigma(s_j)=\ell_\sigma$ for all $j$ and $\ell_\sigma\ge\beta n$ with $\beta>\frac1{15}$, then $r/\ell_\sigma\le\frac1{30\beta}<\frac12$. So
$$\log_2\big(\rho_\sigma2^{-m_\sigma}\big)\le1+\log_2k-\ell_\sigma\big(1-h(\tfrac1{30\beta})\big)\le-\beta\big(1-h(\tfrac1{30\beta})\big)n+O(\log n).$$
   Hence $\theta_W=2^{-\Omega(n)}$, against $\beta>h(1/30)=0.21084\ldots$ needed in [[S47581]].
2. *Windows.* More generally, $\theta_W=2^{-\Omega(n)}$ holds if, for each $\sigma$, either $m_\sigma\ge\beta n$ with $\beta>h(1/30)$, or $L_\sigma=\max_j\ell_\sigma(s_j)\ge2r$ and $L_\sigma h(r/L_\sigma)\le m_\sigma-\gamma n$ for a fixed $\gamma>0$. (Since $V(\ell,r)$ increases with $\ell$, $\rho_\sigma\le2kV(L_\sigma,r)$.)
3. *Example: fixed-type products.* A product of single-qubit stabilizer states with $a_\sigma$ qubits in the $\sigma$-eigenbasis has $\ell_\sigma=n-a_\sigma$; for instance $|0\rangle$ has $Z$-support $\{0\}$ and full $X$- and $Y$-support. A list of $k\le n^{2-\epsilon}$ such products of one type $(a_X,a_Y,a_Z)$, with arbitrary placement and eigenstates, has equal dimensions. It is covered by item 1 as soon as $a_\sigma\le(\frac{14}{15}-c)n$ for every $\sigma$ and some $c>0$.

NORM-BASED.
