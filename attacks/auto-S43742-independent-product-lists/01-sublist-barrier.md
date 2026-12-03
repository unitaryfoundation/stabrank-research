# 01 - An independent product list with exponentially small Gram eigenvalue

Agent E, run 33, 2026-12-03. Proof of S44580. NORM-BASED.

## Statement proved

For every $N\ge1$ there are $N$ linearly independent product stabilizer states $e_0,\dots,e_{N-1}$ on $N$ qubits, using only the rays $|{+}\rangle,|{+}i\rangle,|{-}i\rangle$ on each qubit, such that
1. the Gram matrix of $(e_j)$ has $\lambda_{\min}\le1/(2^N-1)$;
2. $V=\mathrm{span}\{e_j\}$ has a basis of $N$ product stabilizer states $f_0,\dots,f_{N-1}$ whose Gram matrix has $\lambda_{\min}\ge3-2\sqrt2$; hence $\tau_{\rm stab}(V)\le(3+2\sqrt2)N$ and $\xi(v)\le(3+2\sqrt2)N\|v\|^2$ on $V$.

So the answer to PIL (README) is no. A linearly independent product stabilizer list, and therefore any maximal independent sublist of a product list, can be exponentially ill-conditioned in its length. This happens even though its span is polynomially conditioned.

## The lists

Use the qubits $0,\dots,N-1$, and the notation $|{\pm}\rangle=(|0\rangle\pm|1\rangle)/\sqrt2$, $|{\pm}i\rangle=(|0\rangle\pm i|1\rangle)/\sqrt2$. For $0\le j\le N$ put
$$f_j=|{+}\rangle^{\otimes j}\otimes|{+}i\rangle^{\otimes(N-j)},$$
so that qubits $t<j$ carry $|{+}\rangle$ and qubits $t\ge j$ carry $|{+}i\rangle$. For $0\le j\le N-2$ put
$$e_j=|{+}\rangle^{\otimes j}\otimes|{-}i\rangle\otimes|{+}i\rangle^{\otimes(N-j-1)},\qquad e_{N-1}=f_{N-1}=|{+}\rangle^{\otimes(N-1)}\otimes|{+}i\rangle .$$
All are unit product stabilizer states. The only $f_j$ used are $j\le N-1$.

**Letter identity.** $|{-}i\rangle=(1-i)|{+}\rangle+i|{+}i\rangle$. Check: $(1-i)(|0\rangle+|1\rangle)+i(|0\rangle+i|1\rangle)=(1-i+i)|0\rangle+(1-i-1)|1\rangle=|0\rangle-i|1\rangle$, then divide by $\sqrt2$.

Applying it on qubit $j$, where $f_j$ carries $|{+}i\rangle$ and $f_{j+1}$ carries $|{+}\rangle$, and all other qubits agree:
$$e_j=i\,f_j+(1-i)\,f_{j+1}\qquad(0\le j\le N-2),\qquad e_{N-1}=f_{N-1}. \tag{1}$$

## Part 2: the basis $(f_j)$

For $j<l$ the states $f_j,f_l$ differ exactly on the qubits $j,\dots,l-1$, where $f_j$ carries $|{+}i\rangle$ and $f_l$ carries $|{+}\rangle$. So
$$\langle f_j|f_l\rangle=\langle{+}i|{+}\rangle^{\,l-j}=\rho^{\,l-j},\qquad \rho=\tfrac{1-i}{2},\ |\rho|=2^{-1/2}.$$
The Gram matrix $G_f=(\langle f_j|f_l\rangle)_{j,l<N}$ is the $N\times N$ section of the Hermitian Toeplitz matrix with entries $t_m=\rho^m$ for $m\ge0$ and $t_{-m}=\bar\rho^m$. Its symbol is the Poisson kernel
$$P(\theta)=\sum_{m\in\mathbb Z}t_me^{im\theta}=\frac{1-|\rho|^2}{|1-\rho e^{i\theta}|^2}\ \ge\ \frac{1-|\rho|^2}{(1+|\rho|)^2}=\frac{1-|\rho|}{1+|\rho|}=3-2\sqrt2 .$$
(The sum converges absolutely since $|\rho|<1$.) For $c\in\mathbb C^N$, $c^*G_fc=\frac1{2\pi}\int_0^{2\pi}P(\theta)\,|\sum_jc_je^{-ij\theta}|^2d\theta\ge(3-2\sqrt2)\|c\|^2$ by Parseval, with the sign convention of the exponent matched to $t_{l-j}=\langle f_j|f_l\rangle$. So $\lambda_{\min}(G_f)\ge3-2\sqrt2>0$. In particular the $f_j$ are linearly independent.

By (1) the matrix taking $(f_j)$ to $(e_j)$ is upper bidiagonal, with diagonal $(i,\dots,i,1)$. It is invertible, so the $e_j$ are linearly independent and $\mathrm{span}\{e_j\}=\mathrm{span}\{f_j\}=V$. With $W=V$ and $P=(f_j)$ in the definition of [[S40887]], $\tau_{\rm stab}(V)\le N/\lambda_{\min}(G_f)\le(3+2\sqrt2)N$, and the extent bound is the one stated there.

## Part 1: the small eigenvalue

Take $c_0=1$, $c_t=(1+i)^t$ for $1\le t\le N-2$, and $c_{N-1}=-(1-i)c_{N-2}$ (for $N=1$, just $c_0=1$). By (1), the coefficient of $f_0$ in $\sum_jc_je_j$ is $ic_0$. For $1\le t\le N-2$ the coefficient of $f_t$ is $ic_t+(1-i)c_{t-1}=(1+i)^{t-1}\bigl(i(1+i)+(1-i)\bigr)=0$. The coefficient of $f_{N-1}$ is $(1-i)c_{N-2}+c_{N-1}=0$ (for $N\ge2$). Hence
$$\sum_jc_je_j=i f_0,\qquad\Bigl\|\sum_jc_je_j\Bigr\|=1,$$
while $\|c\|^2=\sum_{t=0}^{N-2}2^t+2\cdot2^{N-2}=2^N-1$ for $N\ge2$, and $\|c\|^2=1=2^1-1$ for $N=1$. Therefore $\lambda_{\min}(G_e)\le1/(2^N-1)$. $\blacksquare$

## Remarks

- The rays on qubit $t\le N-2$ are $|{+}\rangle$ (from $e_j$, $j>t$), $|{-}i\rangle$ (from $e_t$) and $|{+}i\rangle$ (from $e_j$, $j<t$). These three are linearly dependent, as they must be: with at most two rays per qubit, or with independent rays per block, the list itself is polynomially conditioned (pull requests 137 and 139, S44380 and S44460, pending, named only).
- The mechanism is the non-normal Toeplitz effect: a triangular bidiagonal map with $|{\rm superdiagonal}/{\rm diagonal}|=\sqrt2>1$ has an exponentially small singular value. The letter identity supplies the ratio $|1-i|/|i|=\sqrt2$. The phase-list analogue is the compressed chain [[S40641]].
- Consequence for HF and IN-SPAN: for product lists with three rays on a qubit, a polynomial frame inside the span cannot in general be a sublist of the list. It has to be chosen, as $(f_j)$ is here.
