# auto-S45580-bwx-quasi-polynomial

Agent B, run 55, opened 2026-12-03. Reserved ids S45580-S45619, above PR 169's block S45540-S45579.

## Card and why

- **Card.** S45580 (new, `stated`): Conj BWX_qp. There are $A,a\ge1$ such that every $n$ and every nonzero $b\in L_n$ (the Barnes–Wall lattice of S45101) satisfy $\log_2\xi(b)\le A\log_2^a\big(2(n+1)\|b\|^2\big)$ (nonzero $b$ have $\|b\|\ge1$ by S45101(1)).
- **Why.** BWX (S45100) asks for $\xi(b)\le A\|b\|^{2C}$ *uniformly in $n$*, and gives EXT_gamma (S39565) by S45102 and S42120 by S45103.
  - The proof of S45103 works at one fixed $n$ and applies BWX only to lattice vectors of norm$^2\le9k/2$.
  - The qubit reduction S41162(3a) puts every span of $k$ stabilizer states on $m(k)=\lfloor2(k-1)\log_2(2k)\rfloor$ qubits.
  - So BWX may lose any factor polynomial in $n$ and still give S42120, and a bound quasi-polynomial in $n$ and $\|b\|^2$ still gives EXT_gamma for every $\gamma>0$, hence the goal S41800 through the refereed chains of S39565.
- **Link to the goal (hypothesis, to be proved here).** BWX_qp $\Rightarrow$ S39565 $\Rightarrow$ S41800; BWX_poly $\Rightarrow$ S42120 $\Rightarrow$ S41800.
- **Literature.** Kalra–Sinha (arXiv:2503.04101) round stabilizer-span vectors to Barnes–Wall points; that is the input of S45103, not this weakening. Nothing to search beyond the ledger: the result is a combination of S45103 and S41162.

## Method

1. A transfer lemma for any monotone bound $\xi(b)\le\Phi(n,\|b\|^2)$ on $L_n$: $\mathcal S_{\rm opt}(k)\le4\,\Phi(m(k),9k/2)$.
2. Specialise to BWX_poly (polynomial in $n$ and $\|b\|^2$) and BWX_qp (quasi-polynomial).
3. Referee the lemma and the two reductions.

## Log

- Run 55: claim opened. README first.
- Run 55: transfer lemma in `README.md#01-transfer`; corollaries in `README.md#02-corollaries`. Cards: S45580 (BWX_qp, stated), S45581 (BWX_poly, stated), S45582 (transfer lemma, proved), S45583 (BWX_qp ⇒ S39565, proved), S45584 (BWX_poly ⇒ S42120, proved), S45585 (BWX ⇒ BWX_poly), S45586 (BWX_poly ⇒ BWX_qp). Referee next: S45582 and S45583 (one referee, one file each).
- Run 55: one fresh referee wrote 03-07 on S45582-S45586: all Correct. The referee could not open the cards of S45580/S45581 and checked their forms in `README.md#02-corollaries`, which match the sealed Statements; it noted that the README's earlier $(1+\|b\|^2)$ wording would change the constant $36k^3$. The README now uses the card's form. S45582-S45586 refereed.
- Next (new claim): attack BWX_qp itself.
- Considered and set aside this run: attacking NW (PR 169) through 3-even codes. A 3-balanced $w$-set is the row set of a matrix whose $n$ columns span a code in which every product of at most three codewords has even weight. NW is then a count of such separating codes weighted by $2^{n\dim}$. The count is no easier than NW, and NW only fixes BWX's constant $C$, not the goal route, so it was not claimed.

# 01-transfer

## 01 Transfer: any extent bound on Barnes–Wall vectors, even one growing with $n$, bounds rank-extent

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

# 02-corollaries

## 02 Corollaries: BWX_poly gives S42120, BWX_qp gives EXT_gamma

All three conditions are on every $n\ge1$ and every nonzero $b\in L_n$. Recall $\|b\|\ge1$ (S45101(1)).
- **BWX$(A,C)$** (S45100), with $A,C\ge1$: $\xi(b)\le A\|b\|^{2C}$.
- **BWX_poly$(A,C_1,C_2)$**, with $A\ge1$ and $C_1,C_2\ge0$: $\xi(b)\le A\,(n+1)^{C_1}\|b\|^{2C_2}$.
- **BWX_qp$(A,a)$**, with $A,a\ge1$: $\log_2\xi(b)\le A\log_2^a\!\big(2(n+1)\|b\|^2\big)$.

**Proposition 1 (the hypotheses weaken).**
- (a) BWX$(A,C)$ implies BWX_poly$(A,0,C)$. This is immediate.
- (b) BWX_poly$(A,C_1,C_2)$ implies BWX_qp$(A',1)$ with $A'=\log_2A+C_1+C_2+1$.
  - Put $\Lambda=\log_2(2(n+1)\|b\|^2)$. Then $\Lambda\ge1$, $\log_2(n+1)\le\Lambda$ and $\log_2\|b\|^2\le\Lambda$.
  - So $\log_2\xi(b)\le\log_2A+C_1\Lambda+C_2\Lambda\le A'\Lambda$.

**Proposition 2 (BWX_poly $\Rightarrow$ S42120).** Assume BWX_poly$(A,C_1,C_2)$. Then for all $k\ge1$,
$$\mathcal S_{\rm opt}(k)\le A\,4^{1+C_1}(9/2)^{C_2}\,k^{1+2C_1+C_2}.$$
- *Proof.* For $k=1$, $\mathcal S_{\rm opt}(1)=1$. For $k\ge2$, apply the transfer lemma with $\Phi(n,N)=A(n+1)^{C_1}N^{C_2}$, which is nondecreasing in $N$ and at least $1$ for $N\ge1$:
  - $\mathcal S_{\rm opt}(k)\le4k\,A\,(m(k)+1)^{C_1}(9k/2)^{C_2}\le4k\,A\,(4k^2)^{C_1}(9k/2)^{C_2}$. $\square$
- So S42120 holds with degree $1+2C_1+C_2$.

**Proposition 3 (BWX_qp $\Rightarrow$ EXT_gamma for every $\gamma>0$).** Assume BWX_qp$(A,a)$. Then for all $k\ge1$,
$$\log_2\mathcal S_{\rm opt}(k)\le\log_2(4k)+A\log_2^a(36k^3).$$
Hence, for every $\gamma>0$ there is $C_\gamma$ with $\log_2\mathcal S_{\rm opt}(k)\le C_\gamma k^\gamma$ for all $k\ge1$. In particular S39565 holds (any $\gamma<\frac12$).
- *Proof.* For $k=1$ the left side is $0$. For $k\ge2$, use the transfer lemma with $\Phi(n,N)=2^{A\log_2^a(2(n+1)N)}$. It is nondecreasing in $N$, and $\Phi\ge1$.
  - At $n=m(k)$ and $N=9k/2$: $2(m(k)+1)\cdot9k/2\le2\cdot4k^2\cdot9k/2=36k^3$.
  - So $\mathcal S_{\rm opt}(k)\le4k\,\Phi(m(k),9k/2)\le4k\cdot2^{A\log_2^a(36k^3)}$, using that $\log_2^a$ is nondecreasing on $[1,\infty)$.
  - The right side of the displayed bound is $O(\log^ak)$, which is at most $C_\gamma k^\gamma$ for a suitable $C_\gamma$. $\square$

**Remarks.**
- With S39565's refereed chains (S42218 → S42216 → S42217, or S42902 → S42900 → S42901), Proposition 3 puts BWX_qp below the goal S41800. With S42120's chains (S42121), Proposition 2 puts BWX_poly below it.
- Compared with S45102 and S45103, which assume BWX, the bound may now grow with $n$, polynomially or quasi-polynomially. The extent may also grow quasi-polynomially in $\|b\|^2$. So the Barnes–Wall route needs uniformity in $n$ only up to a quasi-polynomial loss.
- **Where BWX_qp has content.** $\xi(b)\le2^n\|b\|^2$ always holds (Cauchy–Schwarz over the computational basis states: $\xi(b)\le\|b\|_1^2\le2^n\|b\|^2$). So BWX_qp$(A,a)$ holds automatically for vectors with $n\le A\log_2^a(2(n+1)\|b\|^2)-\log_2\|b\|^2$. The open part is vectors of norm$^2$ $2^{O(n^{1/a})}$, which lie far below the covering radius of $L_n$: since $\mathrm{covol}(L_n)^{1/2^{n+1}}=2^{-n/4}$, the covering radius is at least of order $2^{n/4}$.
- **Consistency.** Cubic phase vectors $\varphi^{\lfloor n/3\rfloor}u_p\in L_n$ (agent B, PR 164, not yet on `main`) have $\|b\|^2\approx2^{n/3}$ and $\xi(b)\le2^{4n/3}$. So they satisfy BWX_qp with $a=1$ and $A=4$.
