## Proof of S47660: multi-scale container mass (run 147)

**Notation.**
- $K_r,H^\sigma_r,U_r,\epsilon_0$ are as in [[S46460]] ($0\le r<n/6$), so $K_r=B_r\cup(\mathbf 1+B_r)$ with $B_r$ the strings of weight at most $r$. $\mu$ is as in [[S46461]], $\Lambda$ as in [[S36660]], and $V(\ell,r)=\sum_{i\le\min(r,\ell)}\binom\ell i$.
- For a stabilizer state $s$, $A_\sigma(s)\subseteq\mathbb F_2^n$ is its support in the $\sigma$-eigenbasis, a flat of dimension $\ell_\sigma(s)$.
- Let $s_1,\dots,s_k$ be stabilizer states and $V=\mathrm{span}\{s_j\}$. For each $\sigma$ fix a partition of $\{1,\dots,k\}$ into nonempty groups $G^\sigma_1,\dots,G^\sigma_{p_\sigma}$. Write $G_{<i}=\bigcup_{i'<i}G_{i'}$ and $G_{\ge i}=\bigcup_{i'\ge i}G_{i'}$, dropping $\sigma$. Put
  - $S_J=\bigcup_{j\in J}A_\sigma(s_j)$ and $m_{\ge i}=\min_{j\in G_{\ge i}}\ell_\sigma(s_j)$;
  - $\tau_i=|S_{G_{<i}}|\,2^{\Lambda(k)+6-m_{\ge i}}$, so $\tau_1=0$;
  - $\rho_i=\min\{|K_r|,\,2\sum_{j\in G_i}V(\ell_\sigma(s_j),r)\}$.
- With these,
$$\theta_M=\frac1{1-2\epsilon_0}\sum_\sigma\sum_{i=1}^{p_\sigma}\frac{\rho^\sigma_i\,2^{\Lambda(k)+6-m^\sigma_{\ge i}}}{1-\tau^\sigma_i}.$$

**Lemma (flats meet $K_r$ in few points).** A flat $A$ of dimension $\ell$ has $|A\cap K_r|\le2V(\ell,r)$.

*Proof.*
- Write $A=x_0+W$, and let $I$ be the pivot columns of a reduced echelon basis of $W$, so $|I|=\ell$. Then $a\mapsto a_I$ is a bijection $A\to\mathbb F_2^I$, and $\mathrm{wt}(a)\ge\mathrm{wt}(a_I)$. So $|A\cap B_r|\le V(\ell,r)$.
- Also $|A\cap(\mathbf 1+B_r)|=|(\mathbf 1+A)\cap B_r|\le V(\ell,r)$. $\square$

**Theorem.** Assume $\epsilon_0<\frac12$ and $\tau^\sigma_i<1$ for all $\sigma,i$. Then every $a\in V$ has $\|P_{U_r}a\|^2\le\theta_M\|a\|^2$. If $\theta_M<1$, then $U_r\cap V=0$ and $\mu(U_r,V)\ge1-\theta_M$.

*Proof.* Fix $\sigma$ and $a=\sum_j\alpha_js_j$, and let $g(x)=\langle x|_\sigma a\rangle$, so $\|g\|=\|a\|$.
- As in Step 1 of the proof of [[S47581]], $g=\sum_j\alpha_jg_j$, where $g_j(x)=\langle x|_\sigma s_j\rangle$ is a stabilizer function on the flat $A_\sigma(s_j)$.
- Put $g_{\ge i}=\sum_{j\in G_{\ge i}}\alpha_jg_j$.

**Step 1 (peaks of the tails).** $g_{\ge i}$ is a combination of $|G_{\ge i}|\le k$ stabilizer functions on flats of dimension at least $m_{\ge i}$. Pad it to exactly $k$ terms by repeating one of them with coefficient $0$. Then [[S47580]] (with $N=k$, $d=m_{\ge i}$) gives
$$|g_{\ge i}(x)|^2\le2^{\Lambda(k)+6-m_{\ge i}}\|g_{\ge i}\|^2\quad\text{for every }x .$$

**Step 2 (tails are not larger than $g$).** The functions $g_j$ with $j\in G_{<i}$ vanish off $S_{G_{<i}}$. So $g=g_{\ge i}$ off $S_{G_{<i}}$, and by Step 1
$$\|g_{\ge i}\|^2=\sum_{x\in S_{G_{<i}}}|g_{\ge i}(x)|^2+\sum_{x\notin S_{G_{<i}}}|g(x)|^2\le\tau_i\|g_{\ge i}\|^2+\|g\|^2 .$$
Hence $\|g_{\ge i}\|^2\le\|g\|^2/(1-\tau_i)$.

**Step 3 (charge each point to its group).** $g$ vanishes off $S=S_{G_{\ge1}}$, and $S$ is the disjoint union of the sets $D_i=S_{G_i}\setminus S_{G_{<i}}$. On $D_i$ we have $g=g_{\ge i}$, as in Step 2. By the Lemma, $|K_r\cap D_i|\le|K_r\cap S_{G_i}|\le\rho_i$. So
$$\|P_{H^\sigma_r}a\|^2=\sum_i\sum_{x\in K_r\cap D_i}|g_{\ge i}(x)|^2\le\sum_i\rho_i\,2^{\Lambda(k)+6-m_{\ge i}}\frac{\|a\|^2}{1-\tau_i}.$$

**Step 4 (three bases, floor).** This is Steps 2 and 3 of the proof of [[S47581]]. Mutual unbiasedness gives $\|P_{U_r}a\|^2\le\frac1{1-2\epsilon_0}\sum_\sigma\|P_{H^\sigma_r}a\|^2\le\theta_M\|a\|^2$. If $\theta_M<1$, then $U_r\cap V=0$ and $\|P_{U_r^\perp}a\|^2\ge(1-\theta_M)\|a\|^2$ on $V$, which is $\mu(U_r,V)\ge1-\theta_M$ by [[S46461]]. $\square$

**Remark.** With one group per basis ($p_\sigma=1$), $\tau=0$ and $\rho\le|K_r|$, so $\theta_M$ is at most $\theta_I$ of [[S47581]].

**Size (two scales).** Let $r\le n/30$, $k\le n^{2-\epsilon}$ (so $\Lambda(k)=o(n)$, as in [[S47581]]) and $\gamma>0$ fixed. Recall $V(\ell,r)\le V(L,r)\le2^{Lh(r/L)}$ for $\ell\le L$ and $L\ge2r$. In each basis $\sigma$ take one of the following.
1. One group, with $m_\sigma\ge(h(1/30)+\gamma)n$. The term is at most $|K_r|2^{\Lambda+6-m_\sigma}\le2^{-\gamma n+o(n)}$, since $|K_r|\le2^{h(1/30)n+1}$.
2. Two groups:
   - $G_1$ with dimensions in $[m_1,L_1]$, where $L_1\ge2r$ and $L_1h(r/L_1)\le m_1-\gamma n$;
   - $G_2$ with dimensions at least $m_2$, where $m_2\ge L_1+\gamma n$ and $m_2\ge(h(1/30)+\gamma)n$.

   Then $m_{\ge1}=m_1$ and $m_{\ge2}=m_2$. Moreover:
   - $\tau_2\le k2^{L_1}2^{\Lambda+6-m_2}\le2^{-\gamma n+o(n)}$;
   - the $G_1$ term is at most $2k2^{L_1h(r/L_1)}2^{\Lambda+6-m_1}\le2^{-\gamma n+o(n)}$;
   - the $G_2$ term is at most $|K_r|2^{\Lambda+6-m_2}/(1-\tau_2)\le2^{-\gamma n+o(n)}$.

Then $\theta_M=2^{-\gamma n+o(n)}$ and the floor is $1-2^{-\Omega(n)}$.

**Example.** Products of single-qubit stabilizer states with $a_\sigma$ qubits in the $\sigma$-eigenbasis have $\ell_\sigma=n-a_\sigma$. Take any $k\le n^{2-\epsilon}$ products, each of type $A=(a_Z,a_X,a_Y)=(0.9n,0.05n,0.05n)$ or of type $B=(n/3,n/3,n/3)$, with any placement and eigenstates.
- In $Z$ the dimensions are $0.1n$ (type $A$) and $\frac23n$ (type $B$). Item 2 applies with $L_1=m_1=0.1n$: here $L_1h(1/3)=0.0918\ldots n\le m_1-0.008n$, and $m_2=\frac23n$.
- In $X$ and $Y$ every dimension is at least $\frac23n$, so item 1 applies.
- Neither [[S47581]] nor a single-window count covers this list. In $Z$ the least dimension $0.1n$ is below $h(1/30)n$, and the count over the largest dimension $\frac23n$ gives $\frac23h(\frac1{20})n=0.19n>0.1n$.

NORM-BASED.
