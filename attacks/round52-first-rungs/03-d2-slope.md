# Line 03: R2 directly on $D^n_2$, using the whole layer

Status: DONE (no unconditional $f(n)\to\infty$). Proved: $\chi(D^n_2)\ge\lfloor n/2\rfloor+1$ for $n\ge7$ (Theorem A); an averaging lemma and the admissible maps of $\delta_{n,2}$ (B, C); the profile of any decomposition with $\frac n2+K$ terms, in particular at most $2^t(K+2)$ terms of span dimension $\le t$ (Theorem D); three reductions to R2 / to $f\to\infty$: from a stability statement for the $W$ state (Theorem H, the main one), from a "good triple" form of [[S0368]] (Theorem F), and from superadditivity (Theorem G). Ids used: S32860–S32863, S32865–S32875 (cards in `cards-03/`; S32864 unused).

Notation. $\delta=\delta_{n,2}=\mathbf 1_{\{|x|=2\}}$, $\Lambda_2=\{|x|=2\}$. A decomposition of $\psi$ is a finite set $T$ of stabilizer states with $\psi\in\operatorname{span}T$. For a stabilizer state $s=\mathbf 1_{A_s}i^{q_s}$: $A_s=p_s+V_s$ its support, $d_s=\dim A_s$, $U_s=\langle A_s\rangle$ the linear span ($\dim U_s\le d_s+1$), $T_\beta(s)=\{i:x_i\equiv\beta\text{ on }A_s\}$. $\gamma(a,b)=\chi(W_a\otimes W_b)$ ([[S0301]]).

## 0 Inputs read

- Brief `00-brief.md`; cards [[S0004]], [[S0030]], [[S0031]], [[S0311]] (and its proof route: restriction to $W_{n-k+1}$), [[S0314]], [[S0316]], [[S0317]], [[S0320]], [[S0345]], [[S0349]] (refuted, superseded by S4201), [[S0366]], [[S0371]], [[S0373]], [[S1125]], [[S4100]] (edge count of a flat).
- `writeup/wstate/main.tex`: Sections 2–3 (P1–P3, Lemmas reduce, sep, xsparse, Prop cert) and the statement of Theorem approxlin.
- `attacks/dicke-program/proofs/separability_3b/REPORT.md` Sections 2–3 (Props 1, 2, 4, Thm 5, missing lemma).
- INDEX searched for: slope / $n/2+$ bounds on $D^n_2$ (none past S0311 + O(1)), direct sums and superadditivity (only S0543, S3602, S4484, unrelated), R2 cards (none).

## 1 Claims

### 1.1 Theorem A (PROVED). $\chi(D^n_2)\ge\lfloor n/2\rfloor+1$ for every $n\ge7$.

This is $\lceil(n-1)/2\rceil+1$, one more than [[S0311]] for every $n\ge7$ (and $\chi(D^{10}_2)\ge6$ is new as a number).

Proof. $n=7$: $\chi(D^7_2)\ge5$ ([[S0371]]). $n\ge8$: by [[S0320]], $\chi(D^n_2)\ge\gamma(3,n-3)$. By [[S0366]], $\gamma(3,b)\ge\gamma(3,b-2)+1$ for $b\ge3$, and $\gamma(3,5)=\gamma(3,6)=5$ ([[S0323]]). Induction from $b=5$ (odd $b$) and $b=6$ (even $b$) gives $\gamma(3,b)\ge\lfloor(b+5)/2\rfloor$ for all $b\ge5$. With $b=n-3\ge5$: $\chi(D^n_2)\ge\lfloor(n+2)/2\rfloor=\lfloor n/2\rfloor+1$. $\square$

Remark (PROVED, same proof). The row step holds for every $a$: $\gamma(a,b)\ge\gamma(a,b-2)+1$ for $a\ge1$, $b\ge2$ ([[S0364]] gives a killed term under a projection with $|u_R|\ge2$, [[S0363]] with the roles of $L,R$ exchanged caps its drop by $|T|-\gamma(a,b-2)$). So any cell with $\gamma(a,b_0)\ge\frac{a+b_0}2+t$ gives $\chi(D^n_2)\ge\frac n2+t$ for all $n\ge a+b_0$ with $n\equiv a+b_0\pmod 2$. The known cells give $t\le1$ ($\gamma(3,5)=5$). This mechanism only transports a finite gain; it never produces $f(n)\to\infty$.

### 1.2 Lemma B (PROVED): averaging over stabilizer maps

Call a linear map $\Phi$ a stabilizer map if it is a composition of Pauli projections $\Pi_{\epsilon P}$, coordinate restrictions, Clifford unitaries and removals of a tensor factor $|\beta\rangle$; by (P1)–(P2) of `writeup/wstate/main.tex` it sends stabilizer states to stabilizer states or $0$. For a finite set $T$ let $\operatorname{drop}_T(\Phi)=|T|-\dim\operatorname{span}\Phi T\ \ge\ |\{s\in T:\Phi s=0\}|$.

Lemma B. Let $T$ be a decomposition of $\psi$ and $\mu$ a probability measure on a finite set of stabilizer maps with $\chi(\Phi\psi)\ge\rho$ for every $\Phi$ in its support. Then
$$|T|\ \ge\ \rho+\mathbb E_\mu\operatorname{drop}_T(\Phi)\ \ge\ \rho+\sum_{s\in T}\mu\{\Phi:\Phi s=0\}.$$

Proof. $\Phi\psi\in\operatorname{span}\Phi T$, and a basis of $\operatorname{span}\Phi T$ can be chosen inside $\Phi T\setminus\{0\}$, a set of stabilizer states; so $\rho\le\chi(\Phi\psi)\le\dim\operatorname{span}\Phi T=|T|-\operatorname{drop}_T(\Phi)$. Average over $\mu$; the second inequality is linearity of expectation. $\square$

So a slope above $\frac12$ follows as soon as some admissible family ($\rho\ge\frac n2-C$) kills every term of every short decomposition with probability $\ge\beta>0$: then $|T|\ge(\frac n2-C)/(1-\beta)$. Section 1.4 shows which terms the natural families kill, Section 2 why the remaining terms escape every family.

### 1.3 Lemma C (PROVED): the admissible maps of $\delta_{n,2}$

Let $n\ge5$. Each map below is a stabilizer map; the right column is the rank floor $\rho$ of the image and the condition for a stabilizer state $s$ to be killed.

| map | image of $\delta$ | $\rho$ | kills $s$ iff (or if) |
|---|---|---|---|
| (a) restrict $x_i=1$ | $\mathbf 1_{E_{n-1}}$ | $\lceil\frac{n-1}2\rceil$ | $i\in T_0(s)$ |
| (b) restrict $x_i=0$ | $\delta_{n-1,2}$ | $\chi(D^{n-1}_2)\ge\lceil\frac{n-2}2\rceil$ | $i\in T_1(s)$ |
| (c) $\Pi_{-Z^C}$, $\emptyset\ne C\subsetneq[n]$ | cut edges $\cong W_{\lvert C\rvert}\otimes W_{n-\lvert C\rvert}$ | $\lceil\frac n2\rceil-1$ | $\mathbf 1_C\in U_s^\perp$ |
| (d) $\Pi^\epsilon_q=\frac12(1+\epsilon\sigma_q)$, $q=(a,b)$, $a\ne0$, then restrictions | see proof | $\lceil\frac{n-4}2\rceil$ | if $q\in L_s$ and $\sigma_qs=-\epsilon s$ |

Proof. (a), (b): $\delta|_{x_i=1}=\mathbf 1_{E_{n-1}}$, $\delta|_{x_i=0}=\delta_{n-1,2}$; ranks by [[S0030]] and [[S0311]]; a restriction kills $s$ iff $A_s$ misses the hyperplane. (c) $Z^C$ acts by $(-1)^{\mathbf 1_C\cdot x}$, so $\Pi_{-Z^C}\delta$ keeps the edges $e_p+e_q$ with $p\in C$, $q\notin C$, which is $W_C\otimes W_{\bar C}$ up to reordering; $\gamma(c,n-c)\ge\lceil c/2\rceil+\lceil(n-c)/2\rceil-1\ge\lceil n/2\rceil-1$ ([[S0317]]); and $\Pi_{-Z^C}s=0$ iff $(-1)^{\mathbf 1_C\cdot x}=1$ on $A_s$ iff $\mathbf 1_C\perp U_s$. (d) Use $(\sigma_q\psi)(x)=i^{a\cdot b}(-1)^{b\cdot(x+a)}\psi(x+a)$.
- $|a|=1$, $a=e_p$: on $x_p=0$, $\delta$ gives $\delta_{n-1,2}$ (even weights) and $\sigma_q\delta$ gives $\theta(-1)^{b'\cdot y}\mathbf 1_{E_{n-1}}(y)$ (odd weights), $\theta^4=1$. Projecting on odd weight leaves a nowhere-zero weighted $W_{n-1}$: $\rho\ge\lceil\frac{n-1}2\rceil$ ([[S0317]], $k=1$).
- $2\le|a|\le n-1$: pick $p\ne p'$ in $\operatorname{supp}a$ and restrict $x_p=x_{p'}=0$. A point $x$ there has $\delta(x+a)\ne0$ only if $x+a=e_p+e_{p'}$, i.e. $x=a'':=a+e_p+e_{p'}$. So the image is $\frac12(\delta_{n-2,2}+\epsilon\theta\delta_{a''})$. As $|a''|\le n-3$ there is $l\notin\operatorname{supp}a''\cup\{p,p'\}$; restricting $x_l=1$ leaves $\frac12\mathbf 1_{E_{n-3}}$: $\rho\ge\lceil\frac{n-3}2\rceil$.
- $|a|=n$: restrict three coordinates to $0$; $x+a$ then has three ones, so $\sigma_q\delta$ vanishes there and the image is $\frac12\delta_{n-3,2}$: $\rho\ge\lceil\frac{n-4}2\rceil$ ([[S0311]]).
In all cases the composite kills $s$ whenever $\Pi^\epsilon_qs=0$. $\square$

Remark (PROVED, junk robustness). The same cut argument gives, for any $\phi=\delta_{m,2}+\eta$ with $\eta$ supported on a set $J$ of points (edges allowed): $\chi(\phi)\ge\gamma(|C|,m-|C|)$ for every $\emptyset\ne C\subsetneq[m]$ with $\mathbf 1_C\perp J$, since such cuts kill $J$ and do not cut an edge of $J$. If $|J|\le m-2$, such $C$ exists ($\dim J^\perp\ge2$), so $\chi(\phi)\ge\lceil m/2\rceil-1$. A peel step of [[S0031]] on such a $\phi$ (kill one term by $\Pi^\epsilon_q$, $|a|\ge2$, restrict two coordinates of $\operatorname{supp}a$ to $0$) maps $J$ to a set of size $\le|J|+1$ (each $y\in J$ survives as $y$ or as $y+a$ or dies, and $\sigma_q\delta$ adds the single point $a''$). So after $t\le(n-2)/3$ drop-one steps the current vector still has rank $\ge\lceil\frac{n-2t}2\rceil-1$: drop-one peeling certifies exactly the split bound and nothing more. A gain over $\frac n2$ needs steps (or averaged maps, Lemma B) with drop at least $2$.

### 1.4 Theorem D (PROVED): profile of a decomposition of $\delta_{n,2}$

Let $n\ge6$ and $T$ any decomposition of $\delta_{n,2}$ (optimal or not), $r=|T|$.

(D1) For every $i$: at most $r-\lceil\frac{n-1}2\rceil$ terms have $i\in T_0(s)$ and at most $r-\lceil\frac{n-2}2\rceil$ have $i\in T_1(s)$. Hence $\sum_{s\in T}\big(|T_0(s)|+|T_1(s)|\big)\le n\,(2r-n+1)$.

(D2) $\displaystyle\sum_{s\in T}2^{-\dim U_s}\ \le\ r-\lceil\tfrac n2\rceil+1+r\,2^{2-n}$. Consequently, for every $t\ge0$, at most $2^t\big(r-\lceil\frac n2\rceil+1+r2^{2-n}\big)$ terms have $\dim U_s\le t$, hence at most that many have $d_s\le t-1$.

(D3) Every $q=(a,b)$ with $a\ne0$ and sign $\epsilon$ has $\operatorname{drop}_T(\Pi^\epsilon_q)\le r-\lceil\frac{n-4}2\rceil$; in particular it kills at most that many terms.

(D4) (covering) $\sum_{s\in T}D_2(d_s)\ge\binom n2$, $D_2(d)=1+d+\binom d2$. Hence some term has $D_2(d_s)\ge\binom n2/r$, i.e. $d_s\ge\sqrt{(n-1)n/r}-2$.

Proof. (D1), (D3): Lemma B with $\mu$ a point mass on the maps (a), (b), (d) of Lemma C; sum (D1) over $i$, using $\lceil\frac{n-1}2\rceil+\lceil\frac{n-2}2\rceil=n-1$. (D2): Lemma B with $\mu$ uniform on the $2^n-2$ maps (c). The set of $C$ with $\mathbf 1_C\in U_s^\perp$ has $2^{n-\dim U_s}$ elements, of which at most $2$ are $\emptyset,[n]$, so $s$ is killed with probability $\ge(2^{n-u}-2)/(2^n-2)\ge2^{-u}-2^{2-n}$ ($u=\dim U_s$; the last step is $2^{1-u}+2\ge2^{3-n}$). So $r\ge\lceil\frac n2\rceil-1+\sum_s(2^{-\dim U_s}-2^{2-n})$. The count follows from $2^{-\dim U_s}\ge2^{-t}$ on the terms with $\dim U_s\le t$. (D4): every $x\in\Lambda_2$ has $1=\delta(x)=\sum_sc_ss(x)$, so $x\in A_s$ for some $s$; and $|A_s\cap\Lambda_2|\le D_2(d_s)$ ([[S4100]]). $\square$

Reading for a decomposition with $r\le\frac n2+K$ terms ($n$ large, so $r2^{2-n}\le1$):
- every coordinate is constant on at most $2K+1$ terms, and on average a term is balanced on all but $\le4K+2+o(1)$ coordinates (D1);
- at most $2^t(K+2)$ terms have span dimension $\le t$, so all but $o(n)$ terms have dimension $\ge\log_2n-\omega(1)$ (D2);
- some terms have dimension $\ge\sqrt{2n}-3$ (D4);
- no non-$Z$ Pauli projection drops more than $K+2$ (D3); and for every $3$-set $C$, Props 1 and 4 of the REPORT applied to the projected decomposition $T_C$ of Section 1.6 give: at most $24(K+2)$ terms have a $C$-local $X$-symmetry after $\Pi_{-Z_C}\Pi_{-Z_{\bar C}}$.
So a decomposition with $\frac n2+O(1)$ terms consists, up to $o(n)$ terms, of spread terms of dimension $\ge\log_2n-\omega(1)$ with almost no local $X$-symmetries. On such a term the uniform measures on the families (c) and (d) of Lemma C have kill probability $\le2^{-\dim U_s}=n^{-1+o(1)}$ and $\le2^{-n+1}$, and (a), (b) kill it only on its $O(K)$ constant coordinates. This is why Lemma B with these families stops at $\frac n2+O(1)$; Theorem H below supplies the missing input from the $W$ side.

### 1.5 Theorem H (PROVED reduction): $W$-stability implies $f(n)\to\infty$, and its linear form implies R2

The tension the brief points at, made precise: a slice $x_i=1$ wants low-dimensional terms (the cheap decompositions of $W_m$ are pairings and $W_4$-blocks), while the cuts of $\delta_{n,2}$ are so cheap that low-dimensional terms are rare (D2). One slice suffices.

Hypothesis $\mathrm{LW}(\kappa,\beta,w)$ at $m$ (here $\kappa\ge0$, $\beta>0$, $w\in\mathbb N$): every set $S$ of stabilizer states on $m$ qubits with $\mathbf 1_{E_m}\in\operatorname{span}S$ and $|S|\le\frac m2+\kappa$ contains at least $\beta m$ states of support dimension $\le w$.

Theorem H. Let $n\ge8$. If $\mathrm{LW}(\kappa,\beta,w)$ holds at $m=n-1$, then
$$\chi(D^n_2)\ \ge\ \min\Big\{\tfrac{n-1}2+\kappa,\ \ \tfrac n2-2+\beta\,2^{-w-2}(n-1)\Big\}.$$
Consequently:
1. (OPEN S32865 $\Rightarrow$ OPEN S32866) if for every integer $K\ge0$ there are $\beta_K>0$, $w_K$, $m_K$ with $\mathrm{LW}(K,\beta_K,w_K)$ at all $m\ge m_K$, then $\chi(D^n_2)-\frac n2\to\infty$;
2. (OPEN S32869 $\Rightarrow$ OPEN S32867) if there are $\epsilon,\beta>0$, $w$, $m_0$ with $\mathrm{LW}(\epsilon m,\beta,w)$ at all $m\ge m_0$, then $\liminf_n\chi(D^n_2)/n\ge\frac12+\min(\epsilon,\beta2^{-w-2})>\frac12$.
The same holds with $w=w(m)$ growing, as long as $\beta m\,2^{-w(m)}\to\infty$ (for 1) or $\beta 2^{-w(m)}$ stays bounded below (for 2).

Proof. Let $T$ be an optimal decomposition of $\delta=\delta_{n,2}$, $r=|T|$, and suppose $r\le\frac{n-1}2+\kappa$ (else the first term of the min holds). Let $T^{(1)}=\{s|_{x_1=1}:s\in T\}\setminus\{0\}$, a set of stabilizer states on $m=n-1$ qubits whose span contains $\delta|_{x_1=1}=\mathbf 1_{E_{m}}$, with $|T^{(1)}|\le r\le\frac m2+\kappa$. By $\mathrm{LW}$, at least $\beta m$ elements $u\in T^{(1)}$ have $\dim A_u\le w$. Each is $u=s|_{x_1=1}$ for some $s\in T$, distinct $u$ for distinct $s$, and $A_u$ is $A_s\cap\{x_1=1\}$ with one coordinate deleted, so $d_s\le\dim A_u+1\le w+1$ and $\dim U_s\le w+2$. By (D2) with $t=w+2$,
$$\beta(n-1)\ \le\ 2^{w+2}\big(r-\lceil\tfrac n2\rceil+1+r2^{2-n}\big).$$
If $r>n$ the claim holds anyway, because $\beta\le1$ makes the second term of the min smaller than $n$; so assume $r\le n$, whence $r2^{2-n}\le1$ for $n\ge8$, and $r\ge\lceil\frac n2\rceil-2+\beta2^{-w-2}(n-1)$. For 1: given $K$, take $\kappa=K$, $\beta=\beta_K$, $w=w_K$; for $n$ large the second term exceeds $\frac n2+K$, so $\chi(D^n_2)\ge\frac{n-1}2+K$. For 2: $\kappa=\epsilon(n-1)$. $\square$

Notes. (i) The proof uses one slice and the cut family; the "whole layer" enters through (D2), i.e. through the fact that every cut of $\delta_{n,2}$ costs at most one term ([[S0317]]). (ii) $\mathrm{LW}$ is a statement about the $W$ state alone, where the exact rank, the peel and the dual certificates are available ([[S0030]], [[S0031]]); it is a stability form of $\chi(W_m)=\lceil m/2\rceil$. (iii) Calibration: the optimal decompositions of $W_{4k}$ by $W_4$-blocks (two full-support terms on each $O_B$, `main.tex` Example W4) have all terms of dimension $3$, so $w\ge3$ is forced; if $\chi$ restricted to full-support terms on $O_b$ equals $b/2$ for some even $b$, then $w\ge b-1$ is forced. Theorem H allows any fixed $w$. (iv) Contrapositive: if $\chi(D^n_2)\le\frac n2+K$ along a sequence, the slices are decompositions of $W_{n-1}$ with excess $\le K+\frac12$ and, by (D2), at most $2^{t+2}(K+2)$ terms of dimension $\le t$: near-optimal $W$-decompositions made of terms of dimension $\ge\log_2n-\omega(1)$. Excluding those is exactly what $\mathrm{LW}$ asks.

### 1.6 Theorem F (PROVED reduction): the missing lemma of [[S0368]] is needed for one triple only

For a $3$-set $C\subseteq[n]$ let $\Pi_C=\Pi_{-Z^C}\Pi_{-Z^{\bar C}}$. Then $\Pi_C\delta_{n,2}$ is the set of edges with one end in $C$, i.e. $\psi_{3,n-3}$ up to reordering, and every nonzero $\Pi_Cs$ lies in the structured dictionary $\mathcal D(C,\bar C)$ of the REPORT. For $s\in T$ say $E_C(s)$ holds if $\Pi_Cs\ne0$, its $C$-support has at least two points, and all its $C$-local symmetries are of $Z$-type (the class $T_E$ of REPORT Section 3 with $L=C$).

Theorem F. For every decomposition $T$ of $\delta_{n,2}$ and every $3$-set $C$: $49|T|\ge51\lceil\frac{n-3}2\rceil-2\,|\{s\in T:E_C(s)\}|$. Hence:
1. (OPEN S32871 $\Rightarrow$ OPEN S32867) if there are $\varepsilon>0$, $n_0$ such that every decomposition $T$ of $\delta_{n,2}$, $n\ge n_0$, with $|T|\le n$ has a $3$-set $C$ with $|\{s:E_C(s)\}|\le(\frac12-\varepsilon)n$, then $\chi(D^n_2)\ge(\frac12+\frac{2\varepsilon}{49})n-2$ for $n\ge n_0$;
2. if instead $\min_C|\{s:E_C(s)\}|\le\lceil\frac{n-3}2\rceil-g(n)$ for all such $T$, then $\chi(D^n_2)\ge\lceil\frac{n-3}2\rceil+\frac{2g(n)}{49}$.

Proof. $T_C=\{\Pi_Cs\}\setminus\{0\}$ is a decomposition of $\psi_{3,n-3}$ over $\mathcal D(3,n-3)$ with $|T_C|\le|T|$, and its class $T_E$ consists of images of terms with $E_C(s)$, so $|T_{C,E}|\le|\{s:E_C(s)\}|$. Apply [[S0367]] to $T_C$. For 1, if $|T|>n$ there is nothing to prove; otherwise $49|T|\ge\frac{51(n-3)}2-(1-2\varepsilon)n=\frac{49}2n+2\varepsilon n-\frac{153}2$. For 2, $49|T|\ge51B-2(B-g)=49B+2g$ with $B=\lceil\frac{n-3}2\rceil$. $\square$

Remarks. (i) Compared with [[S0368]] the hypothesis is weaker in two ways: the split is chosen after seeing the decomposition, and it is a hypothesis about decompositions of $\delta_{n,2}$, whose terms are constrained by all of Theorem D, not about arbitrary decompositions of $\psi_{3,b}$. It follows from the averaged form $\sum_{s\in T}\Pr_C[E_C(s)]\le(\frac12-\varepsilon)n$ over a uniform $3$-set $C$. (ii) $E_C(s)$ fails whenever $C\cap T_B(s)=\emptyset$ (then the $C$-support is one point or $\Pi_Cs=0$), so by (D1) the hypothesis is only about the spread terms. SKETCH: if $V_s$ projects onto $\mathbb F_2^C$ and the quadratic part of $q_s$ is uniformly random, a $C$-local $X$-symmetry $X^uZ^v$ ($u\in\{110,101,011\}$ on $C$, $u\in V_s$) needs the linear form $\beta_s(u,\cdot)$ on $V_s$ ($\beta_s$ the bilinear form of $q_s$) to be the restriction of a form supported on $C$, a subspace of size $\le8$ of $V_s^*$; for a uniform $\beta_s$ this has probability $\le2^{3-d_s}$. So, with (D2), such terms satisfy $E_C(s)$ for all but an $n^{-1+o(1)}$ fraction of $C$. So Theorem F, like Theorem H, isolates the spread high-dimensional terms as the whole difficulty.

### 1.7 Theorem G (PROVED reduction): superadditivity up to a constant

$\mathrm{SA}(C,a_0)$: $\chi(D^{a+b}_2)\ge\chi(D^a_2)+\chi(D^b_2)-C$ for all $a,b\ge a_0$ (convention $\chi(D^1_2)=0$).

Theorem G. $\mathrm{SA}(C,a_0)$ implies $\liminf_n\chi(D^n_2)/n\ge(\chi(D^m_2)-C)/m$ for every $m\ge a_0$. Hence (OPEN S32873 $\Rightarrow$ OPEN S32867) $\mathrm{SA}(1,a_0)$ with $a_0\le7$ gives slope $\ge\frac47$ (from $\chi(D^7_2)\ge5$, [[S0371]]); and for any $C$, $\mathrm{SA}(C,a_0)$ gives the dichotomy: either $\chi(D^m_2)\le\frac m2+C$ for all $m\ge a_0$, or R2 holds.

Proof. With $h=\chi(D^\cdot_2)-C$, $h((k+1)m)\ge h(km)+h(m)$, so $h(km)\ge kh(m)$. For $n=km+\rho$, $0\le\rho<m$, monotonicity ([[S0314]]) gives $\chi(D^n_2)\ge k(\chi(D^m_2)-C)+C$; divide by $n$ and let $k\to\infty$. $\square$

$\mathrm{SA}(1,2)$ holds at every cell with $2\le a\le b$, $a+b\le10$ except $(3,7)$, by [[S0371]], monotonicity and Theorem A (e.g. $(3,3)$: $3\ge2+2-1$, tight; $(2,b)$: monotonicity); $(3,7)$ needs $\chi(D^{10}_2)\ge\chi(D^7_2)+1$, open. No known value violates it.

Direct sums. For $u$ on $a$ qubits, $v$ on $b$ qubits put $u\oplus v=u\otimes|0^b\rangle+|0^a\rangle\otimes v$ and $\sigma(a,b)=\chi(\delta_{a,2}\oplus\delta_{b,2})$. Then (PROVED)
$$\max(\chi(D^a_2),\chi(D^b_2))\ \le\ \sigma(a,b)\ \le\ \chi(D^{a+b}_2)\ \le\ \sigma(a,b)+\gamma(a,b),$$
by restricting $x_B=0$, by $\Pi_{+Z^A}\delta_{a+b,2}=\delta_{a,2}\oplus\delta_{b,2}$, and by the edge split of [[S0320]]. So the direct-sum form $\mathrm{DS}(C,a_0)$: $\sigma(a,b)\ge\chi(D^a_2)+\chi(D^b_2)-C$ implies $\mathrm{SA}(C,a_0)$.

Proposition G' (PROVED). $\sigma(3,3)=2=\chi(D^3_2)$: the direct sum of two copies of $D^3_2$ costs no more than one copy. So $\mathrm{DS}(1,3)$ is false, and any direct-sum route must start at $a_0\ge4$.

Proof. $E_3=\{000,110,101,011\}\cong\mathbb F_2^2$ via $(x_1,x_2)$, and on $E_3$, $[x\ne0]=Q(x)\bmod2$ with $Q=x_1+x_2+x_1x_2$. For $(x,y)\in E_3\times E_3$, $(\delta_{3,2}\oplus\delta_{3,2})(x,y)=1$ iff exactly one of $x,y$ is nonzero, iff $Q(x)+Q(y)\equiv1\pmod 2$. Hence $\delta_{3,2}\oplus\delta_{3,2}=\frac12\mathbf 1_{E_3\times E_3}-\frac12\mathbf 1_{E_3\times E_3}(-1)^{Q(x)+Q(y)}$, two stabilizer states. It is not a stabilizer state (six points), so the rank is $2$; $\chi(D^3_2)=2$ since $\delta_{3,2}=\mathbf 1_{E_3}-\delta_0$ has three points. $\square$

The merge works because $[x\ne0]$ is quadratic on a $2$-dimensional space; on $E_a$, $a\ge4$, it has degree $a-1\ge3$, which is why $\mathrm{DS}(1,4)$ is not excluded by the same trick.

## 2 Obstruction

Smallest open statement that finishes target (1) (via Theorem H.1), card S32865:

> **LW (W-stability), OPEN.** For every integer $K\ge0$ there are $\beta>0$, $w$ and $m_0$ such that, for $m\ge m_0$, every set $S$ of stabilizer states on $m$ qubits with $W_m\in\operatorname{span}S$ and $|S|\le\frac m2+K$ contains at least $\beta m$ states of support dimension at most $w$.

Its linear form (excess $\epsilon m$ instead of $K$, card S32869) finishes target (2). Weaker forms suffice: $w=w(m)$ with $\beta m2^{-w(m)}\to\infty$; and "support dimension" may be replaced by "span dimension". By Theorem D (contrapositive in Note (iv) of 1.5), a counterexample to $f\to\infty$ yields near-optimal decompositions of $W_{n-1}$ in which all but $O(\sqrt n)$ terms have dimension $\ge\frac12\log_2n$; LW says these do not exist.

Why the averaging alone does not close (labels per item):
1. (SKETCH) Per-term slice valuations: a weight $\phi\le2$ with $\sum_j\phi(u_j)\ge m$ on all decompositions of $W_m$ must give positive value to terms covering no point of $W_m$ ($W_3=\mathbf 1_{O_3}-\delta_{111}$) and value $2$ to full-support terms ($W_4$ example of `main.tex`), so it gives no visible per-term deficit for spread terms of $D^n_2$ in their slices; a deficit would have to come from the coefficients.
2. (PROVED) Every admissible family of Lemma C kills a term of span dimension $u$ with probability $\le2^{-u}$ (cuts), $\le2^{1-n}$ (uniform $X$-projections), or only on its constant coordinates (restrictions); (D2) forces $u\ge\log_2n-\omega(1)$ for all but $o(n)$ terms. (SKETCH) Polynomial families of local Paulis (as in REPORT Prop 4) miss terms without local symmetries, which by (D3) and Section 1.4 are almost all terms.
3. (PROVED except the last sentence) Contractions $\langle\tau|_B$ by stabilizer states $\tau$ supported on a distance-$3$ code in a small block $B$ map $\delta_{n,2}$ to $\overline{\tau(0)}\,\delta_{n-|B|,2}$ (admissible, $\rho=\chi(D^{n-|B|}_2)$), but kill a term only if $\tau$ is orthogonal to its whole $B$-marginal span $\operatorname{span}\{s(x_{\bar B},\cdot)\}$; a term whose marginal span contains the parity sector of $\tau$ is never killed. SKETCH: spread high-dimensional terms have this property for almost every small block $B$.
4. (PROVED) Drop-one peeling is matched exactly by the split bound (Remark after Lemma C); a gain needs drops $\ge2$, i.e. two terms sharing a non-$Z$ Pauli with the same sign, or a projected dependency. (SKETCH) Nothing forces this: two Lagrangians of even-support terms generically meet only in $\langle(0,\mathbf 1)\rangle$.
5. (PROVED) Direct sums of Dicke layers can merge completely (Proposition G'), so superadditivity is not a formal consequence of the slice structure.

NORM-BASED note. [[S0345]] gives $r\|a\|_2^2\ge\frac{32}{225}\binom n2$, so a decomposition with $r\approx\frac n2$ terms has $\|a\|_2^2\ge\frac{32(n-1)}{225}\approx0.14\,n$ (heavy cancellation), consistent with (D4). The slice fidelities $F(W_{n-1})=\frac9{4(n-1)}$ only give $\sum_j|a_j|\sqrt{p_{ij}}\ge\frac{2\sqrt2}3(1-o(1))$ per slice ($p_{ij}\in\{0,\frac12,1\}$ the slice mass of $\hat s_j$), which is weaker than the global $\ell_1$ bound. I found no way to turn coefficient norms into a term count without a Gram floor, and Gram floors are refuted (brief, round 21).

## Hand-back

Neither target is reached unconditionally. Results (all in this file; cards in `cards-03/`, ids S32860–S32875, S32864 unused):
- PROVED (S32860) $\chi(D^n_2)\ge\lfloor n/2\rfloor+1$ for $n\ge7$ (from [[S0320]], [[S0366]], [[S0323]], [[S0371]]); one above [[S0311]]; e.g. $\chi(D^{10}_2)\ge6$. Any cell with $\gamma(a,b_0)\ge\frac{a+b_0}2+t$ transports to $\frac n2+t$; never to $f\to\infty$.
- PROVED (S32861) averaging lemma: $|T|\ge\rho+\mathbb E_\mu\operatorname{drop}_T(\Phi)$ for any measure on stabilizer maps with $\chi(\Phi\psi)\ge\rho$.
- PROVED (S32862) admissible maps of $\delta_{n,2}$: restrictions ($\lceil\frac{n-1}2\rceil$, $\chi(D^{n-1}_2)$), every odd cut $\Pi_{-Z^C}$ ($\lceil\frac n2\rceil-1$), every $X$-projection $\Pi^\epsilon_{(a,b)}$, $a\ne0$ ($\lceil\frac{n-4}2\rceil$).
- PROVED (S32863) $\sum_{s\in T}2^{-\dim\langle A_s\rangle}\le r-\lceil\frac n2\rceil+1+r2^{2-n}$ for every decomposition: at most $2^t(K+2)$ terms of span dimension $\le t$ when $r\le\frac n2+K$. With (D1), (D3), (D4) of Theorem D: a decomposition with $\frac n2+O(1)$ terms is, up to $o(n)$ terms, spread, of dimension $\ge\log_2n-\omega(1)$, without local $X$-symmetries.
- PROVED reduction (S32868, S32870), the main result: if near-optimal decompositions of $W_m$ (excess $\le K$, resp. $\le\epsilon m$) always contain $\beta m$ terms of dimension $\le w$ (OPEN S32865, resp. S32869), then $\chi(D^n_2)-\frac n2\to\infty$ (S32866), resp. $\liminf\chi(D^n_2)/n\ge\frac12+\min(\epsilon,\beta2^{-w-2})$ (S32867). Quantitatively $\chi(D^n_2)\ge\min\{\frac{n-1}2+\kappa,\frac n2-2+\beta2^{-w-2}(n-1)\}$. Uses one slice plus the cut averaging: slices want low-dimensional terms, cuts make them rare.
- PROVED reduction (S32872): the missing lemma of [[S0368]] is needed only for one $3$-set $C$ chosen after the decomposition of $\delta_{n,2}$ (OPEN S32871); gives slope $\frac12+\frac{2\varepsilon}{49}$.
- PROVED reduction (S32874): superadditivity $\chi(D^{a+b}_2)\ge\chi(D^a_2)+\chi(D^b_2)-1$ for $a,b\ge7$ (OPEN S32873, consistent with all known values) gives slope $\ge\frac47$; any constant $C$ gives "bounded excess or R2".
- PROVED (S32875) $\chi(\delta_{3,2}\oplus\delta_{3,2})=2$: direct sums of Dicke layers can merge completely, so the direct-sum route to superadditivity must start at block size $\ge4$.
- Obstruction (Section 2): every admissible family kills a term of span dimension $u$ with probability $\le2^{-u}$, and (D2)+(D4) force $u\ge\log_2n-\omega(1)$; per-term slice valuations, local-Pauli pigeonhole, code-state contractions and drop-one peeling all fail on spread high-dimensional terms. LW is the smallest statement found that excludes them, and it is about $W_m$ alone.
- No 2-adic or valuation arguments; the only NORM-BASED remark (Section 2) is negative.
