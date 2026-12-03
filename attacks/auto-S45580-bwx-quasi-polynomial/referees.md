# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee-s45582

## Referee: S45582 (transfer lemma)

Fresh-context referee, 2026-12-03. Checked against the card's `## Statement`; proof file `README.md#01-transfer`.

### Statement checked

$\Phi:\{1,2,\dots\}\times[1,\infty)\to[1,\infty)$ nondecreasing in its second argument, $\xi(b)\le\Phi(n,\|b\|^2)$ for every $n\ge1$ and every nonzero $b\in L_n$. Claims: (i) $\mathcal S_{\rm opt}(k,n)\le2\Phi(n,9k/2)$ for all $k,n\ge1$; (ii) $\mathcal S_{\rm opt}(k)\le4k\,\Phi(m(k),9k/2)$ for $k\ge2$, $m(k)=\lfloor2(k-1)\log_2(2k)\rfloor$.

### Cited cards (exact content used)

- S45101 (refereed): (1) nonzero $b\in L_n$ has $\|b\|\ge1$; (3) every unit stabilizer state has a unimodular multiple in $L_n$. Both as used. That $L_n$ is a $\mathbb Z[i]$-module is not in the S45101 Statement, but it is immediate from the recursive definition by induction ($i(a,a+\varphi c)=(ia,ia+\varphi\,ic)$, $L_0=\mathbb Z[i]$), and it is stated in the S45101 proof (`attacks/auto-S39565-barnes-wall-reduction/README.md#01-lattice`). Citation nit, not a gap.
- S2301: $\xi=\Lambda_S^2$; $\Lambda_S=\xi^{1/2}$ is the atomic norm of the unit stabilizer states (they span $\mathbb C^{2^n}$), so it is a norm, $\xi(cv)=|c|^2\xi(v)$, and it is bounded on the unit ball of any finite-dimensional $W$. As used.
- S41162(3a) (refereed): $\mathcal S_{\rm opt}(s)\le2s\,\mathcal S_{\rm opt}(s,m(s))$ for $s\ge2$, with $m(s)$ the same formula. In the proof (`attacks/round62-dicke-beyond-32-25/20-pauli-energy-and-elementary-tau-sharpening.md`, Theorem 3(3)) $\mathcal S_{\rm opt}(s,m)$ is "the $m$-qubit supremum of $\xi/\|v\|^2$ over $\chi(v)\le s$", i.e. vectors on exactly $m$ qubits; clusters on $m_a<m(s)$ qubits are padded with $|0^{m(s)-m_a}\rangle$, which preserves $\chi$ and $\xi$. So the quantity bounded in (i) at $n=m(k)$ is exactly the one in (3a). No monotonicity of $\Phi$ in $n$ is needed. $\mathcal S_{\rm opt}(s)$ there is the sup over all $n\ge1$, the same as in S42120 and S39565.
- S45103 (refereed) and its proof `README.md#03-polynomial`: the argument reused.

### Step-by-step check

1. **Fixed $n$.** The S45103 argument never compares different $n$: the span $W$, the lattice $M\subseteq L_n$, Babai rounding and the iteration all live in one $(\mathbb C^2)^{\otimes n}$. The extent hypothesis is invoked only on the $b_t$, which lie in $L_n$ for that same $n$. So an $n$-dependent bound is legitimate.
2. **Independence and $k'$.** $\chi(v)\le k$, $v\ne0$: the terms span a space with an independent sublist $s_1,\dots,s_{k'}$, $1\le k'\le k$, containing $v$. $\mathbb C$-independence of the $s_j$ gives $\mathbb R$-independence of $\omega_js_j,i\omega_js_j$, so $M$ is a rank-$2k'$ lattice spanning $W$ over $\mathbb R$; $M\subseteq L_n$ by the module property.
3. **Babai.** Gram–Schmidt vectors have $\|g_j^*\|\le1$; nearest-plane gives $\|y-b\|^2\le\frac14\cdot2k'=k'/2=\rho^2$. Correct.
4. **Iteration.** $\|Rx_t\|\le R$, so $\|b_t\|\le R+\rho=3\rho$; $x_{t+1}=(Rx_t-b_t)/\rho\in W$ has norm $\le1$; $x_t=b_t/R+(\rho/R)x_{t+1}=b_t/R+\frac12x_{t+1}$. Induction gives $v=\sum_{t<T}2^{-t}b_t/R+2^{-T}x_T$. Correct.
5. **Range of $\|b_t\|^2$.** For $b_t\ne0$: $\|b_t\|^2\ge1$ by S45101(1) (this is where the minimum is needed: it keeps $\|b_t\|^2$ in the domain $[1,\infty)$ of $\Phi$), and $\|b_t\|^2\le9\rho^2=9k'/2\le9k/2$. Monotonicity in the second argument gives $\xi(b_t)\le\Phi(n,9k/2)$; $9k/2\ge1$ is in the domain. For $b_t=0$, $\xi(b_t)=0$. Correct.
6. **Sum.** Triangle inequality for $\xi^{1/2}$: $\xi^{1/2}(v)\le\frac{\Phi^{1/2}}R\sum_{t<T}2^{-t}+2^{-T}K_W\to\frac2R\Phi^{1/2}$. Then $\xi(v)\le\frac4{R^2}\Phi=\frac{\Phi}{\rho^2}=\frac2{k'}\Phi\le2\Phi(n,9k/2)$, as $k'\ge1$. With $\|v\|=1$ and homogeneity this is (i). The factor $2/k'$ is right; discarding it to $2$ is valid.
7. **$k=1$ in (i).** $k'=1$, the argument runs unchanged; also directly $\xi(v)=\|v\|^2\le2\Phi$. Fine.
8. **(ii).** For $k\ge2$: $\mathcal S_{\rm opt}(k)\le2k\,\mathcal S_{\rm opt}(k,m(k))\le2k\cdot2\Phi(m(k),9k/2)$. $m(k)\ge m(2)=4\ge1$, so $m(k)$ lies in the domain of $\Phi$. Correct.
9. **The auxiliary bound** at the end of `README.md#01-transfer` ($m(k)+1\le4k^2$, $k\ge2$) is not part of this Statement; it is checked in 04/05.

No step depends on the Description. The Statement matches what is proved.

Verdict: Correct
The S45103 rounding argument runs at a single fixed $n$, needs the extent bound only on nonzero vectors of $L_n$ with $1\le\|b\|^2\le9k/2$, gives $\xi(v)\le\frac2{k'}\Phi(n,9k/2)\|v\|^2$, and combines with S41162(3a), whose $\mathcal S_{\rm opt}(k,m)$ is the same exactly-$m$-qubit supremum, to give both claims.

# 04-referee-s45583

## Referee: S45583 (BWX_qp implies EXT_gamma)

Fresh-context referee, 2026-12-03. Proof: `README.md#02-corollaries`, Proposition 3.

### Statement checked

If S45580 (BWX_qp) holds with $(A,a)$, then $\log_2\mathcal S_{\rm opt}(k)\le\log_2(4k)+A\log_2^a(36k^3)$ for every $k\ge1$; hence for every $\gamma>0$ some $C_\gamma$ gives $\log_2\mathcal S_{\rm opt}(k)\le C_\gamma k^\gamma$ for all $k\ge1$, and S39565 holds.

### Hypothesis BWX_qp: caveat on the source

I could not open the S45580 card: its file name is not in the generated indexes of this worktree and I had no directory listing. I checked against the form in `README.md#02-corollaries`: $A,a\ge1$ and $\log_2\xi(b)\le A\log_2^a\big(2(n+1)\|b\|^2\big)$ for every $n\ge1$ and every nonzero $b\in L_n$. This form is consistent with the S45583 title (the $36k^3$) and with the commit that stated the cards.

**Coordinator check needed.** The round `README.md` ("Card and why") states BWX_qp with $\log_2^a\big(2(n+1)(1+\|b\|^2)\big)$. If the S45580 Statement has that form, the displayed bound of S45583 does not follow as written: at $n=m(k)$, $N=9k/2$ one gets $2(m(k)+1)(1+9k/2)\le36k^3+8k^2$, not $\le36k^3$. The qualitative conclusion would survive (replace $36k^3$ by $44k^3$, say), but the Statement's constant would be unproved. The verdict below assumes the `README.md#02-corollaries` form. Confirm that the S45580 Statement matches it before marking refereed. A weaker requirement in $n$ (for example "every $n\ge0$") is harmless, since it only strengthens the hypothesis.

### Cited card

S45582 (transfer lemma), refereed Correct in `referees.md#03-referee-s45582`: if $\Phi:\{1,2,\dots\}\times[1,\infty)\to[1,\infty)$ is nondecreasing in the second argument and $\xi(b)\le\Phi(n,\|b\|^2)$ for all $n\ge1$ and nonzero $b\in L_n$, then $\mathcal S_{\rm opt}(k)\le4k\,\Phi(m(k),9k/2)$ for $k\ge2$.

### Step-by-step check

1. **$k=1$.** $\mathcal S_{\rm opt}(1)=1$: $v=cs$ has $\xi(v)\le|c|^2=\|v\|^2$, and $\xi(v)\ge\|v\|^2$ always (triangle inequality on any decomposition). So the left side is $0$; the right side is $2+A\log_2^a36>0$. Correct.
2. **Choice of $\Phi$.** $\Phi(n,N)=2^{A\log_2^a(2(n+1)N)}$. For $n\ge1$, $N\ge1$: $2(n+1)N\ge4$, so $\log_2(\cdot)\ge2>0$, $\log_2^a$ is well defined and nondecreasing there (as $a\ge1>0$), and $\Phi\ge2^{A2^a}\ge1$. So $\Phi$ maps into $[1,\infty)$ and is nondecreasing in $N$. BWX_qp is exactly $\xi(b)\le\Phi(n,\|b\|^2)$ (take $2^{(\cdot)}$ of both sides; $\xi(b)>0$ for $b\ne0$).
3. **Numerics.** $2(m(k)+1)\cdot\frac{9k}2=9k(m(k)+1)$. For $k\ge2$: $m(k)\le2(k-1)\log_2(2k)\le2k\log_2(2k)\le2k^2$, because $\log_2(2k)\le k$ for $k\ge2$ ($k=2$: $2\le2$; the gap $k-\log_2(2k)$ is increasing). So $m(k)+1\le2k^2+1\le4k^2$ and $9k(m(k)+1)\le36k^3$. Spot checks: $k=2$, $m=4$, $90\le288$; $k=3$, $m=10$, $297\le972$.
4. **Transfer.** $\mathcal S_{\rm opt}(k)\le4k\,2^{A\log_2^a(9k(m(k)+1))}\le4k\,2^{A\log_2^a(36k^3)}$, by monotonicity of $\log_2^a$ on $[1,\infty)$ ($9k(m(k)+1)\ge90$). Taking $\log_2$ gives the displayed bound for $k\ge2$. Correct.
5. **EXT_gamma.** The right side is $\log_2(4k)+A(\log_236+3\log_2k)^a$, which is $O((\log k)^a)$. For fixed $\gamma>0$, $(\text{right side})/k^\gamma$ is a positive function of $k\ge1$ tending to $0$, hence bounded; its sup is a valid $C_\gamma$. Correct.
6. **S39565.** Its Statement asks for some $\gamma<\frac12$ and $C$ with $\log_2\mathcal S_{\rm opt}(k)\le Ck^\gamma$ for all $k\ge1$, with $\mathcal S_{\rm opt}$ the sup over all $n\ge1$ and $\chi(v)\le k$. Take $\gamma=\frac14$, $C=C_{1/4}$. The $\mathcal S_{\rm opt}$ of S39565, S41162 and S45582 are the same quantity. The conclusion matches the concluded card.

Verdict: Correct
With BWX_qp in the form of `README.md#02-corollaries` ($\log_2^a(2(n+1)\|b\|^2)$, $n\ge1$), the transfer lemma at $n=m(k)$, $N=9k/2$ and $9k(m(k)+1)\le36k^3$ give the displayed bound and EXT_gamma for every $\gamma>0$; the coordinator must confirm that the S45580 Statement uses this form and not the README's $(1+\|b\|^2)$ variant.

# 05-referee-s45584

## Referee: S45584 (BWX_poly implies polynomial rank-extent)

Fresh-context referee, 2026-12-03. Proof: `README.md#02-corollaries`, Proposition 2.

### Statement checked

If S45581 (BWX_poly) holds with $(A,C_1,C_2)$, then $\mathcal S_{\rm opt}(k)\le A\,4^{1+C_1}(9/2)^{C_2}k^{1+2C_1+C_2}$ for every $k\ge1$; in particular S42120 holds.

### Hypothesis BWX_poly: caveat on the source

I could not open the S45581 card (file name not in the generated indexes of this worktree, no directory listing). I checked against the form in `README.md#02-corollaries`: $A\ge1$, $C_1,C_2\ge0$, and $\xi(b)\le A(n+1)^{C_1}\|b\|^{2C_2}$ for every $n\ge1$ and every nonzero $b\in L_n$. The proof needs exactly: $A\ge1$ (for $\Phi\ge1$), $C_1\ge0$ (to use $m(k)+1\le4k^2$ and for $\Phi\ge1$), $C_2\ge0$ (monotonicity in $N$ and $\Phi\ge1$), and the bound for all $n\ge1$. Any Statement of S45581 with these or stronger hypotheses is covered. The coordinator should confirm this against the card.

### Cited card

S45582 (transfer lemma), refereed Correct in `referees.md#03-referee-s45582`: $\mathcal S_{\rm opt}(k)\le4k\,\Phi(m(k),9k/2)$ for $k\ge2$, for any $\Phi:\{1,2,\dots\}\times[1,\infty)\to[1,\infty)$ nondecreasing in its second argument with $\xi(b)\le\Phi(n,\|b\|^2)$ on all nonzero $b\in L_n$, $n\ge1$.

### Step-by-step check

1. **$k=1$.** $\mathcal S_{\rm opt}(1)=1$ ($\xi(cs)=|c|^2$ for a unit stabilizer state $s$: $\le$ from the one-term decomposition, $\ge$ because $\xi(v)\ge\|v\|^2$ always). The right side at $k=1$ is $A\,4^{1+C_1}(9/2)^{C_2}\ge4\ge1$. Correct.
2. **$\Phi$.** $\Phi(n,N)=A(n+1)^{C_1}N^{C_2}$ on $n\ge1$, $N\ge1$: each factor is $\ge1$, so $\Phi\ge1$; nondecreasing in $N$ as $C_2\ge0$. BWX_poly is literally $\xi(b)\le\Phi(n,\|b\|^2)$.
3. **Transfer, $k\ge2$.** $\mathcal S_{\rm opt}(k)\le4k\,A(m(k)+1)^{C_1}(9k/2)^{C_2}$.
4. **$m(k)+1\le4k^2$ for $k\ge2$.** $m(k)\le2(k-1)\log_2(2k)\le2k\log_2(2k)\le2k^2$, using $\log_2(2k)\le k$ for $k\ge2$ (equality at $k=2$, and $k-\log_2(2k)$ increases). So $m(k)+1\le2k^2+1\le4k^2$. Spot checks: $k=2$: $5\le16$; $k=3$: $m=\lfloor4\log_26\rfloor=10$, $11\le36$. With $C_1\ge0$, $(m(k)+1)^{C_1}\le(4k^2)^{C_1}=4^{C_1}k^{2C_1}$.
5. **Constants.** $4k\cdot A\cdot4^{C_1}k^{2C_1}\cdot(9/2)^{C_2}k^{C_2}=A\,4^{1+C_1}(9/2)^{C_2}k^{1+2C_1+C_2}$. Matches the Statement exactly.
6. **S42120.** Its Statement asks for $A'\ge1$ and $C>0$ with $\mathcal S_{\rm opt}(k)\le A'k^C$ for all $k\ge1$, $\mathcal S_{\rm opt}$ the sup over all $n\ge1$ and $\chi(v)\le k$ (the same quantity as in S41162 and S45582). Take $A'=A\,4^{1+C_1}(9/2)^{C_2}\ge1$ and $C=1+2C_1+C_2\ge1>0$. The conclusion matches.

Remark (not part of the Statement): with $C_1=0$ this gives degree $1+C_2$ and a factor $16$, weaker than S45103's degree $C-1$; the card's Description says so. No issue.

Verdict: Correct
The transfer lemma with $\Phi=A(n+1)^{C_1}N^{C_2}$, the bound $m(k)+1\le4k^2$ for $k\ge2$, and the separate $k=1$ case give exactly $A\,4^{1+C_1}(9/2)^{C_2}k^{1+2C_1+C_2}$, hence S42120, provided the S45581 Statement has $A\ge1$, $C_1,C_2\ge0$ and covers every $n\ge1$ as in `README.md#02-corollaries`.

# 06-referee-s45585

## Referee: S45585 (BWX implies BWX_poly)

Fresh-context referee, 2026-12-03. Proof: `README.md#02-corollaries`, Proposition 1(a).

### Statement checked

If S45100 (BWX) holds with $(A,C)$, then S45581 (BWX_poly) holds with $(A,0,C)$.

### Sources

- S45100 `## Statement` (read in `ledger/dossiers/dossier-S45100.md`): constants $A\ge1$, $C\ge1$ with $\xi(b)\le A\|b\|^{2C}$ for every $n\ge0$ and every nonzero $b\in L_n$.
- S45581: I could not open the card (file name not in the generated indexes, no directory listing). Checked against `README.md#02-corollaries`: $A\ge1$, $C_1,C_2\ge0$, $\xi(b)\le A(n+1)^{C_1}\|b\|^{2C_2}$ for every $n\ge1$ and nonzero $b\in L_n$.

### Check

- Constants: $A\ge1$; $C_1=0\ge0$; $C_2=C\ge1\ge0$. Admissible.
- For $n\ge1$ and nonzero $b\in L_n$: $\xi(b)\le A\|b\|^{2C}=A(n+1)^0\|b\|^{2C}$. BWX covers every $n\ge0$, so in particular every $n\ge1$.
- Only failure mode: if the S45581 Statement required $C_1>0$ strictly (or $n\ge0$ with a factor that vanishes or is undefined at $n=0$, which $(n+1)^{C_1}$ is not). With $C_1\ge0$ as in `README.md#02-corollaries` there is nothing to prove beyond the line above. The coordinator should confirm $C_1\ge0$ is allowed in the card.

Verdict: Correct
BWX$(A,C)$ restricted to $n\ge1$ is BWX_poly$(A,0,C)$ verbatim, since $(n+1)^0=1$ and $A\ge1$, $0\ge0$, $C\ge0$ are admissible constants, assuming the S45581 Statement allows $C_1=0$ as in `README.md#02-corollaries`.

# 07-referee-s45586

## Referee: S45586 (BWX_poly implies BWX_qp)

Fresh-context referee, 2026-12-03. Proof: `README.md#02-corollaries`, Proposition 1(b).

### Statement checked

If S45581 (BWX_poly) holds with $(A,C_1,C_2)$, then S45580 (BWX_qp) holds with $a=1$ and $A'=\log_2A+C_1+C_2+1$.

### Sources

S45580 and S45581 could not be opened (file names not in the generated indexes, no directory listing). Checked against `README.md#02-corollaries`: BWX_poly$(A,C_1,C_2)$ with $A\ge1$, $C_1,C_2\ge0$: $\xi(b)\le A(n+1)^{C_1}\|b\|^{2C_2}$; BWX_qp$(A',a)$ with $A',a\ge1$: $\log_2\xi(b)\le A'\log_2^a(2(n+1)\|b\|^2)$; both for every $n\ge1$ and nonzero $b\in L_n$. S45101(1) (refereed): nonzero $b\in L_n$ has $\|b\|\ge1$.

### Check

- $\Lambda=\log_2(2(n+1)\|b\|^2)$. With $n\ge1$ and $\|b\|^2\ge1$: $2(n+1)\|b\|^2\ge4$, so $\Lambda\ge2\ge1$.
- $\log_2(n+1)\le\Lambda$ because $2\|b\|^2\ge1$; $\log_2\|b\|^2\le\Lambda$ because $2(n+1)\ge1$. Both terms are $\ge0$.
- $\xi(b)>0$ for $b\ne0$, so $\log_2\xi(b)\le\log_2A+C_1\log_2(n+1)+C_2\log_2\|b\|^2\le\log_2A+(C_1+C_2)\Lambda$ (uses $C_1,C_2\ge0$) $\le(\log_2A+C_1+C_2)\Lambda$ (uses $\log_2A\ge0$, $\Lambda\ge1$) $\le A'\Lambda$.
- Constants: $a=1\ge1$; $A'\ge1$ because of the $+1$. With $a=1$, $\log_2^a\Lambda$-form is $\Lambda$ itself. Matches the Statement.
- **Coordinator check.** If the S45580 Statement uses $\log_2^a(2(n+1)(1+\|b\|^2))$ (the variant in the round `README.md`), the conclusion still holds with the same $A'$, since that argument is $\ge\Lambda$ and $A'\ge0$. So this card is correct under either form.

Verdict: Correct
Since $\|b\|\ge1$ and $n\ge1$ force $\Lambda\ge1$ with $\log_2(n+1),\log_2\|b\|^2\le\Lambda$, BWX_poly gives $\log_2\xi(b)\le(\log_2A+C_1+C_2+1)\Lambda$, which is BWX_qp with $a=1$ under either reading of the S45580 argument.
