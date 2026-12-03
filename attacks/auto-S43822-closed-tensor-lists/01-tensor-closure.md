# 01 Tensor closure of closed stabilizer lists

Conventions. A list $L=(\phi_1,\dots,\phi_k)$ of unit stabilizer states on $n$ qubits, span $V_L$, Gram $G_L$. As in S43820, $L$ is *closed* if every stabilizer state lying in $V_L$ is a scalar multiple of some $\phi_i$. All lists below are linearly independent.

## Statement (carded as S44220)

Numbering: items 1 to 3 here are S44220(1)-(3). Item 4 here (the closed pair and the floor $0.629$) and item 5 (word lists and stars) together give S44220(4)-(5). Throughout, $d\ge1$, and lists may live on any number of qubits.

Let $L_1=(a_1,\dots,a_p)$ on $n_1$ qubits and $L_2=(b_1,\dots,b_q)$ on $n_2$ qubits be linearly independent closed lists.
1. **Sublists.** Every sublist of $L_1$ is linearly independent and closed.
2. **Products.** The list $L_1\otimes L_2=(a_i\otimes b_j)$ of $pq$ states is linearly independent and closed, its Gram matrix is $G_{L_1}\otimes G_{L_2}$, and $\lambda_{\min}(G_{L_1\otimes L_2})=\lambda_{\min}(G_{L_1})\lambda_{\min}(G_{L_2})$.
3. **Tensor-power trick.** Suppose $A\ge1$, $C\ge0$ are such that every linearly independent closed list $L$ of $k$ states has $\lambda_{\min}(G_L)\ge A^{-1}k^{-C}$. Then every such list has $\lambda_{\min}(G_L)\ge k^{-C}$.
4. **Exponent floor.** The pair $(|0^3\rangle,|{+}^3\rangle)$ is linearly independent and closed with $\lambda_{\min}=1-2^{-3/2}$. Hence a positive answer to S43822 needs $C\ge\log_2\frac1{1-2^{-3/2}}=0.6294\ldots$. More generally it needs $C\ge\log(1/\lambda_{\min}(G_L))/\log k$ for every linearly independent closed list $L$ of $k\ge2$ states.

5. **Word lists and stars.** Let $a=|0^3\rangle$, $b=|{+}^3\rangle$, $\mu=\langle a|b\rangle=2^{-3/2}$. For $W\subseteq\{0,1\}^m$ the word list $(w_u)_{u\in W}$, $w_u=\bigotimes_{i=1}^m(a\text{ if }u_i=0\text{ else }b)$, on $3m$ qubits is linearly independent and closed, with Gram matrix $K_W(u,v)=\mu^{d(u,v)}$ ($d$ the Hamming distance). For the star $W=\{0,e_1,\dots,e_d\}\subseteq\{0,1\}^d$, $\lambda_{\min}(K_W)\le\frac{1-\mu^2}{1+\mu^2d}=\frac7{8+d}$. Consequently a positive answer to S43822 needs $C\ge1$.

## Proof

**(1).** A sublist $L'$ is independent. A stabilizer state $\psi\in V_{L'}\subseteq V_{L_1}$ is $c\,a_i$ for some $i$ by closedness of $L_1$; since $\psi\in V_{L'}$ and $L_1$ is independent, $a_i\in L'$.

**(2), Gram and independence.** $\langle a_i\otimes b_j|a_{i'}\otimes b_{j'}\rangle=\langle a_i|a_{i'}\rangle\langle b_j|b_{j'}\rangle$, so the Gram matrix is the Kronecker product. Its eigenvalues are the products of eigenvalues of the factors, all positive. So the list is independent and $\lambda_{\min}$ multiplies. Its span is $V_1\otimes V_2$ with $V_i=V_{L_i}$.

**(2), closedness.** Let $\psi$ be a stabilizer state on $n_1+n_2$ qubits with $\psi\in V_1\otimes V_2$. Write $\mathsf A$ for the first $n_1$ qubits, $\mathsf B$ for the rest, and $\rho_{\mathsf A}=\mathrm{tr}_{\mathsf B}|\psi\rangle\langle\psi|$.

*Step 1: $\mathrm{range}\,\rho_{\mathsf A}\subseteq V_1$.* Write $\psi=\sum_r v_r\otimes w_r$ with $v_r\in V_1$, which is possible because $\psi\in V_1\otimes V_2$. Then $\rho_{\mathsf A}=\sum_{r,s}\langle w_s|w_r\rangle|v_r\rangle\langle v_s|$ has range in $V_1$.

*Step 2: the range is a stabilizer code.* Let $S$ be the stabilizer group of $\psi$ (signed Paulis, $|S|=2^{n_1+n_2}$, $-I\notin S$), and $S_{\mathsf A}=\{g_{\mathsf A}:g_{\mathsf A}\otimes I_{\mathsf B}\in S\}$, a group of signed Paulis on $\mathsf A$ without $-I$. Then $\rho_{\mathsf A}=2^{-n_1}\sum_{g\in S_{\mathsf A}}g$ (standard: $|\psi\rangle\langle\psi|=2^{-n}\sum_{g\in S}g$ and $\mathrm{tr}_{\mathsf B}$ kills every $g$ that is not the identity on $\mathsf B$). So $\rho_{\mathsf A}=2^{-e}\Pi$, with $\Pi$ the projector onto the code space $Q$ of $S_{\mathsf A}$ and $2^{e}=\dim Q=2^{n_1}/|S_{\mathsf A}|$. Hence $Q=\mathrm{range}\,\rho_{\mathsf A}\subseteq V_1$.

*Step 3: $e=0$.* Suppose $e\ge1$. The code $Q$ has a logical qubit: Paulis $\bar X,\bar Z$ on $\mathsf A$ that commute with $S_{\mathsf A}$, anticommute with each other, and are not in $\pm S_{\mathsf A}$, together with commuting Paulis $\bar Z_2,\dots,\bar Z_e$ that commute with $\bar X,\bar Z$ and with $S_{\mathsf A}$, independent modulo $S_{\mathsf A}$. Let $S''=\langle S_{\mathsf A},\bar Z_2,\dots,\bar Z_e\rangle$. Its code space $D\subseteq Q$ has dimension $2$. For $P\in\{\bar X,\bar Z,i\bar X\bar Z\}$ (Hermitian up to the sign convention) and $\pm$, the group $\langle S'',\pm P\rangle$ is a maximal stabilizer group, so it fixes a unique stabilizer ray in $D$. The six groups are distinct, so these are six distinct stabilizer rays in $D\subseteq V_1$. By closedness each is $c\,a_i$ for some $i$, with six distinct indices. Six distinct list elements then lie in the $2$-dimensional $D$, which contradicts the independence of $L_1$. So $e=0$.

*Step 4: product.* With $e=0$, $\rho_{\mathsf A}=\Pi$ is pure, so $\psi=\psi_{\mathsf A}\otimes\psi_{\mathsf B}$. Here $\psi_{\mathsf A}$ spans $Q$, the code space of the maximal group $S_{\mathsf A}$, so it is a stabilizer state; likewise $\psi_{\mathsf B}$, by the same argument on $\mathsf B$. Step 1 gives $\psi_{\mathsf A}\in V_1$, and the symmetric step gives $\psi_{\mathsf B}\in V_2$. Closedness gives $\psi_{\mathsf A}=c\,a_i$ and $\psi_{\mathsf B}=c'b_j$, so $\psi=cc'\,a_i\otimes b_j$.

**(3).** Let $L$ be independent and closed with $k\ge2$ states and $\lambda=\lambda_{\min}(G_L)$. By (2), $L^{\otimes m}$ is independent and closed, with $k^m$ states and $\lambda_{\min}=\lambda^m$. The hypothesis gives $\lambda^m\ge A^{-1}k^{-Cm}$, that is $\lambda k^{C}\ge A^{-1/m}$ for every $m$. Letting $m\to\infty$ gives $\lambda\ge k^{-C}$. For $k=1$ the claim is $\lambda=1\ge1$.

**(4).** $|\langle0^3|{+}^3\rangle|=2^{-3/2}$, so the Gram matrix has eigenvalues $1\pm2^{-3/2}$. By S43821(2) with $j=3$, the span holds no stabilizer ray besides the two, so the pair is closed. For an independent closed list $L$ there is exactly one basis of $V_L$ made of unit stabilizer states lying in $V_L$, up to order and phases: the list itself, by closedness and $\dim V_L=k$. Phases conjugate $G_L$ by a diagonal unitary and do not change its eigenvalues. So S43822 with $(A,C)$ requires $\lambda_{\min}(G_L)\ge A^{-1}k^{-C}$ on such lists, and (3) turns this into $\lambda_{\min}(G_L)\ge k^{-C}$. With the pair, $k=2$ gives $C\ge\log_2(1/(1-2^{-3/2}))$.

**(5).** The list $(a,b)$ is independent and closed by (4). The full grid $(a,b)^{\otimes m}=(w_u)_{u\in\{0,1\}^m}$ is independent and closed by (2) applied $m-1$ times, and every word list is a sublist of it, hence independent and closed by (1). Its Gram entry is $\prod_i\langle x_i|y_i\rangle$, which is $1$ at agreeing letters and $\mu$ (real) at differing ones, so $K_W(u,v)=\mu^{d(u,v)}$.

For the star, put $c_0=1$ and $c_{e_i}=-1/(\mu d)$. Then:
- $\|c\|^2=1+\frac1{\mu^2d}$;
- $c^*K_Wc=1+d\cdot\frac1{\mu^2d^2}+2\sum_ic_0c_{e_i}\mu+\sum_{i\ne j}c_{e_i}c_{e_j}\mu^2=1+\frac1{\mu^2d}-2+\frac{d-1}d=\frac{1-\mu^2}{\mu^2d}$, using $d(0,e_i)=1$ and $d(e_i,e_j)=2$.

The Rayleigh quotient is $\frac{1-\mu^2}{1+\mu^2d}$. With $\mu^2=\frac18$ this is $\frac7{8+d}$.

By (3)-(4), a positive answer with $(A,C)$ forces $\frac7{8+d}\ge(d+1)^{-C}$ for every $d\ge1$, i.e. $C\ge\log\frac{8+d}7/\log(d+1)$. The right side tends to $1$ as $d\to\infty$, so $C\ge1$.
