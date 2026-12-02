# auto-S42050-two-copy-rates (agent A, run 5)

Card attacked: [[S42050]] (Q RATES): are there enough $\lambda\in\mathbb Q(\zeta_8)$ whose power states $P_\lambda^{\otimes l}$, $P_\lambda=|0\rangle+\lambda|1\rangle$, have amortised exact $T$-rate below $1.6415$? A yes gives [[S41810]] through [[S42051]]; [[S42049]] says hundreds of $\lambda$ with rate in $(1,1.6415)$ are needed, and only the twelve Clifford images of $T$ have known rate below 2.

Reserved ids: S42053 to S42079 (agent A).

## Claim

1. Exhaustive search at the smallest amortised length: every stabilizer map from 3 qubits to 2 qubits is a contraction with a 5-qubit stabilizer state (Choi form), so the outputs of $T^{\otimes3}$ on 2 qubits are a finite list. Find every $\lambda$ with $P_\lambda^{\otimes2}$ among them (rate at most $1.5$).
2. Decide what this says about S42050: a new $\lambda$ would be the first amortised gain below the single-copy $T$-count; none would be evidence (and a card) that rate $<2$ needs longer blocks.

Work, results and referee reports go in this directory.

# 01-two-copy

## Two copies from three T states: an exhaustive census

Proof file for [[S42053]]. Notation of [[S42047]]: a stabilizer map from $m$ to $l$ qubits is $v\mapsto(I_l\otimes\langle0^a|)\,C\,(v\otimes|0^b\rangle)$, $P_\lambda=|0\rangle+\lambda|1\rangle$, $m_l(\lambda)$ is the least $m$ with $P_\lambda^{\otimes l}$ a nonzero multiple of a stabilizer image of $|T\rangle^{\otimes m}$, and $r(\lambda)=\inf_l m_l(\lambda)/l$. Write $\omega=e^{i\pi/4}$, $|T\rangle\propto|0\rangle+\omega|1\rangle$, and $\mathcal S_{17}$ for the five stabilizer values $0,\pm1,\pm i$ together with the twelve $T$-type values $\omega^{\pm1},\omega^{\pm3},\pm(\sqrt2\pm1),\pm i(\sqrt2\pm1)$ of [[S42052]] part 4.

### 1. Outputs of a stabilizer map are contractions with a stabilizer state

**Lemma 1.1.** Let $n=m+l$. A vector $w\in(\mathbb C^2)^{\otimes l}$ is, up to a nonzero scalar, the image of $v\in(\mathbb C^2)^{\otimes m}$ under some stabilizer map if and only if, up to a nonzero scalar, $w=\sum_{x\in\{0,1\}^m}v_x\,\Psi(x,\cdot)$ for some $\Psi$ that is a stabilizer state on $n$ qubits or $0$.

*Proof.* ($\Rightarrow$) Let $\Lambda$ be a stabilizer map and $\Psi_\Lambda=\sum_x|x\rangle\otimes\Lambda|x\rangle$. Up to the factor $2^{m/2}$, $\Psi_\Lambda$ is obtained from the Bell state $2^{-m/2}\sum_x|x\rangle|x\rangle$ (a stabilizer state) by adjoining $|0^b\rangle$, applying the Clifford $I\otimes C$ and projecting $a$ qubits on $\langle0|$; a stabilizer state projected on a computational basis state of some of its qubits is a multiple of a stabilizer state or $0$. By linearity $\Lambda v=\sum_xv_x\Lambda|x\rangle=\sum_xv_x\Psi_\Lambda(x,\cdot)$.

($\Leftarrow$) Given $\Psi$, the map $v\mapsto(\langle\Phi^+|^{\otimes m}\otimes I_l)(v\otimes\Psi)$, where $\langle\Phi^+|$ pairs the $j$-th input qubit with the $j$-th qubit of $\Psi$, is a stabilizer map: prepare $\Psi$ from $|0^n\rangle$ by a Clifford, then rotate each pair by CNOT and $H$ (Clifford) and project both qubits on $\langle0|$. Since $\langle\Phi^+|=2^{-1/2}(\langle00|+\langle11|)$, it sends $v$ to $2^{-m/2}\sum_xv_x\Psi(x,\cdot)$. $\square$

**Corollary 1.2.** Up to nonzero scalars, the stabilizer images of $|T\rangle^{\otimes m}$ on $l$ qubits are the vectors
$$w_\Psi(y)=\sum_{x\in\{0,1\}^m}\omega^{-|x|}\,\Psi(x,y),\qquad\Psi\text{ a stabilizer state on }m+l\text{ qubits.}$$

*Proof.* Lemma 1.1 gives $\sum_x\omega^{|x|}\Psi(x,y)$. Since $\omega^{|x|}=\omega^{-|x|}\,i^{|x|}$, this is the formula above for $\Psi'=(S^{\otimes m}\otimes I_l)\Psi$, which runs over all stabilizer states as $\Psi$ does. $\square$

**Remark 1.3 (fewer T states).** $\langle0|T\rangle\ne0$, so projecting a $T$ qubit on $\langle0|$ discards it; images of $|T\rangle^{\otimes m'}$, $m'\le m$, are images of $|T\rangle^{\otimes m}$. So the census at $(m,l)$ decides $m_l(\lambda)\le m$, not only $m_l(\lambda)=m$.

### 2. Enumerating the stabilizer states

**Lemma 2.1.** For $0\le k\le n$ let $G$ run over the $k\times n$ matrices over $\mathbb F_2$ in reduced row echelon form, with pivot set $\pi(G)$; let $t$ run over the vectors of $\mathbb F_2^n$ supported off $\pi(G)$, $\ell$ over $\mathbb F_2^k$, and $q$ over the quadratic forms $q(u)=\sum_{i\le j}q_{ij}u_iu_j$ on $\mathbb F_2^k$. Then
$$\Psi_{G,t,\ell,q}=\sum_{u\in\mathbb F_2^k}i^{\ell\cdot u}(-1)^{q(u)}\,|uG+t\rangle$$
(with $\ell\cdot u$ computed in $\mathbb Z$) lists every stabilizer state on $n$ qubits exactly once up to a scalar.

*Proof.* Each listed vector is a stabilizer state: $x=uG+t$ has $x|_{\pi(G)}=u$ (identity at the pivots, $t=0$ there), so the phase $i^{\ell\cdot u}(-1)^{q(u)}$ is a product of $S$, $Z$ and $CZ$ gates on the pivot qubits applied to the uniform superposition over the affine space $\{uG+t\}$, which is a stabilizer state. Distinct parameters give distinct rays: the support $\{uG+t\}$ determines $(G,t)$ (RREF basis of the direction space, and the representative vanishing on the pivots); writing $f(u)$ for the phase, $f(e_j)/f(0)=i^{\ell_j}(-1)^{q_{jj}}$ determines $\ell_j,q_{jj}$, and $f(e_i+e_j)f(0)/(f(e_i)f(e_j))=(-1)^{q_{ij}}$ determines $q_{ij}$. The number of listed vectors is $\sum_k 2^{n-k}\binom nk_2\,2^k\,2^{k(k+1)/2}=2^n\sum_k\binom nk_2 2^{k(k-1)/2}2^k=2^n\prod_{j=1}^n(1+2^j)$ by the $q$-binomial theorem, which is the number of stabilizer states on $n$ qubits (Aaronson and Gottesman, quant-ph/0406196, Prop. 2). An injective list of stabilizer states of the full cardinality is all of them. $\square$

Completeness is the lemma above; the script only checks that its loops implement it, by printing the number of $(G,t,\ell,q)$ visited next to $2^n\prod_j(2^j+1)$.

### 3. The test, and why floating point cannot hide a solution

`power_outputs.py m l` computes $w=w_\Psi$ for every $\Psi$ of Lemma 2.1 on $n=m+l$ qubits. A nonzero $w$ is a multiple of $P_\lambda^{\otimes l}$ (coordinates $\lambda^{|y|}$) for some finite $\lambda$ only if $w(0^l)\ne0$, and then $\lambda=w(0^{l-1}1)/w(0^l)$; the script accepts when $|w(y)-w(0)\lambda^{|y|}|<10^{-8}(1+|w(y)|)$ for all $y$, and records $\lambda$ rounded to 7 decimals. ($\lambda=\infty$, $P_\infty=|1\rangle$, is a stabilizer value.)

Every coordinate $w(y)$ is a sum of at most $2^k\le2^n$ eighth roots of unity, so $a=w(y)\in\mathbb Z[\omega]$ with $|\sigma_j(a)|\le2^n$ for the four embeddings $\sigma_j$. If $a\ne0$, then $1\le N(a)=|\sigma_1a|^2|\sigma_3a|^2$ gives $|a|\ge2^{-n}$. Hence:

1. *No false zero:* a nonzero $w(0^l)$ has modulus at least $2^{-5}\gg10^{-9}$ (the threshold), for $n\le5$.
2. *No false rejection:* every entry is a sum of at most $2^n\le32$ terms of modulus 1, computed with absolute error of order $10^{-14}$; for a true solution $|\lambda|=|w(0^{l-1}1)|/|w(0^l)|\le4^n$ and $|w(0)\lambda^{|y|}|=|w(y)|\le2^n$, so the residual is of order $10^{-11}$ at most, far below the tolerance $10^{-8}$.
3. *No misclassification by rounding:* if $\lambda$ is found and $\lambda'\in\mathcal S_{17}$ is written $\lambda'=b/1$ with $b\in\mathbb Z[\omega]$, $|\sigma_jb|\le1+\sqrt2$, then $w(0^{l-1}1)-b\,w(0^l)\in\mathbb Z[\omega]$ has conjugates at most $(2+\sqrt2)2^n$; if nonzero its modulus is at least $((2+\sqrt2)2^n)^{-1}$, so $|\lambda-\lambda'|\ge((2+\sqrt2)4^n)^{-1}>2.8\cdot10^{-4}$ for $n\le5$. So a $\lambda$ outside $\mathcal S_{17}$ is never rounded onto a key of $\mathcal S_{17}$.

4. *No false acceptance at $l=1$:* a nonzero $w$ on one qubit is always $w(0)P_\lambda$ with $\lambda=w(1)/w(0)$, so the test is exact there. For $l=2$ a false acceptance would only add values to a list whose conclusion is that it contains nothing outside $\mathcal S_{17}$.
5. *Counts are of true values:* two distinct values found, $\lambda=a/b$ and $\lambda'=a'/b'$, satisfy $|\lambda-\lambda'|=|ab'-a'b|/|bb'|$ with $ab'-a'b\in\mathbb Z[\omega]\setminus\{0\}$ of conjugates at most $2\cdot4^n$, so $|\lambda-\lambda'|\ge(2\cdot4^n)^{-1}4^{-n}=(2\cdot16^n)^{-1}$, which is $7.6\cdot10^{-6}$ at $n=4$. Two distinct values therefore never share a 7-decimal key. To exclude the converse (one value split across two keys at a rounding boundary), the script merges keys lying within $10^{-6}$ of each other before counting and classifies by distance $10^{-6}$ to $\mathcal S_{17}$; in every run the number of values after merging equals the number of keys (65 at $(2,1)$, 401 at $(3,1)$).

### 4. Results

Each run below printed the expected count of stabilizer states (all runs under `scripts/run_capped.py --gib 2`; the largest, $(3,2)$, peaked at 0.09 GiB).

| $(m,l)$ | stabilizer states on $m+l$ qubits | $\lambda$ found |
|---|---|---|
| $(1,1)$ | 60 | the 5 stabilizer values and the 12 $T$-type values |
| $(2,1)$ | 1080 | $\mathcal S_{17}$ and 48 others |
| $(3,1)$ | 36720 | $\mathcal S_{17}$ and 384 others (the 48 of $(2,1)$ among them, by Remark 1.3) |
| $(2,2)$ | 36720 | $\mathcal S_{17}$ only |
| $(3,2)$ | 2423520 | $\mathcal S_{17}$ only |

The 48 values found at $(2,1)$ are $i^s\mu$, $s=0,1,2,3$, with $\mu$ in $\{3\pm2\sqrt2,\ 2^{\pm1/2}\}$ (16 values), $\mu\in\{(1\pm i)(1-2^{-1/2}),\ (1\pm i)(1+2^{-1/2})\}$ (8 values, since $i(1+i)=-(1-i)$), and $\mu\in\{\sqrt2\pm i,\ (\sqrt2\pm i)/3,\ (2\sqrt2\pm i)/3\}$ (24 values; moduli $\sqrt3$, $1/\sqrt3$, $1$). The full lists are printed by `power_outputs.py 2 1` and `power_outputs.py 3 1`. (The $(3,1)$ run decides "$m_1\le3$", so it contains the $(2,1)$ values; it prints 384 values outside $\mathcal S_{17}$, so exactly 336 values have $m_1=3$.)

### 5. Consequences

**Proposition 5.1.** For every $\lambda\in\mathbb C\setminus\mathcal S_{17}$, $m_2(\lambda)\ge4$. For the twelve $T$-type values $m_2=2$.

*Proof.* By Corollary 1.2 and Lemma 2.1 the $(3,2)$ run lists every stabilizer image of $|T\rangle^{\otimes3}$ on two qubits, and by Remark 1.3 these include the images of $|T\rangle^{\otimes m'}$ for $m'\le3$. None is a multiple of $P_\lambda^{\otimes2}$ with $\lambda\notin\mathcal S_{17}$. For $T$-type $\lambda$, $m_2\le2m_1=2$, and $m_2\ge2$ by [[S42052]] part 3. $\square$

**Corollary 5.2.** (a) For the values with $m_1(\lambda)=2$ (the 48 found at $(2,1)$), $m_2(\lambda)=4$: two copies cost exactly twice one copy. (b) Any $\lambda\notin\mathcal S_{17}$ with $r(\lambda)<2$, as [[S42050]] needs by the hundreds ([[S42049]]), must have $m_l(\lambda)<2l$ for some $l\ge3$; the next cases are $m_3(\lambda)\le4$ (rate $4/3$, below the threshold $1.6415$ of [[S42050]]; a census over the $8.1\cdot10^{10}$ stabilizer states on 7 qubits) and $m_3(\lambda)\le5$ (rate $5/3$, above that threshold; $4.2\cdot10^{13}$ states on 8 qubits), both out of reach of this script.

*Proof.* (a) These 48 values lie outside $\mathcal S_{17}$, so $m_2\ge4$ by Proposition 5.1; the $(2,1)$ run gives $m_1\le2$ (and the $(1,1)$ run, which finds only $\mathcal S_{17}$, gives $m_1=2$), so $m_2\le2m_1=4$. (b) $r<2$ needs some $l$ with $m_l<2l$; $l=1$ is impossible outside $\mathcal S_{17}$ (integer $m_1\ge2$) and $l=2$ by Proposition 5.1. $\square$

What this does to [[S42050]]: nothing is settled. The census removes the shortest block length from the search; the rate-$<2$ values S42050 needs would have to come from blocks of length at least 3. It does not move [[S41800]] or [[S41810]].
