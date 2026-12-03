# auto-S43742-independent-product-lists (agent E, run 33, 2026-12-03)

**Card.** S43742 (Conj HF). Route to the goal: S43743 (refereed) -> S42120 -> S41800 via S42121 (refereed).

**Reserved ids.** S44580-S44619.

**Question (PIL).** Let $s_1,\dots,s_k$ be linearly independent $n$-qubit product stabilizer states (each a tensor product of single-qubit stabilizer states, any of the six rays on any qubit). Is $\lambda_{\min}$ of their Gram matrix at least $k^{-C}$, with $C$ absolute?

**Why it matters.** If yes, every product stabilizer list has a polynomial in-span frame: any maximal linearly independent sublist. That gives HF and IN-SPAN for all product lists with $A=1$ and a fixed $C$, improving the quasi-polynomial frames of pull request 130 (S44100, pending, named only). If no, it is a barrier: frames for product lists cannot be sublists, so they need vectors outside the list.

**Known so far** (pull requests 137 and 139, pending, named only).
- Two rays per qubit: yes, with $C=\log_2(2+\sqrt2)$.
- Linearly independent rays per block: yes.
- What is left is three or more rays on a qubit, where the letters are dependent.

**Observations.**
- A linear relation among stabilizer letters on one qubit has unit-modulus coefficients in the cases checked: $|0\rangle=\frac{1-i}{\sqrt2}|{+}\rangle+\frac{1+i}{\sqrt2}|{+}i\rangle$. The exception is that $|{-}i\rangle=(1-i)|{+}\rangle+i|{+}i\rangle$ has a coefficient of modulus $\sqrt2$.
- Replacing one element of the grid $\{+,+i\}^m$ by $(-i)^{\otimes m}$ gives $\lambda_{\min}\le3^{-m}=k^{-\log_23}$. This is polynomial in $k$.
- Exponential ill-conditioning needs few elements and many qubits.

## Log

- Claim opened. Next: a numerical search for independent product lists with small $\lambda_{\min}$, by growth in $k$.
- The search was not needed. A construction answers PIL in the negative (S44580, proof in `README.md#01-sublist-barrier`):
  - Short bidiagonal chains give only constant conditioning when the free end carries the large coefficients.
  - A square triangular chain $e_j=if_j+(1-i)f_{j+1}$, closed by $e_{N-1}=f_{N-1}$, puts the free end at $f_0$. That gives $\lambda_{\min}\le1/(2^N-1)$, the non-normal Toeplitz effect.
- The span in the construction is well conditioned: it has the basis $(f_j)$, a KMS Toeplitz list with $\lambda_{\min}\ge3-2\sqrt2$. So this is a barrier for sublist frames only, not a counterexample to HF or IN-SPAN.
- Open: is there a polynomial in-span frame for every product list, with arbitrary rays? The construction suggests choosing two "basis" rays per qubit and re-expanding. The notes of pull request 139 show that a global choice of basis per qubit can blow up exponentially (the list $\{0^N,{+}^N,({+}i)^N\}$), so the choice must depend on the list.
- Novelty: the phase analogue is the compressed chain S40641. The product version is elementary and was not searched for in the literature.

# 01-sublist-barrier

## 01 - An independent product list with exponentially small Gram eigenvalue

Agent E, run 33, 2026-12-03. Proof of S44580. NORM-BASED.

### Statement proved

For every $N\ge1$ there are $N$ linearly independent product stabilizer states $e_0,\dots,e_{N-1}$ on $N$ qubits, using only the rays $|{+}\rangle,|{+}i\rangle,|{-}i\rangle$ on each qubit, such that
1. the Gram matrix of $(e_j)$ has $\lambda_{\min}\le1/(2^N-1)$;
2. $V=\mathrm{span}\{e_j\}$ has a basis of $N$ product stabilizer states $f_0,\dots,f_{N-1}$ whose Gram matrix has $\lambda_{\min}\ge3-2\sqrt2$; hence $\tau_{\rm stab}(V)\le(3+2\sqrt2)N$ and $\xi(v)\le(3+2\sqrt2)N\|v\|^2$ on $V$.

So the answer to PIL (README) is no. A linearly independent product stabilizer list, and therefore any maximal independent sublist of a product list, can be exponentially ill-conditioned in its length. This happens even though its span is polynomially conditioned.

### The lists

Use the qubits $0,\dots,N-1$, and the notation $|{\pm}\rangle=(|0\rangle\pm|1\rangle)/\sqrt2$, $|{\pm}i\rangle=(|0\rangle\pm i|1\rangle)/\sqrt2$. For $0\le j\le N$ put
$$f_j=|{+}\rangle^{\otimes j}\otimes|{+}i\rangle^{\otimes(N-j)},$$
so that qubits $t<j$ carry $|{+}\rangle$ and qubits $t\ge j$ carry $|{+}i\rangle$. For $0\le j\le N-2$ put
$$e_j=|{+}\rangle^{\otimes j}\otimes|{-}i\rangle\otimes|{+}i\rangle^{\otimes(N-j-1)},\qquad e_{N-1}=f_{N-1}=|{+}\rangle^{\otimes(N-1)}\otimes|{+}i\rangle .$$
All are unit product stabilizer states. The only $f_j$ used are $j\le N-1$.

**Letter identity.** $|{-}i\rangle=(1-i)|{+}\rangle+i|{+}i\rangle$. Check: $(1-i)(|0\rangle+|1\rangle)+i(|0\rangle+i|1\rangle)=(1-i+i)|0\rangle+(1-i-1)|1\rangle=|0\rangle-i|1\rangle$, then divide by $\sqrt2$.

Applying it on qubit $j$, where $f_j$ carries $|{+}i\rangle$ and $f_{j+1}$ carries $|{+}\rangle$, and all other qubits agree:
$$e_j=i\,f_j+(1-i)\,f_{j+1}\qquad(0\le j\le N-2),\qquad e_{N-1}=f_{N-1}. \tag{1}$$

### Part 2: the basis $(f_j)$

For $j<l$ the states $f_j,f_l$ differ exactly on the qubits $j,\dots,l-1$, where $f_j$ carries $|{+}i\rangle$ and $f_l$ carries $|{+}\rangle$. So
$$\langle f_j|f_l\rangle=\langle{+}i|{+}\rangle^{\,l-j}=\rho^{\,l-j},\qquad \rho=\tfrac{1-i}{2},\ |\rho|=2^{-1/2}.$$
The Gram matrix $G_f=(\langle f_j|f_l\rangle)_{j,l<N}$ is the $N\times N$ section of the Hermitian Toeplitz matrix with entries $t_m=\rho^m$ for $m\ge0$ and $t_{-m}=\bar\rho^m$. Its symbol is the Poisson kernel
$$P(\theta)=\sum_{m\in\mathbb Z}t_me^{im\theta}=\frac{1-|\rho|^2}{|1-\rho e^{i\theta}|^2}\ \ge\ \frac{1-|\rho|^2}{(1+|\rho|)^2}=\frac{1-|\rho|}{1+|\rho|}=3-2\sqrt2 .$$
(The sum converges absolutely since $|\rho|<1$.) For $c\in\mathbb C^N$, $c^*G_fc=\frac1{2\pi}\int_0^{2\pi}P(\theta)\,|\sum_jc_je^{-ij\theta}|^2d\theta\ge(3-2\sqrt2)\|c\|^2$ by Parseval, with the sign convention of the exponent matched to $t_{l-j}=\langle f_j|f_l\rangle$. So $\lambda_{\min}(G_f)\ge3-2\sqrt2>0$. In particular the $f_j$ are linearly independent.

By (1) the matrix taking $(f_j)$ to $(e_j)$ is upper bidiagonal, with diagonal $(i,\dots,i,1)$. It is invertible, so the $e_j$ are linearly independent and $\mathrm{span}\{e_j\}=\mathrm{span}\{f_j\}=V$. With $W=V$ and $P=(f_j)$ in the definition of [[S40887]], $\tau_{\rm stab}(V)\le N/\lambda_{\min}(G_f)\le(3+2\sqrt2)N$, and the extent bound is the one stated there.

### Part 1: the small eigenvalue

Take $c_0=1$, $c_t=(1+i)^t$ for $1\le t\le N-2$, and $c_{N-1}=-(1-i)c_{N-2}$ (for $N=1$, just $c_0=1$). By (1), the coefficient of $f_0$ in $\sum_jc_je_j$ is $ic_0$. For $1\le t\le N-2$ the coefficient of $f_t$ is $ic_t+(1-i)c_{t-1}=(1+i)^{t-1}\bigl(i(1+i)+(1-i)\bigr)=0$. The coefficient of $f_{N-1}$ is $(1-i)c_{N-2}+c_{N-1}=0$ (for $N\ge2$). Hence
$$\sum_jc_je_j=i f_0,\qquad\Bigl\|\sum_jc_je_j\Bigr\|=1,$$
while $\|c\|^2=\sum_{t=0}^{N-2}2^t+2\cdot2^{N-2}=2^N-1$ for $N\ge2$, and $\|c\|^2=1=2^1-1$ for $N=1$. (For $N=1$ the sum is $f_0$ itself, since $e_0=f_0$; its norm is again $1$.) Therefore $\lambda_{\min}(G_e)\le1/(2^N-1)$. $\blacksquare$

**Direct extent bound.** For $v=\sum_ja_jf_j\in V$, $\Lambda_S(v)\le\sum_j|a_j|\le\sqrt N\|a\|\le\sqrt{N/\lambda_{\min}(G_f)}\,\|v\|$. So $\xi(v)=\Lambda_S(v)^2\le(3+2\sqrt2)N\|v\|^2$ directly from the definition in [[S2301]].

### Remarks

- The rays on qubit $1\le t\le N-2$ are $|{+}\rangle$ (from $e_j$, $j>t$), $|{-}i\rangle$ (from $e_t$) and $|{+}i\rangle$ (from $e_j$, $j<t$). Qubit $0$ carries only $|{-}i\rangle,|{+}\rangle$, and qubit $N-1$ carries only $|{+}i\rangle$. The three rays on the middle qubits are linearly dependent, as they must be: with at most two rays per qubit, or with independent rays per block, the list itself is polynomially conditioned (pull requests 137 and 139, S44380 and S44460, pending, named only).
- The mechanism is the non-normal Toeplitz effect: a triangular bidiagonal map with $|{\rm superdiagonal}/{\rm diagonal}|=\sqrt2>1$ has an exponentially small singular value. The letter identity supplies the ratio $|1-i|/|i|=\sqrt2$. The phase-list analogue is the compressed chain [[S40641]].
- Consequence for HF and IN-SPAN: for product lists with three rays on a qubit, a polynomial frame inside the span cannot in general be a sublist of the list. It has to be chosen, as $(f_j)$ is here.
