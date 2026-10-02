# Route 1 (round 21): $\chi(D^7_2)$ by hand

Status: done (2026-09-26); headline: $\chi(D^7_2)\ge4$ proved by hand (Theorem 1), $\chi(D^8_2)\le6$; rank 4 at $n=7$ undecided. Pure reasoning only; every "check" below is a hand check written out. Labels: **Proved / Sketch / Conjecture / False**.

## Plan

1. Reduce to terms supported on $V_7:=V_{\rm even}(7)$ and run Lemma A with $L_0=L_Z$. For every Pauli $q=(a,b)$ with $a\in V_7\setminus0$ (so $\lvert a\rvert\in\{2,4,6\}$) find a coordinate restriction of $\Pi_{\pm W_q}D^7_2$ that is a *one-point perturbation of $D^5_2$* or a weighted $W_5$.
2. Prove by hand that these one-point perturbations have rank $3$ (a rank-2 structure lemma on a 4-dimensional flat, plus a formula for quadratics through the edges).
3. Conclude $\chi(D^7_2)\ge4$ without the computer. Then: why the method stops exactly at $4$ (Bell slice), cheap structural constraints on a rank-4 decomposition, construction attempts at $5$ terms, and what carries over to $D^8_2$.

## 1. Notation and tools

$\Lambda_2\subset\mathbb F_2^n$ = weight-2 strings ("edges"), $V_n:=V_{\rm even}(n)$, $e_2(x)=\binom{\lvert x\rvert}2\bmod2$. Weyl action (round 3-W, P4): $(W_{(a,b)}\psi)(x)=i^{a\cdot b}(-1)^{b\cdot(x+a)}\psi(x+a)$, with $a\cdot b$ computed in $\mathbb Z$; $\Pi_{\epsilon Q}=\tfrac12(1+\epsilon Q)$.

**Fact 0 (Proved).** $D^n_2=\Pi_{+Z^{\otimes n}}D^n_2=\sum_jc_j\Pi_{+Z^{\otimes n}}s_j$, and $\Pi_{+Z^{\otimes n}}$ maps stabilizer states to stabilizer states or $0$. So an optimal decomposition may be taken with every support inside $V_n$. Then $(0,1^n)\in L_j$ for all $j$, and since every $(a,b)\in L_j$ commutes with it, $\lvert a\rvert$ is even.

**Lemma A (round 3-W, Proved).** $\chi(\psi)\ge\min\big(\lvert\operatorname{supp}_{L_0}\psi\rvert,\,1+\min_{q\notin L_0,\epsilon}\chi(\Pi_{\epsilon W_q}\psi)\big)$.

**Fact 1 (phases; standard, Proved).** A stabilizer state supported on a flat $A$ is $\lambda i^{\varphi}\mathbf 1_A$ with, in affine coordinates $t\in\mathbb F_2^d$ of $A$, $\varphi(t)=\sum_k\ell_kt_k+2Q(t)$, $\ell_k\in\mathbb Z_4$, $Q$ an $\mathbb F_2$-quadratic. Hence: (i) the difference of two such phases on the same $A$ is again of this form; (ii) $\varphi\bmod2$ is an $\mathbb F_2$-affine function; (iii) if $\varphi$ is even everywhere then all $\ell_k$ are even and $\varphi/2$ is an $\mathbb F_2$-quadratic function.

**Lemma Q (quadratics through the edges; Proved).** Let $t:\binom{[n]}2\to\mathbb F_2$. Every $\mathbb F_2$-quadratic $Q$ on $V_n$ with $Q(e_i+e_j)=t_{ij}$ for all edges is of the form
$$Q(x)=c\,(1+e_2(x))+t(X),\qquad t(X):=\sum_{\{i<j\}\subseteq X}t_{ij},\quad X=\operatorname{supp}x ,$$
for some $c\in\mathbb F_2$ (and $c=Q(0)$).
*Proof.* Write $Q=c+\sum\ell_ix_i+\sum_{i<j}q_{ij}x_ix_j$ on $\mathbb F_2^n$. The edge conditions give $q_{ij}=t_{ij}+c+\ell_i+\ell_j$. For $\lvert X\rvert$ even, $Q(x)=c+\ell(X)+\sum_{i<j\in X}(t_{ij}+c+\ell_i+\ell_j)=c+\ell(X)+t(X)+c\,e_2(x)+(\lvert X\rvert-1)\ell(X)=c(1+e_2(x))+t(X)$. $\square$

Special cases used below: $t\equiv1$ gives $Q=c(1+e_2)+e_2$; $t=1+[ij=kl]$ (one edge $kl$ flipped) gives $Q=c(1+e_2)+e_2+x_kx_l$.

**Hyperplane census of $V_5$ (hand check, Proved).** $V_5$ has dimension $4$; its affine hyperplanes are $\{x:\lambda\cdot x=c\}$ with $\lambda\in\{e_k,\ e_k+e_l\}$ (as $\lambda\sim\lambda+1^5$). Contents (points of $V_5$: $0$, $10$ edges, $5$ weight-4 points $1^5+e_k$):
- $x_k=0$: $0$, the $6$ edges avoiding $k$, $1^5+e_k$.
- $x_k=1$: the $4$ edges at $k$, the $4$ points $1^5+e_j$, $j\ne k$.
- $x_k=x_l$: $0$, edge $kl$, the $3$ edges inside $[5]\setminus\{k,l\}$, the $3$ points $1^5+e_j$, $j\notin\{k,l\}$.
- $x_k+x_l=1$: the $6$ edges between $\{k,l\}$ and the rest, $1^5+e_k$, $1^5+e_l$.

So **a hyperplane of $V_5$ contains at most $6$ edges**, with equality only for $\{x_k=0\}$ and $\{x_k+x_l=1\}$.

**Lemma R2 (rank-2 structure on a 4-dimensional flat; Proved).** Let $V$ be a $4$-dimensional affine space over $\mathbb F_2$, $f:V\to\mathbb C$, $S=\operatorname{supp}f$, $Z=V\setminus S$, and assume $\operatorname{hull}(S)=\operatorname{hull}(Z)=V$. If $f=c_1s_1+c_2s_2$ with stabilizer states $s_i\ne0$ supported on flats $A_i\subseteq V$, then one of:
- **(C) common support** $A_1=A_2=V$, and after relabelling $s_2\mapsto i^ks_2$: $f=c\,i^{\varphi}(1-i^{\psi})$ with $\psi$ a stabilizer phase (Fact 1(i)) and $Z=\{\psi\equiv0\bmod 4\}$. In particular, if $\lvert f\rvert$ is constant on $S$ then either $\psi\equiv2$ on $S$ (so $\mathbf 1_S=\psi/2$ is an $\mathbb F_2$-quadratic, and $f=2c\,i^{\varphi}$ on $S$) or $\psi$ is odd on $S$ (so $\mathbf 1_S=\psi\bmod2$ is affine and $\lvert S\rvert=8$). In general $\lvert f\rvert/\lvert c\rvert\in\{\sqrt2,2\}$ on $S$, $\sqrt2$ exactly where $\psi$ is odd.
- **(D) distinct supports**: after relabelling, $A_1$ is a hyperplane (dim $3$), $\dim A_2\le2$, $A_2\not\subseteq A_1$, $B:=A_1\cap A_2$ has $\lvert B\rvert\le\lvert A_2\rvert/2\le2$, $A_1\setminus B\subseteq S$, $A_2\setminus B\subseteq S$, and $S\subseteq A_1\cup A_2$, so $\lvert S\rvert\le 8+\lvert A_2\rvert-\lvert B\rvert$ and $\lvert A_1\cap S\rvert\ge6$;
- **(E)** $\lvert S\rvert\le8$.

*Proof.* Off $A_1\cup A_2$, $f=0$; on $A_1\setminus A_2$, $f=c_1s_1\ne0$; similarly on $A_2\setminus A_1$. Hence $S\subseteq A_1\cup A_2$ and $Z\subseteq B\cup C$, $C:=V\setminus(A_1\cup A_2)$.
If $A_1=A_2=:A$ then $S\subseteq A$ and $\operatorname{hull}(S)=V$ force $A=V$. Write $s_k=\lvert s_k\rvert i^{\varphi_k}\mathbf 1_V$, $f=c_1'i^{\varphi_1}(1+\kappa i^{\psi})$, $\psi=\varphi_2-\varphi_1$. As $Z\ne\emptyset$, pick $z\in Z$: $\kappa i^{\psi(z)}=-1$; replacing $s_2$ by $i^{\psi(z)}s_2$ gives $\kappa=-1$, $\psi(z)=0$, and then $f(x)=0\iff\psi(x)=0$. The values $\lvert1-i^{\psi}\rvert$ are $\sqrt2,2,\sqrt2$ for $\psi=1,2,3$. The two sub-cases follow from Fact 1(ii),(iii); an affine $\mathbb F_2$-function on a $4$-space that is neither $0$ nor $1$ has exactly $8$ ones.
If $A_1\subsetneq A_2$: $S\subseteq A_2$ forces $A_2=V$, and then $C=\emptyset$, $B=A_1$, so $Z\subseteq A_1\ne V$, contradicting $\operatorname{hull}(Z)=V$. So neither support contains the other, whence $\lvert B\rvert\le\lvert A_i\rvert/2$ and neither is $V$.
If both are hyperplanes: if parallel, $B=C=\emptyset$ and $Z=\emptyset$, impossible; otherwise $B$ is a $2$-flat and $B,A_1\setminus B,A_2\setminus B,C$ are the four cosets of $\vec B$, so $B\cup C$ is a hyperplane containing $Z$, contradiction.
So either both have dim $\le2$ (then $\lvert S\rvert\le8$: case (E)) or exactly one, $A_1$, is a hyperplane: case (D), with $\lvert A_1\cap S\rvert\ge\lvert A_1\setminus B\rvert\ge6$. $\square$

Two elementary facts used with (D): a $2$-flat meets a hyperplane in $0$, $2$ or $4$ points; so if $\lvert S\rvert\ge11$ in case (D) then $\lvert A_2\rvert-\lvert B\rvert\ge3$ forces $\lvert A_2\rvert=4$, $B=\emptyset$, and then $A_1\subseteq S$ (all $8$ points of a hyperplane in $S$).

## 2. One-point perturbations of $D^5_2$

**Lemma P (Proved).** On $\mathbb F_2^5$ each of the following has stabilizer rank exactly $3$:
- (P0) $f=D^5_2+\eta\,\delta_0$, $\lvert\eta\rvert=1$;
- (P1) $f=K_5^w:=D^5_2+(w-1)\delta_{p^\ast}$ ($p^\ast$ an edge, i.e. edge $p^\ast$ gets weight $w$), for every $w\notin\{1,-1\}$;
- (P4) $f=D^5_2+u\,\delta_{z^\ast}$, $\lvert z^\ast\rvert=4$, $\lvert u\rvert=1$.

(Rank $\le3$: sieve $\tfrac12(\mathbf 1_{V_5}-(-1)^{e_2}\mathbf 1_{V_5})=D^5_2$ plus one point term. $w=-1$ is a genuine exception: $K_5^{-1}=CZ_{kl}D^5_2$ has rank $2$.)

*Proof of $\ge3$.* Rank $1$ is impossible ($\lvert S\rvert\in\{9,10,11\}$ is not a power of $2$). By Fact 0 (applied with $\Pi_{+Z^{\otimes5}}$; all three $f$ live on $V_5$) a rank-2 decomposition may be taken inside $V:=V_5$. Hypotheses of Lemma R2: $S$ contains at least $9$ edges of $K_5$ forming a connected non-bipartite graph on $5$ vertices, so $\operatorname{hull}(S)=V$ (hull dimension $v-1=4$). For $Z$: in (P0) $Z=\{1^5+e_k\}_{k\le5}$, differences $e_k+e_l$ span $\vec V$; in (P1) $Z\supseteq\{0\}\cup\{1^5+e_k\}$; in (P4) $Z=\{0\}\cup\{1^5+e_k:k\ne k^\ast\}$ and the four vectors $1^5+e_k$ ($k\ne k^\ast$) are independent (an odd subset sums to $1^5+e_T\ne0$, an even one to $e_T\ne0$). So $\operatorname{hull}(Z)=V$ in all cases. Case (E) is excluded since $\lvert S\rvert\ge9$.

(P0). $S=\{0\}\cup\Lambda_2$, $\lvert S\rvert=11$, $\lvert f\rvert\equiv1$ on $S$. (C): $\psi$ odd needs $\lvert S\rvert=8$; $\psi\equiv2$ needs $\mathbf 1_S$ quadratic, and by Lemma Q with $t\equiv1$ and $Q(0)=1$: $c=1$, $Q\equiv1$, but $Q(1^5+e_k)$ must be $0$. (D): $\lvert S\rvert=11$ forces $A_1\subseteq S$, a hyperplane with $8$ points of $S$; by the census a hyperplane holds at most $6$ edges plus possibly $0$, i.e. $\le7$. $\square$

(P4). $S=\Lambda_2\cup\{z^\ast\}$, $\lvert S\rvert=11$, $\lvert f\rvert\equiv1$ on $S$. (C): $\psi$ odd impossible; $\psi\equiv2$: Lemma Q with $t\equiv1$, $Q(0)=0$ gives $Q=e_2$, and $e_2(z^\ast)=\binom42\equiv0\ne1$. (D): again a hyperplane with $8$ points of $S$, but it holds $\le6$ edges plus possibly $z^\ast$, i.e. $\le7$ points of $S$. $\square$

(P1). $S=\Lambda_2$ ($w\ne0$) or $\Lambda_2\setminus\{p^\ast\}$ ($w=0$); write $p^\ast=e_k+e_l$.
(C), $w=0$: $\lvert f\rvert\equiv1$ on the $9$ points of $S$; $\psi$ odd impossible; $\psi\equiv2$: Lemma Q with $t=1+[\cdot=kl]$, $Q(0)=0$: $Q=e_2+x_kx_l$, which is $1$ at the three weight-4 points containing $\{k,l\}$ (these lie in $Z$). Contradiction.
(C), $w\ne0$: the moduli on $S$ are $\lvert c\rvert\cdot\{\sqrt2,2\}$. If $\lvert w\rvert\notin\{1,\sqrt2,1/\sqrt2\}$ impossible. If $\lvert w\rvert=1$ all ten moduli agree: $\psi$ odd on $10$ points impossible, so $\psi\equiv2$ and $f=2c\,i^{\varphi}$ on $S$; then $\varphi\bmod2$ is affine and constant on the $9$ edges $\ne p^\ast$, more than half of $V$, hence constant, so $i^{\varphi}=\text{const}\cdot(-1)^{Q'}$ and $w=\pm1$, excluded. If $\lvert w\rvert=\sqrt2$ then $\psi$ is odd on exactly the $9$ edges $\ne p^\ast$ (and $2$ at $p^\ast$), so $\psi\bmod2$ is an affine function with $9$ ones; impossible. ($\lvert w\rvert=1/\sqrt2$ symmetric: $\psi$ odd only at $p^\ast$, one "1", impossible.)
(D): $\lvert A_1\cap S\rvert\ge6$ and $S\subseteq\Lambda_2$, so by the census $A_1$ is $\{x_m=0\}$ or $\{x_m+x_{m'}=1\}$, $\lvert B\rvert=2$, $B$ = the two non-edges of $A_1$, $A_2=B\cup(B+d)$ a $2$-flat with $B+d\subseteq S\setminus A_1$.
 - $A_1=\{x_m=0\}$: $B=\{0,1^5+e_m\}$, so $B+d=\{d,d+1^5+e_m\}$ with both in $\Lambda_2\cap\{x_m=1\}$: $d=e_m+e_j$ gives $d+1^5+e_m=1^5+e_j$ of weight $4$. Contradiction.
 - $A_1=\{x_m+x_{m'}=1\}$: $B=\{1^5+e_m,1^5+e_{m'}\}$; the two points of $B+d$ are edges summing to $e_m+e_{m'}$, hence of the form $\{m,j\},\{m',j\}$, which lie in $A_1$, not in its complement. Contradiction. $\square$

We also use **Theorem 2 of round 3-W (Proved there):** $\chi(\sum_{i\le m}\alpha_i\delta_{e_i})\ge\lceil m/2\rceil$ whenever all $\alpha_i\ne0$.

## 3. Theorem 1: $\chi(D^7_2)\ge4$, by hand

**Theorem 1 (Proved).** $\chi(D^7_2)\ge4$. Hence $\chi(D^7_2)\in\{4,5,6\}$ with no computer input, and also $\chi(D^n_2)\ge4$ for all $n\ge7$ (restriction $x_n=0$).

*Proof.* Let $\psi=D^7_2=\sum_{j\le r}c_js_j$ be optimal with supports in $V_7$ (Fact 0). Lemma A with $L_0=L_Z$: $\lvert\operatorname{supp}_{L_Z}\psi\rvert=21$. So it suffices to show $\chi(\Pi_{\epsilon W_q}\psi)\ge3$ for every $\epsilon$ and every $q=(a,b)$ with $a\ne0$ that can lie in some $L_j$, i.e. $a\in V_7\setminus0$, $\lvert a\rvert\in\{2,4,6\}$. By $S_7$-symmetry fix $a$. Throughout, $2\Pi_{\epsilon W_q}\psi=\psi+\epsilon W_q\psi$ and $(\epsilon W_q\psi)(x)=\epsilon i^{a\cdot b}(-1)^{b\cdot(x+a)}\psi(x+a)$; coordinate restrictions do not increase $\chi$.

*Case $\lvert a\rvert=2$, $a=e_6+e_7$.* Write $x=(x',x_6,x_7)$.
 - If $a\cdot b=b_6+b_7=1$: on the slice $(x_6,x_7)=(1,0)$ we have $\psi(x',1,0)=W_5(x')$ and $\psi(x+a)=\psi(x',0,1)=W_5(x')$, so $2\Pi\psi\vert_{(1,0)}=\sum_{i\le5}\big(1+\epsilon i(-1)^{b_i+b_7}\big)\delta_{e_i}$, all five coefficients $1\pm i\ne0$. Theorem 2 of 3-W: rank $\ge3$.
 - If $b_6=b_7=\beta$: on the slice $(0,0)$, $\psi(x',0,0)=D^5_2(x')$ and $\psi(x',1,1)=\delta_0(x')$ with coefficient $\eta=\epsilon i^{2\beta}(-1)^{2\beta}=\epsilon(-1)^{\beta}\in\{\pm1\}$. So $2\Pi\psi\vert_{(0,0)}=D^5_2+\eta\delta_0$: rank $3$ by (P0).

*Case $\lvert a\rvert=4$, $a=e_4+e_5+e_6+e_7$.* Restrict to $x_4=x_5=0$ (coordinates $\{1,2,3,6,7\}$ remain). There $\psi=D^5_2$, and $\psi(x+a)\ne0$ forces $x+a$ to be an edge containing $4,5$, i.e. $x+a=e_4+e_5$, $x=e_6+e_7$. So the restriction is $D^5_2+u\,\delta_{e_6+e_7}$ with $u=\epsilon i^{a\cdot b}(-1)^{b_4+b_5}\in\{\pm1,\pm i\}$, i.e. $K_5^w$ with $w=1+u\in\{0,2,1+i,1-i\}$, never $\pm1$. Rank $3$ by (P1).

*Case $\lvert a\rvert=6$, $a=e_1+\dots+e_6$.* Restrict to $x_1=x_2=0$ (coordinates $\{3,4,5,6,7\}$). There $\psi=D^5_2$, and $\psi(x+a)\ne0$ forces $x+a=e_1+e_2$, i.e. $x=e_3+e_4+e_5+e_6$, a weight-4 point of $V_5$. So the restriction is $D^5_2+u\,\delta_{z^\ast}$ with $u$ a unit: rank $3$ by (P4).

Hence $r\ge\min(21,1+3)=4$. $\square$

**Remarks.** (1) This replaces both exhaustive computations of round 4-D (restriction–lift and the 120-class ratio solver); it agrees with them. (2) Sanity check of the method one size down: for $D^6_2$ the same slices are one-point perturbations of $D^4_2$, which can have rank $2$ (e.g. $D^4_2+\delta_0=\mathbf 1_{V_4}-\delta_{1^4}$), so Lemma A gives only $\chi(D^6_2)\ge3$ — the true value, consistent. (3) Choice of slices: the point of every restriction is that it keeps a full $D^5_2$ while the translate $\psi(\cdot+a)$ meets the slice in a single point (or, for $\lvert a\rvert=2$, $a\cdot b$ odd, a $W_5$ with non-cancelling coefficients).

## 4. Why single-step Lemma A stops at $4$ (for $D^7_2$ and $D^8_2$)

**Proposition 4.1 (Proved).** For $\psi=D^7_2$ and *every* Lagrangian $L_0$, the Lemma A bound $\min(\lvert\operatorname{supp}_{L_0}\psi\rvert,1+\min_{q\notin L_0,\epsilon}\chi(\Pi_{\epsilon W_q}\psi))$ is $\le4$.
*Proof.* If $L_0=L_Z$: $q=(e_6+e_7,0)$, $\epsilon=-1$ gives the Bell identity $\Pi_{-X_6X_7}D^7_2=\tfrac12(\lvert00\rangle-\lvert11\rangle)\otimes(D^5_2-\delta_0)$, and $D^5_2-\delta_0=\tfrac12\mathbf 1_{V_5}-\tfrac12(-1)^{e_2}\mathbf 1_{V_5}-\delta_0$ has rank $3$ (with (P0)). If $L_0\ne L_Z$ then some $(0,e_i)\notin L_0$, and $\Pi_{\pm Z_i}$ is the restriction $x_i=0$ or $1$, giving $D^6_2$ or $W_6$, both of rank $3$. $\square$

**Proposition 4.2 (Proved).** The same holds for $D^8_2$ with bound $4$: for $L_0=L_Z$ the Bell projection is $\tfrac12(\lvert00\rangle-\lvert11\rangle)\otimes(D^6_2-\delta_0)$ and
$$D^6_2-\delta_0=\tfrac12\mathbf 1_{V_6}-\tfrac12(-1)^{e_2}\mathbf 1_{V_6}-(\delta_0+\delta_{1^6})$$
(the sieve gives weights $2$ and $6$; the junk $1^6$ and the new $-\delta_0$ merge into the line $\{0,1^6\}$ with phase $(+,+)$), so rank $\le3$; for $L_0\ne L_Z$ containing all $(0,e_i+e_k)$, $L_0$ is the GHZ-type Lagrangian $\langle(0,\text{even}),(1^8,b_0)\rangle$, which does not contain the Bell $q=(e_7+e_8,0)$; for any other $L_0$ some $(0,e_i+e_k)\notin L_0$ and the restriction $x_i+x_k=1$ gives $K_{2,6}=W_2\otimes W_6$, rank $3$. $\square$

So **no single projection–separation step, with a fixed frame, can prove $\chi(D^7_2)\ge5$ or $\chi(D^8_2)\ge5$.** The only single-step escape is Lemma A$^+$ (the prover chooses $Q$ inside the killed term's stabilizer group), which needs a case analysis over all possible terms.

**What Lemma A$^+$ would need at $n=7$ (Sketch).** For the Bell-type term $s=\Phi^+_{67}\otimes\delta_0$ (killed by $\Pi_{-X_6X_7}$), the other available $Q$ are $(e_6+e_7,(b',\beta,\beta))$ with $b'\in\mathbb F_2^5$ arbitrary. With $b'=1^5$, $\beta=0$ one gets (computation as in Theorem 1: $\eta=-1$, and the $(1,0)$-slice coefficients are $1+\epsilon(-1)^{b_i}=2$)
$$\Pi\psi=\tfrac12(D^5_2-\delta_0)\otimes(\lvert00\rangle-\lvert11\rangle)+W_5\otimes(\lvert01\rangle+\lvert10\rangle)\ \cong\ \varphi:=\tfrac12(D^5_2-\delta_0)\otimes\lvert0\rangle+W_5\otimes\lvert1\rangle$$
(up to a two-qubit Clifford and a stabilizer factor). So this particular adversary is beaten iff $\chi(\varphi)\ge4$; a rank-3 $\varphi$ would need three terms restricting simultaneously to rank-3 decompositions of $D^5_2-\delta_0$ ($x_6=0$) and of $W_5$ ($x_6=1$). I did not settle $\chi(\varphi)$ (Open).

## 5. Constraints on a hypothetical rank-4 decomposition of $D^7_2$

Let $D^7_2=\sum_{j\le4}c_js_j$, supports $A_j\subseteq V_7$ (Fact 0). Every restriction of rank $\ge k$ must be hit by at least $k$ terms.

**Proposition 5.1 (Proved).**
- (S1) For each vertex $i$: at most one $A_j\subseteq\{x_i=1\}$ (restriction $x_i=1$ is $W_6$, rank $3$) and at most one $A_j\subseteq\{x_i=0\}$ ($D^6_2$, rank $3$).
- (S2) For each ordered pair $i\ne k$: at most one $A_j$ avoids $\{x_i=1,x_k=0\}$ (that restriction is $W_5$, rank $3$). On a flat, "avoids" means $x_i\equiv0$, or $x_k\equiv1$, or $x_i=x_k$ as functions on $A_j$ (the image of $A_j$ under $(x_i,x_k)$ is an affine subset of $\mathbb F_2^2$ missing $(1,0)$).
- (S3) For each partition $[7]=A\sqcup B$, $\lvert A\rvert=3$: at most one $A_j$ lies in $\{\lvert x_A\rvert\ \text{even}\}$ (the complementary flat carries $W_3\otimes W_4$, of rank $\ge3$ by the proved bound $\gamma(a,b)\ge\lfloor\frac{a-1}2\rfloor+\lfloor\frac{b-1}2\rfloor+1$).
- (S4) For every term $j$, every $q\in L_j\setminus L_Z$ and the killing sign $\epsilon$: the three other terms, projected by $\Pi_{\epsilon W_q}$ and restricted to the slice used in Theorem 1, form a rank-3 decomposition of the corresponding slice state ($D^5_2\pm\delta_0$, $K_5^w$, $D^5_2+u\delta_{z^\ast}$, or a weighted $W_5$); in particular none of them vanishes there.

**Proposition 5.2 (Proved, conditional on the computer value $\gamma(3,4)=\chi(W_3\otimes W_4)=4$).** Every term of a rank-4 decomposition of $D^7_2$ has $\dim A_j\ge3$ (at least $8$ points). In particular no point, line, Bell-pair or plane term occurs.
*Proof.* If $\gamma(3,4)=4$, (S3) sharpens to: no $A_j$ lies in $\{\lvert x_A\rvert\text{ even}\}$ for any $3$-set $A$ (else restricting to the complement kills $s_j$ and leaves $\le3$ terms for $W_3\otimes W_4$). Since $A_j\subseteq\ker\lambda$ iff $\lambda$ vanishes on $\operatorname{span}(A_j)$, the annihilator $N_j\subseteq V_7^\ast=\mathbb F_2^7/\langle1^7\rangle$ of $\operatorname{span}(A_j)$ contains no class of "type 3" (classes $\{\lambda,\lambda+1^7\}$ with weights $\{3,4\}$). Claim: a subspace $N$ of $\mathbb F_2^7/\langle1^7\rangle$ with no type-3 class has $\dim N\le2$. Indeed each nonzero class has a unique representative of weight $\le2$; the sum of two such representatives has weight $\le4$, so (being in the lift of $N$ and not of type 3) weight $\le2$; hence these representatives with $0$ form a subspace of $\mathbb F_2^7$ all of whose vectors have weight $\le2$, and a $3$-dimensional subspace always contains a vector of weight $\ge3$ (sum of an echelon basis). So $\dim\operatorname{span}(A_j)=6-\dim N_j\ge4$ and $\dim A_j\ge3$. $\square$

(The same argument lists the possible $N_j$ of dimension $2$: $\langle e_i,e_k\rangle$ or $\langle e_i+e_k,e_i+e_l\rangle$.) Note the contrast with $D^6_2$, whose unique optimal decomposition contains a point term ($-\delta_{1^6}$): at $n=7$ the $W_3\otimes W_4$ restriction forbids such terms. Proposition 5.2 would be unconditional after a hand proof of $\gamma(3,4)=4$, which is route 3's target; with it, the remaining rank-4 search space is "four flats of dimension $3..6$ in $V_7$", which is where a hand classification would have to start. (I checked that Lemma A with $L_0=L_Z$ does *not* give $\gamma(3,4)\ge4$: for $a=(0,a_B)$ the projection is $\sum_{i\in A}\delta_{e_i}\otimes\Pi_{\epsilon_iq_B}W_B$, and with all $\epsilon_i$ equal and $q_B$ a Bell Pauli on $B$ this is $W_3\otimes(\text{stabilizer})$, rank $2$.)

## 6. Upper bounds and constructions

**6.1 Symmetric and sieve-based decompositions give $6$ (Proved).** By Lemma Q, the only quadratics on $V_7$ that equal $1$ on all $21$ edges are $e_2$ and $1$; so a pair of terms with common support $V_7$ realising all edges with value $1$ is the sieve, with junk the weight-6 layer $\{1^7+e_k\}\cong W_7$ of rank $4$: total $6$. Every $S_7$-invariant stabilizer state on $V_7$ is a function of $\lvert x\rvert\bmod4$ on its support; and no $S_6$-invariant decomposition exists at all with $\le5$ terms that I can see (at $x_7=1$ the invariant phases cannot separate $\lvert x'\rvert=1$ from $\lvert x'\rvert=5$, and the only invariant flat containing a point with $\lvert x'\rvert=5$, $x_7=1$ is the whole odd layer) — Sketch. So a $5$-term decomposition, if it exists, has a small symmetry group.

**6.2 Tile splittings of $K_7$ all give $6$.** tile16 ($K_6$ on $\{2..7\}$ + edge $17$, rank $3$) + star $\{12,\dots,16\}\cong W_5$ (rank $3$); $K_5$ sieve ($2$) + $\{67\}$ ($1$) + $K_{2,5}=W_2\otimes W_5$ ($3$); $K_5$ ($2$) + $K_{1,1,5}$, where $3\le\chi(K_{1,1,5})\le4$ (lower: restriction $x_6=1$ is $W_6$; upper: $K_{2,4}=W_2\otimes W_4$ plus the triangle $\{56,57,67\}=\mathbf 1_{\{0,56,57,67\}}-\delta_0$). A rank-3 $K_{1,1,5}$ would give $\chi(D^7_2)\le5$; but **(Proved)** $\chi(K_{1,1,5})\ge\chi(\Pi_{+X_6X_7}\Psi_{K_{1,1,5}})$, and $\Pi_{+X_6X_7}\Psi_{K_{1,1,5}}=W_5\otimes\Psi^+_{67}+\tfrac12\delta_0\otimes\Phi^+_{67}$ is, up to a two-qubit Clifford, the weighted $W_6$ with weights $(1,1,1,1,1,\tfrac12)$. A $2$-term block on $V_{\rm odd}(4)$ (the only way to get $W_4$ in two terms with common support) forces equal moduli (hand check: the zero set $\{\lvert x\rvert=3\}$ has hull $V_{\rm odd}(4)$, so $\psi\equiv2$ on the weight-1 points), so the $\tfrac12$ cannot sit in a block; I expect this weighted $W_6$ to have rank $4$ (Conjecture), which would kill this route.

**6.3 A better bound at $n=8$ (Proved): $\chi(D^8_2)\le6$** (round 4-D table: $7$). Merge the junk of the $K_6$ sieve with the *disjoint* edge $78$ (merge family with $J=\{1_S\}$, $S'=\{1_S,e_7+e_8\}$), and use that $W_2$ is free in $K_{2,6}$:
$$D^8_2=\underbrace{\tfrac12\mathbf 1_A-\tfrac12(-1)^{e_2(x_{1..6})}\mathbf 1_A}_{K_6\ +\ \delta_{1^600}}+\underbrace{\big(\delta_{e_7+e_8}-\delta_{1^600}\big)}_{\text{line}}+\sum_{k=1}^3\underbrace{(\delta_{e_{2k-1}}+\delta_{e_{2k}})\otimes(\delta_{10}+\delta_{01})_{78}}_{C_4\ \text{planes}},$$
$A=\{x_7=x_8=0,\ \lvert x_{1..6}\rvert\text{ even}\}$. Six stabilizer terms; checked by hand: the first two give $K_6$ plus $1^600$, the line swaps $1^600$ for edge $78$, the three planes are the $12$ edges of $K_{2,6}$. So $K_6\sqcup K_2$ has rank $3$ like tile16, and $4\le\chi(D^8_2)\le6$ (efficiency $28/6$, not a record).

**6.4 The complement splitting of $D^8_2$ (Proved identity; open target).** Use the CNOT change of coordinates $y_i=x_i+x_8$ ($i\le7$), $s=x_8$ on $V_8$: then $y\in V_7$, and $x=(y,0)$ has weight $\lvert y\rvert$ while $x=(y+1^7,1)$ has weight $8-\lvert y\rvert$. Hence
$$D^8_2\ \cong\ D^7_2(y)\otimes\lvert0\rangle_s+D^7_6(y)\otimes\lvert1\rangle_s\ \overset{H_s}{\cong}\ \tfrac1{\sqrt2}\Big(\underbrace{(D^7_2+D^7_6)}_{\text{sieve on }V_7}\otimes\lvert0\rangle+h\otimes\lvert1\rangle\Big),\qquad h:=D^7_2-D^7_6 .$$
So $\chi(h)\le\chi(D^8_2)\le2+\chi(h)$, and also $\chi(D^7_2)\le2+\chi(h)$ (as $D^7_2=\tfrac12(\text{sieve}+h)$). In particular **$\chi(D^7_2-D^7_6)\le3$ would give $\chi(D^7_2)\le5$ and $\chi(D^8_2)\le5$, i.e. a tile of efficiency $28/5=5.6>16/3$, a new record.** Evidence that $h$ is "easier" than $D^7_2$: its Bell projection has rank $2$, not $3$. Indeed $h=D^5_2\lvert00\rangle+(W_5-\delta_{1^5})(\lvert01\rangle+\lvert10\rangle)+(\delta_0-D^5_4)\lvert11\rangle$ in the split $(x',x_6,x_7)$, and
$$\Pi_{-X_6X_7}h=\tfrac12\big(D^5_2+D^5_4-\delta_0\big)\otimes(\lvert00\rangle-\lvert11\rangle)=\tfrac12\big(\mathbf 1_{V_5}-2\delta_0\big)\otimes(\lvert00\rangle-\lvert11\rangle).$$
Against this, $\Pi_{+X_6X_7}h\cong\rho:=\tfrac12(D^5_2-D^5_4+\delta_0)\otimes\lvert0\rangle+(W_5-\delta_{1^5})\otimes\lvert1\rangle$, and any decomposition of $h$ projects onto one of $\rho$, so $\chi(h)\ge\chi(\rho)$. The first block $\tfrac12(D^5_2-D^5_4+\delta_0)$ has values $(+,+,-)\cdot\tfrac12$ on weights $0,2,4$ of $V_5$; by Lemma Q ($t\equiv0$ forces $Q=c(1+e_2)$, and $Q(0)=0$ forces $Q\equiv0$) it is not a single stabilizer state. The second block is cheap: **$W_5-\delta_{1^5}$ has rank $2$** (Proved): on $V_{\rm odd}(5)$, $\tfrac12(1+(-1)^{e_2})$ is the indicator of weights $\{1,5\}$ ($\binom12=0$, $\binom32=1$, $\binom52=0$), and twisting by $(-1)^{x_1x_2}$ flips exactly the sign at $1^5$:
$$W_5-\delta_{1^5}=\tfrac12(-1)^{x_1x_2}\mathbf 1_{V_{\rm odd}(5)}+\tfrac12(-1)^{x_1x_2+e_2(x)}\mathbf 1_{V_{\rm odd}(5)} .$$
(I first claimed rank $3$ here via a projection $\kappa$ on $\mathbb F_2^3$; that was **False** — $\kappa=2\delta_0+\sum_{i\le3}\delta_{e_i}-\delta_{111}=(-1)^{y_1y_2}\mathbf 1_{\mathbb F_2^3}+s_2$ with $s_2$ supported on the plane $\{000,110,101,011\}$ with signs $(+,+,-,-)$, rank $2$.)

**Lower bound (Proved): $\chi(h)\ge3$.** Restrict $h$ to $x_7=0$: $D^6_2-\delta_{1^6}$ on $V_6$ ($+1$ on the $15$ edges, $-1$ at $1^6$). Rank $2$ is impossible: the argument of Lemma R2 is dimension-free except for the final count, so with $\dim V_6=5$, $Z=\{0\}\cup\{\text{weight }4\}$ (hull $V_6$) and $\lvert S\rvert=16$: (C) $\psi\equiv2$ needs $\mathbf 1_S=e_2$ (fine) but then $i^{\varphi}$ is constant on the edges (their hull is $V_6$), so $\varphi=\text{const}+2R$ with $R$ constant on edges and different at $1^6$, impossible by Lemma Q ($R=c(1+e_2)+\text{const}$ takes the same value on edges and at $1^6$ since $e_2(1^6)=1$); $\psi$ odd needs $\mathbf 1_S$ affine, but $12+13+14=1234\notin S$. (D) needs a hyperplane of $V_6$ with $\ge12$ points of $S$; the census of $V_6$ ($x_k=0$: $10$; $x_k=1$: $5+1$; $x_k=x_l$: $7+1$; $x_k\ne x_l$: $8$; $\lvert x_T\rvert$ even, $\lvert T\rvert=3$: $6$; odd: $9+1$) gives at most $10$. Two flats of dim $\le3$ cover $\le16$ points and would need a $3$-flat inside $S$, but a $3$-flat holds $\le6$ edges. $\square$ Also $\chi(D^6_2-\delta_{1^6})\le3$ (sieve $-2\delta_{1^6}$).

So $3\le\chi(h)\le6$ ($h=\text{sieve}-2D^7_6$), and **$\chi(D^7_2-D^7_6)=3$?** is the sharpest small open question this route produced: a yes gives $\chi(D^7_2)\le5$ and the record tile $\chi(D^8_2)\le5$. A rank-3 $h$ needs three terms whose $\Pi_{+X_6X_7}$-parts form a rank-3 decomposition of $\rho$ (so in particular $\chi(\rho)\le3$) and whose $\Pi_{-X_6X_7}$-parts sum to $\tfrac12(\mathbf 1_{V_5}-2\delta_0)\otimes\Phi^-$.

**6.5 The natural rank-3 ansatz for $h$ fails (Proved, conditional on hypothesis U).** Hypothesis U: every rank-3 decomposition of $D^6_2-\delta_{1^6}$ is $\{\tfrac12\mathbf 1_{V_6},\,-\tfrac12(-1)^{e_2}\mathbf 1_{V_6},\,-2\delta_{1^6}\}$ (the analogue of the computer-verified uniqueness of the sieve for $D^6_2$; I have only checked by hand, via Lemma R2 in dimension $5$, that a *two-term* sub-sum with common support $V_6$ equal to the sieve must be this pair). Under U, $\chi(h)\ge4$.
*Proof.* Coordinates $x'\in\mathbb F_2^6$ on $V_7$ ($x_7=\sum x'_i$), so $\{x_7=0\}=V_6$ and $\{x_7=1\}=V_{\rm odd}(6)$. A rank-3 decomposition of $h$ restricts on $V_6$ to one of $D^6_2-\delta_{1^6}$ (rank $3$, so no term vanishes there), hence by U: $T_1\vert_{V_6}=\tfrac12\mathbf 1$, $T_2\vert_{V_6}=-\tfrac12(-1)^{e_2}$, $T_3\vert_{V_6}=-2\delta_{1^6}$. Each $T_k$ is supported on $V_6$ or on all of $\mathbb F_2^6$ ($k=1,2$), resp. on a point or a line ($k=3$), so $T_3$ contributes at most one point $p$ on $V_{\rm odd}(6)$, where $h=[\lvert x'\rvert=1]-[\lvert x'\rvert=5]$ (12 points, $20$ zeros at weight $3$). If $T_1$ or $T_2$ is supported on $V_6$ only, $V_{\rm odd}(6)$ receives one full-modulus term plus one point: cannot vanish at $19$ points. So both are full. A stabilizer phase on $\mathbb F_2^6$ that is prescribed on the hyperplane $V_6$ is determined on the other coset up to $\text{const}+2m$ with $m$ affine (write $\Phi=\ell+2Q$ in coordinates with $t_1$ the coset coordinate: vanishing of $\Phi-\Phi_0$ on $t_1=0$ forces its $t_1=0$ part to be $2\cdot$affine, so on $t_1=1$ it is $\text{const}+2\cdot$affine). Hence on $V_{\rm odd}(6)$: $T_1=\lambda_1(-1)^{m_1}$, $T_2=\lambda_2(-1)^{e_2+m_2}$ with $\lvert\lambda_k\rvert=\tfrac12$. Vanishing at $\ge19$ weight-3 points (where $e_2=1$) forces $(-1)^{m_1+m_2}$ constant on $>16$ points, so $m_1+m_2$ constant, and then $T_1+T_2=2\lambda_1(-1)^{m_1}\mathbf 1_{\{\lvert x'\rvert\in\{1,5\}\}}$. This must be $+1$ at the weight-1 points $\ne p$ and $-1$ at the weight-5 points $\ne p$. If $p$ is not of weight $1$, $m_1$ is constant on $\{e_1,\dots,e_6\}$, whose hull is $V_{\rm odd}(6)$, so $m_1$ is constant and all weight-5 points get $+$: contradiction. If $p=e_k$, $m_1$ is constant on $\{e_i\}_{i\ne k}$, whose hull is $\{x_k=0\}\cap V_{\rm odd}(6)$, so $m_1\in\{c,c+x_k\}$; either way the weight-5 point $1^6+e_k$ (which has $x_k=0$ and is $\ne p$) gets the sign $+$: contradiction. $\square$

So a rank-3 $h$ (and through it $\chi(D^8_2)\le5$) would have to restrict to a *non-sieve* rank-3 decomposition of $D^6_2-\delta_{1^6}$. Deciding U by hand is the concrete next step for this sub-question.

## 7. $D^8_2$

- **Bounds: $4\le\chi(D^8_2)\le6$.** Lower: $\lceil(8-1)/2\rceil=4$ (already hand-provable before this round; also from Theorem 1 by restriction). Upper: 6.3 above (new; the table had $7$).
- **Lemma A cannot give $5$** (Proposition 4.2): the Bell slice is $D^6_2-\delta_0$, of rank $3$ via the merged line $\{0,1^6\}$. The Theorem-1 slices at $n=8$ are one-point perturbations of $D^6_2$, and at least one of them has rank $3$: e.g. for $\lvert a\rvert=4$ the slice $K_6$ minus an edge is $\text{sieve}_6-(\delta_{1^6}+\delta_{e})$, where $\{1^6,e\}$ is a line (so $K_6-e$ is a rank-3 tile with $14$ edges).
- **Record-relevant reformulation (6.4):** $\chi(D^8_2)\le2+\chi(D^7_2-D^7_6)$ and $\chi(D^7_2-D^7_6)\ge3$. A tile beating $16/3$ at $n=8$ needs $\chi(D^8_2)\le5$; via 6.4 it suffices that $\chi(D^7_2-D^7_6)=3$.

## 8. What I tried that did not work (for the record)

- A 4- or 5-term merge in the tile16 style: the only flats through the $K_6$ junk $1_S$ that contain further star edges also contain weight-4 points on which the sieve is $0$ (e.g. the plane through $1_S$, $e_1+e_7$, $e_1+e_j$ has fourth point $1_S+e_7+e_j$, of weight $4$ with $x_1=0$, i.e. a point of $A$ where the sieve is $0$). So the tile16 bonus is exactly one edge (as the paper notes), and the star $K_{1,5}$ costs $3$.
- Symmetric/sieve decompositions: capped at $6$ by the mod-4 wall and Lemma Q (6.1).
- Lemma A with any fixed frame for rank $\ge5$: capped at $4$ (Section 4).
- Lemma A for $W_3\otimes W_4$ with $L_0=L_Z$: capped at $3$ (end of Section 5).
- A claimed rank-3 lower bound for $W_5-\delta_{1^5}$ (**False**; it has rank $2$, see 6.4).

## Summary

**Results.**
1. **Theorem 1 (Proved, by hand): $\chi(D^7_2)\ge4$**, replacing both exhaustive computations of round 4-D. Proof: Lemma A with $L_0=L_Z$ after projecting all terms into $V_7$; for every Pauli with $X$-part $a$ of weight $2,4,6$ a two-coordinate (or one-slice) restriction of $\Pi_{\pm W_q}D^7_2$ is a weighted $W_5$ with coefficients $1\pm i$, or one of the one-point perturbations $D^5_2\pm\delta_0$, $K_5^w$ ($w\in\{0,2,1\pm i\}$), $D^5_2+u\delta_{z^\ast}$ ($\lvert z^\ast\rvert=4$), all of rank exactly $3$ (**Lemma P, Proved**, via a rank-2 structure lemma on 4-flats, Lemma R2, the hyperplane census of $V_5$, and Lemma Q: the quadratics on $V_n$ with prescribed edge values are $c(1+e_2)+t(X)$). Status now: $\chi(D^7_2)\in\{4,5,6\}$ with no computer input.
2. **The method is exactly saturated (Proved):** single-step projection–separation with any fixed frame gives at most $4$ for both $D^7_2$ and $D^8_2$ (Bell slices $D^5_2-\delta_0$, $D^6_2-\delta_0$ have rank $3$; the latter via the new line merge $\{0,1^6\}$). Rank $\ge5$ needs Lemma A$^+$ or a genuinely two-step argument; the first adversary to beat is $\varphi=\tfrac12(D^5_2-\delta_0)\otimes\lvert0\rangle+W_5\otimes\lvert1\rangle$ (need $\chi(\varphi)\ge4$; open).
3. **Rank-4 structure (Proved):** incidence constraints (S1)-(S4); and, **conditional on the computer value $\gamma(3,4)=4$**, every term of a rank-4 decomposition has support of dimension $\ge3$ (no point, line, Bell or plane terms). Rank 4 itself is **undecided**.
4. **$\chi(D^8_2)\le6$ (Proved, explicit; table had $7$):** $K_6\sqcup K_2$ is a rank-3 merge tile and $K_{2,6}=W_2\otimes W_6$ costs $3$. So $4\le\chi(D^8_2)\le6$.
5. **Complement splitting (Proved identity):** $D^8_2\cong\text{sieve}_7\otimes\lvert0\rangle+(D^7_2-D^7_6)\otimes\lvert1\rangle$, so $\chi(D^8_2)\le2+\chi(h)$ and $\chi(D^7_2)\le2+\chi(h)$ for $h=D^7_2-D^7_6$; $3\le\chi(h)\le6$ (lower bound Proved via $D^6_2-\delta_{1^6}$). $\chi(h)=3$ would give $\chi(D^7_2)\le5$ and a **record tile** $\chi(D^8_2)\le5$ ($28/5>16/3$); the natural (sieve-restricting) rank-3 ansatz is **excluded** (Proved conditional on uniqueness hypothesis U for $D^6_2-\delta_{1^6}$). Side facts: $W_5-\delta_{1^5}$ has rank $2$ (twisted sieve); $K_6-e$ has rank $3$.

**Conjecture (low–moderate confidence):** $\chi(D^7_2)\ge5$ (local-search evidence of round 4-D plus the failure of every merge I tried); I would not rule out $6$.

**Most promising next steps.** (a) Hand proof of $\gamma(3,4)=4$ (route 3): makes Proposition 5.2 unconditional and shrinks a rank-4 decomposition to four flats of dimension $\ge3$, where Lemma A$^+$ has many Paulis to choose from. (b) Decide $\chi(\varphi)\ge4$ (the Bell adversary under Lemma A$^+$). (c) Decide hypothesis U / $\chi(D^7_2-D^7_6)=3$: the only route I found that could produce a record tile at $n=8$.

---

# Part 2 (continuation, 2026-09-26): towards $\chi(D^7_2)\ge5$

Plan: (i) decide $\chi(\varphi_\eta)$ for $\varphi_\eta:=\tfrac12(D^5_2+\eta\delta_0)\otimes\lvert0\rangle+W_5\otimes\lvert1\rangle$, $\eta=\pm1$ (the Section-4 adversary is $\varphi_{-1}$); (ii) turn it into a Lemma A$^+$ exclusion of term types; (iii) map what remains among Bell-pair projections.

## 9. Theorem 2: $\chi(\varphi_\eta)\ge4$ for $\eta=\pm1$

As a function on $\mathbb F_2^6$ (vertex $6$ = the extra qubit), $\varphi_\eta$ is supported on $V_6$: value $\tfrac12$ on the $10$ edges inside $[5]$, $1$ on the $5$ edges $\{j,6\}$ ("star"), $\tfrac\eta2$ at $0$, and $0$ at weights $4,6$. So Fact 0 applies (terms in $V_6$, $X$-parts even), and $\lvert\operatorname{supp}_{L_Z}\varphi_\eta\rvert=16$. By Lemma A it suffices to show $\chi(\Pi_{\epsilon W_q}\varphi_\eta)\ge3$ for all $q=(a,b)$, $a\in V_6\setminus0$, all $\epsilon$. The symmetry is $S_5$ on $[5]$, so the cases are: $\lvert a\rvert=2$ with $a\subseteq[5]$ or $6\in a$; $\lvert a\rvert=4$ with $a\subseteq[5]$ or $6\in a$; $a=1^6$. Write $\zeta,\zeta'$ for the unit factors $\epsilon i^{a\cdot b}(-1)^{b\cdot(x+a)}$ (always in $\{\pm1,\pm i\}$).

**Lemma W4 (weighted $K_4$; Proved).** On $V_4$ (vertices $\{1,2,3,6\}$, dim $3$, points $0$, six edges, $1236$), let $f$ have value of modulus $\tfrac12$ on at least two triangle edges $\{12,13\}$, modulus $1$ on at least two star edges $\{16,26\}$, $f(1236)=0$, and all other values arbitrary. Suppose further that either $\lvert\operatorname{supp}f\rvert=7$, or $\operatorname{supp}f$ misses exactly one more point and that point is $0$ or $23$; and (N): it is not the case that $\lvert f(0)\rvert=\lvert f(23)\rvert=\lvert f(36)\rvert=1$, and not the case that $\lvert f(0)\rvert=\lvert f(23)\rvert=\tfrac12$. Then $\chi(f)\ge3$.
*Proof.* Common support $V_4$: $Z\ni1236$ is nonempty, so $f=c\,i^{\varphi}(1-i^{\psi})$ and $\lvert f\rvert/\lvert c\rvert\in\{\sqrt2,2\}$ on $S$; the ratio $2$ between $\tfrac12$ and $1$ is not available. Distinct supports: $A_1\cup A_2\supseteq S$. If $\lvert S\rvert=7$: two distinct planes of a $3$-space meet in $\emptyset$ or a line, so $\lvert A_1\cup A_2\rvert\in\{8,6\}$ or less; $8$ means parallel planes, $B=C=\emptyset$, and the zero $1236$ has nowhere to go; $6<7$. If $\lvert S\rvert=6$: we need two planes meeting in a line $B$, union $=S$, so $C=Z$ is a line and $B\cup C$ is a plane through both zeros; each $A_i\setminus B$ is a line of $S$ parallel to $C$ carrying constant modulus. For $Z=\{0,1236\}$ the lines parallel to $C$ are complementary pairs $\{12,36\},\{13,26\},\{23,16\}$: each has a triangle edge and a star edge. For $Z=\{23,1236\}$, $C$ has direction $e_1+e_6$ and the parallel lines inside $S$ are $\{0,16\},\{12,26\},\{13,36\}$; two of them must be $A_i\setminus B$ and each contains a point of modulus $\tfrac12$ (or $\lvert f(0)\rvert$) and one of modulus $1$ unless it is $\{0,16\}$ with $\lvert f(0)\rvert=1$; but at most one of the two lines is $\{0,16\}$, and the other mixes $\tfrac12$ and $1$. Nested supports $A_1\subsetneq A_2$: $S\subseteq A_2$ forces $A_2=V_4$, and then $V_4\setminus A_1$ ($\ge4$ points, all in $S$) carries $c_2s_2$, of constant modulus, while $Z\subseteq A_1$. If $A_1$ is a line or point, $V_4\setminus A_1$ contains one of $12,13$ and one of $16,26$: mixed moduli. So $A_1$ is a plane through $1236$ that contains $\{12,13\}$ or $\{16,26\}$ (otherwise the complement again mixes): $A_1=\{1236,12,13,16\}$ leaves $\{0,23,26,36\}$, needing $\lvert f(0)\rvert=\lvert f(23)\rvert=\lvert f(36)\rvert=1$; $A_1=\{1236,16,26,36\}$ leaves $\{0,12,13,23\}$, needing $\lvert f(0)\rvert=\lvert f(23)\rvert=\tfrac12$. Both are excluded by (N). Remaining non-nested configuration with $\lvert S\rvert=6$: a plane $A_1\subseteq S$ of constant modulus plus a disjoint line. The planes of $V_4$ inside $\Lambda_2$ are the three $4$-cycles, each containing one of $12,13$ and one of $16,26$ (mixed); the planes through $0$ inside $S$ are $\{0\}\cup$triangle, and constant modulus on $\{0,12,13,23\}$ or $\{0,23,26,36\}$ is excluded by (N), the other two contain $12$ or $13$ together with $16$. Anything with a line or point and $\lvert S\rvert=7$ fails by counting ($\le6$ points). $\square$

**Theorem 2 (Proved).** $\chi(\varphi_\eta)\ge4$ for $\eta=\pm1$ (and $\le 6$ trivially).
*Proof, case by case* (values of $2\Pi\varphi_\eta=\varphi_\eta+\epsilon W_q\varphi_\eta$ on the slice named).

*(i) $a=e_4+e_5$.* Slice $x_4=x_5=0$, vertices $\{1,2,3,6\}$: the translate hits the slice only at $x=0$ (from the edge $45$, value $\tfrac12$). Values: triangle edges $\tfrac12$, star $1$, $f(0)=\tfrac12(\eta+\zeta)$, $f(1236)=0$. (N) holds: $\lvert f(23)\rvert=\tfrac12\ne1$ and $\lvert\eta+\zeta\rvert\in\{0,\sqrt2,2\}$, never $1$. Lemma W4: rank $\ge3$.

*(ii) $a=e_2+e_3+e_4+e_5$.* Slice $x_4=x_5=0$: the translate hits only $x=e_2+e_3$ (from the edge $45$). Values: $12,13:\tfrac12$; $23:\tfrac12(1+\zeta)$; star $1$; $f(0)=\tfrac\eta2$. (N): $\lvert f(0)\rvert=\tfrac12\ne1$, and $\lvert1+\zeta\rvert\in\{0,\sqrt2,2\}$ so $\lvert f(23)\rvert\ne\tfrac12$. Lemma W4 (the extra zero, if any, is $23$).

*(iii) $a=e_3+e_4+e_5+e_6$.* Slice $x_4=x_5=0$: the translate hits only $x=e_3+e_6$ (from $45$). Values: triangle $\tfrac12$; $16,26:1$; $36:1+\tfrac\zeta2\ne0$; $f(0)=\tfrac\eta2$; $\lvert S\rvert=7$. Here $\lvert f(0)\rvert=\lvert f(23)\rvert=\tfrac12$, so (N) fails and Lemma W4 does not apply verbatim; but in its proof (N) is used only for the nested configurations and for planes through $0$ when $\lvert S\rvert=6$ (here $\lvert S\rvert=7$), and the only configuration left open is $A_1=\{1236,16,26,36\}$, $A_2=V_4$ with $c_2s_2=f$ on $\{0,12,13,23\}$. Then $c_2s_2$ takes values in $\tfrac12\{\pm1,\pm i\}$ everywhere, $c_1s_1$ has constant modulus on $A_1$, equal to $\lvert0-c_2s_2(1236)\rvert=\tfrac12$, but at $36$ it equals $1+\tfrac\zeta2-v$ with $\zeta,2v\in\{\pm1,\pm i\}$, i.e. one of $1,2,0,\tfrac{3\pm i}2,\tfrac{1\pm i}2,1\pm i$ — never of modulus $\tfrac12$. So rank $\ge3$.

*(iv) $a=e_5+e_6$.* Slice $x_6=0$ only (vertices $\{1,\dots,5\}$, a function on $V_5$): edges inside $[4]$: $\tfrac12$; edges $\{j,5\}$: $c_j=\tfrac12+\zeta_j$; $f(0)=\tfrac\eta2+\zeta_0$ (the translate brings the star edge $j6\mapsto j5$ and $56\mapsto0$). All $11$ points of $\{0\}\cup\Lambda_2$ are nonzero ($\lvert\zeta\rvert=1$), the weight-4 points are zeros. By Lemma R2, (D) needs a hyperplane of $V_5$ with $8$ points of $\{0\}\cup\Lambda_2$ (at most $7$), so only (C) remains, which needs all moduli in $\lvert c\rvert\{\sqrt2,2\}$. The moduli are $\tfrac12$ (six edges) and $\lvert\tfrac12+\zeta\rvert\in\{\tfrac12,\tfrac32,\tfrac{\sqrt5}2\}$, $\lvert\tfrac\eta2+\zeta\rvert\in\{\tfrac12,\tfrac32,\tfrac{\sqrt5}2\}$; ratios $3$ and $\sqrt5$ are forbidden, so all eleven moduli equal $\tfrac12$ and then (C) needs $\psi\equiv2$ on $S$ ($\lvert S\rvert=11\ne8$), i.e. $\mathbf 1_{\{0\}\cup\Lambda_2}$ quadratic on $V_5$, false by Lemma Q (as in (P0)). Rank $\ge3$.

*(v) $a=1^6$.* Slice $x_1=x_2=0$, vertices $\{3,4,5,6\}$: the translate hits only $x=3456$ (from the edge $12$, value $\tfrac12$). With $g:=2f$: $g=\eta$ at $0$, $1$ on $34,35,45$, $2$ on $36,46,56$, $u\in\{\pm1,\pm i\}$ at $3456$. Full support on $V_4$. Put $P_0=\{0,34,35,45\}$ (a linear plane) and $P_1=P_0+36=\{36,46,56,3456\}$.
 - Distinct supports: the union is $V_4$. Two parallel planes each of constant modulus: the only constant-modulus plane is $P_0$, and $P_1$ is mixed. One full term and a proper $A_2$: $V_4\setminus A_2$ has constant modulus, which forces $A_2=P_1$. Then $c_1s_1=g$ on $P_0$, values $(\eta,1,1,1)$ at $(0,34,35,45)$. By the coset rule (Section 6.5: a stabilizer phase prescribed on a hyperplane is, on the other coset, $\lambda'(-1)^{m}$ times the translate, $m$ affine, here $\lambda'\in\{\pm1,\pm i\}$), $c_1s_1=\lambda'(\sigma_0\eta,\sigma_1,\sigma_2,\sigma_3)$ at $(36,46,56,3456)$ with $\sigma_j=\pm1$, $\sigma_0\sigma_1\sigma_2\sigma_3=1$. $c_2s_2=g-c_1s_1$ must have constant modulus on $P_1$. If $\lambda'=\pm i$ the star values $2-c_1s_1$ have modulus $\sqrt5>\lvert u\rvert+1$. If $\lambda'=\pm1$, equal moduli $\lvert2-c_1s_1\rvert$ on the star force $\lambda'\sigma_0\eta=\lambda'\sigma_1=\lambda'\sigma_2=:v\in\{\pm1\}$, hence $\sigma_3=\sigma_0$ and $c_1s_1(3456)=\eta v$; a stabilizer state on a plane with three equal values $2-v$ has fourth value $\pm(2-v)$, so $u=\eta v\pm(2-v)\in\{0,\pm2,\pm4\}$, not a unit. Impossible.
 - Common support $V_4$: $g=c\,i^{\Phi}(1+\kappa i^{\psi})$ with $M(k):=\lvert1+\kappa i^k\rvert$ equal to $2m$ on the star and $m$ elsewhere. If $\psi\bmod2$ is constant, $\psi/2$ (after a shift) is a quadratic with a level set of size $3$, impossible (RM$(2,3)$ is the even-weight code). So $\psi\bmod2$ splits $V_4$ into two parallel planes $H,H'$. If the star lies in one of them, it is $P_1$ (the hull of the star), with $\psi=k$ on the star and $k+2$ at $3456$, and $\psi\in\{k\pm1\}$ on $P_0$; two values on $P_0$ would need $M(k+1)=M(k+3)$, i.e. $\kappa i^k$ real, and then $M(k)=2M(k+2)=2M(k+1)$ forces $\kappa=0$; so $\psi\equiv k\pm1$ on $P_0$. If the star splits $2+1$, then $H$ holds two star points ($\psi=k$) and two non-star points ($\psi=k+2$), one of which has $g=\pm1$. In both cases there is a star point $s$ and a non-star point $n$ with $g(n)=\pm1$ whose values of $1+\kappa i^\psi$ are $w_s=1+\kappa''$ and $w_n\in\{1-\kappa'',1\pm i\kappa''\}$ ($\kappa'':=\kappa i^k$), with $\lvert w_s\rvert=2\lvert w_n\rvert$. The equal-modulus conditions fix the line of $\kappa''$: in the $3+0$ case $M(k\pm1)=M(k+2)$ gives $\kappa''=t(1\pm i)$ and $(w_s,w_n)=(1+t+it,\,1-t+it)$ or its conjugate; in the $2+1$ case $M(k)=M(k\pm1)$ and $M(k+2)=M(k\pm1+2)$ give $\kappa''=t(1\mp i)$ and $(w_s,w_n)=(1+t-it,\,1-t+it)$ or its conjugate ($t$ real; the modulus condition is $6t^2-10t+3=0$). Since $i^{\Phi}\propto g/(1+\kappa i^\psi)$ takes values in one coset of $i^{\mathbb Z}$ and $g(s)=2$, $g(n)=\pm1$, we need $w_s/w_n\in2\,i^{\mathbb Z}$, i.e. $w_s=2\mu w_n$, $\mu\in\{\pm1,\pm i\}$. Real and imaginary parts give: for $(1+t+it,1-t+it)$: $\mu=\pm1$: the imaginary part forces $t=0$, then the real part fails; $\mu=i$: $t=-\tfrac13$ and $t=\tfrac23$; $\mu=-i$: $t=1$ and $t=2$. For $(1+t-it,1-t+it)$: $\mu=1$: $t=\tfrac13$ and $t=0$; $\mu=-1$: $t=3$ and $t=0$; $\mu=i$: $t=-\tfrac13$ and $t=2$; $\mu=-i$: $t=1$ and $t=\tfrac23$. All inconsistent (and $t=0$ gives $\lvert w_s\rvert=\lvert w_n\rvert$). Conjugate pairs are the same equations conjugated. Impossible.
 So rank $\ge3$.

Hence every projection has rank $\ge3$ and Lemma A gives $\chi(\varphi_\eta)\ge\min(16,4)=4$. $\square$

## 10. Lemma A$^+$ consequence: a class of terms is excluded from rank 4

**Normal form of the Bell projections (Proved).** Let $q=(e_6+e_7,b)$ with $b_6=b_7=\beta$ ($a\cdot b$ even), killing sign $\epsilon$, and put $K:=\{i\le5:\epsilon(-1)^{b_i}=1\}$, $\eta:=\epsilon(-1)^\beta$. From the slice computation of Theorem 1, $2\Pi\psi=(D^5_2+\eta\delta_0)\lvert00\rangle+(\delta_0+\eta D_K)\lvert11\rangle+2W_K(\lvert01\rangle+\lvert10\rangle)$, where $D_K$ is $D^5_2$ with the sign of each edge $ij$ equal to $+$ if $i,j$ are on the same side of $K$ and $-$ otherwise. Splitting $D^5_2=D_{\rm same}+D_{\rm cut}$ and $\Phi_{\pm\eta}:=\lvert00\rangle\pm\eta\lvert11\rangle$,
$$\Pi\psi=\tfrac12\big(D_{\rm same}+\eta\delta_0\big)\otimes\Phi_\eta+\tfrac12D_{\rm cut}\otimes\Phi_{-\eta}+W_K\otimes\Psi^+ \ \cong\ \Theta_{K,\eta}:=\tfrac12(D_{\rm same}+\eta\delta_0)\lvert00\rangle+\tfrac12D_{\rm cut}\lvert10\rangle+W_K\lvert01\rangle$$
(a two-qubit Clifford maps the Bell basis to the computational basis). $K=\emptyset$ is the Bell adversary ($\Theta=\tfrac12(D^5_2+\eta\delta_0)\lvert00\rangle$, rank $3$); $K=[5]$ gives $\varphi_\eta$ up to a stabilizer factor (checked directly for $\eta=-1$ in Section 4; $\eta=+1$: $\tfrac12(D^5_2+\delta_0)\Phi^++W_5\Psi^+$, and $\mathrm{CNOT}_{6\to7}$ maps $\Phi^+\mapsto\sqrt2\lvert+\rangle\lvert0\rangle$, $\Psi^+\mapsto\sqrt2\lvert+\rangle\lvert1\rangle$).

**Corollary 3 (Proved).** In any decomposition of $D^7_2$ into $4$ stabilizer states supported in $V_7$, no term $s$ satisfies $X_kX_ls=-s$ or $Y_kY_ls=-s$ for any pair $k\ne l$.
*Proof.* By symmetry $\{k,l\}=\{6,7\}$. If $X_6X_7s=-s$, use $Q=X_6X_7$ ($b=0$): $\Pi_{+Q}$ kills $s$, so $\epsilon=+1$, $K=[5]$, $\eta=+1$, and $\Pi_{+Q}\psi\cong\varphi_{+}\otimes(\text{stabilizer})$ has rank $\ge4$ by Theorem 2, whereas it is a sum of the $3$ other projected terms. If $Y_6Y_7s=-s$, use $Q=X_6X_7Z^{[5]}$ ($b=1^500$, $i^{a\cdot b}=1$): since $Z^{1^7}s=s$ and $X_6Z_6X_7Z_7=-Y_6Y_7$, $Qs=X_6X_7Z_6Z_7s=-Y_6Y_7s=s$, so $\Pi_{-Q}$ kills $s$; $\epsilon=-1$, $(-1)^{b_i}=-1$ gives $K=[5]$, $\eta=-1$, and $\Pi_{-Q}\psi\cong\varphi_-\otimes(\text{stabilizer})$, rank $\ge4$. Contradiction in both cases. $\square$

These two are exactly the choices with $K=[5]$: up to $Z^{1^7}$ (which acts as $+1$ on $s$ and $\psi$) the Paulis with $X$-part $e_6+e_7$ and $b\vert_{[5]}$ constant are $X_6X_7$ and $X_6X_7Z^{[5]}\equiv-Y_6Y_7$, and $K=[5]$ requires the killing sign to match. Examples of excluded terms: $\Phi^-_{kl}\otimes t$, $\Psi^-_{kl}\otimes t$ and $\Phi^+_{kl}\otimes t$ for any stabilizer state $t$ on the other five qubits ($\Phi^+$ is a $-1$ eigenvector of $YY$), and any term whose stabilizer group contains $-X_kX_l$ or $-Y_kY_l$. Not excluded: $\Psi^+_{kl}\otimes t$ (the "cherry" line $\{e_1+e_6,e_1+e_7\}$ is of this type), the complex Bell pairs $\lvert00\rangle\pm i\lvert11\rangle$, $\lvert01\rangle\pm i\lvert10\rangle$ (their $X$-part-$e_k+e_l$ Paulis have $a\cdot b$ odd), and the sieve-type terms $\mathbf 1_{V_7}$, $(-1)^{e_2}\mathbf 1_{V_7}$ (which are $+1$ eigenvectors of every $X_kX_l$, resp. every $Y_kY_l$, as $X^aZ^a(-1)^{e_2}=(-1)^{\lvert a\rvert+e_2(a)}(-1)^{e_2}$ on $V_7$).

## 11. What remains for $\chi(D^7_2)\ge5$ via Lemma A$^+$

A term $s$ of a rank-4 decomposition must, for **every** $Q\in\pm\operatorname{Stab}(s)$ with the killing sign, give $\chi(\Pi\psi)\le3$. The Bell-type Paulis (X-part of weight $2$) are available to the prover iff the $X$-space $U_s$ contains a weight-2 vector $e_k+e_l$; then $b$ is fixed modulo $U_s^\perp$ and the options are the $\Theta_{K,\eta}$ (if $a\cdot b$ is even) for the $(K,\eta)$ reachable by $b\mapsto b+c$, $c\in U_s^\perp$. Remaining Bell-type cases:

1. **$\Psi^+$-type terms** ($X_kX_ls=s$, $Y_kY_ls=s$), e.g. $s=\Psi^+_{67}\otimes\delta_{p'}$ with $\lvert p'\rvert$ odd (the cherry $\{e_1+e_6,e_1+e_7\}$ is $p'=e_1$). Computation (Proved): here $b'$ is free, and with $\beta=0$ the killing sign is $\epsilon=-(-1)^{b'\cdot p'}$, so the reachable $K$ are exactly the sets with $\lvert K\cap p'\rvert$ even (both $\eta$ occur, via $\beta\in\{0,1\}$). $K=[5]$ is unreachable ($\lvert p'\rvert$ odd), the largest reachable $K$ have size $4$, e.g. $K=\{2,3,4,5\}$ for the cherry, where
$$\Theta_{K,\eta}\cong\lvert0\rangle_{x_1}\otimes\Big[\tfrac12(D^4_2+\eta\delta_0)\lvert00\rangle+W_4\lvert01\rangle\Big]+\lvert1\rangle_{x_1}\otimes\tfrac12W_4\lvert10\rangle .$$
Its restriction to $x_1=0$, $c_1=0$ is $\varphi^{(4)}_\eta=\tfrac12(D^4_2+\eta\delta_0)\lvert0\rangle+W_4\lvert1\rangle$, whose support in $V_5$ is $\{0\}\cup\Lambda_2$ with moduli $\tfrac12$ and $1$, so rank $\ge3$ by Lemma R2 (ratio $2$ unavailable). **Open:** $\chi(\Theta_{\{2,3,4,5\},\eta})\ge4$. (If yes, cherry-type terms, i.e. every $\Psi^+_{kl}\otimes\delta_{p'}$, are excluded too.)
2. **Complex Bell pairs** ($a\cdot b$ odd, e.g. $(\lvert00\rangle+i\lvert11\rangle)_{67}\otimes t$). With $b'=0$ one gets (Proved, by the eigenbasis of $X_6Y_7$: $\Phi_{\pm i}=\lvert00\rangle\pm i\lvert11\rangle$, $\Psi_{\pm i}=\lvert01\rangle\pm i\lvert10\rangle$)
$$\Pi\psi\ \cong\ \varphi^{\rm odd}:=(D^5_2-i\delta_0)\otimes\lvert0\rangle+(1+i)W_5\otimes\lvert1\rangle$$
up to scalars and a stabilizer factor; other $b'$ change the star coefficients to $1\pm i$ patterns. Here the modulus ratio between $K_5$ edges and star is $\sqrt2$, which common-support pairs *can* produce, and indeed the Theorem-2 slice for $a=e_2+e_3+e_4+e_5$ (weighted $K_4$ with $\psi$ odd on the plane $\{0,12,13,23\}$) is not excluded by moduli. So Lemma A on $\varphi^{\rm odd}$ may fail; **open** whether $\chi(\varphi^{\rm odd})\ge4$.
3. **Terms with no weight-2 vector in $U_s$** (e.g. $U_s$ inside the simplex code, all weights $4$): only $\lvert a\rvert\in\{4,6\}$ projections and $Z$-type restrictions are available; the Theorem-1 slices certify only $3$ there, and certificates of rank $4$ for the full projected $7$-qubit states are needed. **Open.**

Also (from Section 5, conditional on $\gamma(3,4)=4$): all terms of dimension $\le2$ — in particular all Bell-line terms, including cherries and complex pairs tensored with a point — are already excluded by the $W_3\otimes W_4$ restrictions. So, conditionally, the whole difficulty sits in terms of dimension $\ge3$; Corollary 3 is the unconditional part and applies in every dimension.

## Summary 2

- **Theorem 2 (Proved): $\chi(\varphi_\eta)\ge4$** for $\varphi_\eta=\tfrac12(D^5_2+\eta\delta_0)\otimes\lvert0\rangle+W_5\otimes\lvert1\rangle$, $\eta=\pm1$ — the open case of Part 1 is decided. Proof: Lemma A with $L_Z$; five Pauli classes; slices are weighted $K_4$'s (a new rank-2 exclusion lemma W4 on $V_4$, using the modulus ratio $2$ between $K_5$-edges and star edges, which common-support pairs cannot produce), a weighted $K_5$ with support $\{0\}\cup\Lambda_2$ (Lemma R2 + Lemma Q), and for $a=1^6$ a full-support function on $V_4$ excluded by a coset-rule argument and an explicit phase/modulus computation.
- **Corollary 3 (Proved, Lemma A$^+$):** no term of a rank-4 decomposition of $D^7_2$ is a $-1$ eigenvector of any $X_kX_l$ or $Y_kY_l$. This kills the Bell adversary of Part 1 and every term containing $\Phi^\pm_{kl}$ or $\Psi^-_{kl}$ as a factor, in any support dimension, unconditionally. The Bell projections normalise to $\Theta_{K,\eta}$ (Section 10), and Corollary 3 is exactly the case $K=[5]$.
- **Not achieved:** $\chi(D^7_2)\ge5$. Remaining Bell-type cases: $\Psi^+$-type terms (best reachable $K$ has size $4$; need $\chi(\Theta_{\{2..5\},\eta})\ge4$), complex Bell pairs ($a\cdot b$ odd; need $\chi(\varphi^{\rm odd})\ge4$, and Lemma A there may fail because the modulus ratio is $\sqrt2$); and terms without weight-2 directions (need rank-4 certificates for $\lvert a\rvert=4,6$ projections). Conditional on $\gamma(3,4)=4$, all low-dimensional terms are gone anyway.
- **Next step:** decide $\chi(\Theta_{\{2,3,4,5\},\eta})\ge4$ (same toolkit as Theorem 2, one qubit more), then $\chi(\varphi^{\rm odd})$; a hand proof of $\gamma(3,4)=4$ (route 3) would make the low-dimensional exclusions unconditional.

---

# Part 3 (2026-09-26): the three open classes, and a look for a rank-4 survivor

Plan: (12) the $\Psi^+$/cherry projection $\Theta_{\{2,3,4,5\},\eta}$; (13) $\varphi^{\rm odd}$; (14) terms with no weight-2 direction, via the Fano/simplex structure of $V_7$, which is where such terms naturally live; (15) symmetric searches for a rank-4 decomposition.

## 12. The cherry projection $\Theta:=\Theta_{\{2,3,4,5\},\eta}$

**Reduction (Proved).** $\Theta$ is supported on the $5$-flat $\{c_1=x_1,\ c_2=\lvert y\rvert+x_1\}$ ($y=(x_2,\dots,x_5)$, $(c_1,c_2)$ the Bell-basis qubits), so $\chi(\Theta)=\chi(G)$ for the function $G$ on $\mathbb F_2^4\times\mathbb F_2\ni(y,z)$, $z=x_1$:
$$2G=H\otimes\lvert0\rangle+g_1\otimes\lvert1\rangle,\qquad H:=\eta\,\delta_0+2g_1+g_2,$$
$g_w$ the indicator of $\{\lvert y\rvert=w\}$. So $3\le\chi(G)\le5$ ($H\lvert0\rangle$ costs $3$, see below, $g_1\lvert1\rangle$ costs $2$; the lower bound is from the $z=0$ slice).

**The $z=0$ slice has rank exactly $3$ (Proved).** $H=\varphi^{(4)}_\eta$ in reduced coordinates, and
$$H_{+}=\mathbf 1_{\mathbb F_2^4}-\delta_{1111}+(-1)^{e_2(y)}\mathbf 1_{V_{\rm odd}(4)},\qquad H_{-}=-(-1)^{e_1(y)+e_2(y)}\mathbf 1_{\mathbb F_2^4}+\delta_{1111}+\mathbf 1_{V_{\rm odd}(4)}$$
(check by weights $0..4$: $H_+=(1,2,1,0,0)$ from $(1,1,1,1,0)+(0,1,0,-1,0)$; $H_-$: $(-1,1,1,-1,-1)+(0,0,0,0,1)+(0,1,0,1,0)=(-1,2,1,0,0)$). So no single slice of $\Theta$ certifies $4$; the cheap route of Part 2 is closed here, and a proof of $\chi(G)\ge4$ must use how the $z=1$ layer $g_1$ is glued to a rank-3 decomposition of $H$.

**Structure of rank-3 decompositions of $H$, one-mixed-term case (Proved).** Split by parity of $y$: $H_e=\eta\delta_0+g_2$ on $V_{\rm even}(4)$ and $H_o=2g_1$ on $V_{\rm odd}(4)$. The rank-2 decomposition of $H_e$ is unique: $\{(-1)^{[\eta=-1](1+e_2)}\mathbf 1_{V_{\rm even}},\ \pm\delta_{1111}\}$ (common support fails: $\mathbf 1_S$ would be $1-\delta_{1111}$, cubic on $\mathbb F_2^3$; a full term plus a line/plane through $1111$ would need $\lvert1-v\rvert=1$ with $v\in\{\pm1,\pm i\}$). If exactly one term of a rank-3 decomposition of $H$ meets both parities, it is the full term extended to $\mathbb F_2^4$, and $T_3=2g_1-T_1\vert_{\rm odd}$ must be one stabilizer state; $\lvert2-T_1(e_i)\rvert=\lvert T_1(w)\rvert=1$ forces $T_1(e_i)=1$, then the coset rule forces $T_1=\mathbf 1$ (for $\eta=+1$) and recovers $H_+$ above. **Gluing test:** in that decomposition no term can carry the $z=1$ layer ($T_1=\mathbf 1$ extended would put a full-modulus layer on $z=1$ that nothing cancels; $T_3$ extended would put modulus-1 values on all $8$ odd $y$ at $z=1$ where only $4$ are wanted, with only the point term left to cancel). So a rank-3 $G$ needs a decomposition of $H$ with $\ge2$ mixed-parity terms. I did not finish that classification. **Status: open**, with $3\le\chi(\Theta)\le5$.

## 13. Complex Bell pairs: $\chi(\varphi^{\rm odd})\ge4$, and Corollary 4

**General form of the $a\cdot b$-odd Bell projection (Proved).** For $q=(e_6+e_7,b)$ with $b_6\ne b_7$, the eigenbasis of the pair part is $\Phi_{\pm i}=\lvert00\rangle\pm i\lvert11\rangle$, $\Psi_{\pm i}=\lvert01\rangle\pm i\lvert10\rangle$. Writing $T=\operatorname{supp}b\cap[5]$ and splitting edges of $[5]$ into "same side of $T$" and "cut", one gets (for one killing sign; the other is the complex conjugate picture)
$$\Pi\psi=\tfrac12(D_{\rm same}-i\delta_0)\,\Phi_i+\tfrac12D_{\rm cut}\,\Phi_{-i}+\tfrac{1+i}2W_{[5]\setminus T}\,\Psi_{-i}+\tfrac{1-i}2W_T\,\Psi_i ,$$
and since the support lies in a $5$-flat this is $\cong\tfrac12F_T$ with $F_T:=D^5_2-i\delta_0+\sum_{j\notin T}(1+i)\delta_{e_j}+\sum_{j\in T}(1-i)\delta_{e_j}$ on $\mathbb F_2^5$. For $T=\emptyset$ (or $T=[5]$) the star coefficient $\omega$ is constant and, via $\mathrm{CNOT}_{6\to7}$ then $HS^\dagger$ on qubit $6$ ($\Phi_i\mapsto(\lvert0\rangle+i\lvert1\rangle)\lvert0\rangle$, $\Psi_{-i}\mapsto(\lvert0\rangle-i\lvert1\rangle)\lvert1\rangle$), $F_\emptyset\cong\varphi^{\rm odd}_{\iota,\omega}:=(D^5_2+\iota\delta_0)\otimes\lvert0\rangle+\omega W_5\otimes\lvert1\rangle$ on $V_6$, with $\iota\in\{\pm i\}$, $\omega\in\{1\pm i\}$.

**Theorem 3 (Proved).** $\chi(\varphi^{\rm odd}_{\iota,\omega})\ge4$ for all $\iota\in\{\pm i\}$, $\omega\in\{1\pm i\}$.
*Proof.* Lemma A with $L_Z$ ($16$ support points, $S_5$-symmetry), same five Pauli classes and slices as Theorem 2. Moduli of $\varphi^{\rm odd}$: $1$ on $K_5$ edges and at $0$, $\sqrt2$ on the star. In the common-support case (C) the points with $\psi$ odd are exactly the smaller-modulus points, so the set of modulus-$\min$ points must be an affine half of the flat; this is what fails below. Lemma W4 holds verbatim with "modulus $\tfrac12$ / $1$" replaced by any two *different* moduli $m_t$ (on $12,13$) and $m_s$ (on $16,26$), except its common-support step, which is redone case by case; (N) reads: not $\lvert f(0)\rvert=\lvert f(23)\rvert=\lvert f(36)\rvert=m_s$, and not $\lvert f(0)\rvert=\lvert f(23)\rvert=m_t$.
 - (i) $a=e_4+e_5$, slice $x_4=x_5=0$: triangle $1$, star $\omega$, $f(0)=\iota+\zeta$ with $\lvert\iota+\zeta\rvert\in\{0,\sqrt2,2\}$. (C): three moduli classes, or the modulus-1 set is the triangle ($3$ points), not a half of $V_4$. (N) holds ($\lvert f(23)\rvert=1\ne\sqrt2$, $\lvert f(0)\rvert\ne1$). Rank $\ge3$.
 - (ii) $a=e_2+\dots+e_5$: $12,13:1$; $23:1+\zeta$ ($\lvert\cdot\rvert\in\{0,\sqrt2,2\}$); star $\omega$; $f(0)=\iota$. (C): the modulus-1 set is $\{0,12,13\}$ ($3$ points) or there are three classes. (N) holds. Rank $\ge3$.
 - (iii) $a=e_3+\dots+e_6$: triangle $1$; $16,26:\omega$; $36:\omega+\zeta\in\{\text{modulus }1,\sqrt5\}$; $f(0)=\iota$. (C): if $\lvert f(36)\rvert=\sqrt5$ there are three moduli classes; if $\lvert f(36)\rvert=1$ the modulus-1 set $\{0,12,13,23,36\}$ has $5$ points, not a half of $V_4$. (N): the second clause fails ($\lvert f(0)\rvert=\lvert f(23)\rvert=1$), and the configuration it protects is $A_2=V_4$ with $c_2s_2=f$ on $P_0=\{0,12,13,23\}$, values $(\iota,1,1,1)$ — not a stabilizer pattern on a plane (three equal values force the fourth to be $\pm$ them). Rank $\ge3$.
 - (iv) $a=e_5+e_6$, slice $x_6=0$: edges in $[4]$: $1$; $\{j,5\}$: $1+\zeta_j\omega\in\{\pm i,2\pm i,\dots\}$, moduli in $\{1,\sqrt5\}$, never $0$; $f(0)=\iota+\zeta_0\omega\in\{\pm1,\pm1\pm2i\}$, moduli in $\{1,\sqrt5\}$. Support $\{0\}\cup\Lambda_2$, so (D) is excluded by the census and (C) needs all moduli equal ($\sqrt5$ is not an allowed ratio), then fails by Lemma Q as in (P0). Rank $\ge3$.
 - (v) $a=1^6$, slice $x_1=x_2=0$: $g=f$: $\iota$ at $0$, $1$ on $34,35,45$, $\omega$ on $36,46,56$, $\zeta$ at $3456$; full support. Distinct supports: the only constant-modulus plane is $P_0=\{0,34,35,45\}$, $P_1$ is mixed; a full term plus $A_2=P_1$ needs $c_1s_1=g$ on $P_0$, pattern $(\iota,1,1,1)$, impossible. Common support: as in Theorem 2(v), $\psi\bmod2$ separates two parallel planes; if the star lies in $P_1$, $\psi$ is constant on $P_0$ unless $\kappa''=0$, and then $i^{\Phi}\propto g/w_0$ has pattern $(\iota,1,1,1)$ on $P_0$, impossible; if the star splits $2+1$, then $\kappa''=t(1\mp i)$ with $2t^2-6t+1=0$ and the phase test $w_s/w_n\in\omega\,i^{\mathbb Z}=(1+i)i^{\mathbb Z}$ with $(w_s,w_n)=(1+t-it,1-t+it)$ (or conjugate) gives the pairs $(t=0,t=-1)$, $(2,1)$, $(-2,1)$, $(0,\tfrac13)$ (resp. $(0,\tfrac13)$, $(-2,1)$, $(2,1)$, $(0,-1)$) — all inconsistent. Rank $\ge3$.
So every projection has rank $\ge3$ and $\chi\ge\min(16,4)=4$. $\square$

**Corollary 4 (Proved, Lemma A$^+$).** In a rank-4 decomposition of $D^7_2$ no term is an eigenvector (of either sign) of $X_kY_l$ for an ordered pair $k\ne l$. Indeed $X_kY_l=W_{(e_k+e_l,\,e_l)}$ has $a\cdot b=1$ and $b\vert_{[7]\setminus\{k,l\}}=0$, i.e. $T=\emptyset$; the killing projection of $\psi$ is $\cong\tfrac12\varphi^{\rm odd}_{\iota,\omega}\otimes(\text{stabilizer})$, rank $\ge4$ by Theorem 3. This excludes every term with a factor $\lvert00\rangle\pm i\lvert11\rangle$ or $\lvert01\rangle\pm i\lvert10\rangle$ on some pair (these are $X\otimes Y$ eigenvectors).

**Bell-type terms still open (after Corollaries 3, 4).** A term $s$ whose $X$-space contains $e_k+e_l$ survives only if none of $-X_kX_l$, $-Y_kY_l$, $\pm X_kY_l$, $\pm Y_kX_l$ is in its stabilizer group. This leaves: (a) $\Psi^+_{kl}$-type factors ($+1$ for $X_kX_l$ and $Y_kY_l$), whose best reachable $K$ in the product case has size $4$ (Section 12, open); (b) terms in which the $X$-part $e_k+e_l$ comes with a $Z$-part that is non-constant on $[7]\setminus\{k,l\}$ modulo $U_s^\perp$ (entangled with the other five qubits), where only the non-constant $K$ or $T$ are reachable.

## 14. Terms with no weight-2 direction are excluded; the list of possible term types

Route 3 has now proved $\gamma(3,4)=4$ by hand (`03-WxW.md`, Thm 4.1), so **Proposition 5.2 is unconditional**: every term of a rank-4 decomposition has $\dim A_j\ge3$, and more precisely the annihilator $N_j$ of $\operatorname{span}(A_j)$ in $V_7^\ast=\mathbb F_2^7/\langle1^7\rangle$ contains no class of type $3$.

**Proposition 5.3 (Proved; term types).** $N_j$ is one of: $0$; $\langle x_i\rangle$; $\langle x_i+x_k\rangle$; $\langle x_i,x_k\rangle$; $\langle x_i+x_k,x_i+x_l\rangle$ (the subspaces of $V_7^\ast$ avoiding type $3$, from the proof of 5.2). Correspondingly $\operatorname{span}(A_j)$ is $V_7$; $\{x_i=0\}$; $\{x_i=x_k\}$; $\{x_i=x_k=0\}$; $\{x_i=x_k=x_l\}$, and $A_j$ is either that subspace or an affine hyperplane of it not through $0$ that spans it. So every term is supported on one of these five subspaces (dimensions $6,5,5,4,4$) or on an affine hyperplane of one of them not through $0$ (dimensions $5,4,4,3,3$).

**Corollary 5.4 (Proved): every term has a weight-2 direction.** Suppose $U_j$ (the direction space, $\dim\ge3$) has no weight-2 vector. An even-weight code of length $7$, dimension $\ge3$ and minimum distance $\ge4$ is a $[7,3,4]$ code (no $[7,4,4]$ code exists), and a $[7,3,4]$ code meets the Griesmer bound $4+2+1=7$ with $d=2^{k-1}$, hence is a simplex code (standard; equivalently its $7$ nonzero words have weight $4$ and pairwise overlap $2$, i.e. are the complements of the lines of a Fano plane): $U_j=S$, the even subcode of a Hamming code, i.e. $S=\{0\}\cup\{1^7+1_L:L\in\mathcal F\}$ for a Fano plane $\mathcal F$ on $[7]$. Then $\dim A_j=3$ and $N_j\subseteq S^\perp/\langle1^7\rangle$, whose seven nonzero classes are the lines $1_L$, $L\in\mathcal F$ — all of type $3$ — while $\dim N_j=6-\dim\operatorname{span}(A_j)\ge2$. Contradiction. (Concretely: a coset $p+S$ lies in $\{\lvert x_L\rvert\equiv p\cdot1_L\}$ for every line $L$; for $p=0$ or $p=1^7+e_k$ the parity is even for the lines through $k$, and restricting to $\{\lvert x_L\rvert\text{ odd}\}$ kills the term and leaves $W_3\otimes W_4$.) So **the third open class of Part 2 is closed.**

**Side facts about the Fano structure (Proved), recorded because this is where "no weight-2 direction" terms would have lived.** $V_7=S\oplus S'$ for the two Fano planes $\mathcal F=\{i+\{0,1,3\}\}$ and $\mathcal F'=\{i+\{0,2,3\}\}$ on $\mathbb Z_7$; each nonzero coset of $S$ is $w_k+S$ ($w_k=1^7+e_k$) and consists of $w_k$, the three edges $\{a,b\}$ with $\{k,a,b\}\in\mathcal F$ (a perfect matching of $[7]\setminus k$, forming with $w_k$ a plane $P_k$), and four weight-4 points; $e_2(w_k+s)=1+w_k\cdot s$ on it, so the sieve is exactly $\sum_k\mathbf 1_{P_k}$.

## 15. Looking for a rank-4 survivor; what is left

**No rank-4 decomposition is invariant under a $7$-cycle (Proved).** If the set of $4$ terms is invariant under $\sigma:i\mapsto i+1$ on $\mathbb Z_7$, every term is fixed (orbits have size $1$ or $7$). $\sigma$-invariant flats in $V_7=S\oplus S'$ are $0,S,S',V_7$ (a coset $p+S$ is invariant iff $(\sigma-1)p\in S$, and $\sigma-1$ is invertible on $V_7/S\cong S'$). Invariant stabilizer phases have $\Phi\bmod2$ invariant affine, hence constant, so $\Phi=\text{const}+2Q$ with $Q$ an invariant quadratic, i.e. $Q_D(x)=\#\{\text{edges of distance class }D\text{ inside }x\}$ for $D\subseteq\{1,2,3\}$ (cyclic distance); on $S$, $S'$ only $\mathbf 1_S,\mathbf 1_{S'}$. On the $10$ $\sigma$-orbits of $V_7$ ($0$; edges of distance $1,2,3$; $S\setminus0$; $S'\setminus0$; the three other weight-4 orbits $A,B,C$, complements of triples of distance types $\{1,1,2\},\{2,2,3\},\{1,3,3\}$; weight $6$) one computes $Q_d=[\delta=d]$ on edges, $0$ on $S,S'$, $(1,0,1),(1,1,0),(0,1,1)$ on $A,B,C$, $1$ on weight $6$ (for $d=1,2,3$; the weight-4 values come from $n_d(T)=1+r_d(T^c)$). Solving the linear system for $D^7_2$ in the span of $\mathbf 1,(-1)^{e_2},(-1)^{Q_d},(-1)^{e_2+Q_d},\mathbf 1_S,\mathbf 1_{S'},\delta_0$: the orbits $A,B,C$ force $z_d+w_d=u$ constant, the edges and weight $6$ force $z_d-w_d=\tfrac14$ for all $d$ and $x-y=\tfrac34$ (coefficients $x,y,z_d,w_d$ of $\mathbf1,(-1)^{e_2},(-1)^{Q_d},(-1)^{e_2+Q_d}$), and the orbit $S$ forces $x+y+3u=-\sigma$. So at least one of $z_d,w_d$ is nonzero for each $d$ and one of $x,y$ is nonzero: $\ge4$ full-support terms, and with exactly four, $\sigma=\sigma'=\tau=0$ forces $x+y=u=0$, contradicting $x-y=\tfrac34$ with only one of $x,y$ nonzero. The cheapest cyclic decomposition has $8$ terms, e.g. $D^7_2=\tfrac12\mathbf 1-\tfrac14(-1)^{e_2}+\tfrac14\sum_d(-1)^{Q_d}-\mathbf 1_S-\mathbf 1_{S'}+\delta_0$. (Also: no decomposition invariant under the Frobenius group of order $21$ — its invariant phases are symmetric.)

**What a rank-4 decomposition must look like now (Proved constraints, all unconditional).**
1. Four terms of the Proposition 5.3 types (dimension $3$–$6$, spans $V_7$, $\{x_i=0\}$, $\{x_i=x_k\}$, $\{x_i=x_k=0\}$ or $\{x_i=x_k=x_l\}$), each with a weight-2 direction (Corollary 5.4).
2. For every pair $k,l$ with $e_k+e_l\in U_j$: the stabilizer group of $s_j$ contains none of $-X_kX_l$, $-Y_kY_l$, $\pm X_kY_l$, $\pm Y_kX_l$ (Corollaries 3, 4). So the 2-local stabilizers with $X$-part on $\{k,l\}$ are among $+X_kX_l$, $+Y_kY_l$ (both: a $\Psi^+_{kl}$ factor), or there are none.
3. The incidence constraints (S1)-(S4) of Section 5.

The two sieve terms $\mathbf 1_{V_7}$ and $(-1)^{e_2}\mathbf 1_{V_7}$ satisfy 1–2 for every pair ($+X_kX_l$, resp. $+Y_kY_l$, are their only 2-local stabilizers), so the natural decompositions are not touched by what I proved. For $\mathbf 1_{V_7}$ the Lemma A$^+$ options are $\Pi_{-X^a}\psi$, $a\in V_7\setminus0$ (its stabilizer group is $\{X^a\}\times\langle Z^{1^7}\rangle$). Computed (Proved): $\lvert a\rvert=2$ gives the Bell adversary (rank $3$); $\lvert a\rvert=4$ gives, after the complement coordinates on $a$,
$$\Pi_{-X^{4567}}\psi\ \cong\ \tfrac12\big[D^3_2\otimes\delta_{000}+W_3\otimes P\big]\otimes\lvert-\rangle,\qquad P=\delta_{100}+\delta_{010}+\delta_{001}-\delta_{111}\ (\text{a plane state}),$$
of rank between $2$ and $4$; $\lvert a\rvert=6$ gives $\tfrac12\Lambda\otimes\lvert-\rangle$ with $\Lambda$ on $\mathbb F_2^5$ equal to $1,1,-1,-1$ on weights $1,2,4,5$ (and $0$ on $0,3$), which has rank $\le4$ ($-(-1)^{e_2}\mathbf 1_{V_5}+\delta_0$ plus the twisted sieve for $W_5-\delta_{1^5}$). I did not decide whether either has rank $4$. If one does, $\mathbf 1_{V_7}$ cannot be a term of a rank-4 decomposition.

**Survivor search.** Following the coordinator's suggestion I looked for a rank-4 decomposition satisfying 1–3, organised around the Fano/simplex structure and the sieve terms. All cyclic ones fail (above), and I found none by hand. The exclusions do not fail in a structured way that suggests a construction: every class I closed (Bell with $-XX$/$-YY$, complex Bell, simplex cosets, dimension $\le2$) closed for a rigid reason (a modulus ratio of $2$, a Fano-type parity, or $W_3\otimes W_4$). The survivors are exactly the "sieve-like" terms (stabilized by all $+X_kX_l$ or all $+Y_kY_l$ on their weight-2 directions), and sieve-based decompositions are known to cost $6$ because of the $W_7$ junk.

## Summary 3

- **Class 1, $\Psi^+$/cherry ($\Theta_{\{2,3,4,5\},\eta}$): open, but largely moot.** $\Theta\cong G$ on $\mathbb F_2^5$, $2G=H\lvert0\rangle+g_1\lvert1\rangle$, with $3\le\chi(G)\le5$. The $z=0$ slice $H=\varphi^{(4)}_\eta$ has rank exactly $3$ (explicit decompositions, Proved), so no slice certifies $4$. In the one-mixed-term case the unique decomposition of $H$ cannot carry the $z=1$ layer (Proved); the general case is open. Since cherry terms are lines, they are now excluded anyway by the unconditional Proposition 5.2.
- **Class 2, complex Bell: closed.** Theorem 3 (Proved): $\chi(\varphi^{\rm odd}_{\iota,\omega})\ge4$. Corollary 4 (Proved): no term of a rank-4 decomposition is an eigenvector of any $X_kY_l$. The general $a\cdot b$-odd Bell projection is $F_T=D^5_2-i\delta_0+\sum_j\omega_j\delta_{e_j}$ on $\mathbb F_2^5$ (Proved).
- **Class 3, no weight-2 direction: closed.** Corollary 5.4 (Proved, using route 3's $\gamma(3,4)=4$): such a term would be supported on a simplex-code coset, whose span is annihilated by Fano-line functionals, contradicting Proposition 5.2. Proposition 5.3 (Proved) lists the possible supports of the terms of a rank-4 decomposition (dimensions 3–6, ten shapes: five subspaces and their off-origin affine hyperplanes).
- **Construction side (Proved):** no rank-4 decomposition is invariant under a 7-cycle, or under the order-21 Frobenius group; the best cyclic decomposition has $8$ terms. I found no rank-4 survivor.
- **$\chi(D^7_2)\ge5$: not achieved.** What remains is the sieve-like terms (2-local stabilizers only $+X_kX_l$ / $+Y_kY_l$), including $\mathbf 1_{V_7}$ and $(-1)^{e_2}\mathbf 1_{V_7}$ themselves, plus entangled weight-2-direction terms. Concrete next targets: $\chi\ge4$ for the $\lvert a\rvert=4$ projection $\tfrac12[D^3_2\otimes\delta_{000}+W_3\otimes P]$ or for $\Lambda$ (these would exclude $\mathbf 1_{V_7}$); then the analogous projections for $(-1)^{e_2}\mathbf 1_{V_7}$ (via $X^aZ^a$).

---

# Part 4 (2026-09-26): the sieve term $\mathbf 1_{V_7}$; support types for route 9

## 16. A hidden symmetry: the two sieve terms are equivalent (Proved)

$U:=\prod_{i<j}CZ_{ij}$ acts as $(-1)^{e_2(x)}$, and $e_2=1$ on every edge, so **$UD^n_2=-D^n_2$**. (Round 4-D's "no diagonal Clifford symmetries" is about exact invariance; up to the sign $-1$ there is one.) $U$ maps $\mathbf 1_{V_7}\mapsto(-1)^{e_2}\mathbf 1_{V_7}$, and it conjugates $X^a$ to $\pm X^aZ^{a}$ times $Z$'s. So if $D=c(-1)^{e_2}\mathbf 1_{V_7}+\sum_{j\le3}c_js_j$, then $D=-c\,\mathbf 1_{V_7}-\sum_jc_jUs_j$. Hence **excluding $\mathbf 1_{V_7}$ as a term (with any coefficient) excludes $(-1)^{e_2}\mathbf 1_{V_7}$ too**, and every Lemma A$^+$ statement for one transfers to the other. The symmetry group of $D^7_2$ up to scalars therefore contains $S_7\times\langle U\rangle$ at least. Also, the constraints of Parts 1–3 are consistent with $U$: conjugation by $U$ sends $X_kX_l$ to $\pm X_kX_lZ_kZ_l=\mp Y_kY_l$ (the $Z$'s on the other qubits cancel in pairs), which is why Corollary 3 treats $-X_kX_l$ and $-Y_kY_l$ together.

## 17. The $\lvert a\rvert=6$ projection $\Lambda$

$\Lambda$ on $\mathbb F_2^5$: values $0,1,1,0,-1,-1$ on weights $0,\dots,5$.

**Reformulation (Proved).** With $z_i=y_i+y_5$ ($i\le4$), $t=y_5$: $(z,0)$ has weight $\lvert z\rvert$ and $(z+1^4,1)$ has weight $5-\lvert z\rvert$, so
$$\Lambda\ \cong\ A\otimes\lvert0\rangle+B\otimes\lvert1\rangle,\qquad A=(0,1,1,0,-1),\ \ B=(-1,-1,0,1,1)\ \text{(by weight }0..4\text{ on }\mathbb F_2^4).$$
- $\chi(B)=2$: $B=-(-1)^{e_2}\mathbf 1_{V_{\rm odd}(4)}+(\delta_{1111}-\delta_0)$ (on odd weights $-1,+1$ at $1,3$; on even $-1,+1$ at $0,4$).
- $\chi(A)\ge3$ (Proved): $A$ has support $w_1\cup w_2\cup w_4$ (11 points), zeros $\{0\}\cup w_3$ with hull $\mathbb F_2^4$. In Lemma R2, (C) needs $\mathbf 1_S$ quadratic, but $\mathbf 1_S$ has binomial coefficients $a_2=1$, $a_3=0$, $a_4=1$, so degree $4$; $\psi$ odd needs $\lvert S\rvert=8$. (D) needs a hyperplane inside $S$, i.e. avoiding $0$ and $w_3$: $\lambda\cdot x=1$ with $\lvert\lambda\rvert+\lambda_k=0$ for all $k$, impossible.
- In the $H_s$ picture $\Lambda\cong(A+B)\lvert0\rangle+(A-B)\lvert1\rangle$ with $A+B=(-1,0,1,1,0)$ and $A-B=(1,2,1,-1,-2)$, and both have rank $\ge3$ (Proved). For $A+B$ use Lemma R2: zeros $w_1\cup w_4$, hull $\mathbb F_2^4$; $\mathbf 1_S$ has degree $\ge3$; no hyperplane avoids $w_1\cup w_4$. For $A-B$ (full support, moduli $2$ on the $5$ points $w_1\cup w_4$ and $1$ elsewhere): in (C) the modulus-2 set is a union of $\psi$-level sets inside parity classes of $\psi$, so it has even size; distinct supports force a hyperplane of constant modulus or a proper flat containing $w_1\cup w_4$, whose hull is $\mathbb F_2^4$. So **every term of a rank-3 decomposition of $\Lambda$ meets both $t$-layers.**
- **Structure of rank-3 decompositions of $A$ (Proved, partial).** On even $z$, $A_e=D^4_2-\delta_{1111}$ has the unique rank-2 decomposition $\{-(-1)^{e_2}\mathbf 1_{V_{\rm even}(4)},\ \delta_0\}$. (Common support would need $\mathbf 1_S=1-\delta_0$, cubic on $\mathbb F_2^3$. Full plus a line or plane through $0$ needs $\lvert\pm1-v\rvert=1$ with $v\in\{\pm1,\pm i\}$. Two planes cover at most $6<7$ or leave the zero uncovered.) If only two terms of a 3-term decomposition of $A$ meet even $z$, then:
  - if the full term extends to odd $z$, the coset rule makes its odd part $\mu(-1)^{e_2+\ell}$, and the third term $W_4-\mu(-1)^{e_2+\ell}$ must vanish on $w_1$, which forces $\mu(-1)^\ell\equiv1$ and leaves $\mathbf 1_{w_3}$, not a flat;
  - if $\delta_0$ extends to a line, a single term must equal $W_4$ minus one point.
  
  All sub-cases fail. So **every 3-term decomposition of $A$ has all three terms meeting even $z$**, i.e. restricts to a 3-term decomposition of $A_e$.

**Status: $3\le\chi(\Lambda)\le4$, undecided.** The upper bound is the parity split of $\Lambda$ on $\mathbb F_2^5$: even part $D^5_2-D^5_4=-(-1)^{e_2}\mathbf 1_{V_5}+\delta_0$, odd part $W_5-\delta_{1^5}$ (twisted sieve, two terms). A rank-3 $\Lambda$ would need three terms each meeting both $t$-layers, with the $t=0$ restriction a 3-term decomposition of $A$ all of whose terms meet even $z$ (so restricting to a 3-term decomposition of $A_e$). The remaining step, classifying the 3-term decompositions of $A_e$ (a function on $\mathbb F_2^3$ with values $0,1,-1$ at weights $0,2,4$) and gluing, is finite but I did not finish it.

## 18. The $\lvert a\rvert=4$ projection $\Xi$

$\Xi:=D^3_2\otimes\delta_{000}+W_3\otimes P$ on $\mathbb F_2^3\times\mathbb F_2^3$ ($P$ the plane state $(+,+,+,-)$ on $\{100,010,001,111\}$).

**Simplification (Proved).** The CNOT map $y\mapsto(y_1,y_2,y_1+y_2+y_3)$ fixes $000$ and sends $P$ to $(-1)^{y_1y_2}\otimes\lvert1\rangle$; then $CZ_{12}$ removes the sign. So
$$\Xi\ \cong\ D^3_2\otimes\delta_{00}\otimes\lvert0\rangle_u+W_3\otimes\mathbf 1_{\mathbb F_2^2}\otimes\lvert1\rangle_u ,$$
i.e. $D^4_2$ on $(x',u)$ with its $u=0$ half tensored with the point $\delta_{00}$ and its $u=1$ half with the uniform plane $\mathbf 1_{\mathbb F_2^2}$. (A controlled-$H^{\otimes2}$ would turn one into the other, but that is not Clifford.)

**$\chi(\Xi)\ge3$ (Proved).** Both $u$-layers have rank $2$ ($K_3\otimes$point, $W_3\otimes$plane), so a rank-2 decomposition would consist of two mixed terms. Their $u=0$ parts form a rank-2 decomposition of $K_3\otimes\delta_{00}$, whose pieces have $\le4$ points each: common support on a flat of dimension $\ge3$ is impossible (a 3-point level set of a quadratic, RM$(2,m)$ being even for $m=3$ and of minimum weight $\ge4$ beyond), and in the distinct case $\lvert A_i\setminus B\rvert\ge\lvert A_i\rvert/2$ with $A_i\setminus B$ inside the 3-point support. Their $u=1$ parts are translates of the same sizes, so they cover $\le8<12$ points.

**Rank 3 not found; rank 4 not proved.** I checked the natural shapes, all by hand:
- (a) two mixed terms plus one pure $u=1$ term, with the $u=0$ decomposition being the sieve pair on the plane $\{0,12,13,23\}\otimes00$: the translates keep their $x'$-direction and a fixed $v$, so they give $W_3\otimes\delta_{v_0}$ or modulus-$\tfrac12$ leftovers, and the pure term would have to be $W_3\otimes(\text{3 points})$;
- (b) the same with plane + point or line + point at $u=0$: the leftover at $u=1$ has $9$ points;
- (c) three full-$v$ terms $\tfrac12\mathbf 1_P\otimes(-1)^{R_1(v)}$, $-\tfrac12(-1)^{Q}\mathbf 1_P\otimes(-1)^{R_2(v)}$ plus a correction: this needs $R_1-R_2=[v\ne00]$ and leaves the three points $(0,v\ne00)$, not a flat.

**Status: $3\le\chi(\Xi)\le4$, undecided.** Consequently **I cannot exclude $\mathbf 1_{V_7}$** (nor, by Section 16, $(-1)^{e_2}\mathbf 1_{V_7}$) as a term of a rank-4 decomposition. Its only Lemma A$^+$ certificates are $\Pi_{-X^a}D^7_2$: $\lvert a\rvert=2$ gives rank $3$, and $\lvert a\rvert=4,6$ give $\Xi$ and $\Lambda$, both in $\{3,4\}$.

**If $\Lambda$ or $\Xi$ has rank $3$: does that give a rank-4 $D^7_2$? No, not directly (Proved).** $D=\Pi_+D+\Pi_-D$, and $\Pi_{+X^{1^6}}D\cong\tfrac12\Lambda_+\otimes\lvert+\rangle$ with $\Lambda_+=\mathbf 1$ on weights $\{1,2,4,5\}$ of $\mathbb F_2^5$. $\Lambda_+$ has rank $\ge3$ (common support would need $\mathbf 1_{\{1,2,4,5\}}$ quadratic, and its binomial coefficient $a_4=1$), so the split gives at best $3+3=6$. A rank-4 decomposition containing $\mathbf 1_{V_7}$ would need the other three terms to decompose $D-c\mathbf 1_{V_7}$, and $\chi(\Pi_{-X^a}(D-c\mathbf 1))=\chi(\Pi_{-X^a}D)$ only bounds that from below.

**The exact $K_7$ sieve pair (Proved, easy).** A 4-term decomposition cannot contain $\tfrac12\mathbf 1_{V_7}$ and $-\tfrac12(-1)^{e_2}\mathbf 1_{V_7}$ with exactly these coefficients, because the remainder $-D^7_6\cong W_7$ has rank $4$. This is the $K_7$ analogue of route 9's Theorem 3.1. General coefficients $a\mathbf 1+b(-1)^{e_2}$: the remainder takes the values $1-a+b$ on edges, $-a-b$ on weights $0,4$ and $b-a$ on weight $6$. Its rank-1 case is excluded (a stabilizer phase constant on the edges is $\pm$ the same on weight $6$, by Lemma Q). I did not finish the rank-2 case.

## 19. Support types for a 4-term decomposition of $K_7$ (for route 9, `12-rank4-tiles.md`)

All **Proved** (Propositions 5.2, 5.3 and Corollary 5.4, with route 3's $\gamma(3,4)=4$). Take the terms in $V_7=\mathrm{Even}(7)$. Every term's support $A$ is one of the following. Counts are the number of flats of that shape; $w_k$ is the number of weight-$k$ points.

| type | $\operatorname{span}(A)$ | $A$ | $\dim$ | $\lvert A\rvert$ | representative / contents |
|---|---|---|---|---|---|
| F | $V_7$ | $V_7$ | 6 | 64 | all |
| Ha | $V_7$ | $\{x_i=1\}$ ($7$) | 5 | 32 | $w_2=6$ (star at $i$), $w_4=20$, $w_6=6$ |
| Hb | $V_7$ | $\{x_i+x_k=1\}$ ($21$) | 5 | 32 | $w_2=10$ ($K_{2,5}$), $w_4=20$, $w_6=2$ |
| Hc | $V_7$ | $\{\lvert x_T\rvert\text{ odd}\}$, $\lvert T\rvert=3$ ($35$) | 5 | 32 | $w_2=12$ ($K_{3,4}$), $w_4=16$, $w_6=4$ |
| Z | $\{x_i=0\}$ | itself ($7$) | 5 | 32 | $\mathrm{Even}([7]\setminus i)$: $w_0=1$, $w_2=15$, $w_4=15$, $w_6=1$ |
| Z$'$ | $\{x_i=0\}$ | $\{x_i=0,\ \mu\cdot x=1\}$, $\mu\in\{x_k,\ x_k+x_l,\ \lvert x_T\rvert\ (T\subseteq[7]\setminus i,\lvert T\rvert=3)\}$ | 4 | 16 | off-origin hyperplanes of Z |
| E | $\{x_i=x_k\}$ | itself ($21$) | 5 | 32 | contains $0$ |
| E$'$ | $\{x_i=x_k\}$ | off-origin hyperplanes of E | 4 | 16 | |
| ZZ | $\{x_i=x_k=0\}$ | itself ($21$) | 4 | 16 | $\mathrm{Even}$ of a 5-set: $K_5$ + $0$ + five weight-4 points |
| ZZ$'$ | $\{x_i=x_k=0\}$ | off-origin hyperplanes | 3 | 8 | at most $6$ edges |
| T | $\{x_i=x_k=x_l\}$ | itself ($35$) | 4 | 16 | $w_0=1$, $w_2=6$ ($K_4$ on the other four), $w_4=5$, $w_6=4$ |
| T$'$ | $\{x_i=x_k=x_l\}$ | off-origin hyperplanes | 3 | 8 | |

Forbidden, for comparison: every flat of dimension $\le2$ (points, lines, Bell pairs, planes, $4$-cycles); every simplex-code coset; every flat inside some $\{\lvert x_T\rvert\text{ even}\}$, $\lvert T\rvert=3$; and every flat whose span is annihilated by a $3$-set functional.

Further proved constraints that route 9 can use:
- (S1) At most one term inside $\{x_i=0\}$ and at most one inside $\{x_i=1\}$, for each $i$. So at most one of the Z/Z$'$/ZZ/ZZ$'$ types per vertex, and at most one Ha per vertex.
- (S2) For each ordered pair $(i,k)$, at most one term has $x_i\le x_k$ on its support.
- (S3') No term lies in $\{\lvert x_T\rvert\text{ even}\}$ (this is the source of the table).
- Phases (Corollaries 3, 4): for every pair $k,l$ with $e_k+e_l$ in the direction space of the term, the stabilizer group contains none of $-X_kX_l$, $-Y_kY_l$, $\pm X_kY_l$, $\pm Y_kX_l$. So route 9's common-support pieces cannot carry these Bell structures.
- Symmetry: $S_7\times\langle U\rangle$ with $U=(-1)^{e_2}$ ($UD=-D$), and $U$ preserves supports. So one may normalise, e.g., "if a full-support term is present, WLOG its phase restricted to edges is ..." up to $U$.
- Route 9's (T3), "free supports have dimension $\le5$", combined with the table: a free support ($R_l\ne\emptyset$) is of type Ha/Hb/Hc/Z/E (dimension $5$) or smaller.

## Summary 4

- **Hidden symmetry (Proved):** $U=\prod_{i<j}CZ_{ij}$ satisfies $UD^n_2=-D^n_2$ and swaps the two sieve terms. So excluding $\mathbf 1_{V_7}$ as a term excludes $(-1)^{e_2}\mathbf 1_{V_7}$ as well.
- **$\Lambda$ ($\lvert a\rvert=6$ projection): $3\le\chi(\Lambda)\le4$, undecided.** Proved:
  - $\Lambda\cong A\lvert0\rangle+B\lvert1\rangle$ with $\chi(B)=2$ and $\chi(A)\ge3$;
  - both Hadamard-rotated layers have rank $\ge3$, so every term of a rank-3 decomposition meets both layers;
  - every 3-term decomposition of $A$ restricts to a 3-term decomposition of $A_e=D^4_2-\delta_{1111}$.
  
  The final classification-and-gluing step is not done.
- **$\Xi$ ($\lvert a\rvert=4$ projection): $3\le\chi(\Xi)\le4$, undecided.** Proved: $\Xi\cong D^3_2\otimes\delta_{00}\lvert0\rangle+W_3\otimes\mathbf 1_{\mathbb F_2^2}\lvert1\rangle$, and $\chi(\Xi)\ge3$. Three natural rank-3 shapes fail.
- **Hence $\mathbf 1_{V_7}$ and $(-1)^{e_2}\mathbf 1_{V_7}$ are not excluded.** If either projection has rank $3$, that does not produce a rank-4 $D^7_2$: the complementary projection $\Lambda_+$ has rank $\ge3$. The exact $K_7$ sieve pair is excluded (remainder $\cong W_7$). General sieve-like and entangled terms: not handled.
- **For route 9:** Section 19 gives the complete list of admissible supports (ten shapes, twelve rows with orbit counts and edge contents), plus the incidence, phase and symmetry constraints.
- **Assessment:** my Lemma A$^+$ programme reduces $\chi(D^7_2)\ge5$ to the sieve-like terms, and there the single-projection certificates $\Xi$, $\Lambda$ are exactly at the threshold ($3$ or $4$). If they turn out to have rank $3$, single-step Lemma A$^+$ cannot finish the job and a two-step argument (projection, then Lemma A on the projected $3$-term decomposition) or route 9's support-type case analysis is needed. The most efficient next step is the finite classification of 3-term decompositions of $A_e$ on $\mathbb F_2^3$ (8 points) and their gluing (Section 17). It decides $\chi(\Lambda)$.

---

# Part 5 (2026-09-26): $\chi(\Lambda)=4$; the dimension-$\le4$ sub-case

(The full-support terms are now excluded by route 9. I finished $\chi(\Lambda)$ before the change of plan and record it, since it excludes more than the full-support terms: Corollary 6.)

## 20. Theorem 5: $\chi(\Lambda)=4$

$\Lambda(y)=f(\lvert y\rvert)$ on $\mathbb F_2^5$ with $f=(0,1,1,0,-1,-1)$. Zeros $Z=\{0\}\cup w_3$ ($11$ points, affine hull $\mathbb F_2^5$), support $w_1\cup w_2\cup w_4\cup w_5$ ($21$ points). Symmetry $S_5$.

**Step 0: the hyperplane restrictions (Proved).** Up to $S_5$ the hyperplanes are $\{\lambda\cdot y=c\}$ with $\lvert\lambda\rvert=k\in\{1,\dots,5\}$, $c\in\{0,1\}$. By Lemma R2-type arguments (hull, level sets, hyperplane censuses; for the two cases where $\operatorname{hull}(Z\cap F)$ is only a $3$-flat, the nested and two-hyperplane configurations were checked by hand):
- rank $\le2$: $\{y_i=1\}$ (the function $(1,1,0,-1,-1)$: $\delta_0-\delta_{1^4}$ on even weights plus $(-1)^{e_2}$ on odd weights); $\{y_i+y_j=1\}$ (the plane state on $\{e_1,e_2,e_3,111\}$ plus $\delta_0$, tensored with a free qubit); $V_{\rm even}(5)$ ($-(-1)^{e_2}\mathbf 1+\delta_0$); $V_{\rm odd}(5)$ ($W_5-\delta_{1^5}$, twisted sieve).
- rank $\ge3$: $\{y_i=0\}$ (this is $A$, Section 17); $\{y_i=y_j\}$; $\{\lvert y_T\rvert\equiv c\}$ for $\lvert T\rvert=3$, $c=0,1$; and for $\lvert T\rvert=4$, $c=0,1$.

Hence in a 3-term decomposition every term meets every hyperplane in the second list.

**Step 1: every term meets both $\{y_i=0\}$ and $\{y_i=1\}$, for every $i$ (Proved).** The first is Step 0. For the second:
- The restriction to $\{y_5=1\}$ (call it $A'$) has a **unique** rank-2 decomposition, {line state on $\{0,1^4\}$, full odd-weight state}. The argument is Lemma R2 adapted: zeros $w_2$ with hull $V_{\rm even}(4)$; the two-hyperplane case forces a plane through $\{0,1^4\}$ carrying $\pm1$ from two unit terms; every other configuration fails by counting.
- If only two terms met $\{y_5=1\}$, they would be these two. Each of them meets exactly one parity cell of $\{y_5=0\}$, and by Section 17 that cell is the even one. Then the odd cell of $\{y_5=0\}$, which carries $W_4$ of rank $2$, would be met by one term only. Contradiction.

**Step 2: the number $f$ of full-support terms.**
- **$f=3$ (Proved impossible).** Write $\Lambda=T_1(1+\rho_2+\rho_3)$ with $\rho_j=\kappa_ji^{\psi_j}$ and $\Psi=(\psi_2,\psi_3)$. The zero set is $Z=\Psi^{-1}(S)$, where $S$ is the solution set of $1+\kappa_2i^a+\kappa_3i^b=0$, so $\lvert S\rvert\le2$ (two circles meet in $\le2$ points).
  - $\lvert S\rvert=1$, or $\lvert S\rvert=2$ with equal mod-2 classes: $\operatorname{hull}(Z)=\mathbb F_2^5$ forces $\psi_j=c_j+2Q_j$, so $\mathbf 1_Z$ has $\mathbb F_2$-degree $\le4<5$ and $\lvert Z\rvert$ is even. But $\lvert Z\rvert=11$.
  - $\lvert S\rvert=2$ with different mod-2 classes: one affine combination of $\psi_2,\psi_3\bmod2$ is constant and the other splits $Z$ along a hyperplane $H$.
    - If only $\psi_3$ changes parity, the two zero equations force $\lvert\kappa_2\rvert=1$ and $\lvert\kappa_3\rvert=\sqrt2$. The flip moduli are then $2,\,2\sqrt2,\,2$, so either only the "$Q_3$-flip" class occurs (then $Z$ splits into two even-size level sets) or it never occurs (then $Z=\{Q_2+\lambda_3=\text{const}\}$ is a quadric level set). Both give $\lvert Z\rvert$ even.
    - If both change parity, $u-w=\pm i$ gives flip moduli $\sqrt2,\sqrt2,2$, and either case again makes $\lvert Z\rvert$ even by inclusion–exclusion of even level sets.
  
  Contradiction in all cases.
- **$f=2$ (Proved impossible).**
  - If the third support $A_3$ is a hyperplane, then $\Lambda$ equals the pair $T_1+T_2$ on $A_3^c$. By Step 0 and Lemma R2(C), the only hyperplane on which $\Lambda$ is a common-support pair with zeros is $V_{\rm odd}(5)$ (it is $W_5-\delta_{1^5}$, whose nonzero set $w_1\cup w_5=\{1+e_2=1\}$ is a quadric). So $A_3=V_{\rm even}$, $T_1\vert_{\rm odd}=\tfrac12(\pm1)$-valued and $T_2=T_1(-1)^{e_2}$ there. By the coset rule, on $V_{\rm even}$ the ratio is $\kappa(-1)^{q}$ with $q$ a nondegenerate quadric and $\kappa\in\{\pm1,\pm i\}$.
    - $\kappa=\pm1$: $T_3=E'-T_1(1+\rho)$ would need $\lvert\pm1-v\rvert=1$ with $v\in i^{\mathbb Z}$.
    - $\kappa=\pm i$: the modulus conditions force $u=E'(1\pm i)/2$, and the stabilizer condition on $T_3$ forces $q\bmod2$ to be affine. Impossible.
  - If $A_3$ is smaller, at least three hyperplanes miss $A_3$, and each would have to be $V_{\rm odd}$.
- **$f\le1$ (Proved impossible).**
  - A proper term lies in a hyperplane $H$ and misses $H^c$, so $\chi(\Lambda\vert_{H^c})\le2$. By Step 0 and Step 1, $H\in\{y_i=y_j,\ V_{\rm even},\ V_{\rm odd}\}$.
  - Hence the proper terms are exactly $\{y_i=y_j\}$, $V_{\rm even}$, $V_{\rm odd}$, or $\{y_i=y_j=y_k\}$ (a 3-flat must lie in three such hyperplanes, whose normals span a 2-dimensional space of weight-2 vectors: $\{e_i+e_j,e_j+e_k,e_i+e_k\}$). Dimension $\le2$ is impossible, and $V_{\rm odd}$ misses $\{y_5=0,\ \lvert y\rvert\text{ even}\}$, against Section 17.
  - On $V_{\rm odd}$, $\tau=W_5-\delta_{1^5}$ has rank $2$ and cannot be split between two such supports (Lemma R2: (C) needs two full terms, and (D)/(E) need a hyperplane or two planes covering $N=w_1\cup w_5$). So all three terms meet $V_{\rm odd}$, and none is $V_{\rm even}$.
    - If $f=1$, the ten zeros $w_3$ must lie in the two proper supports, each of which contains at most $4$ of them.
    - If $f=0$, the ten edges of $V_{\rm even}$ must be covered: $\{y_i=y_j\}$ covers $4$ and $\{y_i=y_j=y_k\}$ covers $1$, so all three terms are of the first type, and a short check shows the three pairs must form a triangle $\{12,13,23\}$. Then the zero $\{1,2,4\}\in w_3$ lies in exactly one support (only $\{y_1=y_2\}$), where a single stabilizer state cannot vanish.

So $\chi(\Lambda)\ge4$, and the parity split gives $\le4$. $\square$ **Theorem 5 (Proved): $\chi(\Lambda)=4$.**

(A remark on method: in Part 4 I had also set up a "same-$z$" pointwise system between the $t=0$ and $t=1$ layers. That silently assumed each term's $t$-translation vector has no $z$-part, so it is **not valid in general**, and nothing above uses it.)

**Corollary 6 (Proved, Lemma A$^+$).** In a rank-4 decomposition of $D^7_2$, no term $s$ satisfies $X^as=s$ or $Z^aX^as=-s$ for a $6$-set $a\subseteq[7]$.
*Proof.* $\Pi_{-X^a}$ kills an $X^a$-fixed term, and $\Pi_{-X^a}D^7_2\cong\tfrac12\Lambda\otimes\lvert-\rangle$ (Part 3, Section 15) has rank $4$ by Theorem 5. For the second condition apply $U$: $UX^aU=-Z^aX^a$ for $\lvert a\rvert=6$ (from $e_2(x+a)-e_2(x)=1+a\cdot x$ on $V_7$), and $UD=-D$. $\square$

This covers $\mathbf 1_{V_7}$ and $(-1)^{e_2}\mathbf 1_{V_7}$ (also excluded by route 9), and additionally every *proper* term whose direction space contains a weight-6 vector $a$ with the stated eigen-sign. That includes the E-, E$'$-, T- and Z$'$-type supports whenever the relevant $X^aZ^{b}$ in the stabilizer has $b\in\{0,a\}$ modulo $\langle1^7\rangle$ and the matching sign.

## 21. The sub-case "all four supports of dimension $\le4$" (my share)

The admissible supports here (Section 19) are ZZ, T, E$'$, Z$'$ (dimension 4, 16 points) and ZZ$'$, T$'$ (dimension 3, 8 points). **Proved data**, for route 9 and for any follow-up:

| type | $\#$edges | $\#$zeros | lies inside |
|---|---|---|---|
| ZZ$(i,k)=\mathrm{Even}([7]\setminus\{i,k\})$ | $10$ ($K_5$) | $6$ ($0$, five weight-4) | $\{x_i=0\}$, $\{x_k=0\}$, $\{x_i=x_k\}$ |
| ZZ$'$: $\mu=x_m$ / $x_m+x_n$ | $4$ / $6$ | $4$ / $2$ | as ZZ, plus $\{x_m=1\}$ resp. $\{x_m+x_n=1\}$ |
| Z$'(i)$: $\mu=x_m$ / $x_m+x_n$ / $\lvert x_T\rvert$ | $5$ / $8$ / $9$ | $11$ / $8$ / $7$ | $\{x_i=0\}$ and $\{\mu=1\}$ (for $\lvert x_T\rvert$: inside $\{\lvert x_T\rvert\text{ odd}\}$) |
| E$'(i,k)$ | $\le7$ | $\ge9$ | $\{x_i=x_k\}$ and $\{\mu=1\}$ |
| T$(i,k,l)$ | $6$ ($K_4$ on the complement) | $10$ | $\{x_i=x_k=x_l\}$ |
| T$'$ | $\le4$ | $\ge4$ | $\{x_i=x_k=x_l\}$ and $\{\mu=1\}$ |

**Incidence limits (Proved).** Each follows because the complementary restriction has rank $3$ (resp. $4$), so it must be met by $3$ (resp. $4$) terms:
- at most one term inside each $\{x_i=0\}$, each $\{x_i=1\}$, each $\{x_i=x_k\}$ (complement $K_{2,5}$), each $\{x_i+x_k=1\}$ (complement $K_5\sqcup K_2$), and each $\{\lvert x_T\rvert\text{ odd}\}$ (complement $K_3\sqcup K_4$, of rank $3$ because $9$ edges is not an admissible rank-2 size);
- none inside $\{\lvert x_T\rvert\text{ even}\}$.

For example, two ZZ terms need disjoint vertex pairs, a ZZ$(i,k)$ and an E$'(i,k)$ cannot coexist, and so on.

**Phase exclusions (Proved):** Corollaries 3, 4, 6 apply to every term along its weight-2 and weight-6 directions.

**Status: open.** A phase-free edge count does not close it: capacities $\le10$ per term against $21$ edges leave room. The next step is to combine, for each $3$-set $T$, the fact that the four restrictions to $\{\lvert x_T\rvert\text{ odd}\}$ form a *rank-4 decomposition of $W_3\otimes W_4$*. Route 3's classification tools (15 two-term decompositions of $g_3$, 6 of $g_2$) should make those local decompositions finite, and the table above says which of them each type can supply.

## Summary 5

- **Theorem 5 (Proved): $\chi(\Lambda)=4$.** The proof is support-and-phase bookkeeping on $\mathbb F_2^5$:
  - classify all hyperplane restrictions (rank $\le2$: $\{y_i=1\}$, $\{y_i+y_j=1\}$, $V_{\rm even}$, $V_{\rm odd}$; rank $\ge3$: all others);
  - every term meets both halves of every coordinate (using a uniqueness lemma for the $y_5=1$ layer);
  - three full terms force an even zero set, but the zero set has $11$ points;
  - two full terms force $V_{\rm odd}$ as the pair region, then a contradiction at $\kappa\in\{\pm1,\pm i\}$;
  - with at most one full term, the proper terms can only be $\{y_i=y_j\}$ or $\{y_i=y_j=y_k\}$, and edge and zero coverage fails.
- **Corollary 6 (Proved):** no term of a rank-4 decomposition of $D^7_2$ is a $+1$ eigenvector of $X^a$, or a $-1$ eigenvector of $Z^aX^a$, for a $6$-set $a$. This excludes both sieve terms (independently of route 9) and constrains the proper E/E$'$/T/Z$'$ types along their weight-6 directions.
- **Correction:** Part 4's "same-$z$" reformulation of the two $t$-layers was invalid; it is not used anywhere.
- **Sub-case "all supports of dimension $\le4$": not closed.** I provide the type table (edges, zeros, containing hyperplanes), the incidence limits (one term per $\{x_i=0\}$, $\{x_i=1\}$, $\{x_i=x_k\}$, $\{x_i+x_k=1\}$, $\{\lvert x_T\rvert\text{ odd}\}$) and the phase exclusions. The natural next step is the local rank-4 decompositions of $W_3\otimes W_4$ on each $\{\lvert x_T\rvert\text{ odd}\}$.

---

# Part 6 (2026-09-26): the dimension-$\le4$ sub-case via the $W_3\otimes W_4$ restrictions

## 22. What the local $W_3\otimes W_4$ decompositions give at the level of supports

Fix a $3$-set $T=\{a,b,c\}$. On $F_T=\{\lvert x_T\rvert\text{ odd}\}$ the four restricted terms form a rank-4 decomposition of $W_3\otimes W_4\cong g_2\otimes g_3$, and every term survives (route 9, Lemma 14.1). Route 3's four-basis argument (Theorem 4.1, Step 1) needs rank $3$ to force full projections. At rank $4$ the frame counting only gives the following, in the $ZZ$ frame of the $W_3$ side (which is the computational $x_T$-frame).
- (L1) Each nonzero slice $\{x_T=e_a\}=\{x_a=1,x_b=x_c=0\}$ carries $W_4$ on $[7]\setminus T$, of rank $2$, so **at least two terms meet each $G_{a\mid bc}:=\{x_a=1,x_b=x_c=0\}$** ($105$ flats).
- (L2) The zero slice $\{x_a=x_b=x_c=1\}$ carries $0$, so it is **met by $0$ or $\ge2$ terms** ($35$ flats).

Both are restriction statements and hold with any number of terms. The other three admissible frames (Bell, $ZX$, $XZ$) give phase-level, not support-level, conditions. Rank-4 decompositions of $g_2\otimes g_3$ are plentiful (e.g. products of pairings), so I found no support-level structure beyond (L1), (L2) and Prop 5.2. **The local-rigidity route does not close the sub-case by itself** (Sketch/assessment: route 3's rigidity is specifically a rank-3 phenomenon, Step 1 of Theorem 4.1).

**Double counts (Proved data, not decisive).**
- (L1) requires $\sum_j\#\{G_{a\mid bc}\text{ met by }s_j\}\ge210$. For example ZZ$(i,k)$ meets exactly the $75$ flats with $a\notin\{i,k\}$, and T$(i,k,l)$ meets $78$. So four large terms satisfy it easily.
- The $W_5$ restrictions $\{x_a=1,x_b=0\}$ reproduce S2: the sets $P_j=\{(a,b):x_a\le x_b\text{ on }A_j\}$ are pairwise disjoint. The values of $\lvert P_j\rvert$ are:
  - ZZ: $12$; T: $6$;
  - Z$'$ with $\mu=x_m$: $11$, otherwise $6$;
  - E$'$ with $\mu=x_i$ (i.e. $x_i=x_k=1$): $12$; with $\mu=x_m$: $8$; otherwise $2$;
  - ZZ$'$: $16$ / $12$;
  - T$'$ with $\mu=x_m$: $12$; with $\mu=x_i$: $18$; otherwise $6$.
  
  Consequences: ZZ$(i,k)$ is incompatible with E$(i,k)$-, E$'(i,k)$-, T$\supseteq\{i,k\}$- and Z$'(i)$/Z$'(k)$-type terms. Total $\le42$.

**Zero-coverage parities (Proved).**
- The origin lies only in the linear types ZZ and T. So **the number of ZZ/T terms is $0$, $2$, $3$ or $4$**, never $1$.
- The point $w_v=1^7+e_v$ lies in T$(i,k,l)$ for $v\notin\{i,k,l\}$, in Z$'(v;\mu)$ iff $\mu(w_v)=1$, in E$'(i,k;\mu)$ for $v\notin\{i,k\}$ iff $\mu(w_v)=1$, and in no ZZ or ZZ$'$. Each $w_v$ is covered $0$ or $\ge2$ times.

**Two ZZ terms (Proved).** ZZ$(i,k)$ and ZZ$(i',k')$ need disjoint pairs (S1). Together they cover every edge except the $4$-cycle $\{i,k\}\times\{i',k'\}$, which is a $2$-flat. So the other two terms must supply that $C_4$ while also correcting the two $K_5$'s, which overlap on $\mathrm{Even}([7]\setminus\{i,k,i',k'\})$. Not pursued further.

## 23. The reduction that should finish it: kill by a coordinate restriction

**Proposition 7 (Proved).** In the dimension-$\le4$ sub-case every term lies in some $\{x_i=0\}$ (types ZZ, Z$'$, ZZ$'$) or some $\{x_i=x_k\}$ (types E$'$, T, T$'$).
- Restricting to $\{x_i=1\}$, resp. $\{x_i+x_k=1\}$, kills that term. The other three terms then restrict to a **rank-3 decomposition of $W_6$**, resp. of $K_{2,5}=W_5\otimes(\delta_{10}+\delta_{01})_{ik}$, i.e. of $W_5$ tensored with a line state.
- By S1 and the pair limits, each $\{x_i=0\}$ and each $\{x_i=x_k\}$ contains at most one term. So the four terms give four such rank-3 decompositions, with distinct killing hyperplanes, all glued from the same four terms.

So the sub-case reduces to (i) the classification of rank-3 decompositions of $W_6$ ($\cong g_5$) and of $W_5\otimes(\text{line})$, which route 3 is doing for $W_5$ (`14-W5-rank3.md`, not yet available to me), and (ii) a gluing check across the four kills. With such a classification the gluing is finite:
- a W$_6$-type remainder fixes the three other terms on the $32$-point flat $\{x_i=1\}$;
- a second, different kill fixes them on another hyperplane;
- two hyperplanes cover $48$ of the $64$ points of $V_7$, so the terms are nearly determined.

**Status: open, reduced.** I did not complete (i)–(ii) by hand here.

## Summary 6

- **Local $W_3\otimes W_4$ route:** at rank $4$ it yields only support-level conditions (L1): every $\{x_a=1,x_b=x_c=0\}$ is met by $\ge2$ terms, and (L2): every $\{x_a=x_b=x_c=1\}$ is met by $0$ or $\ge2$. Route 3's rigidity is a rank-3 phenomenon. Double counts over all 35 $T$'s, the S2 disjointness ($\lvert P_j\rvert$ per type tabulated) and edge coverage do not close the sub-case.
- **Proved constraints added:**
  - the number of ZZ/T terms is $\ne1$ (origin coverage);
  - coverage parity at each $w_v$;
  - type incompatibilities from S2;
  - two ZZ terms leave exactly a $C_4$ of edges uncovered.
- **Reduction (Proposition 7, Proved):** every term of a dimension-$\le4$ decomposition is killed by a coordinate restriction ($\{x_i=1\}$ or $\{x_i\ne x_k\}$). The other three terms then form a rank-3 decomposition of $W_6$ or of $W_5\otimes$line. **The sub-case therefore reduces to route 3's pending classification of rank-3 decompositions of $W_5$ (and of $W_6$) plus a finite gluing check.** This is the recommended next step. I did not finish it.

---

# Part 7 (2026-09-26): the dimension-$\le4$ sub-case is closed

Inputs:
- `14-W5-rank3.md` Thm 2.1: the rank-3 decompositions of $W_5$ with all supports of dimension $1$–$3$ ("(★)") are exactly $\mathcal F_1\cup\mathcal F_2$, with term moduli $\{1,\tfrac12,\tfrac12\}$ in both families.
- `14` Thm 5.1 with `12` Props 16.1/16.2: every rank-3 decomposition of $W_6$ with all supports of dimension $\ge2$ (this includes hyperplane and full supports of the ambient 5-flat) is the nested shape: a unit plane (modulus $1$) plus a pair of modulus $\tfrac12$ on a 3-flat.

I do **not** need Cor. 4.3 (the invariant-lift statement for $K_{2,5}$), so the invariance hypothesis never arises.

## 24. Hypothesis check (Proved)

Let $D^7_2=\sum_{j\le4}c_js_j$ with all supports of the types ZZ, Z$'$, ZZ$'$, E$'$, T, T$'$ (dimension $3$ or $4$). By Prop. 7 each term lies in some $\{x_v=0\}$ (Z-types) or some $\{x_i=x_k\}$ (E$'$, T, T$'$).

**(a) Z-type term $s_j\subseteq\{x_v=0\}$.** Restrict to $\{x_v=1\}\cap V_7$, a $5$-flat carrying $W_6$, of rank $3$.
- $s_j$ vanishes there, and no other term lies in $\{x_v=0\}$ (S1). So the other three terms all meet the flat and form a rank-3 decomposition of $W_6$.
- Trace dimensions: a term not inside $\{x_v=1\}$ has trace of dimension $\dim-1\ge2$; a term inside $\{x_v=1\}$ has trace equal to itself (dimension $3$ or $4$, an H-type support).
- So all traces have dimension $\ge2$, the hypothesis of the $W_6$ classification. **No gap.**

**(b) E$'$/T/T$'$ term $s_j\subseteq\{x_i=x_k\}$.** Restrict to the codimension-2 slice $\Sigma=\{x_i=1,x_k=0\}\cap V_7$, a $4$-flat carrying $W_5$ on $[7]\setminus\{i,k\}$, of rank $3$. $s_j$ vanishes on $\Sigma$, so the other three terms all meet $\Sigma$. Trace dimensions:
- *No point traces:* a flat of dimension $\ge3$ cut by two coordinate conditions keeps dimension $\ge1$.
- *No 4-dimensional traces:* a 4-dimensional trace means a term $s_m$ lies inside $\Sigma$, for example Z$'(k;\mu=x_i)=\{x_k=0,x_i=1\}$. Then $s_m$ and $s_j$ both miss the mirror slice $\Sigma'=\{x_i=0,x_k=1\}$, which also carries $W_5$ of rank $3$ but is then met by at most two terms. Contradiction.
- So the traces have dimensions $1$–$3$, i.e. (★) holds, and Thm 2.1 applies. **No gap.**

(For the record, the potential gaps the coordinator asked about: non-invariant traces arise, e.g. from ZZ$(i,m)$ under a kill along $\{x_i\ne x_k\}$, but the argument never uses invariance; point traces cannot occur; 4-dimensional traces are either covered by the $W_6$ classification (case (a)) or impossible (case (b)).)

## 25. Theorem 6: no rank-4 decomposition of $D^7_2$ has all supports of dimension $\le4$ (Proved)

*Proof.* By §24, for **every** $j\in\{1,2,3,4\}$ the three terms other than $s_j$ restrict to a rank-3 decomposition of $W_6$ (nested shape) or of $W_5$ ($\mathcal F_1\cup\mathcal F_2$). In both classifications the three terms have moduli exactly $\{1,\tfrac12,\tfrac12\}$ as a multiset, because the targets are $0/1$-valued and the listed decompositions are exact. A restriction does not change a term's constant modulus $m_l=\lvert c_ls_l\rvert$ on its support. Hence
$$\{m_l:l\ne j\}=\{1,\tfrac12,\tfrac12\}\qquad\text{for every }j.$$
Comparing $j=1$ and $j=2$ gives $m_1=m_2$, and likewise all four moduli are equal, so $\{m,m,m\}=\{1,\tfrac12,\tfrac12\}$. Contradiction. $\square$

**Consistency check by explicit gluing (one branch, by hand).** Take a Z-type term $s_4\subseteq\{x_7=0\}$. The nested shape at $x_7=1$ forces:
- the two modulus-$\tfrac12$ terms to contain $C_b=\{x_7=1,\ x_a=x_b=x_c\}$;
- hence their supports to be among T$(abc)$, T$'(abc;x_7)=C_b$ and $E_{ab}=\{x_a=x_b,\ x_c=x_a+x_7+1\}$ (and its two relabelings), the complete list of dimension-$\le4$ admissible flats containing $C_b$.

Any two of these share a hyperplane that can contain at most one term:
- $\{x_y=x_z\}$ for T, T$'$ and any $E$ on the same pair;
- $\{\lvert x_{yz7}\rvert\text{ odd}\}$ for two different $E$'s, since e.g. $E_{ab},E_{ac}\subseteq\{x_b+x_c+x_7=1\}$.

So this branch dies on incidence alone, in agreement with Theorem 6.

## Summary 7

- **Theorem 6 (Proved): no 4-term decomposition of $K_7$ (i.e. of $D^7_2$) has all four supports of dimension $\le4$.**
  - Every such term is killed by a coordinate restriction: $\{x_v=1\}$, leaving $W_6$, or the slice $\{x_i=1,x_k=0\}$, leaving $W_5$.
  - After the kill, the other three terms form a rank-3 decomposition covered by the new classifications (`14` Thm 2.1 for $W_5$, `14` Thm 5.1 with `12` Props 16.1/16.2 for $W_6$).
  - Every decomposition in both lists has term moduli $\{1,\tfrac12,\tfrac12\}$. Requiring this for all four choices of the killed term is impossible.
- **Hypothesis check:** all traces satisfy the classification hypotheses.
  - $W_6$ traces have dimension $\ge2$.
  - $W_5$ traces have dimension $1$–$3$: no points (dimension count), and no 4-dimensional traces (the mirror slice would be met by $\le2$ terms).
  - Invariance (Cor. 4.3) is not needed, so non-invariant traces are harmless.
  - **No gaps in the lists were hit.**
- The **moduli-multiset argument is general.** Any 4-term decomposition of $K_7$ in which *every* term can be killed with a remainder covered by these classifications is impossible. The same argument may shorten route 9's 5-dimensional cases wherever a kill with a classified remainder is available.
- With route 9's cases (at least one 5-dimensional support, and full-support terms excluded), this would complete $\chi(D^7_2)\ge5$. The status of those cases is in `12-rank4-tiles.md`.

---

# Part 8 (2026-09-26): towards $\chi(D^7_2)\ge6$ — what transfers to rank 5, and what does not

## 26. The obstruction to a direct transfer (Proved)

The rank-4 proof used two things. Every term could be killed by a restriction $R$ with $\chi(D\vert_R)=3$, and the other three terms then formed a **minimal** (rank-3) decomposition of $W_6$ or $W_5$, which is rigid (moduli $\{1,\tfrac12,\tfrac12\}$).

At rank 5, killing one term by such an $R$ leaves **four** terms for a rank-3 target. That decomposition is not minimal and carries no invariant: any term $cs$ can be split as $\alpha cs+(1-\alpha)cs$, so no moduli, support or phase statement survives. **Hence a rank-5 argument must use restrictions that are *tight* at rank 5**, i.e. restrictions $R$ with $\chi(D\vert_R)=k$ that are met by exactly $k$ terms. Then the $5-k$ killed terms can be anything, but the remaining $k$ form a minimal decomposition.

**Tight restrictions available (Proved ranks):**

| $R$ | target | rank | killed terms needed |
|---|---|---|---|
| $\{\lvert x_T\rvert\text{ odd}\}$, $\lvert T\rvert=3$ | $W_3\otimes W_4$ | $4$ | $1$ (a term inside $\{\lvert x_T\rvert\text{ even}\}$) |
| $\{x_v=1\}$ / $\{x_v=0\}$ | $W_6$ / $D^6_2$ | $3$ | $2$ |
| $\{x_v\ne x_w\}$ / $\{x_v=x_w\}$ | $K_{2,5}$ / $K_5\sqcup K_2$ | $3$ | $2$ |
| $\{\lvert x_T\rvert\text{ even}\}$ | $K_3\sqcup K_4$ | $3$ | $2$ |
| $\{x_v=1,x_w=0\}$ | $W_5$ | $3$ | $2$ |
| $\{x_v=x_w=0\}$ | $D^5_2$ | $2$ | $3$ |

**Incidence limits at rank 5 (Proved):**
- at most one term inside each $\{\lvert x_T\rvert\text{ even}\}$;
- at most two terms inside each $\{x_v=0\}$, $\{x_v=1\}$, $\{x_v=x_w\}$, $\{x_v\ne x_w\}$, $\{\lvert x_T\rvert\text{ odd}\}$, or avoiding each $\{x_v=1,x_w=0\}$.

These are the rank-5 versions of S1–S3. In particular **Prop 5.2 fails at rank 5**: low-dimensional terms (points, lines, Bell pairs) are allowed, one per $3$-set $T$.

## 27. The moduli argument at rank 5: the co-kill graph

**Lemma 8 (Proved).** Call two terms $j,j'$ *co-killable* if some tight rank-3 restriction $R$ from the table is avoided by exactly $s_j,s_{j'}$, and the rank-3 remainder satisfies the hypotheses of a rigidity classification:
- $W_5$ with traces of dimension $1$–$3$ (`14` Thm 2.1);
- $W_6$ with traces of dimension $\ge2$ (nested shape).

Then $\{m_l:l\notin\{j,j'\}\}=\{1,\tfrac12,\tfrac12\}$. If the co-kill graph on the $5$ terms contains, for instance, all edges at two vertices $j_1,j_2$, the multiset equations force $m_l$ constant on the other three terms and give a contradiction. **If the co-kill graph is $K_5$, a rank-5 decomposition is impossible.**

This is the rank-5 analogue of Theorem 6. It does not decide anything by itself: at rank 5 two terms need to *jointly* avoid a hyperplane, which is a strong condition rarely met by large supports. Also the $K_{2,5}$, $D^6_2$, $K_5\sqcup K_2$ and $K_3\sqcup K_4$ remainders are not classified by hand. (The $D^6_2$ uniqueness is a computer fact from round 4-D.)

## 28. The vertex split (partial, Proved except where marked)

Fix a vertex $v$. Let $d$ be the number of terms meeting $\{x_v=0\}$ (target $D^6_2$, rank 3), $w$ the number meeting $\{x_v=1\}$ ($W_6$, rank 3), and $m$ the number meeting both. Then $d+w-m=5$ with $d,w\ge3$, so $m\ge1$, and a term meeting both halves has twisted-translate halves.

**Proposition 9 (Proved conditional on round 4-D's computer-verified uniqueness of the rank-3 decomposition of $D^6_2$).** For every $v$, $d_v\ne3$.

*Proof sketch, written out for the cases.* If $d=3$, the $x_v=0$ side is $\{\tfrac12\mathbf 1_{V_6},-\tfrac12(-1)^{e_2}\mathbf 1_{V_6},-\delta_{1^6}\}$, so $w=m+2$.
- **$m=1$, extended term = the point:** the $W_6$ side is (point) + 2 terms. But $W_6-c\delta_p$ has rank $\ge3$ for every $p$ and $c$ (weighted $W_6$ or $W_5$, or $7$ affinely independent points).
- **$m=1$, extended term = a sieve term:** its $x_v=1$ half is a full-layer modulus-$\tfrac12$ term. Two further terms cannot cancel it on the $26$ zeros, because they would then form, with it, the pair analysed next.
- **$m=2$, both sieve terms extended:** on the odd layer the translated phases are $(-1)^{e_2+\text{affine}}$ (the computation $e_2(y+d)=e_2(y)+\text{affine}$). So the pair's support is a quadric level set $\{[w_3]+a=c\}$ of size $12$, $16$ or $20$. For $a=0$ the junk is the weight-5 layer $\cong W_6$ (rank $3>2$). For $a\ne0$ the pair misses a $W_6$ point or leaves $\ge10$ junk points, and in every case the remaining two terms would have to fix a function of rank $\ge3$.
- If $\kappa=\pm i$, the pair has modulus $\tfrac1{\sqrt2}$ on all $32$ points.
- **$m=2$, a sieve term and the point extended:** reduces to the previous two items.

(The case analysis for $a\ne0$ is compressed and should be rechecked. Label: **Sketch**.) $\square$

So in a rank-5 decomposition every vertex has $d_v\in\{4,5\}$: **at least four terms meet each $\{x_v=0\}$** (Sketch, conditional). With $w_v\ge3$ this gives $m_v\ge2$.

## 29. What a rank-5 $K_7$ would have to look like (for route 17)

Combining Sections 26–28, a 5-term decomposition must satisfy all of the following.
- (i) Every $\{x_v=0\}$ is met by $\ge4$ terms (conditional).
- (ii) At most one term lies in each $\{\lvert x_T\rvert\text{ even}\}$.
- (iii) The co-kill graph is not complete. So there are two terms that never jointly avoid a rigid rank-3 restriction, i.e. every tight restriction avoided by that pair has a non-rigid remainder ($K_{2,5}$ with non-invariant traces, $D^6_2$, $K_5\sqcup K_2$, $K_3\sqcup K_4$, or traces of excluded dimension).
- (iv) Corollaries 3 and 4 and Theorem 5 do **not** transfer (their certificates have rank exactly $4$, so at rank 5 they exclude nothing).

The structured candidates I tested all fail on the natural tight restrictions:
- $K_5$ sieve + $K_{1,1,5}$ (would need $\chi(K_{1,1,5})=3$). With the nested shape forced at both $x_6=1$ and $x_7=1$, the plane term becomes $\pm\mathbf 1_{\mathrm{Even}(\{a,b,6,7\})}$ and the two $\tfrac12$-terms are forced onto the common 4-flat $\{x_a=x_b,\ x_a+x_6+x_7=1\}$, which misses the origin where the plane term is nonzero. Only this nested choice ($c=7$, $c'=6$, same pair) was checked.
- $K_6$ sieve + star merges (Proposition 9).

**Not achieved:** $\chi(D^7_2)\ge6$, or a 5-term construction.

## Summary 8

- **Why rank 4 does not transfer (Proved):** killing one term leaves a non-minimal decomposition with no invariants. Only *tight* restrictions help at rank 5. I list them all with their ranks: $W_3\otimes W_4$ (rank 4, kill 1), $W_6$, $D^6_2$, $K_{2,5}$, $K_5\sqcup K_2$, $K_3\sqcup K_4$, $W_5$ (rank 3, kill 2), $D^5_2$ (rank 2, kill 3). I also give the rank-5 incidence limits.
- **Moduli argument at rank 5 (Lemma 8, Proved):** if the "co-kill graph" (pairs jointly avoiding a rigid rank-3 restriction) is complete, rank 5 is impossible. Deciding it needs the unclassified rigid families: minimal decompositions of $K_{2,5}$ in general, $D^6_2$ by hand, $K_5\sqcup K_2$, $K_3\sqcup K_4$, and rank-4 decompositions of $W_3\otimes W_4$.
- **Vertex split (Proposition 9, Sketch, conditional on the computer uniqueness of $D^6_2$'s rank-3 decomposition):** at least four terms meet every $\{x_v=0\}$, because the sieve-plus-point side cannot be glued to a 3-term $W_6$ side.
- **For route 17:** a rank-5 $K_7$ must meet every $\{x_v=0\}$ with $\ge4$ terms (conditional). It has at most one term inside each $\{\lvert x_T\rvert\text{ even}\}$, and at least one pair of terms never co-killable by a rigid restriction. The $K_5+K_{1,1,5}$ route fails in its most natural nested choice.
- **Next step for the lower bound:** by hand, classify minimal decompositions of $K_{2,5}$ without the invariance hypothesis, and prove $D^6_2$'s rank-3 uniqueness. Then compute the co-kill graph for each support pattern allowed by the rank-5 incidence limits.

---

# Part 9 (2026-09-26): $D^6_2$ uniqueness by hand; all rank-3 decompositions of $W_5$ and $K_{2,5}$; the co-kill test

**Erratum (route 33 referee, `33-referee-phase2.md` §8).**
- Thm 7 below had two unjustified sub-steps, both patched in `33`:
  - Case A with $\kappa=\pm i$;
  - Case B with lines, where the claim "$q$ must be an edge through $v$" is false.
  The conclusion stands.
- Thm 8 is **False as stated**: it misses the two-plane family $c\delta_\omega+(\text{plane }\{\omega,s_1,s_2,h_T\})+\mathrm{aff}(T)$, which has 40 members. The correct count is 197. Cor 8.1, (G3) and Thm 6 are unaffected.

## 30. Theorem 7: $D^6_2$ has exactly one rank-3 decomposition (Proved, by hand)

**Theorem 7.** The only rank-3 decomposition of $D^6_2$ is $\{\tfrac12\mathbf 1_{V_6},\ -\tfrac12(-1)^{e_2}\mathbf 1_{V_6},\ -\delta_{1^6}\}$, with no symmetry quotient needed.

*Proof.* Write $D=t_1+t_2+t_3$.

*Terms lie in $V_6$.* Project onto $V_6$: all projections are nonzero (rank $3$), so they form a decomposition inside $V_6$, which by the rest of the proof is the one displayed. The odd parts must then sum to $0$ and are twisted translates of the even parts (sizes $32,32,1$).
- If the point term had an odd part, two full modulus-$\tfrac12$ odd parts would have to sum to a single point. That is impossible: their ratio is $-1$ on $31$ of $32$ points, which forces a constant ratio.
- If both full terms had odd parts summing to $0$, $e_2$ would be affine on the odd layer. It is not ($e_2=[w_3]$ there).

So work in $V_6$. Two facts:
- (F1) Each restriction $\{x_v=1\}\cap V_6$ carries $W_5$ (rank 3), so all three terms meet every $\{x_v=1\}$.
- (F2) $D^5_2$ has the unique rank-2 decomposition $\{\tfrac12\mathbf 1_{V_5},-\tfrac12(-1)^{e_2}\mathbf 1_{V_5}\}$. In common support, the zero set forces $\psi\equiv2$ on edges, so $\psi/2=e_2$, and the prefactor is $\tfrac12(-1)^{c(1+e_2)}$ by Lemma Q. Distinct supports fail by the hyperplane census.

**Case A: some term, say $t_3$, lies in $\{x_v=1\}$** ($v=6$). Then $t_1,t_2$ restricted to $\{x_6=0\}$ are the pair of (F2), and on the layer $\{x_6=1\}$ (the $16$ odd-weight points of $[5]$, a copy of $\mathbb F_2^4$ with $W_5=\mathbf 1_S$):
- *Both extend.* The layers are twisted translates, and the translate of $(-1)^{e_2}$ is $(-1)^{e_2+\text{affine}}$. So $(t_1+t_2)\vert_1=\tfrac12\lambda(-1)^{m_1}\big(1+\kappa(-1)^{e_2+m}\big)$ with $\kappa\in\{\pm1,\pm i\}$.
  - For $\kappa=\pm i$ the modulus is $\tfrac1{\sqrt2}$ on all $16$ points, and $t_3$ cannot fix $11$ zeros.
  - For $\kappa=\pm1$ the sum is supported on a quadric level set $L$ with unit modulus. $t_3=W_5-(t_1+t_2)$ needs constant modulus on its support $L\triangle S$ (a value $2$ is impossible next to unit values). Level sets have size $6$ or $10$, so the only flat option is $L=S\cup\{p\}$, a point. $L\supseteq S$ forces $m$ constant (hull), and then $L=\{e_2=0\}=w_1\cup w_5$, $p=1^5$. Unit value on $S$ forces $\lambda(-1)^{m_1}\equiv1$ (hull). Result: $t_1=\tfrac12\mathbf 1_{V_6}$, $t_2=-\tfrac12(-1)^{e_2}\mathbf 1_{V_6}$, $t_3=-\delta_{1^6}$.
- *Only $t_1$ extends.* Then $t_3=W_5-t_1\vert_1$ must be full with modulus $\tfrac12$. So $t_1=\tfrac12$ on $S$, hence $t_1\vert_1\equiv\tfrac12$ and $t_3=\tfrac12(-1)^{\mathbf 1_R}$. But $\mathbf 1_R=1+g_4$ has degree $4$.
- *Only $t_2$ extends.* Similarly $t_3=\tfrac12(-1)^{[w_5]}$, and $\delta_{1^5}$ has degree $4$.
- *Neither extends.* $W_5=t_3$, rank 1.

**Case B: no term lies in any $\{x_v=1\}$.** Then every term also meets every $\{x_v=0\}$.
- *Points:* impossible.
- *Lines:* a line meets all ten half-spaces only if its direction is $1^6$. At each $v$ its trace on $\{x_v=1\}$ is then a point $q$, and $W_5-c\delta_q$ must have rank $2$, which forces $q$ to be an edge through $v$ with $c=1$. The line $\{p,p+1^6\}$ cannot supply an edge at every $v$: if $p$ is an edge, $p+1^6$ has weight 4. Impossible.
- *All terms of dimension 2–4 (B1).* At each $v$ the traces have dimension 1–3, so by `14` Thm 2.1 they are $\mathcal F_1$ or $\mathcal F_2$. The two modulus-$\tfrac12$ terms then have equal plane traces at every $v$, so they are one 3-flat $A$ (every nonzero point lies in some $\{x_v=1\}$). The unit term is a plane or a 3-flat. So at most $6+6=12<15$ edges are covered.
- *Some term full (B2).* At each $v$ the $W_5$ decomposition has a full term $f$. By the $W_5$ classification (§31, (c)), such a decomposition is sieve-type with a point term. That would make the third term of dimension $\le1$, excluded above. (Directly: if the other two traces are not full, they are two hyperplanes or a hyperplane plus a plane covering the $11$ zeros. The parallel-hyperplane case needs $\lvert S\cap H\rvert$ and $\lvert S\cap H^c\rvert$ both even (modulus $\tfrac12$) or both in $\{0,4,8\}$ (modulus $\tfrac1{\sqrt2}$), impossible for $\lvert S\rvert=5$. The other two leave $4$ points of $S$ outside the union forming a plane, impossible for an affinely independent $S$.) $\square$

This removes the last computer dependence of round 4-D at $n\le6$, and it makes Proposition 9 (Part 8) unconditional, modulo its own compressed sub-case.

## 31. Theorem 8: all rank-3 decompositions of $W_5$ (Proved)

Model $g_4=\mathbf 1_S$ on $\mathbb F_2^4$; $\omega$ is the unique point with $e_2=0$ outside $S$ (label $[5]$), and $h_T$ is the fourth point of $\mathrm{aff}(T)$ for a triple $T\subseteq S$. **Every rank-3 decomposition is exactly one of:**

| family | terms | dims | moduli | count |
|---|---|---|---|---|
| $\mathcal F_1,\mathcal F_2$ (`14` Thm 2.1) | line or plane + sieve pair on a plane | $(1,2,2)$, $(2,2,2)$ | $1,\tfrac12,\tfrac12$ | $30$ |
| $W_4$ + point | $\delta_s$ ($s\in S$) + one of `03`'s $15$ decompositions of $\mathbf 1_{S\setminus s}$ | $(0;1,1)$ P, $(0;2,1)$ L, $(0;3,3)$ F | $1,1,1$ / $1,1,1$ / $1,\tfrac12,\tfrac12$ | $75$ |
| $h$-type | $c\,\delta_{h_T}$ + $(\mathbf 1_T-c\delta_{h_T})$ on $\mathrm{aff}(T)$ + $\mathbf 1_{S\setminus T}$, $c=\pm1$ | $(0,2,1)$ | $1,1,1$ | $20$ |
| sieve-type | $\tfrac12(-1)^R\mathbf 1$, $\tfrac12(-1)^{R+e_2}\mathbf 1$, $-(-1)^{R(\omega)}\delta_\omega$, $R\in\mathrm{span}\{y_iy_j\}$ | $(4,4,0)$ | $\tfrac12,\tfrac12,1$ | $32$ |

*Proof.*
- (a) If all traces have dimension 1–3, this is Thm 2.1.
- (b) If a term is a point $c\delta_q$, the other two form a rank-2 decomposition of $\mathbf 1_S-c\delta_q$:
  - $q\in S$ needs $c=1$ (otherwise it is a weighted $W_5$, rank $\ge3$), and then it is one of the $15$ decompositions of $g_3$;
  - $q\notin S$: in common support, $S\cup\{q\}$ must be a quadric level set, i.e. $1+e_2+e_4+\delta_q$ must have degree $\le2$, which holds only for $q=\omega$ (sieve-type);
  - with distinct supports, a plane $\sqcup$ line forces $q=h_T$; nested or other shapes cannot contain the affinely independent $S$ in a 3-flat.
- (c) If a term $f$ is full, the other two cover the $11$ zeros.
  - Both full: the zero set is $\Psi^{-1}(\text{solutions})$ with at most $2$ solutions, and the parity/modulus argument of Theorem 5 (level sets of quadrics on $\mathbb F_2^4$ and on its hyperplanes are even) excludes $\lvert R\rvert=11$.
  - One full and one not: the pair $f+a$ must be sieve-type with $b$ the point $\omega$ (the Case-A computation of §30).
  - Neither full: excluded as in §30 B2. $\square$

**Corollary 8.1: all rank-3 decompositions of $K_{2,5}\cong W_5\otimes\text{line}$ are trivial lifts $a_k\otimes\mathbf 1_{\{0,u\}}$ of the $157$ above (Proved, no invariance hypothesis).**
- Both slices carry $W_5$ (rank 3), so every term meets both, with the slice-1 support a translate $A_k+d_k$ of the slice-0 support.
- Trace dimensions agree across slices, so the family type is the same on both slices, or one of (L at $s$) $\leftrightarrow$ ($h_T$-type), which have the same dimensions.
- For each family, the translated supports must again be supports of a decomposition of the *same* $\mathbf 1_S$. Planes $\mathrm{aff}(T)$ are parallel only if equal; lines inside $S$ with a given direction are unique; the 3-flats $\mathrm{aff}(S\setminus s)$ are pairwise non-parallel; $\omega$ is unique. So every $d_k\in\vec A_k$: all supports are $u$-invariant. The L$\leftrightarrow h$ mixing fails because a line $\{q,h_T\}$ would have to translate to a line $\{s,q\}\subseteq S$.
- Twists are trivial:
  - point coefficients are fixed ($c=1$ or $\pm1$ determined);
  - $g_3$ decompositions are rigid (`03` Cor. 2.5);
  - $\mathcal F_1,\mathcal F_2$ by `14` Lemma 4.1;
  - affine twists fixing three affinely independent points of a plane are trivial;
  - sieve pairs need $(-1)^{\text{affine}}\equiv1$ on $S$.

## 32. The co-kill test at rank 5: the moduli argument does not apply

The rigid families now known are $D^5_2$ (1), $D^6_2$ (1), $W_5$ (157), $K_{2,5}$ (157 lifts) and $W_6$ with traces of dimension $\ge2$ (nested). Their moduli multisets are $\{\tfrac12,\tfrac12\}$, $\{1,\tfrac12,\tfrac12\}$, **and $\{1,1,1\}$** (P, L and $h$ types, and the $W_6$ pairing).

At rank 5 point and line terms are allowed (Part 8, §26). So a co-killed pair can leave a remainder of modulus type $\{1,1,1\}$, and the multiset equations of Lemma 8 become satisfiable. With two admissible types, the equations say only that every triple complementary to a co-kill edge has moduli $\{1,1,1\}$ or $\{1,\tfrac12,\tfrac12\}$. For example five terms with moduli $(1,1,1,\tfrac12,\tfrac12)$ satisfy this for every pair $\{j,j'\}$ except pairs of two unit terms. **So Lemma 8 does not decide rank 5, and I cannot close $\chi(D^7_2)\ge6$ this way** (Proved, as a statement about the method).

What the classifications still give (Proved): in a rank-5 decomposition, every tight restriction of the table in §26 leaves a remainder that is *one of an explicit finite list* (up to the known twists). That is a finite (large) gluing problem, which I have not carried out.

**General-$n$ statements (Proved), for the asymptotic routes.**
- (G1) For every $n$ and every restriction $R$, if a decomposition of $D^n_2$ has exactly $\chi(D^n_2\vert_R)$ terms meeting $R$, then those terms restrict to a *minimal* decomposition of $D^n_2\vert_R$. Every other restriction carries no information (Part 8, §26). This is the precise sense in which only tight restrictions matter.
- (G2) Minimal decompositions of $D^n_2$ are unique for $n=5$ and $n=6$ (the sieve, resp. sieve $-\delta_{1^6}$). They are not unique for $n=4$: $K_4=C_4+$line, three ways, besides the sieve.
- (G3) All minimal decompositions of $W_5$ and $K_{2,5}$ have moduli in $\{1,\tfrac12\}$ and are Pauli-rigid (trivial twists).

## Summary 9

- **Theorem 7 (Proved by hand):** $D^6_2$ has exactly one rank-3 decomposition, $\tfrac12\mathbf 1-\tfrac12(-1)^{e_2}\mathbf 1-\delta_{1^6}$. This removes round 4-D's computer dependence at $n=6$ and makes Proposition 9 unconditional (up to its compressed sub-case). The proof is a case split on whether some term lies in a coordinate hyperplane $\{x_v=1\}$. Case A pins everything via the unique $D^5_2$ pair and a level-set count on the $W_5$ layer. Case B dies by edge counting after `14`'s $W_5$ classification, and by parity for full terms.
- **Theorem 8 (Proved):** complete list of rank-3 decompositions of $W_5$: $157$ in five families ($\mathcal F_1,\mathcal F_2$; $W_4$+point; $h$-type; sieve-type). **Corollary 8.1:** every rank-3 decomposition of $K_{2,5}$ is a trivial lift, with no invariance hypothesis needed (translation forces invariance).
- **Co-kill test:** the moduli argument does **not** extend to rank 5. The rigid families have two modulus types, $\{1,\tfrac12,\tfrac12\}$ and $\{1,1,1\}$, and point terms are allowed at rank 5, so Lemma 8's equations are satisfiable (e.g. moduli $(1,1,1,\tfrac12,\tfrac12)$). **$\chi(D^7_2)\ge6$ is not decided.** What remains is a finite gluing problem over tight restrictions, now with complete lists for $W_5$, $K_{2,5}$, $D^5_2$ and $D^6_2$, and for $W_6$ in dimension $\ge2$.
- **General-$n$:** (G1) only tight restrictions carry information and they force minimal sub-decompositions; (G2) uniqueness of minimal decompositions for $D^5_2$, $D^6_2$ but not $D^4_2$; (G3) $W_5$/$K_{2,5}$ minimal decompositions are rigid with moduli in $\{1,\tfrac12\}$.


