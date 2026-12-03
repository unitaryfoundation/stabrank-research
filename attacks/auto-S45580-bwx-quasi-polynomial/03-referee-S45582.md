# Referee: S45582 (transfer lemma)

Fresh-context referee, 2026-12-03. Checked against the card's `## Statement`; proof file `01-transfer.md`.

## Statement checked

$\Phi:\{1,2,\dots\}\times[1,\infty)\to[1,\infty)$ nondecreasing in its second argument, $\xi(b)\le\Phi(n,\|b\|^2)$ for every $n\ge1$ and every nonzero $b\in L_n$. Claims: (i) $\mathcal S_{\rm opt}(k,n)\le2\Phi(n,9k/2)$ for all $k,n\ge1$; (ii) $\mathcal S_{\rm opt}(k)\le4k\,\Phi(m(k),9k/2)$ for $k\ge2$, $m(k)=\lfloor2(k-1)\log_2(2k)\rfloor$.

## Cited cards (exact content used)

- S45101 (refereed): (1) nonzero $b\in L_n$ has $\|b\|\ge1$; (3) every unit stabilizer state has a unimodular multiple in $L_n$. Both as used. That $L_n$ is a $\mathbb Z[i]$-module is not in the S45101 Statement, but it is immediate from the recursive definition by induction ($i(a,a+\varphi c)=(ia,ia+\varphi\,ic)$, $L_0=\mathbb Z[i]$), and it is stated in the S45101 proof (`attacks/auto-S39565-barnes-wall-reduction/README.md#01-lattice`). Citation nit, not a gap.
- S2301: $\xi=\Lambda_S^2$; $\Lambda_S=\xi^{1/2}$ is the atomic norm of the unit stabilizer states (they span $\mathbb C^{2^n}$), so it is a norm, $\xi(cv)=|c|^2\xi(v)$, and it is bounded on the unit ball of any finite-dimensional $W$. As used.
- S41162(3a) (refereed): $\mathcal S_{\rm opt}(s)\le2s\,\mathcal S_{\rm opt}(s,m(s))$ for $s\ge2$, with $m(s)$ the same formula. In the proof (`attacks/round62-dicke-beyond-32-25/20-pauli-energy-and-elementary-tau-sharpening.md`, Theorem 3(3)) $\mathcal S_{\rm opt}(s,m)$ is "the $m$-qubit supremum of $\xi/\|v\|^2$ over $\chi(v)\le s$", i.e. vectors on exactly $m$ qubits; clusters on $m_a<m(s)$ qubits are padded with $|0^{m(s)-m_a}\rangle$, which preserves $\chi$ and $\xi$. So the quantity bounded in (i) at $n=m(k)$ is exactly the one in (3a). No monotonicity of $\Phi$ in $n$ is needed. $\mathcal S_{\rm opt}(s)$ there is the sup over all $n\ge1$, the same as in S42120 and S39565.
- S45103 (refereed) and its proof `README.md#03-polynomial`: the argument reused.

## Step-by-step check

1. **Fixed $n$.** The S45103 argument never compares different $n$: the span $W$, the lattice $M\subseteq L_n$, Babai rounding and the iteration all live in one $(\mathbb C^2)^{\otimes n}$. The extent hypothesis is invoked only on the $b_t$, which lie in $L_n$ for that same $n$. So an $n$-dependent bound is legitimate.
2. **Independence and $k'$.** $\chi(v)\le k$, $v\ne0$: the terms span a space with an independent sublist $s_1,\dots,s_{k'}$, $1\le k'\le k$, containing $v$. $\mathbb C$-independence of the $s_j$ gives $\mathbb R$-independence of $\omega_js_j,i\omega_js_j$, so $M$ is a rank-$2k'$ lattice spanning $W$ over $\mathbb R$; $M\subseteq L_n$ by the module property.
3. **Babai.** Gram–Schmidt vectors have $\|g_j^*\|\le1$; nearest-plane gives $\|y-b\|^2\le\frac14\cdot2k'=k'/2=\rho^2$. Correct.
4. **Iteration.** $\|Rx_t\|\le R$, so $\|b_t\|\le R+\rho=3\rho$; $x_{t+1}=(Rx_t-b_t)/\rho\in W$ has norm $\le1$; $x_t=b_t/R+(\rho/R)x_{t+1}=b_t/R+\frac12x_{t+1}$. Induction gives $v=\sum_{t<T}2^{-t}b_t/R+2^{-T}x_T$. Correct.
5. **Range of $\|b_t\|^2$.** For $b_t\ne0$: $\|b_t\|^2\ge1$ by S45101(1) (this is where the minimum is needed: it keeps $\|b_t\|^2$ in the domain $[1,\infty)$ of $\Phi$), and $\|b_t\|^2\le9\rho^2=9k'/2\le9k/2$. Monotonicity in the second argument gives $\xi(b_t)\le\Phi(n,9k/2)$; $9k/2\ge1$ is in the domain. For $b_t=0$, $\xi(b_t)=0$. Correct.
6. **Sum.** Triangle inequality for $\xi^{1/2}$: $\xi^{1/2}(v)\le\frac{\Phi^{1/2}}R\sum_{t<T}2^{-t}+2^{-T}K_W\to\frac2R\Phi^{1/2}$. Then $\xi(v)\le\frac4{R^2}\Phi=\frac{\Phi}{\rho^2}=\frac2{k'}\Phi\le2\Phi(n,9k/2)$, as $k'\ge1$. With $\|v\|=1$ and homogeneity this is (i). The factor $2/k'$ is right; discarding it to $2$ is valid.
7. **$k=1$ in (i).** $k'=1$, the argument runs unchanged; also directly $\xi(v)=\|v\|^2\le2\Phi$. Fine.
8. **(ii).** For $k\ge2$: $\mathcal S_{\rm opt}(k)\le2k\,\mathcal S_{\rm opt}(k,m(k))\le2k\cdot2\Phi(m(k),9k/2)$. $m(k)\ge m(2)=4\ge1$, so $m(k)$ lies in the domain of $\Phi$. Correct.
9. **The auxiliary bound** at the end of `01-transfer.md` ($m(k)+1\le4k^2$, $k\ge2$) is not part of this Statement; it is checked in 04/05.

No step depends on the Description. The Statement matches what is proved.

Verdict: Correct
The S45103 rounding argument runs at a single fixed $n$, needs the extent bound only on nonzero vectors of $L_n$ with $1\le\|b\|^2\le9k/2$, gives $\xi(v)\le\frac2{k'}\Phi(n,9k/2)\|v\|^2$, and combines with S41162(3a), whose $\mathcal S_{\rm opt}(k,m)$ is the same exactly-$m$-qubit supremum, to give both claims.
