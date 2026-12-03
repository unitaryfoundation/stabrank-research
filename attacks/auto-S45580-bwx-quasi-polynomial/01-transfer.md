# 01 Transfer: any extent bound on Barnes–Wall vectors, even one growing with $n$, bounds rank-extent

**Notation.**
- $L_n$ is the lattice of S45101. Every nonzero $b\in L_n$ has $\|b\|\ge1$ (S45101(1)). Every unit stabilizer state has a unimodular multiple in $L_n$ (S45101(3)).
- $\xi$ is the stabilizer extent (S2301). $\xi^{1/2}$ is a norm, $\xi(cv)=|c|^2\xi(v)$, and $\xi(s)=1$ for a unit stabilizer state $s$.
- $\mathcal S_{\rm opt}(k)$ is as in S42120 and S39565. $\mathcal S_{\rm opt}(k,m)$ is the same supremum over $m$-qubit vectors only.
- $m(k)=\lfloor2(k-1)\log_2(2k)\rfloor$ for $k\ge2$. S41162(3a): $\mathcal S_{\rm opt}(k)\le2k\,\mathcal S_{\rm opt}(k,m(k))$.

**Lemma (transfer).** Let $\Phi:\{1,2,\dots\}\times[1,\infty)\to[1,\infty)$ be nondecreasing in its second argument, with
$$\xi(b)\le\Phi(n,\|b\|^2)\quad\text{for every }n\ge1\text{ and every nonzero }b\in L_n .$$
Then $\mathcal S_{\rm opt}(k,n)\le2\,\Phi(n,9k/2)$ for all $k,n\ge1$, and $\mathcal S_{\rm opt}(k)\le4k\,\Phi(m(k),9k/2)$ for all $k\ge2$.

*Proof.* NORM-BASED. This is the proof of S45103 (`attacks/auto-S39565-barnes-wall-reduction/README.md#03-polynomial`) at one fixed $n$, with $\Phi$ in place of $A\|b\|^{2C}$.
- **Setting.** Let $v\ne0$ on $n$ qubits have $\chi(v)\le k$. Then $v$ lies in the span $W$ of a linearly independent list $s_1,\dots,s_{k'}$ of unit stabilizer states, $k'\le k$. Scale so $\|v\|=1$.
- **Lattice.** Pick unimodular $\omega_j$ with $\omega_js_j\in L_n$, and let $g_j=\omega_js_j$, $g_{k'+j}=i\omega_js_j$.
  - With $\mathrm{Re}\langle\cdot|\cdot\rangle$, $W$ is a real space of dimension $2k'$.
  - The $g_j$ form an $\mathbb R$-basis of $W$ of norm-1 vectors.
  - Their $\mathbb Z$-span $M$ is a lattice in $W$, and $M\subseteq L_n$ because $L_n$ is a $\mathbb Z[i]$-module.
- **Babai.** Nearest-plane rounding against the Gram–Schmidt vectors $g_j^*$ ($\|g_j^*\|\le1$) gives, for every $y\in W$, some $b\in M$ with $\|y-b\|^2\le\frac14\sum_j\|g_j^*\|^2\le k'/2$.
  - Put $\rho=\sqrt{k'/2}$ and $R=2\rho$.
- **Iterated rounding.** Set $x_0=v$. Given $x_t\in W$ with $\|x_t\|\le1$, choose $b_t\in M$ with $\|Rx_t-b_t\|\le\rho$, and set $x_{t+1}=(Rx_t-b_t)/\rho$.
  - Then $\|x_{t+1}\|\le1$, $\|b_t\|\le3\rho$, and $x_t=b_t/R+\frac12x_{t+1}$.
  - So $v=\sum_{t<T}2^{-t}b_t/R+2^{-T}x_T$ for every $T$.
- **Extent of each $b_t$.** If $b_t\ne0$, then $1\le\|b_t\|^2\le9\rho^2=9k'/2\le9k/2$. By the hypothesis and monotonicity, $\xi(b_t)\le\Phi(n,9k/2)$.
- **Sum.** Let $K_W=\max\{\xi^{1/2}(x):x\in W,\|x\|\le1\}<\infty$. The triangle inequality for $\xi^{1/2}$ gives
$$\xi^{1/2}(v)\le\sum_{t<T}2^{-t}\frac{\Phi(n,9k/2)^{1/2}}{R}+2^{-T}K_W\ \xrightarrow{T\to\infty}\ \frac2R\,\Phi(n,9k/2)^{1/2}.$$
  - So $\xi(v)\le\frac4{R^2}\Phi(n,9k/2)=\frac2{k'}\Phi(n,9k/2)\le2\,\Phi(n,9k/2)$.
- This proves $\mathcal S_{\rm opt}(k,n)\le2\Phi(n,9k/2)$. With S41162(3a), $\mathcal S_{\rm opt}(k)\le2k\cdot2\Phi(m(k),9k/2)$ for $k\ge2$. Note $m(k)\ge4$ for $k\ge2$. $\square$

**A bound used below.** For $k\ge2$, $m(k)+1\le2k\log_2(2k)+1\le4k^2$, because $\log_2(2k)\le k$ for $k\ge2$, so $2k\log_2(2k)+1\le2k^2+1\le4k^2$.
