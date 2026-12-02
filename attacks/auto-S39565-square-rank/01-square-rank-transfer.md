# The square-rank transfer (S42124 to S42127)

Notation. $\Lambda_S(v)$ is the least $\sum_i|c_i|$ over decompositions $v=\sum_ic_is_i$ into unit
stabilizer states and $\xi=\Lambda_S^2$ (S2300, S2301). For integers $t,d\ge1$ put
$$M(t,d)=\sup\{\xi(u)/\|u\|^2:\ u\in(\mathbb C^2)^{\otimes d}\setminus0,\ \chi(u)\le t\}.$$
So $M(t,d)\le2^d$ (S2300(1) with $\mathcal C$ the whole space) and $\mathcal S_{\rm opt}(t)=\sup_dM(t,d)$.
For $d=0$ the space is $\mathbb C$ and $M(t,0)=1$.

## Lemma 1 (tensoring a stabilizer state, codes)

(a) For a $d$-qubit $u$ and an $m$-qubit stabilizer state $s$, $\xi(u\otimes s)=\xi(u)$. Hence
$M(t,d)\le M(t,d+m)$: $M$ is nondecreasing in both arguments.

(b) Let $\mathcal C$ be an $n$-qubit stabilizer code of dimension $2^{d'}$, and $w=\sum_{i\le t}a_ip_i$
with each $p_i$ a stabilizer state lying in $\mathcal C$. Then $\xi(w)\le M(t,d')\|w\|^2$.

Proof. (a) $\le$: tensor a decomposition of $u$ with $s$. $\ge$: if $u\otimes s=\sum_ic_i\phi_i$, apply
$I\otimes\langle s|$: $u=\sum_ic_i(I\otimes\langle s|)\phi_i$. Each $(I\otimes\langle s|)\phi_i$ is $0$ or a
scalar of modulus at most 1 times a $d$-qubit stabilizer state (a partial inner product of two
stabilizer states is a scaled stabilizer state; its norm is at most $\|\phi_i\|\|s\|=1$). So
$\Lambda_S(u)\le\sum|c_i|$. Monotonicity: apply (a) with $s=|0^m\rangle$, $\chi(u\otimes s)=\chi(u)$.
(b) There is a Clifford $U$ with $U\mathcal C=|0^{n-d'}\rangle\otimes(\mathbb C^2)^{\otimes d'}$ (S41160(1),
or the standard encoding Clifford). $U$ maps a stabilizer state stabilized by the stabilizer group
of $\mathcal C$ to $|0^{n-d'}\rangle\otimes q$ with $q$ a $d'$-qubit stabilizer state. So
$Uw=|0^{n-d'}\rangle\otimes u$ with $\chi(u)\le t$. $\xi$ is Clifford invariant, so by (a)
$\xi(w)=\xi(u)\le M(t,d')\|u\|^2=M(t,d')\|w\|^2$. $\square$

## Lemma 2 (S2301(1) with $M$ in place of the code dimension)

Let $v$ have a $t$-term stabilizer decomposition of which at least $r$ states lie in a stabilizer
code $\mathcal C$ of dimension $2^{d'}$, and suppose every vector with at most $t-r$ stabilizer
summands has $\xi(w)\le b\|w\|^2$. Then $\xi(v)\le(M(t,d')+2b)\|v\|^2$.

Proof. This is the proof of S2301(1) (Description of S2301) with one change. Let $H$ be the signed
stabilizer group of $\mathcal C$, $P=\mathbb E_{g\in H}g$ its projector, $Q_g=(I-g)/2$. Then
$\mathbb E_gQ_g=(I-P)/2$, so $v=Pv+2\mathbb E_gQ_gv$, and $\mathbb E_g\|Q_gv\|^2=\frac12\|(I-P)v\|^2$.
(i) $Pv=\sum_ic_iPs_i$, and $Ps_i$ is $0$ or a scaled stabilizer state lying in $\mathcal C$, so by
Lemma 1(b) $\Lambda_S(Pv)\le\sqrt{M(t,d')}\|Pv\|$. (S2301 uses $\sqrt{D}$ here, from S2300(1).)
(ii) For $g\in H$, $Q_g$ kills the $r$ states in $\mathcal C$ and sends each other state to $0$ or a
scaled stabilizer state, so $\Lambda_S(Q_gv)\le\sqrt b\|Q_gv\|$.
Then $\Lambda_S(v)\le\sqrt M\|Pv\|+2\sqrt b\,\mathbb E_g\|Q_gv\|\le\sqrt M\|Pv\|+\sqrt{2b}\|(I-P)v\|
\le\sqrt{M+2b}\,\|v\|$ (Jensen, then Cauchy-Schwarz with $\|Pv\|^2+\|(I-P)v\|^2=\|v\|^2$). $\square$

## Lemma 3 (S2300(3) with $M$ in place of the code dimension)

Let $K\ge2$, $2\le r\le K$, and $v=\sum_{i=1}^tc_is_i$ with $t\le K$ unit stabilizer states. Put
$d_1=\lfloor(4r-6)\log_2(2K)\rfloor$ and $d_2=\lfloor2(r-2)\log_2(2K)\rfloor$. Either some stabilizer
code of dimension at most $2^{d_1}$ contains at least $r$ of the $s_i$, or
$\xi(v)\le2K\,M(r-1,d_2)\|v\|^2$.

Proof. Run the greedy merging of S2300(3): start from singleton clusters with codes $\mathbb Cs_i$,
and merge two clusters whenever their code projectors have $\|P_aP_b\|_{\rm op}\ge(2K)^{-1}$; by
S2300(2) a cluster of $q$ states then lies in a code of dimension at most $(2K)^{2(q-1)}$. If a
cluster reaches $r$ states it has at most $2r-2$ (two clusters of at most $r-1$ merged), hence lies
in a code of dimension at most $(2K)^{4r-6}$, and since dimensions are powers of 2 this is at most
$2^{d_1}$: first alternative. Otherwise the terminal clusters $I_1,\dots,I_h$ ($h\le K$) have at
most $r-1$ states each, codes $\mathcal C_j$ of dimension at most $(2K)^{2(r-2)}$, so at most $2^{d_2}$,
and $\|P_aP_b\|<(2K)^{-1}$ for $a\ne b$. Put $v_j=\sum_{i\in I_j}c_is_i\in\mathcal C_j$. Then
$|\langle v_a,v_b\rangle|=|\langle v_a,P_aP_bv_b\rangle|\le(2K)^{-1}\|v_a\|\|v_b\|$, so
$\|v\|^2\ge\sum_j\|v_j\|^2-(2K)^{-1}(h-1)\sum_j\|v_j\|^2\ge\frac12\sum_j\|v_j\|^2$. By Lemma 1(b) and
monotonicity, $\Lambda_S(v_j)\le\sqrt{M(r-1,d_2)}\|v_j\|$, so by Cauchy-Schwarz
$\Lambda_S(v)\le\sum_j\Lambda_S(v_j)\le\sqrt{h\,M(r-1,d_2)}\,(\sum_j\|v_j\|^2)^{1/2}\le\sqrt{2K\,M(r-1,d_2)}\,\|v\|$.
$\square$

## Theorem 4 (square-rank transfer, S42124)

For all integers $K\ge2$ and $2\le r\le K$, with $d=\lfloor(4r-6)\log_2(2K)\rfloor$,
$$\mathcal S_{\rm opt}(K)\ \le\ (2K+1)\,M(K,d)\,\bigl(2^{\lfloor K/r\rfloor+1}-1\bigr).$$

Proof. Put $B=(2K+1)M(K,d)$. For $0\le t\le K$ let $b_t$ be the supremum of $\xi(w)/\|w\|^2$ over
$w\ne0$ with a stabilizer decomposition of at most $t$ terms ($b_0=0$; so $b_t$ is nondecreasing in $t$). We show $b_t\le B(2^{\lfloor t/r\rfloor+1}-1)$
by induction on $t$. Take $w$ with a $t$-term decomposition and apply Lemma 3 (with this $K$, $r$).
Second alternative: $\xi(w)\le2K\,M(r-1,d_2)\|w\|^2\le B\|w\|^2$, since $d_2\le d$ and $r-1\le K$.
First alternative (only possible if $t\ge r$): a code of dimension $2^{d'}$, $d'\le d$, contains $r$
of the states; Lemma 2 with $b=b_{t-r}$ gives $\xi(w)\le(M(t,d')+2b_{t-r})\|w\|^2\le(B+2b_{t-r})\|w\|^2$.
So $b_t\le B$ for $t<r$ and $b_t\le B+2b_{t-r}$ for $t\ge r$, and $B+2B(2^{\lfloor t/r\rfloor}-1)
=B(2^{\lfloor t/r\rfloor+1}-1)$. Every $v$ with $\chi(v)\le K$ has a $\chi(v)$-term decomposition. $\square$

With the trivial $M(K,d)\le2^d\le(2K)^{4r}$ this is S2301(2) up to the factor $2K+1$.

## The square-rank conjecture MESO (S42125)

There are $\epsilon\in(0,1)$ and $C>0$ such that for every $n\ge1$, every $n$-qubit $u\ne0$ with
$\chi(u)\le n^{2-\epsilon}$ satisfies $\xi(u)\le2^{Cn^{1-\epsilon}}\|u\|^2$.

## Corollary 5 (S42126): MESO implies S39565

Assume MESO with $(\epsilon,C)$ and put $\gamma_0=(1-\epsilon)/(2-\epsilon)<\frac12$. Then for every
$\gamma\in(\gamma_0,\frac12)$ there is $C'$ with $\log_2\mathcal S_{\rm opt}(K)\le C'K^\gamma$ for all $K\ge1$.

Proof. Let $K\ge K_1$ (a constant chosen below), $r=\lceil K^{1/(2-\epsilon)}\rceil$, so $2\le r\le K$ and
$r\le2K^{1/(2-\epsilon)}$. Let $d=\lfloor(4r-6)\log_2(2K)\rfloor$. Since $\log_2(2K)\ge2$,
$d\ge8r-13\ge r$ for $r\ge2$, so $d^{2-\epsilon}\ge r^{2-\epsilon}\ge K$, and MESO at $n=d$ gives
$M(K,d)\le2^{Cd^{1-\epsilon}}$. Also $d\le4r\log_2(2K)\le8K^{1/(2-\epsilon)}\log_2(2K)$, so
$d^{1-\epsilon}\le8K^{\gamma_0}\log_2(2K)$. And $\lfloor K/r\rfloor+1\le K^{1-1/(2-\epsilon)}+1=K^{\gamma_0}+1$.
Theorem 4 gives $\log_2\mathcal S_{\rm opt}(K)\le\log_2(2K+1)+8CK^{\gamma_0}\log_2(2K)+K^{\gamma_0}+1$.
For $\gamma>\gamma_0$ the right side is at most $C''K^\gamma$ for all $K\ge K_1$. For $K<K_1$ use
S2301(3) ($\mathcal S_{\rm opt}(K)\le2^{12\sqrt{K\log_2(2K)}}$, a constant). Take $C'$ the larger. $\square$

## Corollary 6 (S42127): S39565 implies MESO

Assume $\log_2\mathcal S_{\rm opt}(k)\le Ck^\gamma$ for all $k\ge1$, with $C>0$ and $\gamma<\frac12$. Since
$k^\gamma\le k^{\gamma'}$ for $\gamma\le\gamma'$ and $k\ge1$, we may assume $0<\gamma<\frac12$. Put
$\epsilon=(1-2\gamma)/(1-\gamma)\in(0,1)$; then $(2-\epsilon)\gamma=1-\epsilon$. Every $n$-qubit $u$ with
$\chi(u)\le n^{2-\epsilon}$ has $\xi(u)\le\mathcal S_{\rm opt}(\lfloor n^{2-\epsilon}\rfloor)\|u\|^2
\le2^{Cn^{(2-\epsilon)\gamma}}\|u\|^2=2^{Cn^{1-\epsilon}}\|u\|^2$.
If $\gamma\le0$ one gets more directly, for every $\epsilon\in(0,1)$ and the same $C$: $Ck^\gamma\le C\le
Cn^{1-\epsilon}$ for $k,n\ge1$, so $\xi(u)\le2^{Cn^{1-\epsilon}}\|u\|^2$ (the case is vacuous, since
$\mathcal S_{\rm opt}$ is unbounded). $\square$

So S39565 and MESO are equivalent, with $\gamma=(1-\epsilon)/(2-\epsilon)$ up to an arbitrarily small loss.

## What this says

- In the MESO regime S2301 gives $\log_2\xi\le12\sqrt{n^{2-\epsilon}\log_2(2n^{2-\epsilon})}=O(n^{1-\epsilon/2}\sqrt{\log n})$;
  MESO asks for $n^{1-\epsilon}$. The trivial bound is $n$.
- The conjecture concerns about $n\approx k^{1/2}$ qubits for rank $k$, far below the reduction to
  $O(k\log k)$ qubits of S41162(3a). There the number of stabilizer states, $2^{n^2/2+O(n)}$, is
  $2^{O(k)}$, and n-dependent tools (S40887 is one) become comparable to rank-dependent ones.
