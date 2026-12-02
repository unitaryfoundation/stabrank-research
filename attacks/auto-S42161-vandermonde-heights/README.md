# auto-S42161-vandermonde-heights (agent A, run 4)

Card attacked: [[S42161]] (cheap $T$-synthesis of a Hamming-ball cover state), which gives $c_T>0.014$ ([[S41810]]) through [[S42164]].

Reserved ids: S42047 to S42079 (agent A).

## Claim

1. Vandermonde route. The exact ball indicator, and every function of the Hamming weight, is a sum of product states $|1\rangle^{S}\otimes P_\lambda^{\otimes S^c}$ with $P_\lambda=|0\rangle+\lambda|1\rangle$ (confluent Vandermonde). With [[S42163]] this turns cheap synthesis of the single-qubit power states $P_\lambda^{\otimes l}$ into a lower bound on $c_T$, with an explicit loss from the number of terms.
2. Height barrier. A vector made from $m$ $T$ states by Clifford gates, stabilizer ancillas and Pauli postselection has absolute Weil height at most $2^m$. So the amortised $T$-cost of $P_\lambda^{\otimes l}$ is at least $\log_2H(\lambda)$, and only finitely many $\lambda\in\mathbb Q(\zeta_8)$ are cheap (Northcott). Count them and decide whether the route can reach $0.014$.

Work, results and referee reports go in this directory.

## Results (proof file `README.md#01-vandermonde-heights`)

- S42047 (theorem): Vandermonde reduction. If finitely many $\lambda$ with rates $r(\lambda)$ and weights $\delta_\lambda$ satisfy $\sum\delta_\lambda>1-\alpha\theta$ and $h(\delta_\lambda)+c\,r(\lambda)<A$, then $c_T\ge c$.
- S42052 (theorem; supersedes S42048, whose height formula omitted the finite places): $r(\lambda)<\infty$ only for $\lambda\in\mathbb Q(\zeta_8)$. For non-stabilizer $\lambda$, $r(\lambda)\ge\max(1,\log_2H(\lambda))$: Weil height of stabilizer outputs is at most $2^m$, and stabilizer nullity is monotone. The 12 Clifford images of $T$ have rate exactly 1.
- S42049 (barrier): every symmetric Vandermonde certificate for $c\ge0.014$ has $c<0.01736$ and uses at least 457 values with $1<r<1.6415$.
- S42050 (question Q RATES) and S42051 (reduction S42050 $\Rightarrow$ S41810).

Census (`uv run --with numpy python attacks/auto-S42161-vandermonde-heights/height_count.py 1.6415 0.014`, under a second):

```
stabilizer lambda found (without 0): 5
height-1 points without 0: 9
log2H <= 0.500: N =     57  S_height = 0.09364  S_rate = 0.05079
log2H <= 1.000: N =    329  S_height = 0.36211  S_rate = 0.25779
log2H <= 1.250: N =   1913  S_height = 1.30363  S_rate = 1.19931
log2H <= 1.625: N =  16377  S_height = 3.24704  S_rate = 3.14271
nonstabilizer lambda with H <= 2: 324; their budget at c: 0.24657; stabilizer budget 0.01122; one rate-1 lambda gives 0.000761
necessary 1-2*alpha*theta = 0.60528: ceiling c* = 0.017359 (valid if A/c* <= tau, A/c* = 1.3239)
sufficient 1-alpha*theta = 0.80264: ceiling c* = 0.016764 (valid if A/c* <= tau, A/c* = 1.3709)
```

(`S_rate` uses $\rho=0$ on stabilizer values and $\max(1,\log_2H)$ elsewhere; the full output lists every step of $1/8$.)

Verdict on S42161. The route does not answer S42161: it needs $\delta_\lambda\to0$, hence infinitely many $\lambda$, while only finitely many have bounded rate (Northcott). It bypasses S42161 through S42163 directly. Heights and nullity cap the route at $0.01736$, so they do not bar $0.014$. Reaching $0.014$ needs hundreds of $\lambda$ with amortised exact rate in $(1,1.6415)$; only 12 values with rate below 2 are known. Does not move S41800 or S41810.

# 01-vandermonde-heights

## Vandermonde route to ball-cover states, and what heights say about it

Notation of [[S42163]]: $\theta=42895/10^5$, $\alpha=46010/10^5$, $t=t_K=\lfloor\alpha\lfloor\theta K\rfloor\rfloor$, $\beta=h_2(\alpha\theta)=0.716616\ldots$, $A=0.02298134$. $h=h_2$ is the binary entropy, $h^{-1}:[0,1]\to[0,1/2]$ its inverse. $c_T=\lim_n\frac1n\log_2\chi(T^{\otimes n})$, a limit and an infimum by submultiplicativity ([[S0300]]).

**Stabilizer maps.** A *stabilizer map* from $m$ qubits to $l$ qubits is $\Phi(v)=(I_l\otimes\langle0^a|)\,C\,(v\otimes|0^b\rangle)$ with $C$ a Clifford on $m+b=l+a$ qubits. Stabilizer ancillas, Clifford gates and postselected Pauli measurements compose to maps of this form: a postselected Pauli outcome is $D(|0\rangle\langle0|_q\otimes I)D^\dagger$ with $D$ Clifford; write $|0\rangle\langle0|_q$ as "postselect qubit $q$ on $\langle0|$, then prepare a fresh $|0\rangle$ as qubit $q$"; fresh preparations move to the input as $|0^b\rangle$, postselected wires are never touched again so their $\langle0|$ move to the output as $\langle0^a|$, and stabilizer ancillas are $|0\rangle$ followed by a Clifford. They send stabilizer states to multiples of stabilizer states or to $0$, so $\chi(\Phi v)\le\chi(v)$.

**Power states and rates.** For $\lambda\in\mathbb C$ let $P_\lambda=|0\rangle+\lambda|1\rangle$, and $P_\infty=|1\rangle$. Let $m_l(\lambda)\in\mathbb Z_{\ge0}\cup\{\infty\}$ be the least $m$ such that $P_\lambda^{\otimes l}$ is a nonzero multiple of $\Phi(T^{\otimes m})$ for a stabilizer map $\Phi$. Postselecting the last qubit of $P_\lambda^{\otimes(l+1)}$ on $\langle0|$ (on $\langle1|$ for $\lambda=\infty$) leaves $P_\lambda^{\otimes l}$, so $m_l\le m_{l+1}$, and $m_1<\infty$ forces $m_l\le lm_1<\infty$; hence either every $m_l$ is finite or every $m_l$ is infinite (then $r(\lambda)=\infty$). In the finite case, tensoring maps gives $m_{l+l'}\le m_l+m_{l'}$, so (Fekete) the *rate* $r(\lambda)=\lim_l m_l/l=\inf_l m_l/l$ exists in $[0,\infty]$, and $m_l\le(r(\lambda)+\varepsilon)l+C_\varepsilon$ for all $l$.

### 1. The Vandermonde decomposition (card S42047)

For $\lambda\in\mathbb C$ and $k\ge0$ put $\varphi_{\lambda,k}(w)=\binom wk\lambda^{w-k}$ on $w\in\{0,\dots,K\}$ (with $0^0=1$, so $\varphi_{0,k}(w)=[w=k]$).

**Lemma 1.1 (product form).** $\sum_{S\subseteq[K],\,|S|=k}|1\rangle^{S}\otimes P_\lambda^{\otimes S^c}=\sum_x\varphi_{\lambda,k}(|x|)\,|x\rangle$.

*Proof.* The term $S$ has amplitude at $x$ equal to $[S\subseteq x]\,\lambda^{|x|-k}$ (each $i\in S^c$ contributes $1$ if $x_i=0$ and $\lambda$ if $x_i=1$). Summing over the $\binom{|x|}k$ sets $S\subseteq x$ gives $\varphi_{\lambda,k}(|x|)$. $\square$

**Lemma 1.2 (confluent Vandermonde).** Let $\Lambda\subset\mathbb C$ be finite, $d_\lambda\ge0$ integers with $\sum_\lambda d_\lambda=N+1$. The functions $\varphi_{\lambda,k}$ ($\lambda\in\Lambda$, $k<d_\lambda$) restricted to $\{0,\dots,N\}$ are a basis of $\mathbb C^{\{0..N\}}$.

*Proof.* $\sum_{w\ge0}\varphi_{\lambda,k}(w)z^w=z^k/(1-\lambda z)^{k+1}$. If $g=\sum a_{\lambda,k}\varphi_{\lambda,k}$ vanishes on $\{0..N\}$, then $G(z)=\sum a_{\lambda,k}z^k/(1-\lambda z)^{k+1}=Q(z)/\prod_\lambda(1-\lambda z)^{d_\lambda}$ with $\deg Q\le N$ (the term $(\lambda,k)$ contributes $z^k(1-\lambda z)^{d_\lambda-1-k}\prod_{\mu\ne\lambda}(1-\mu z)^{d_\mu}$, of degree $\le N$), and $G=O(z^{N+1})$, so $Q=O(z^{N+1})$, so $Q=0$. For fixed $\lambda\ne0$ the functions $z^k/(1-\lambda z)^{k+1}$, $k<d_\lambda$, are a unitriangular (up to the factors $\lambda^{-k}$) combination of $(1-\lambda z)^{-j}$, $j=1..d_\lambda$, via $z=(1-(1-\lambda z))/\lambda$; for $\lambda=0$ they are $z^k$. Partial fractions with distinct poles are independent, so all $a_{\lambda,k}=0$. Count: $N+1$ functions. $\square$

**Theorem 1.3.** Let $\Lambda\subset\mathbb C$ be finite, $c>0$, and $\delta_\lambda\in[0,1/2)$ ($\lambda\in\Lambda$) with
$$\textstyle\sum_\lambda\delta_\lambda>1-\alpha\theta\qquad\text{and}\qquad h(\delta_\lambda)+c\,r(\lambda)<A\ \text{ for every }\lambda\in\Lambda .$$
Then $c_T\ge c$.

*Proof.* Suppose $c_T<c$. Pick $\varepsilon>0$ with $\varepsilon<1/2-\max_\lambda\delta_\lambda$ and $h(\delta_\lambda+\varepsilon)+c(r(\lambda)+\varepsilon)<A-\varepsilon$ for all $\lambda$ (strict inequalities, $h$ continuous; every $r(\lambda)$ is finite). Let $K$ be even and large, $N=K-t$, and $d_\lambda=\lceil\delta_\lambda K\rceil+1$. Since $t\ge\alpha\theta K-2$, $\sum d_\lambda\ge(\sum\delta_\lambda)K>N+1$ for large $K$; lower some $d_\lambda$ so that $\sum d_\lambda=N+1$. By Lemma 1.2 there are $a_{\lambda,k}$ with $f:=\sum a_{\lambda,k}\varphi_{\lambda,k}$ equal to $1$ on $\{0..t\}$ and $0$ on $\{t+1..N\}$. Put $\psi_K=\sum_xf(|x|)|x\rangle$. It is nonzero on the ball of radius $t$, and its support lies in $B(K,t)\cup\{|x|>K-t\}$, of size $\le2|B(K,t)|$. As $t/K\le\alpha\theta<1/2$, $|B(K,t)|\le\frac{1-p}{1-2p}\binom Kt\le O(K^{-1/2})\,2^{h(t/K)K}\le O(K^{-1/2})2^{\beta K}$ with $p=t/K$, so the support is at most $2^{\beta K}$ for large $K$. By [[S42163]], $\log_2\chi(\psi_K)\ge AK-C\log_2K$.

By Lemma 1.1, $\psi_K=\sum_{\lambda,k}a_{\lambda,k}\sum_{|S|=k}|1\rangle^S\otimes P_\lambda^{\otimes(K-k)}$ (qubits reordered). Each $P_\lambda^{\otimes(K-k)}$ is a multiple of $\Phi(T^{\otimes m})$ with $m\le(r(\lambda)+\varepsilon)K+C_\varepsilon$, and $|1\rangle^S\otimes\cdot$ is a stabilizer map, so its rank is at most $\chi(T^{\otimes m})\le C'2^{cm}$ (as $c>c_T$ and $c_T$ is a limit). Hence, using $\sum_{k<d}\binom Kk\le2^{h(d/K)K}$ for $d/K\le1/2$ and $d_\lambda/K\le\delta_\lambda+\varepsilon$ for large $K$,
$$\chi(\psi_K)\le\sum_\lambda2^{h(\delta_\lambda+\varepsilon)K}\,C''2^{c(r(\lambda)+\varepsilon)K}\le|\Lambda|\,C''\,2^{(A-\varepsilon)K},$$
which contradicts the lower bound for large $K$. $\square$

*Remarks.* (i) $\lambda=0$ has $r=0$ and gives the computational-basis decomposition; it can carry only $\delta_0<h^{-1}(A)=0.0022441$. (ii) $\lambda=\infty$ gives functions supported on the top layers and is useless here. (iii) The theorem answers [[S42161]] only when the number of terms is $2^{o(K)}$, which needs $\delta_\lambda\to0$, i.e. infinitely many $\lambda$; it bypasses [[S42161]] and uses [[S42163]] directly, with the loss $h(\delta_\lambda)$.

### 2. Lower bounds on the rate (card S42052, which supersedes S42048)

$\mathbb K=\mathbb Q(\zeta_8)$, $\omega=\zeta_8=e^{i\pi/4}$, $[\mathbb K:\mathbb Q]=4$, ring of integers $\mathbb Z[\omega]$. Its four embeddings $\sigma_j:\omega\mapsto\omega^j$ ($j=1,3,5,7$) form two complex places. The absolute height of $a=[a_0:\dots:a_M]\in\mathbb P^M(\mathbb K)$ is $H(a)=\prod_v\max_i|a_i|_v^{d_v/4}$ (product formula: independent of scaling). For $\lambda\in\mathbb K$, $H(\lambda)=H([1:\lambda])=\prod_v\max(1,|\lambda|_v)^{d_v/4}$ over all places, finite ones included; $H(\infty)=1$. If $\lambda=\alpha/\beta$ with $\alpha,\beta\in\mathbb Z[\omega]$ coprime ($\mathbb Z[\omega]$ is a PID), then $H(\lambda)^4=\prod_j\max(|\sigma_j\alpha|,|\sigma_j\beta|)$ (this is what `height_count.py` computes). Note that $\prod_j\max(1,|\sigma_j\lambda|)^{1/4}$ alone is not the Weil height when $\lambda\notin\mathbb Z[\omega]$ (for $\lambda=1/2$ it is $1$, while $H(1/2)=2$). Standard facts: $H(\lambda^l)=H(\lambda)^l$; deleting coordinates (not all of the nonzero ones) does not raise $H$; if all $a_i\in\mathbb Z[\omega]$ the finite places contribute $\le1$, so $H(a)\le\prod_j\max_i|\sigma_ja_i|^{1/4}$.

**Proposition 2.1 (height of stabilizer outputs).** If $v=\Phi(T^{\otimes m})\ne0$ for a stabilizer map $\Phi$, then $v$ is a scalar multiple of a vector $a$ with coordinates in $\mathbb Z[\omega]$ and $|\sigma_j(a_y)|\le2^m$ for all $y,j$. Hence $[v]\in\mathbb P(\mathbb K)$ and $H([v])\le2^m$.

*Proof.* Write $\Phi(v)=(I\otimes\langle0^a|)C(v\otimes|0^b\rangle)$. For a basis vector $|x\rangle$, $C|x\rangle=(CX^xC^\dagger)C|0\rangle=Q_xC|0\rangle$ with $Q_x$ a Hermitian Pauli, a monomial matrix with nonzero entries in $\{\pm1,\pm i\}$. The nonzero amplitudes of the stabilizer state $C|0\rangle$ are $e^{i\phi}2^{-g/2}i^{q}$ for one phase $\phi$ and one $g$. So every entry $\langle u|C|x\rangle$ lies in $e^{i\phi}2^{-g/2}\{0,\pm1,\pm i\}$. With $T^{\otimes m}=2^{-m/2}\sum_{x\in\{0,1\}^m}\omega^{|x|}|x\rangle$,
$$\langle y|v\rangle=e^{i\phi}2^{-(m+g)/2}a_y,\qquad a_y=\sum_{x}\omega^{|x|}\epsilon_{x,y},\ \epsilon_{x,y}\in\{0,\pm1,\pm i\}.$$
Each $a_y$ is a sum of at most $2^m$ roots of unity, and so is each conjugate $\sigma_j(a_y)$. $\square$

**Proposition 2.2 (rates).** (a) $r(\lambda)<\infty$ only if $\lambda\in\mathbb K\cup\{\infty\}$. (b) $r(\lambda)=0$ for the six stabilizer values $\lambda\in\{0,\infty,\pm1,\pm i\}$. (c) For every other $\lambda\in\mathbb K$, $r(\lambda)\ge\max(1,\log_2H(\lambda))$. (d) $r(\lambda)=1$ for the twelve values $\omega^{\pm1},\omega^{\pm3},\ \pm(\sqrt2\pm1),\ \pm i(\sqrt2\pm1)$ (the single-qubit Clifford images of $|T\rangle$).

*Proof.* (a) If $P_\lambda^{\otimes l}\propto\Phi(T^{\otimes m})$ with $\lambda\ne\infty$, the coordinates at $0^l$ and $10^{l-1}$ are $c$ and $c\lambda$ with $c\neq0$, and by Prop. 2.1 their ratio $\lambda$ lies in $\mathbb K$. (b) $P_\lambda$ is a stabilizer state, prepared with $m=0$. (c) Height: the coordinates at $0^l$ and $1^l$ are $c,c\lambda^l$, so $H(\lambda)^l=H([1:\lambda^l])\le H([v])\le2^{m}$, and $m_l\ge l\log_2H(\lambda)$. Nullity: the stabilizer nullity $\nu(\psi)=n-\log_2|\mathrm{Stab}(\psi)|$ ($\mathrm{Stab}$ = Pauli operators with $P\psi=\psi$) does not increase under stabilizer operations including postselected Pauli measurements, and $\nu(T^{\otimes m})=m$ (Beverland, Campbell, Howard, Kliuchnikov, arXiv:1904.01124; in the ledger, every output on $m$ copies has $\nu\le m$ by [[S42089]] part 1). (Phased elements $\pm i P$ fix no nonzero vector, so the convention for $\mathrm{Stab}$ is immaterial.) If $\pm\bigotimes_iP_i$ fixes $P_\lambda^{\otimes l}$ then each $P_i$ has $P_\lambda$ as an eigenvector, so $P_i\propto I$ because $P_\lambda$ is not a stabilizer state; hence $\nu(P_\lambda^{\otimes l})=l$ and $m_l\ge l$. (d) The single-qubit Clifford group acts on the Bloch sphere as the rotation group of the octahedron, transitively on the twelve edge midpoints, so $P_\lambda\propto V|T\rangle$ for a single-qubit Clifford $V$ (Bloch vectors $(\pm1,\pm1,0)/\sqrt2$, $(\pm1,0,\pm1)/\sqrt2$, $(0,\pm1,\pm1)/\sqrt2$, $\lambda=(x+iy)/(1+z)$), so $m_l\le l$; and $m_l\ge l$ by (c). $\square$

The height bound is useless for the four values $\omega^{\pm1},\omega^{\pm3}$ (height 1); nullity is what gives $r\ge1$ there. For $\pm(\sqrt2\pm1)$ the height bound gives $r\ge\log_2(1+\sqrt2)/2=0.6358$.

### 3. A ceiling for the symmetric Vandermonde route (card S42049)

For $\lambda=\infty$ put $\varphi_{\infty,k}(w)=[w=K-k]$ (the analogue of Lemma 1.1 with $|0\rangle^S\otimes|1\rangle^{S^c}$).

**Lemma 3.1.** Let $\Lambda\subset\mathbb C\cup\{\infty\}$ be finite and $f=\sum_{\lambda\in\Lambda,k<d_\lambda}a_{\lambda,k}\varphi_{\lambda,k}$ on $\{0..K\}$. Let $u<a\le b\le K$ be integers with $f(u)\ne0$, $f(w)=0$ for $a\le w\le b$, $d_0\le u$ and $d_\infty\le K-b$. Then $D':=\sum_{\lambda\notin\{0,\infty\}}d_\lambda\ge b-a+2$.

*Proof.* Let $E=\sum_{\lambda\notin\{0,\infty\}}\sum_ka_{\lambda,k}\binom wk\lambda^{w-k}$, defined for all $w\in\mathbb Z$ ($\binom wk$ as a polynomial in $w$). It satisfies the linear recurrence with characteristic polynomial $\prod_{\lambda\notin\{0,\infty\}}(x-\lambda)^{d_\lambda}$, of order $D'$ and with nonzero constant term, so it runs both ways. The $0$-part is supported on $w<d_0\le u$ and the $\infty$-part on $w>K-d_\infty\ge b$; both vanish at $u$ and on $W=\{a,\dots,b\}$, so $E=f=0$ on $W$. If $D'\le|W|=b-a+1$, then $E\equiv0$ on $\mathbb Z$ and $f(u)=0$, a contradiction. $\square$

**Lemma 3.2.** If $\psi=\sum_xf(|x|)|x\rangle$ has at most $2^{\beta K}$ nonzero amplitudes, then $f(w)=0$ for $t+s_K\le w\le K-t-s_K$, with $s_K=\lceil\log_2(32(K+1))\rceil+1$, for large even $K$.

*Proof.* $t/K\ge\alpha\theta-2/K$ and $h'\le2.1$ near $\alpha\theta$ give $\binom Kt\ge2^{h(t/K)K}/(K+1)\ge2^{\beta K}/(32(K+1))$. For $0\le j\le K/10$, $\binom K{t+j}/\binom Kt=\prod_{i<j}\frac{K-t-i}{t+i+1}\ge2^j$. So $\binom Kw>2^{\beta K}$ on the stated range (symmetrically near $K-t$; the middle layers are larger still), and a nonzero layer there would exceed the support bound. $\square$

**Definition.** A *symmetric Vandermonde certificate for $c$* is a finite $\Lambda\subset\mathbb C\cup\{\infty\}$ together with, for infinitely many even $K$, integers $d_\lambda(K)\ge0$ and a function $f_K$ in the span of $\{\varphi_{\lambda,k}:k<d_\lambda(K)\}$ such that $\psi_K=\sum_xf_K(|x|)|x\rangle$ satisfies the hypotheses of [[S42163]], and such that $\delta_\lambda:=\limsup_Kd_\lambda(K)/K$ satisfies $\delta_\lambda\le1/2$ and $h(\delta_\lambda)+c\,r(\lambda)\le A$ for each $\lambda\in\Lambda$. (This is what the counting in Theorem 1.3 needs in order to give $c_T\ge c$; Theorem 1.3 produces one when the inequalities there hold.)

**Theorem 3.3.** If a symmetric Vandermonde certificate for $c\ge0.014$ exists, then
(a) $\sum_{\lambda\in\Lambda\setminus\{0,\infty\}}\delta_\lambda\ge1-2\alpha\theta=0.605280\ldots$, hence $\sum_{\lambda\in\Lambda\setminus\{0,\infty\}}h^{-1}\big((A-c\,r(\lambda))_+\big)\ge1-2\alpha\theta$;
(b) $\Lambda$ contains at least $457$ values $\lambda\in\mathbb Q(\zeta_8)$ with $1<r(\lambda)<A/c\le1.6415$;
(c) $c<0.01736$.

*Proof.* (a) $h(\delta_0)\le A$ gives $\delta_0\le0.00225<\alpha\theta$, and likewise for $\infty$, so for large $K$ in the sequence $d_0\le t$ and $d_\infty\le t+s_K$. $\psi_K$ is nonzero at weight $t$, and by Lemma 3.2 $f_K$ vanishes on $[t+s_K,K-t-s_K]$; Lemma 3.1 with $u=t$, $a=t+s_K$, $b=K-t-s_K$ gives $\sum_{\lambda\notin\{0,\infty\}}d_\lambda(K)\ge K-2t-2s_K+2$. Divide by $K$, take limsup and use $\limsup\sum\le\sum\limsup$. The second form follows from $\delta_\lambda\le h^{-1}((A-c\,r(\lambda))_+)$.
(b),(c) By Prop. 2.2, every $\lambda$ with $r(\lambda)<\infty$ lies in $\mathbb K$, and $r(\lambda)\ge\rho(\lambda)$ where $\rho=0$ on the stabilizer values and $\rho=\max(1,\log_2H)$ elsewhere. `height_count.py` enumerates all $\lambda\in\mathbb K^\times$ with $H(\lambda)\le2^{1.6415}$ (exact search box, explained in its docstring) and finds: 9 values of height 1 besides $0$ (the eight roots of unity in $\mathbb K$, and $\infty$, which is added by hand), 329 values of height at most 2 besides $0$ (5 stabilizer, 324 others), and 16377 of height at most $2^{1.625}$. Stabilizer values contribute at most $5\,h^{-1}(A)=0.01122$; values with $r\le1$ that are not stabilizer have $H\le2$, so there are at most 324, each contributing at most $h^{-1}(A-0.014)=0.000761$, in all $0.24657$. Since $0.60528-0.01122-0.24657=0.34749>456\times0.000761$, and every remaining $\lambda$ has $r>1$, contributes less than $0.000761$, and contributes $0$ unless $r<A/c$, at least 457 values have $1<r<A/c$. *Tail (after the referee report `referees.md#05-referee-s42049`, Defect 1):* $A/0.014=1.6415243>1.6415$, so values with $1.6415\le r<A/c$ must be bounded separately. Only $\pm1,\pm i$ are stabilizer values in the sum of (a) ($\infty$ is excluded), giving $4h^{-1}(A)=0.008977$; the referee bounds the values with $1.6415\le\log_2H<A/0.014$ by an ideal count ($\le129{,}792$ of them, each contributing at most $1.25\cdot10^{-8}$, in all $\le0.00163$). Then the values with $1<r<1.6415$ carry at least $0.605280-0.008977-0.246566-0.00163=0.34811>457\times0.000761$, so there are at least 458 of them, and (b) holds as stated. For (c), $B(c)=\sum_{\lambda\in\mathbb K\cup\{\infty\},\lambda\ne0}h^{-1}((A-c\rho(\lambda))_+)$ is decreasing in $c$ and the script finds $B(c)<0.60528$ for $c\ge0.017359$ (all terms with $\rho<A/c=1.324$ are enumerated). $\square$

**What this means.** Heights and nullity do not rule out the route at $0.014$: they cap it at $0.01736$. To reach $0.014$, at least 457 values $\lambda\in\mathbb Q(\zeta_8)$ need amortised rate strictly between 1 and $1.6415$ (716 for the sufficient form of Theorem 1.3, threshold $1-\alpha\theta$). Only the twelve Clifford images of $T$ have known rate below 2. Single-copy Clifford+$T$ synthesis gives integer rates (the $T$-count), so the open part is amortised exact synthesis of $P_\lambda^{\otimes l}$ below the single-copy $T$-count.
