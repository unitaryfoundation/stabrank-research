# Line 11 (wave 2): adversary for $W$-stability (S32865, S32869)

Status: DONE. No counterexample at $w\ge4$ (line 09 settles $w\le3$); W-stability reduced to the growth of one number $\mathrm{ex}_w(m)$; merge, sieve and sector routes closed by proofs.

Ids: S33060–S33089. Proposed cards: `cards-11/`.

## 0 Inputs read

- `00-brief-wave2.md`, `00-brief.md`, `README.md` of round 52.
- `writeup/wstate/main.tex`: Theorem 1, Lemma 2.3 (projection–separation), Lemma 2.4 ($X$-sparsity), Example W4, dual certificates.
- [[S0030]], [[S0031]], [[S32865]], [[S32869]]; `03-d2-slope.md` Sections 1.4, 1.5, 2.
- Sieve cards [[S0403]], [[S0125]], [[S1160]], [[S0109]]; [[S0185]] (restriction rigidity of optimal $W$ decompositions).
- Coordinator notes during the run: line 10's WS ([[S33037]], unrefereed) and line 09's gadgets (`09-w-stability-proof.md` 1.1–1.4, unrefereed; (G5) and Theorem B rechecked in 1.4(e) below).

Notation. $E_m=\{e_1,\dots,e_m\}$, $\mathbf 1_{E_m}\propto W_m$. A term is a stabilizer state $s=c\,\mathbf 1_A i^{q}$, $A$ an affine flat, $\dim s:=\dim A$. A decomposition of $W_m$ with excess $K$ is a set $S$ with $\mathbf 1_{E_m}\in\operatorname{span}S$, $|S|=\lceil m/2\rceil+K$.

## 1 Claims

Summary. No counterexample. The adversary's question is reduced to one number, the high-dimension excess $\mathrm{ex}_w(m)$ (1.1). S32869 is *equivalent* to $\liminf_m\mathrm{ex}_w(m)/m>0$ for some $w$, and to a linear lower bound on $\sum_s2^{-\dim s}$ (1.2); the much weaker "$\mathrm{ex}_w(m)\to\infty$ for one fixed $w$" already gives S32866 (1.3). Constructions give $\mathrm{ex}_w(m)\le(2^{w-2}-1)\frac m2+O_w(1)$ and nothing better (1.4). Three construction routes are closed by proofs: sieve corrections are $W$ in disguise, block-parity sectors cannot exchange junk, and Pauli-orbit merging raises dimension by at most $\log_2(2K+2)$ because a non-$Z$ Pauli stabilizes at most $K+1$ terms with one sign (1.5, 1.6).

### 1.1 Definitions and the lifting lemma (PROVED)

For a finite set $S$ of stabilizer states on $m$ qubits with $\mathbf 1_{E_m}\in\operatorname{span}S$ put $\mathrm{ex}(S)=|S|-\lceil m/2\rceil$ and $\Theta(S)=\sum_{s\in S}2^{-\dim s}$. For $w\ge0$ let
$$\mathrm{ex}_w(m)=\min\{\mathrm{ex}(S):\ \dim s>w\ \text{for all }s\in S\}\qquad(0\le w<m),$$
the least excess of a decomposition with no term of dimension $\le w$ (the "cheap direction" of the brief). It is nondecreasing in $w$, and finite because the Fourier expansion $\mathbf 1_{E_m}=2^{-m}\sum_\ell(\sum_i(-1)^{\ell_i})(-1)^{\ell\cdot x}$ uses only full-support terms.

**Lifting lemma (PROVED).** Let $s=\mathbf 1_Ai^q$ be a stabilizer state with $\dim A=d<m$ and direction space $V$, and $a\notin V$. Then $s=\Pi_{+X^a}s+\Pi_{-X^a}s$, and both summands are stabilizer states with support $A\cup(A+a)$, of dimension $d+1$. Iterating, $s$ is a combination of $2^{D-d}$ stabilizer states of dimension $D$, for every $d\le D\le m$, and $\Theta$ is unchanged: $2^{D-d}\cdot2^{-D}=2^{-d}$.

Proof. $\Pi_{\pm X^a}=\frac12(1\pm X^a)$ and $s=\Pi_++\Pi_-$ applied to $s$. Since $X^a\notin\pm L_s$ ($a\notin V$, so $X^as$ has support $A+a\ne A$), $X^a$ anticommutes with some element of $L_s$ or commutes with all of it; it commutes with all of $L_s$ only if $X^a\in\pm L_s$, impossible. So by (P1) of `main.tex` $\Pi_{\pm X^a}s=\frac12(s\pm X^as)$ is a stabilizer state; it is nonzero, its support is $A\sqcup(A+a)$ ($A$ and $A+a$ are disjoint cosets of $V$), an affine flat of dimension $d+1$. $\square$

Consequence. From any decomposition $S$ with $t$ terms of dimension $\le w$ one gets a decomposition with no such terms and at most $|S|+(2^{w+1}-1)t$ terms (lift each low term to dimension $w+1$). Hence
$$t\ \ge\ \frac{\mathrm{ex}_w(m)-\mathrm{ex}(S)}{2^{w+1}-1}.\tag{L}$$

The lemma holds verbatim in the eigenbasis of any Lagrangian $\mathcal M$ (conjugate by a Clifford taking $\mathcal M$ to $L_Z$), with $\dim_{\mathcal M}$ of [[S33037]] (line 10) in place of $\dim$.

### 1.2 Theorem 1 (PROVED): three equivalent forms of S32869

The following are equivalent.
1. (S32869) There are $\epsilon,\beta>0$, $w$, $m_0$ such that every $S$ with $|S|\le(\frac12+\epsilon)m$, $m\ge m_0$, has at least $\beta m$ terms of dimension $\le w$.
2. There are $w$ and $c>0$ with $\mathrm{ex}_w(m)\ge cm$ for all large $m$.
3. (charge form) There are $\epsilon,\theta>0$, $m_0$ such that every $S$ with $|S|\le(\frac12+\epsilon)m$, $m\ge m_0$, has $\Theta(S)\ge\theta m$.

Proof. 1⇒2: a decomposition with no term of dimension $\le w$ has fewer than $\beta m$ such terms, so it has more than $(\frac12+\epsilon)m$ terms: $\mathrm{ex}_w(m)\ge\epsilon m-1$. 2⇒1: take $\epsilon=c/2$; if $|S|\le(\frac12+\epsilon)m$ then $\mathrm{ex}(S)\le\epsilon m$, and (L) gives $t\ge\frac{c}{2(2^{w+1}-1)}m$. 1⇒3: $\Theta(S)\ge\beta m2^{-w}$. 3⇒1: terms of dimension $>w$ contribute at most $|S|2^{-w-1}\le m2^{-w-1}$ (for $\epsilon\le\frac12$), so terms of dimension $\le w$ contribute at least $(\theta-2^{-w-1})m$, each at most $1$; choose $w$ with $2^{-w-1}\le\theta/2$ and $\beta=\theta/2$. $\square$

Remarks. (i) Form 3 is line 10's WS ([[S33037]]) with the basis fixed to $\mathcal M=L_Z$; WS lets $\mathcal M$ depend on $S$ and is implied by it. (ii) $\Theta$ is invariant under lifting, so lifting never changes the charge, only the count: every decomposition with all dimensions $>w$ obtained by lifting a decomposition $S_0$ has at least $2^{w+1}\Theta(S_0)$ terms. Forms 2 and 3 say the same thing from the two ends of the lifting trade-off.
(iii) The calibration of [[S33037]]: pairings have $\Theta=\frac m4$, $W_4$-blocks $\frac m{16}$, the $W_3$ sieve pair ($W_3=\frac12(1+(-1)^{e_2})\mathbf 1_{O_3}$, [[S0185]] referee note) $\frac m6$ per block.

### 1.3 Theorem 2 (PROVED reduction): one fixed $w$ with $\mathrm{ex}_w\to\infty$ suffices for S32866

**Weak $W$-stability (OPEN, proposed S33063).** There is $w$ with $\mathrm{ex}_w(m)\to\infty$: decompositions of $W_m$ with no term of dimension $\le w$ have unbounded excess.

Theorem 2. Weak $W$-stability implies $\chi(D^n_2)-\frac n2\to\infty$ ([[S32866]]). It is implied by S32865 whenever the $w_K$ there can be taken bounded, and by S32869.

Proof. Let $T$ be an optimal decomposition of $\delta_{n,2}$ with $r\le\frac n2+K$ terms, $n\ge8$, $r\le n$. Its slice $T^{(1)}$ at $x_1=1$ decomposes $\mathbf 1_{E_{n-1}}$ with excess $\le K+1$ (Theorem H of `03-d2-slope.md`, first lines of its proof). Let $t$ be the number of elements of $T^{(1)}$ of dimension $\le w$. By (L), $t\ge(\mathrm{ex}_w(n-1)-K-1)/(2^{w+1}-1)$. Each such element is the slice of a distinct $s\in T$ with $\dim U_s\le w+2$ (same proof), so (D2) of `03` Theorem D gives $t\le2^{w+2}(r-\lceil\frac n2\rceil+2)\le2^{w+2}(K+2)$. Hence $\mathrm{ex}_w(n-1)\le K+1+(2^{w+1}-1)2^{w+2}(K+2)$. If $K$ stayed bounded along a sequence of $n$, this would bound $\mathrm{ex}_w(n-1)$, contradicting weak $W$-stability. The two implications: S32865 with $w_K\le w$ gives $\mathrm{ex}_w(m)>K$ for $m\ge m_K$ (a decomposition with excess $\le K$ and no term of dimension $\le w$ would have $0<\beta_Km$ low terms), and S32869 gives it by Theorem 1. $\square$

So the bounded-excess target S32866 needs only that a single dimension threshold is *eventually unaffordable*, with no density $\beta$ at all. This is the cheapest statement on the $W$ side I can find that still closes S32866.

### 1.4 Constructions: upper bounds on $\mathrm{ex}_w(m)$ (PROVED)

**Quadratic lifting lemma (PROVED).** A stabilizer state $s$ of dimension $d\le m-2$ is a combination of two stabilizer states of dimension $d+2$. Iterating, of $2^g$ states of dimension $d+2g$ ($d+2g\le m$); the charge $\sum2^{-\dim/2}$ is unchanged, while $\Theta$ is halved at each step.

Proof. The support $A$ lies in the zero set of $m-d$ independent affine forms; an affine bijection $\phi$ of $\mathbb F_2^m$ (a CNOT/$X$ circuit, which preserves the dimension of every flat) moves two of them to $x_1,x_2$, so $s=\phi_*(\delta_{00}\otimes s')$. On $\mathbb F_2^2$, $q(y)=y_1y_2+y_1+y_2$ vanishes only at $00$, so $\delta_{00}=\frac12\big(\mathbf 1+(-1)^{q}\big)$, two full-support stabilizer states. Hence $s=\frac12\phi_*(\mathbf 1\otimes s')+\frac12\phi_*((-1)^q\otimes s')$, both of dimension $d+2$. $\square$

This beats the linear lift of 1.1 (one dimension per doubling) and is the one to use in (L): a term of dimension $d\le w$ reaches dimension $>w$ with $2^{\lceil(w+1-d)/2\rceil}$ terms, so (L) holds with $2^{\lceil(w+1)/2\rceil}-1$ in the denominator (for $m\ge w+2$). Theorems 1 and 2 are unaffected (they only need some finite lifting cost).

**Proposition 3 (PROVED).** (a) $\mathrm{ex}_0(m)=0$ for $m\ge2$; (b) $\mathrm{ex}_1(m)=0$ for $m\equiv0,3\pmod 4$, $m\ge3$, and $\mathrm{ex}_1(m)\le1$ for $m\ge5$; (c) $\mathrm{ex}_2(m)=0$ for $4\mid m$; (d) for $w\ge3$, with $g=\lceil(w-2)/2\rceil$,
$$\mathrm{ex}_w(m)\ \le\ (2^{g}-1)\tfrac m2+2^{(w+3)/2}.$$
(e) (with line 09, UNREFEREED there, rechecked here) $\mathrm{ex}_3(5^H)\le3$ and $\mathrm{ex}_3(m)=O(\log m)$.

So the linear constant in Theorem 1(2), if it exists, is at most $\frac12(2^{\lceil w/2\rceil-1}-1)$, and by (e) Theorems 1 and 2 can only hold with $w\ge4$: weak $W$-stability (S33063) is false for $w\le3$.

Proof of (e). Line 09's gadget (G5): on $O_5$, $\binom{|x|}2\equiv0,1,0$ at $|x|=1,3,5$, so $\frac12(1+(-1)^{e_2})\mathbf 1_{O_5}=\mathbf 1_{E_5}+\delta_{\mathbf 1_5}$, two terms of dimension $4$. Recursion (line 09 Theorem B, checked): on $5^H$ qubits apply (G5) in each block of $5$; the $5^{H-1}$ exported points $\mathbf 1_B$ are linearly independent, so an injective linear map $\phi$ sends $e_1,\dots,e_5$ to five of them and $\phi_*$ of (G5), scaled by $-1$, cancels them at the cost of one new exported point $\phi(\mathbf 1_5)$; the terms $\phi_*(\cdot)$ keep dimension $4$. After $H$ levels: $2\frac{5^H-1}4=\frac{5^H-1}2$ terms of dimension $4$ and one weighted point. Lifting that point quadratically twice gives $4$ terms of dimension $4$: $\frac{5^H-1}2+4=\lceil5^H/2\rceil+3$. For general $m$, write $m=\sum_jn_j$ with each $n_j$ a power of $5$ (at most $4$ of each, $O(\log m)$ blocks), use the family on each block and lift each block's point: excess $\le\sum_j(\lceil n_j/2\rceil+3)-\lceil m/2\rceil\le3.5\cdot\#\text{blocks}$. $\square$

Proof. Blocks: a pair $\mathbf 1_{\{e_i,e_j\}}$ (one term, dim 1); the $W_3$ sieve pair $\frac12(\mathbf 1_{O_3}+(-1)^{e_2}\mathbf 1_{O_3})$ (two terms, dim 2; $e_2=0$ on weight $1$ and $1$ on $111$); the $W_4$ block of Example W4 (two terms, dim 3); each tensored with $\delta_0$ on the other coordinates, which keeps the dimension. (a) pairs, plus one $W_3$ block if $m$ is odd. (b) $W_4$ blocks, plus one $W_3$ block if $m\equiv3$; for $m\equiv1,2\pmod4$, $m\ge5$, use two or three $W_3$ blocks with $W_4$ blocks ($m=4a+6$, $4a+9$) or, for $m=5$, a $W_3$ block and a pair lifted linearly to dimension $2$: one more term than $\lceil m/2\rceil$. (c) $W_4$ blocks. (d) $W_4$ blocks lifted quadratically by $2g$: $2^{g+1}$ terms of dimension $3+2g>w$ per four qubits; the at most three remaining qubits are covered by a lifted pair, $W_3$ block or point, at most $2\cdot2^{\lceil w/2\rceil}\le2^{(w+3)/2}$ terms. Count: $2^{g+1}\lfloor m/4\rfloor+2^{(w+3)/2}$, minus $\lceil m/2\rceil$. $\square$

Remark (lifted constructions are logically narrow). The two terms $\mathbf 1\otimes s'$, $(-1)^q\otimes s'$ of a quadratic lift both have dimension $1$ on the lifted pair in the Bell basis $\langle X_1X_2,Z_1Z_2\rangle$ ($X_1X_2\in L(|{+}{+}\rangle)$, $Y_1Y_2\in L((-1)^q)$). So lifting raises the computational dimension but not the dimension in a well-chosen basis; constructions of this kind refute nothing basis-free, in particular not line 10's WS ([[S33037]]).

### 1.5 Lemma K (PROVED): a non-$Z$ Pauli stabilizes at most $K+1$ terms with one sign

Lemma K. Let $m\ge3$, $S$ a decomposition of $W_m$ with excess $K$, $q=(a,b)$ with $a\ne0$, $\epsilon=\pm1$. Then at most $K+1$ terms $s\in S$ satisfy $\sigma_qs=\epsilon s$.

Proof. $\Pi_{-\epsilon\sigma_q}$ kills each such $s$ ((P1) of `main.tex`) and maps the other terms to stabilizer states or $0$. The proof of Proposition 3.1 of `main.tex` (weighted $W$) shows $\chi(\Pi_{\pm\sigma_q}\psi)\ge\mu(m-2)=\lceil m/2\rceil-1$ for every $\psi\in\mathcal F_m\ni\mathbf 1_{E_m}$ and every $q$ with nonzero $X$-part. So if $k$ terms are killed, $|S|-k\ge\lceil m/2\rceil-1$, i.e. $k\le K+1$. $\square$

Corollary K1 (excess $0$: pairwise sign-transversality). If $K=0$ and $s\ne s'$ are terms with $M=\mathcal L(s)\cap\mathcal L(s')$, then $\dim M\le\dim(M\cap L_Z)+1$, and on $M\setminus L_Z$ the two signs are opposite.

Proof. For commuting $q,q'$, $\sigma_q\sigma_{q'}=\kappa\,\sigma_{q+q'}$ with $\kappa=\pm1$ depending only on $q,q'$; so the ratio $\rho(q)=\mathrm{sign}_s(q)\,\mathrm{sign}_{s'}(q)$ is a character of $M$. Lemma K with $K=0$ forbids $\rho(q)=+1$ for $q\in M\setminus L_Z$ (two terms with the same sign). So $\ker\rho\subseteq M\cap L_Z$, and $\ker\rho$ has codimension $\le1$ in $M$. $\square$

Corollary K2 (Lagrangian classes are small). At most $2K+2$ terms of $S$ share one Lagrangian $\mathcal L\ne L_Z$. If $K=0$ and two terms share $\mathcal L$, both have dimension $\le1$.

Proof. Terms with Lagrangian $\mathcal L$ are $\mathcal L$-basis states, i.e. Pauli translates $\sigma_ps$ of one of them, and $\mathrm{sign}_{\sigma_ps}(q)=(-1)^{\omega(q,p)}\mathrm{sign}_s(q)$. Pick $q\in\mathcal L\setminus L_Z$: the class splits into two sign classes, each of size $\le K+1$ by Lemma K. For $K=0$ and two terms, K1 with $M=\mathcal L$ gives $m-d=\dim(\mathcal L\cap L_Z)\ge m-1$. $\square$

What this closes. The count-preserving *merge* — replace $2^g$ terms $\{\sigma_ps:p\in P\}$ ($P$ isotropic, $X$-parts independent of $V_s$) by the $2^g$ joint eigenprojections $\Pi_\chi s$, of dimension $\dim s+g$ — is the only way I found to raise dimension without adding terms. Its input and output are Lagrangian classes, so by K2 it needs $2^g\le2K+2$: **merging raises dimension by at most $\log_2(2K+2)$**, and at excess $0$ it applies only to dimension-$\le1$ pairs and must output dimension $\le1$, i.e. never applies. Lemma K is about Paulis with nonzero $X$-part only; it says nothing about terms in general position, whose Lagrangians meet only inside $L_Z$ — that is again the wall.

Corollary K3 (gadget families). In an optimal decomposition (excess $0$), terms of dimension $\ge2$ have pairwise distinct Lagrangians (K2). So in the families of line 09's Theorem B no two dimension-$4$ terms are Pauli translates, and no merge can be applied to them; a dimension-$5$ gadget cannot be obtained from (G5) copies by merging. PROVED (immediate from K2).

### 1.6 Two more closed routes (PROVED)

(a) *Sieve corrections are $W$ in disguise.* Let $\chi_{>w}(f)$ be the least size of a set of stabilizer states of dimension $>w$ spanning $f$, $R_m=\sum_{j\ge1}\mathbf 1_{\Lambda_{4j+1}}$ and $t_2=\frac12(\mathbf 1_{O_m}+(-1)^{e_2}\mathbf 1_{O_m})=\mathbf 1_{\{|x|\equiv1(4)\}}$ (two terms of dimension $m-1$, [[S0403]]). Since $\mathbf 1_{E_m}=t_2-R_m$, for $w<m-1$
$$|\chi_{>w}(\mathbf 1_{E_m})-\chi_{>w}(R_m)|\le2 .$$
So "paying the $\Lambda_5,\Lambda_9,\dots$ corrections with $o(m)$ extra high-dimensional terms" is literally the original question; the same holds for sieves on sub-flats $O_B\times0$ (block corrections $R_B$ against $W_B$). The brief's sieve route gives no leverage; its useful finite instance is exactly (G5), where the correction $\Lambda_5$ is one point and is *exported* instead of paid.

(b) *Block-parity sectors do not exchange junk.* For a partition $[m]=B_1\sqcup\dots\sqcup B_k$ and $\epsilon\in\mathbb F_2^k$ let $\Pi_\epsilon=\prod_j\Pi_{(-1)^{\epsilon_j}Z^{B_j}}$ (projection onto block parities $\epsilon$). Then $\Pi_\epsilon\mathbf 1_{E_m}=\mathbf 1_{E_{B_i}}\otimes\delta_0$ if $\epsilon=e_i$ and $0$ otherwise, and $\Pi_\epsilon s$ is a stabilizer state or $0$ of dimension $\le\dim s$. A term confined to one sector contributes to one sector only, so junk created by sector-confined terms of different sectors never cancels. Consequently every high-dimensional construction must contain terms whose block-parity image $\pi(A_s)\subseteq\mathbb F_2^k$ has dimension $\ge1$; my attempts with logical encodings of $W_4$-blocks ($z,z'=\delta_{0},\delta_{\mathbf 1}$; $u,v=\mathbf 1_{\Lambda_1},\mathbf 1_{\Lambda_3}$; logical $|\pm\rangle\leftrightarrow z\pm z'$, $\mathbf 1_{O_4}$, $(-1)^{e_2}\mathbf 1_{O_4}$) are all sector-confined, which is why they produced weighted-$W$ junk such as $\mathbf 1_{\Lambda_7}$ on $8$ qubits ($\frac12[\mathbf 1_{O_4}\otimes(z+z')+(-1)^{e_2}\mathbf 1_{O_4}\otimes(z-z')]=u\otimes z+v\otimes z'$, dimension $4$, junk $v\otimes z'$). Line 09's recursion escapes (b) because the exported point $\mathbf 1_B$ is consumed at the next level by terms spanning several blocks.

## 2 Obstruction

No counterexample to S32865/S32869 at $w\ge4$; no proof. Where the adversary stops:

1. (PROVED, 1.2–1.3) The whole question is the growth of $\mathrm{ex}_w(m)$. Linear growth for one $w$ is S32869; unbounded growth for one $w$ already gives S32866 through Theorem H. By 1.4(e) both need $w\ge4$.
2. (PROVED, 1.1, 1.4) All count-raising lifts cost a factor $2$ per one (linear) or two (quadratic) dimensions. Applied to the (G5) families of 1.4(e) they give $\mathrm{ex}_w(m)\le(2^{\lceil(w-3)/2\rceil}-1)\frac m2+O_w(\log m)$ for $w\ge4$ (each dimension-$4$ term becomes $2^{\lceil(w-3)/2\rceil}$ terms of dimension $>w$), which improves (d); so at $w=4,5$ the best I have is excess $\frac m2+O(\log m)$, and lifting never gives sublinear excess above dimension $4$.
3. (PROVED, 1.5) All count-*preserving* dimension raises I found are merges of Pauli-translate families, and Lemma K caps them at $\log_2(2K+2)$ dimensions (none at excess $0$).
4. (PROVED, 1.6) Sieve corrections are $W$ again; sector-confined junk never cancels. The only escape found (line 09's export of a point to the next level) keeps the dimension of its gadget.

Smallest open statement that would refute W-stability in the computational basis: line 09's Q-G (S33004), an $(a,b,5)$-gadget. Smallest open statement that would prove the bounded-excess form S32866: **weak $W$-stability at $w=4$** (proposed S33063): $\mathrm{ex}_4(m)\to\infty$, i.e. decompositions of $W_m$ all of whose terms have dimension $\ge5$ have unbounded excess. By K3, an excess-$0$ counterexample cannot contain two Pauli-translate terms of dimension $\ge2$, so it would need a genuinely new mechanism beyond pairing, blocks, sieves, export and merging.

On line 10's WS ([[S33037]]): nothing here threatens it. Lifted constructions lower the computational charge but have dimension $\le1$ per lifted pair in a Bell basis (1.4 Remark), and gadget families of bounded dimension satisfy it computationally.

## Hand-back

No counterexample to S32865/S32869 at $w\ge4$; no proof. Proposed cards in `cards-11/` (S33060–S33066).
- **PROVED S33060** lifting lemmas: a term of dimension $d$ is $2$ terms of dimension $d+1$ (linear, $\sum2^{-\dim}$ invariant) or $2$ of dimension $d+2$ ($\delta_{00}=\frac12(1+(-1)^{y_1y_2+y_1+y_2})$). With $\mathrm{ex}_w(m)$ = least excess of a $W_m$ decomposition with all dimensions $>w$: a decomposition of excess $e$ has $\ge(\mathrm{ex}_w(m)-e)/(2^{\lceil(w+1)/2\rceil}-1)$ terms of dimension $\le w$.
- **PROVED S33061** S32869 $\iff$ $\exists w$: $\mathrm{ex}_w(m)\ge cm$ $\iff$ charge form $\sum_s2^{-\dim s}\ge\theta m$ for $|S|\le(\frac12+\epsilon)m$ (= line 10's WS S33037 with the basis fixed to $L_Z$).
- **PROVED reduction S33062** (assumes S33063, concludes S32866): $\mathrm{ex}_w(m)\to\infty$ for one fixed $w$ gives $\chi(D^n_2)-\frac n2\to\infty$, via Theorem H/(D2) of line 03; no density $\beta$ needed.
- **OPEN S33063** weak $W$-stability at $w=4$: $\mathrm{ex}_4(m)\to\infty$. False for $w\le3$ (next item).
- **PROVED S33064** constructions: $\mathrm{ex}_0=0$; $\mathrm{ex}_1(m)=0$ for $m\equiv0,3\ (4)$, $\le1$ else ($m\ge5$); $\mathrm{ex}_2(4k)=0$; with line 09's (G5) gadget (rechecked) $\mathrm{ex}_3(5^H)\le3$, $\mathrm{ex}_3(m)=O(\log m)$; for $w\ge4$, $\mathrm{ex}_w(m)\le(2^{\lceil(w-3)/2\rceil}-1)\frac m2+O_w(\log m)$.
- **PROVED S33065** Lemma K: in a decomposition of $W_m$ ($m\ge3$) of excess $K$, a Pauli with nonzero $X$-part stabilizes at most $K+1$ terms with one sign. Corollaries: at excess $0$ any two terms have $\dim(\mathcal L\cap\mathcal L')\le\dim(\mathcal L\cap\mathcal L'\cap L_Z)+1$ with opposite signs off $L_Z$; at most $2K+2$ terms share a Lagrangian; at excess $0$ terms of dimension $\ge2$ have distinct Lagrangians. So count-preserving Pauli-orbit merges raise dimension by at most $\log_2(2K+2)$ and never apply to optimal decompositions (in particular not to line 09's gadget families).
- **PROVED S33066** closed routes: $|\chi_{>w}(W_m)-\chi_{>w}(\sum_{j\ge1}\mathbf 1_{\Lambda_{4j+1}})|\le2$ (sieve corrections are $W$ again); junk of terms confined to one block-parity sector never cancels across sectors.
- Re WS (S33037): nothing here threatens it; quadratic lifts lower the computational charge but are dimension $\le1$ per lifted pair in a Bell basis.
- Obstruction: line 09's Q-G (a dimension-5 gadget) is the smallest open refuting object; S33063 the smallest open proving statement for S32866.
