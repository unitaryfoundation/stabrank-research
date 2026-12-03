# EXPFLOOR holds for all stabilizer lists, through the Barnes-Wall lattice

## Setup

- Write $\varphi=1+i$, so that $|\varphi|^2=2$, $\varphi^2=2i$ and $2/\varphi=1-i$.
- Every unit $\gamma\in\{\pm1,\pm i\}$ satisfies $\gamma-1\in\varphi\mathbb Z[i]$, since $1-i=-i\varphi$.
- Split $\mathbb C^{2^{n+1}}=\mathbb C^2\otimes\mathbb C^{2^n}$ at the first qubit, and write $(u,w)$ for $|0\rangle\otimes u+|1\rangle\otimes w$.
- Norms are Euclidean.

**Definition.** $L_0=\mathbb Z[i]\subset\mathbb C$, and
$$L_{n+1}=\big\{2^{-1/2}(u,\,u+\varphi v):\ u,v\in L_n\big\}\subset\mathbb C^{2^{n+1}}.$$
By induction each $L_n$ is a $\mathbb Z[i]$-submodule of $\mathbb C^{2^n}$, because the map $(u,v)\mapsto2^{-1/2}(u,u+\varphi v)$ is $\mathbb Z[i]$-linear. Up to scaling, $L_n$ is the complex Barnes-Wall lattice, but nothing below uses that.

## Lemma A

1. **(Minimum.)** Every nonzero $x\in L_n$ has $\|x\|\ge1$.
2. **(Paulis.)** Every $n$-qubit Pauli operator $P$, meaning a product of $X_j$, $Z_j$ and $iI$, satisfies $PL_n=L_n$ and $(P-I)L_n\subseteq\varphi L_n$.
3. **(Stabilizer states.)** For every unit stabilizer state $s$ on $n$ qubits there is $\omega\in\mathbb C$ with $|\omega|=1$ and $\omega s\in L_n$. For $n=0$, a stabilizer state means a unit complex number.

**Proof of 1.**
- $L_0=\mathbb Z[i]$ has minimum 1.
- Let $x=2^{-1/2}(u,u+\varphi v)\ne0$. Then $2\|x\|^2=\|u\|^2+\|u+\varphi v\|^2$. We show this is at least 2, using the induction hypothesis on $L_n\ni u,\,v,\,u+\varphi v$.
  - If $v=0$, then $u\ne0$, and the sum is $2\|u\|^2\ge2$.
  - If $u=0$, the sum is $\|\varphi v\|^2=2\|v\|^2\ge2$.
  - If $u+\varphi v=0$ and $v\ne0$, the sum is $\|u\|^2=2\|v\|^2\ge2$.
  - Otherwise $u$ and $u+\varphi v$ are both nonzero, and the sum is at least $1+1$.

**Proof of 2.**
- Let $\mathcal P_n$ be the set of invertible $\mathbb Z[i]$-linear maps $P$ with $PL_n\subseteq L_n$, $P^{-1}L_n\subseteq L_n$ and $(P-I)L_n\subseteq\varphi L_n$.
- $\mathcal P_n$ is closed under products. Indeed $AB-I=A(B-I)+(A-I)$, and $A(\varphi L_n)=\varphi AL_n\subseteq\varphi L_n$. It is also closed under inverses, since $P^{-1}-I=-P^{-1}(P-I)$.
- So it suffices to check the generators.
- **$iI$:** $i-1\in\varphi\mathbb Z[i]$.
- The base case $n=0$ has only $iI$. In the step to $n+1$, write $x=2^{-1/2}(u,u+\varphi v)$ with $u,v\in L_n$.
- **A Pauli $Q$ on qubits $2,\dots,n+1$:** $Qx=2^{-1/2}(Qu,\,Qu+\varphi Qv)\in L_{n+1}$. By induction $(Q-I)u=\varphi u'$ and $(Q-I)v=\varphi v'$ with $u',v'\in L_n$. So $(Q-I)x=\varphi\cdot2^{-1/2}(u',u'+\varphi v')$.
- **$X_1$:** $X_1x=2^{-1/2}(u+\varphi v,\,u)$, which is of the form $2^{-1/2}(u',u'+\varphi v')$ with $u'=u+\varphi v$ and $v'=-v$.
  - Also $(X_1-I)x=2^{-1/2}(\varphi v,-\varphi v)=\varphi\cdot2^{-1/2}(v,\,v+\varphi v'')$ with $v''=-(1-i)v\in L_n$, because $\varphi v''=-2v$.
- **$Z_1$:** $Z_1x=2^{-1/2}(u,-u-\varphi v)=2^{-1/2}(u,\,u+\varphi v')$ with $v'=-(1-i)u-v$.
  - Also $(Z_1-I)x=2^{-1/2}(0,-2(u+\varphi v))=\varphi\cdot2^{-1/2}(0,\,0+\varphi v'')$ with $v''=i(u+\varphi v)$, because $\varphi^2v''=2i\cdot i(u+\varphi v)=-2(u+\varphi v)$.
- In each case the inverse is again a generator up to the unit $-1$. So every generator lies in $\mathcal P_{n+1}$.

**Proof of 3.** Induction on $n$. For $n=0$, take $\omega=\bar s$. Let $s=(a,b)$ be a unit stabilizer state on $n+1$ qubits, with stabilizer group $S$.

*Two standard facts.*
- (F1) If $(I+Z_1)s\ne0$, then $|0\rangle\otimes a$ is a multiple of a stabilizer state. That is, $a/\|a\|$ is a stabilizer state on $n$ qubits, and likewise for $b$. This is Gottesman–Knill: a Pauli measurement maps stabilizer states to stabilizer states.
- (F2) If $\pm Z_1\notin S$, then some $g\in S$ acts as $X$ or $Y$ on qubit 1.
  - Otherwise $Z_1$ commutes with all of $S$.
  - $S$ is a maximal abelian group of Hermitian Paulis without $-I$, so then $\pm Z_1\in S$.

*Case $Z_1\in S$.* Then $s=(a',0)$ with $a'$ a unit stabilizer state, and by induction $\omega a'\in L_n$.
- Put $\omega'=\varphi\omega/\sqrt2$, so $|\omega'|=1$.
- Then $\omega's=2^{-1/2}(u,u+\varphi v)$ with $u=\varphi\omega a'\in L_n$ and $v=-\omega a'\in L_n$.
- Check: $u+\varphi v=0$, and $2^{-1/2}u=\omega'a'$.

*Case $-Z_1\in S$.* Then $s=(0,b')$. With $\omega'=\varphi\omega/\sqrt2$, $\omega's=2^{-1/2}(0,0+\varphi v)$ with $v=\omega b'\in L_n$.

*Case $\pm Z_1\notin S$.* Take $g$ from (F2).
- If $g=X_1\otimes Q$, then $gs=s$ gives $b=Qa$.
- If $g=Y_1\otimes Q$, it gives $b=iQa$, using $Y|0\rangle=i|1\rangle$ and $Y|1\rangle=-i|0\rangle$.
- Here $Q$ is a Hermitian Pauli up to sign, so $b=\gamma Pa$ with $P$ a product of $X_j,Z_j$ (and $i$'s) and $\gamma\in\{\pm1,\pm i\}$.
- Then $\|a\|=\|b\|$ and $\|a\|^2+\|b\|^2=1$, so $a=a'/\sqrt2$ with $\|a'\|=1$. By (F1), $a'$ is a stabilizer state, and by induction $\omega a'\in L_n$ for some unit $\omega$.
- Now $\omega s=2^{-1/2}(u,u+\varphi v)$ with $u=\omega a'\in L_n$ and
$$v=\frac{\gamma P(\omega a')-\omega a'}{\varphi}=\frac{\gamma-1}{\varphi}P(\omega a')+\frac{(P-I)(\omega a')}{\varphi}.$$
- Both terms lie in $L_n$, by part 2 and $\gamma-1\in\varphi\mathbb Z[i]$. $\square$

## Theorem B

Let $s_1,\dots,s_k$ be linearly independent unit stabilizer states on $n$ qubits, with Gram matrix $G=(\langle s_j|s_l\rangle)$. Then
$$\det G\ \ge\ \frac{\pi^k}{4^k\,k!}\qquad\text{and}\qquad\lambda_{\min}(G)\ \ge\ \frac{\pi^k}{e\,4^k\,k!}\ \ge\ e^{-1}\Big(\frac{\pi}{4k}\Big)^k,$$
uniformly in $n$.

**Proof.** NORM-BASED.
1. **The lattice.** By Lemma A(3), choose units $\omega_j$ with $v_j=\omega_js_j\in L_n$.
   - View $\mathbb C^{2^n}$ as a real space with inner product $\mathrm{Re}\langle x|y\rangle$.
   - The $2k$ vectors $v_j$ and $iv_j$ are $\mathbb R$-linearly independent: a real relation is a complex relation among the $v_j$.
   - So $\Lambda=\mathbb Z\{v_j,iv_j\}$ is a lattice of rank $2k$ in their real span $E$.
   - $\Lambda\subseteq L_n$, because $L_n$ is a $\mathbb Z[i]$-module. By Lemma A(1), every nonzero vector of $\Lambda$ has norm at least 1.
2. **Minkowski.** The open unit ball of $E$ is convex and symmetric, with volume $V_{2k}=\pi^k/k!$, and it contains no nonzero point of $\Lambda$. Minkowski's convex body theorem therefore gives $V_{2k}\le2^{2k}\,\mathrm{covol}(\Lambda)$.
3. **The covolume.**
   - $\mathrm{covol}(\Lambda)^2$ is the determinant of the real Gram matrix of the generators, which is $\begin{pmatrix}\mathrm{Re}\,G'&-\mathrm{Im}\,G'\\ \mathrm{Im}\,G'&\mathrm{Re}\,G'\end{pmatrix}$ with $G'=D^*GD$ and $D=\mathrm{diag}(\omega_j)$.
   - This is the realification of the Hermitian matrix $G'$. Its eigenvalues are those of $G'$, each twice, so its determinant is $(\det G')^2=(\det G)^2$.
   - Hence $\det G=\mathrm{covol}(\Lambda)\ge\pi^k/(4^kk!)$.
4. **The eigenvalue.**
   - For $k=1$, $G=(1)$.
   - For $k\ge2$, the eigenvalues are positive and sum to $\mathrm{tr}\,G=k$. So the other $k-1$ eigenvalues have product at most $(k/(k-1))^{k-1}<e$, and $\lambda_{\min}\ge\det G/e$.
   - Finally $k!\le k^k$. $\square$

**In the form of [[S44780]].**
- Since $\log_2k\le k-1$, we get $k\log_2(4k/\pi)+\log_2e\le k^2-0.65k+1.45\le3k^2$.
- So $\lambda_{\min}(G)\ge2^{-3k^2}$: EXPFLOOR holds with $A=3$, $C=2$.
- More precisely, $\log_2(1/\lambda_{\min})\le k\log_2k+0.35k+1.45$.
- Against the examples of [[S44580]], which have $\lambda_{\min}\le1/(2^k-1)$, the optimal exponent lies between $k-1$ and $k\log_2k+O(k)$.

## Relation to the literature (searched 2026-12-03)

- **Kalra and Sinha** (arXiv:2503.04101, v3 of July 2026, accepted in Quantum), Theorem 1. If $|\phi\rangle=\sum_{j\le k}c_j|s_j\rangle$ is a unit vector and the $s_j$ are linearly independent stabilizer states, then $\|c\|_1\le\sqrt e\,(2k)^{(2k+1)/2}$.
  - Since $\max_{\|\phi\|=1}\|c\|_2^2=1/\lambda_{\min}(G)$ and $\|c\|_2\le\|c\|_1$, this already gives $\lambda_{\min}(G)\ge e^{-1}(2k)^{-(2k+1)}$, uniformly in $n$.
  - So [[S44780]] is answered in the literature.
  - Their proof is the same mechanism: Minkowski's theorem on the lattice generated by the $s_j$ and $is_j$.
  - Its input is the theorem of Kliuchnikov and Schönnenbeck (2024) that the stabilizer states are, up to phase, the minimal vectors of the Barnes-Wall lattice.
- **Mehraban and Tahmasbi** (arXiv:2410.24202), Lemma 4.1. They prove $\lambda_k^*>0$ by compactness, with no explicit bound. They conjecture $\lambda_k^*\ge2^{-k}/C$. That linear exponent is still open: it would match [[S44580]].
- **What this file adds.**
  - A self-contained proof. The lattice is built by the $(u,u+\varphi v)$ recursion, and the containment of the stabilizer states and the Pauli congruence $(P-I)L_n\subseteq\varphi L_n$ are proved by induction, not imported.
  - The constant $\pi^k/(e4^kk!)$, in place of $e^{-1}(2k)^{-(2k+1)}$.
  - In the ledger, this replaces the doubly exponential floor of [[S44621]] and makes the code route [[S44783]] unnecessary for EXPFLOOR.
