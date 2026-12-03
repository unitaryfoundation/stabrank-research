# auto-S42235-two-step-agreement

## Card

[[S42235]] (Conjecture LIN$_D$: the T-weighted linearity test on Z-free Pauli strings $D=\{I,X,Y\}^n$ is stable with a constant independent of $n$). Priority normal, live; the only recorded attempt is on [[S42236]] (one reduction away). That attempt glued per-label BLR characters along hypercube edges and lost a factor $n$ (Poincare). [[S42236]] (STAB) follows from LIN$_D$ through the refereed reduction [[S42237]]. Agent D, run 20, 2026-12-02. Reserved ids: S43940-S43979 (PR 125 holds S43900-S43939, PR 124 holds S43860-S43899).

## Method

1. Run BLR on each label cube: for each label vector $\ell\in\{X,Y\}^n$, decode a linear function $u(\ell)\in\mathbb F_2^n$.
2. Prove an agreement test: two label vectors that agree on each coordinate with probability $3/4$ have decodings that agree on the shared coordinates, except with probability $O(\epsilon)$. The tool is a random dense subset of the agreement set together with a parity-detection bound.
3. A two-step chain connects *independent* label vectors through such pairs, with no isoperimetric loss.
4. Decode a global character from one reference label vector and its complement, whose agreement sets partition $[n]$.

## Log

- 2026-12-02 claim opened.
- 2026-12-03 Lemma A and Theorem B written. The build refuses `proved` on a conjecture card, so the results are carded as the theorems S43941 (LIN$_D$, $K=25$) and S43942 (STAB, $K=152$), with the lemma S43940. The conjectures [[S42235]] and [[S42236]] stay `stated` until a referee confirms; they are then closed as `deprecated`, with `superseded_by` pointing at the theorems, as was done for S41810.

## Novelty

Searched on 2026-12-03 (web search):
- direct sum and direct product testing with constant soundness;
- biased BLR and linearity testing;
- Pauli distribution, Bell sampling and stabilizer testing.

Nearest literature:
- **Direct sum testing.** A character of [[S42235]] is exactly a direct sum $P\mapsto\sum_jc_j(P_j)$ over $\mathbb F_2$ with $c_j(I)=0$. Dinur and Golubev ("Direct sum testing: the general case", arXiv:1904.12747, APPROX/RANDOM 2019) prove constant soundness for the 4-query "square in a cube" test on $[d]^n$ under the uniform measure. Bogdanov and Prakriya (ECCC TR20-164) improve the soundness to optimal up to constants. Both prove it, as here, by BLR on subcubes followed by an agreement or direct product step.
- **The test here** has 3 queries, the letterwise constraint $PQR=I$ with $I$ forced on one letter of each $X$ or $Y$ pair, and the biased measure $(\frac12,\frac14,\frac14)$. We did not find it in those papers, and did not check whether their general theorems cover it after a change of test.
- **Pauli side.** Bu, Gu and Jaffe (arXiv:2306.09292) treat stabilizer testing as a quantum BLR test. Hinsche et al. (arXiv:2405.06544) treat Pauli sampling. Neither states a uniform bound of the form [[S42236]] for $T^{\otimes n}$.

Verdict: the technique is standard (BLR on subcubes plus agreement). The two-step chain and the complement trick are a short self-contained substitute for the direct product test. The constant-$K$ statements S43941 and S43942 for this weighted test and for $T^{\otimes n}$ were not found in the literature.

# 01-agreement

## Notation

Label vectors are $\ell\in\Lambda:=\{X,Y\}^n$. For $x\in\mathbb F_2^n$ let $P(\ell,x)\in D$ be the string with letter $\ell_i$ where $x_i=1$ and $I$ where $x_i=0$. For $\ell,\ell'\in\Lambda$ let $\mathrm{Agr}(\ell,\ell')=\{i:\ell_i=\ell'_i\}$. For $u,v\in\mathbb F_2^n$ and $A\subseteq[n]$, $u=_Av$ means $u_i=v_i$ for all $i\in A$.

A pair $(\ell,\ell')$ is *$\frac34$-coupled* if $\ell$ is uniform and, independently for each $i$, $\ell'_i=\ell_i$ with probability $\frac34$ and $\ell'_i$ is the other label otherwise. The law is symmetric in $(\ell,\ell')$, and $\ell'$ is uniform.

## Lemma A (two-step agreement)

Let $u:\Lambda\to\mathbb F_2^n$ be any map and
$$\eta=\Pr_{(\ell,\ell')\ \frac34\text{-coupled}}\big[u(\ell)\ne_{\mathrm{Agr}(\ell,\ell')}u(\ell')\big].$$
Then there are $c_1,\dots,c_n:\{X,Y\}\to\mathbb F_2$ with $\Pr_\ell[u(\ell)\ne(c_i(\ell_i))_i]\le4\eta$, $\ell$ uniform.

*Proof.*

*Independent pairs.* Let $\ell,\ell^*$ be independent and uniform. Build $\ell^1$ coordinate by coordinate, independently:
- $\ell^1_i=\ell_i$ if $\ell_i=\ell^*_i$;
- otherwise $\ell^1_i$ is $\ell_i$ or $\ell^*_i$, with probability $\frac12$ each.

Then $\ell^1_i=\ell_i$ with probability $\frac12+\frac12\cdot\frac12=\frac34$, independently over $i$ and independently of $\ell$, so $(\ell,\ell^1)$ is $\frac34$-coupled. The construction is symmetric in $\ell\leftrightarrow\ell^*$, so $(\ell^*,\ell^1)$ is $\frac34$-coupled as well. Since $\ell^1$ equals both on $\mathrm{Agr}(\ell,\ell^*)$,
$$\mathrm{Agr}(\ell,\ell^*)\subseteq\mathrm{Agr}(\ell,\ell^1)\cap\mathrm{Agr}(\ell^1,\ell^*).$$
If $u(\ell)=_{\mathrm{Agr}(\ell,\ell^1)}u(\ell^1)$ and $u(\ell^1)=_{\mathrm{Agr}(\ell^1,\ell^*)}u(\ell^*)$, then $u(\ell)=_{\mathrm{Agr}(\ell,\ell^*)}u(\ell^*)$. By the union bound,
$$\Pr_{\ell,\ell^*\text{ indep.}}\big[u(\ell)\ne_{\mathrm{Agr}(\ell,\ell^*)}u(\ell^*)\big]\le2\eta.$$

*A reference and its complement.* For $m\in\Lambda$ let $\beta(m)=\Pr_\ell[u(\ell)\ne_{\mathrm{Agr}(\ell,m)}u(m)]$, so $\mathbb E_m\beta(m)\le2\eta$. Let $\bar m$ be $m$ with $X$ and $Y$ exchanged in every coordinate. It is uniform when $m$ is, so $\mathbb E_m[\beta(m)+\beta(\bar m)]\le4\eta$. Fix $m$ with $\beta(m)+\beta(\bar m)\le4\eta$, and set
$$c_i(m_i)=u(m)_i,\qquad c_i(\bar m_i)=u(\bar m)_i.$$
This defines $c_i$ on both labels, since $m_i\ne\bar m_i$. For every $\ell$, $\mathrm{Agr}(\ell,m)$ and $\mathrm{Agr}(\ell,\bar m)$ partition $[n]$. So if $u(\ell)=_{\mathrm{Agr}(\ell,m)}u(m)$ and $u(\ell)=_{\mathrm{Agr}(\ell,\bar m)}u(\bar m)$, then $u(\ell)_i=c_i(\ell_i)$ for every $i$. Hence $\Pr_\ell[u(\ell)\ne(c_i(\ell_i))_i]\le\beta(m)+\beta(\bar m)\le4\eta$. $\square$

The chain $\ell\to\ell^1\to\ell^*$ is what removes the factor $n$.

# 02-lin-d

## Theorem B (LIN$_D$ with $K=25$)

In the notation of [[S42235]], every $s:D\to\{\pm1\}$ has a character $\chi$ with $\Pr_{P\sim p_D}[s(P)\ne\chi(P)]\le25\,\epsilon(s)$.

*Proof.*

*Step 0: the test as an average of cube tests.* Draw $\ell\in\Lambda$ and $x,y\in\mathbb F_2^n$ uniformly and independently, and put $(P,Q,R)=(P(\ell,x),P(\ell,y),P(\ell,x+y))$. Per coordinate, with $a=\ell_i$:
- $(x_i,y_i)=(0,0),(0,1),(1,0),(1,1)$ give $(I,I,I),(I,a,a),(a,I,a),(a,a,I)$, each with probability $\frac14$;
- so $(I,I,I)$ has probability $\frac14$ and each of the six others $\frac18$.

Coordinates are independent, so $(P,Q,R)\sim\mu$. Likewise $P(\ell,x)\sim p_D$ when $\ell$ and $x$ are uniform and independent.

*Step 1: BLR on each cube.* Put $f_\ell(x)=s(P(\ell,x))$ and $\epsilon_\ell=\Pr_{x,y}[f_\ell(x)f_\ell(y)f_\ell(x+y)=-1]$, so $\epsilon(s)=\mathbb E_\ell\epsilon_\ell$. By the Blum-Luby-Rubinfeld theorem ($\sum_v\hat f_\ell(v)^3=1-2\epsilon_\ell$, so $\max_v\hat f_\ell(v)\ge1-2\epsilon_\ell$), there is $u(\ell)\in\mathbb F_2^n$ with
$$\delta_\ell:=\Pr_x[f_\ell(x)\ne(-1)^{u(\ell)\cdot x}]\le\epsilon_\ell.$$
So $\mathbb E_\ell\delta_\ell\le\epsilon:=\epsilon(s)$. Fix such a map $u$.

*Step 2: the decodings pass the agreement test.* Draw $\ell,x$ uniformly and let $\ell'$ equal $\ell$ on $S=\mathrm{supp}\,x$ and be fresh uniform off $S$. Then:
- $\ell'$ is uniform and independent of $x$, so $\mathbb E\,\delta_{\ell'}\le\epsilon$ along this coupling;
- $P(\ell',x)=P(\ell,x)$, so $f_{\ell'}(x)=f_\ell(x)$;
- hence $\Pr[(u(\ell)+u(\ell'))\cdot x=1]\le\mathbb E\delta_\ell+\mathbb E\delta_{\ell'}\le2\epsilon$.

Per coordinate, independently:
- $i\in S$ and $\ell'_i=\ell_i$ with probability $\frac12$;
- $i\notin S$ and $\ell'_i=\ell_i$ with probability $\frac14$;
- $i\notin S$ and $\ell'_i\ne\ell_i$ with probability $\frac14$.

So $(\ell,\ell')$ is $\frac34$-coupled. Given $(\ell,\ell')$, $S$ is a random subset of $\mathrm{Agr}(\ell,\ell')$ containing each element independently with probability $\frac23$. Let $w$ be $u(\ell)+u(\ell')$ restricted to $\mathrm{Agr}(\ell,\ell')$. Since $S\subseteq\mathrm{Agr}$, $(u(\ell)+u(\ell'))\cdot x=w\cdot1_S$. If $w$ has weight $k\ge1$, then
$$\Pr_S[w\cdot1_S=1\mid\ell,\ell']=\tfrac12\big(1-(1-\tfrac43)^k\big)=\tfrac12\big(1-(-\tfrac13)^k\big)\ge\tfrac13.$$
Hence $\eta:=\Pr[u(\ell)\ne_{\mathrm{Agr}(\ell,\ell')}u(\ell')]\le3\cdot2\epsilon=6\epsilon$.

*Step 3: a global character.* Lemma A gives $c_i:\{X,Y\}\to\mathbb F_2$ with $\Pr_\ell[u(\ell)\ne(c_i(\ell_i))_i]\le4\eta\le24\epsilon$. Let $\chi$ be the character with $\chi_i(I)=1$ and $\chi_i(a)=(-1)^{c_i(a)}$. Then $\chi(P(\ell,x))=(-1)^{c(\ell)\cdot x}$ with $c(\ell)=(c_i(\ell_i))_i$, and
$$\Pr_{P\sim p_D}[s(P)\ne\chi(P)]=\Pr_{\ell,x}[f_\ell(x)\ne(-1)^{c(\ell)\cdot x}]\le\mathbb E_\ell\delta_\ell+\Pr_\ell[u(\ell)\ne c(\ell)]\le\epsilon+24\epsilon.$$
$\square$

## Corollary C (STAB with $K=152$)

By the refereed reduction [[S42237]] with $K_{\rm LIN}=25$: for every $n$ and every unit vector $f$ on $n$ qubits, some Pauli string $Q$ has
$$|\langle f|QT^{\otimes n}\rangle|^2\ge1-152\,t,$$
where $t$ is the total variation distance between $\Xi_f$ and $\Xi_{T^{\otimes n}}$ ([[S42234]]). This is [[S42236]] with $K=2+6\cdot25=152$. It improves the $1-2nt$ of [[S42234]] once $n>76$.

The constants are not optimised. The census in [[S42235]] (ratio at most $1.19$ for $n\le4$) suggests that the true constant is small. A single $\frac34$-coupled step already reaches independent label vectors in two moves, so no path along hypercube edges, and no isoperimetric inequality, is needed.
