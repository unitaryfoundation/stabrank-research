# Route E1 (computation): $S(m)$, $\chi(D^m_{m/2})$, and the exponent $c$

Status: in progress (8 Sept 2026). Scripts `scripts/dtop_*.py`, logs `logs/`.

## (i) Target

$S(m)$ = least number of stabilizer states on $m$ qubits whose span contains $\mathrm{Sym}_m=\mathrm{span}(D^m_0,\dots,D^m_m)$; exact for small $m$, bounds otherwise; exact/bounded $\chi(D^m_{m/2})$ for $m=4,6,8,10$; the best explicit $c$ in $\chi(D^n_{n/2})\le2^{cn}$.

Conventions. $V_m:=\mathrm{span}\{\text{symmetric stabilizer states}\}\subseteq\mathrm{Sym}_m$. By F3 a symmetric function $g(\lvert x\rvert)$ lies in $V_m$ iff it is a function of $\lvert x\rvert\bmod4$ corrected at the two endpoints, i.e. $V_m=\{g:\ g(k)=g(k+4)\text{ whenever }1\le k<k+4\le m-1\}$; so $\dim V_m=\min(m+1,6)$ for $m\ge3$ ($\dim V_3=4$, $V_4=5$, $V_5=6$, $V_m=6$ for $m\ge6$). Verified numerically below by enumerating all stabilizer states.

## (ii) Results

### $S(m)$ (spanning sets of $\mathrm{Sym}_m$)

| $m$ | $S(m)$ | $\log_2S(m)/m$ | status / spanning set |
|---|---|---|---|
| 3 | $4$ | $0.667$ | $=m+1$: the four phase states $(\lvert0\rangle+i^a\lvert1\rangle)^{\otimes3}$ |
| 4 | $5$ | $0.580$ | $=m+1$: four phases $+\delta_{1111}$ |
| 5 | $6$ | $0.517$ | $=m+1$: four phases $+\delta_0+\delta_{1^5}$ (brief's $S(5)\le8$ improved; $W_5$ is not needed) |
| 6 | $\in\{8,9\}$ | $0.500$ / $0.528$ | $\le9$: $V_6$ (six states) $+$ three product states $\lvert01\rangle{+}\lvert10\rangle$-type on a pair $\otimes$ symmetric on the rest (structured search); $\ge8$ since $\dim V_6=6<7$; exact decision by the bucket computation (see (iii), pending) |
| 7 | $\le13$ | $\le0.528$ | structured search (2-block products), `logs/span_m7_b2.out`; $\ge S(6)$ |
| 8 | $\le18$ | $\le0.521$ | structured search, `logs/span_m8_b2.out` (brief: $21$) |
| 9 | $\le24$ | $\le0.509$ | structured search (running) |
| 10 | pending | | |

Proved facts behind the exact values: (a) with $r=m+1$ states the span *equals* $\mathrm{Sym}_m$, so every state is symmetric; hence $S(m)=m+1$ iff the symmetric stabilizer states span $\mathrm{Sym}_m$, i.e. iff $\dim V_m=m+1$, which holds exactly for $m\le5$ (the 18 symmetric stabilizer states per $m\ge3$: $i^{a\lvert x\rvert}(-1)^{be_2(x)}$ (8), their even/odd parts (4), $\delta_0,\delta_{1^m}$, $\delta_0+i^a\delta_{1^m}$ (4); enumerated and checked for $m=3,4,5$, and $\dim V_6=6$). (b) $S(m)\ge S(m-1)$ (restrict to $x_m=0$).

### $\chi(D^m_{m/2})$

| $m$ | $\chi(D^m_{m/2})$ | decomposition (verified exact identity, all terms stabilizer: `dtop_constructions.py`, `logs/constructions.log`) |
|---|---|---|
| 4 | $2$ | sieve $\tfrac12(\mathbf 1_{\rm even}-(-1)^{e_2}\mathbf 1_{\rm even})$ (round 4) |
| 6 | $2$ | $D^6_3=\mathbf 1_{\{\lvert x\rvert\equiv3\ (4)\}}=\tfrac12(\mathbf 1_{\rm odd}-(-1)^{e_2}\mathbf 1_{\rm odd})$; found by the exhaustive rank-2 hash on the reduced target (5 qubits), and $\ge2$ trivially. LIMDD heuristic $4$ was far off |
| 8 | $3$ | $D^8_4=\tfrac12(\mathbf 1_{\rm even}+(-1)^{e_2}\mathbf 1_{\rm even})-(\delta_0+\delta_{1^8})$ (three terms; $\delta_0+\delta_{1^8}$ is the GHZ state). Lower bound: restrict $x_7=x_8=1$ to get $D^6_2$, $\chi(D^6_2)=3$ (round 4, exhaustive). LIMDD: $11$ |
| 10 | $\in[4,7]$ | $\le7$: structured 2-block search (`logs/span_m10_d5.out`); explicit $12$: $\mathbf 1_{\{\lvert x\rvert\equiv1(4)\}}-W_{10}-X^{\otimes10}W_{10}$; $\ge\chi(D^7_2)\ge4$ (F1 with $m=7=n/2+2$; round 4) |

General identity (Proved, all $n$): $\mathbf 1_{\{\lvert x\rvert\equiv c\ (4)\}}=\tfrac12\big(\mathbf 1_{\{\lvert x\rvert\equiv c\ (2)\}}+\epsilon_c(-1)^{e_2(x)}\mathbf 1_{\{\lvert x\rvert\equiv c\ (2)\}}\big)$ with $\epsilon_c=+1$ for $c\in\{0,1\}$, $-1$ for $c\in\{2,3\}$, because $e_2(x)=\binom{\lvert x\rvert}2\bmod2$ is $0$ iff $\lvert x\rvert\equiv0,1\pmod4$. So every mod-4 sieve has rank $2$ (not $4$), and $D^n_{n/2}=\mathbf 1_{\{\lvert x\rvert\equiv n/2\ (4)\}}-\sum_{j\ne0}D^n_{n/2+4j}$ gives $\chi(D^n_{n/2})\le2+\sum_{j\neq0}\chi(D^n_{n/2+4j})$ ("sieve minus tails"): $2,2,3,12,\le2+2\chi(D^{12}_2)\le32$ for $n=4,6,8,10,12$.

### Complement-symmetrisation lemma (Proved) and the $n=10,12$ bounds

**Lemma.** Let $t=i^{\phi}\mathbf 1_A$ be a stabilizer state on $n$ qubits whose support satisfies $A\cap(A+1^n)=\emptyset$. Then $t+X^{\otimes n}t$ is a single stabilizer state. *Proof.* The support $A\cup(A+1^n)=A+\langle1^n\rangle$ is affine; on it $c(x):=[x\in A+1^n]$ is an affine functional, the map $x\mapsto x+c(x)1^n$ is $\mathbb F_2$-affine onto $A$, and the phase of the sum is $\phi(x+c(x)1^n)$, the pull-back of $\phi\in\mathrm{RM}(1)+2\mathrm{RM}(2)$ along an affine map, hence again of that form. $\square$

**Corollary.** If $v=\sum_it_i$ with every $\mathrm{supp}(t_i)$ disjoint from its own complement translate (e.g. every tile-type term $t_i=u_i\otimes\delta_{0_{S_i^c}}$ with $S_i\ne[n]$), then $\chi(v+X^{\otimes n}v)\le\chi(v)$ with the same number of terms. Applications: $\mathbf 1_{\{\lvert x\rvert\in\{1,n-1\}\}}=\sum_j(\lvert01\rangle+\lvert10\rangle)_{2j-1,2j}\otimes\mathrm{GHZ}_{n-2}$ has rank $\le n/2$ (this is the $7$-term decomposition of $D^{10}_5$ found by the search, verified); $\mathbf 1_{\{\lvert x\rvert\in\{2,n-2\}\}}$ costs no more than the round-4 tilings of $D^n_2$ (tiles $K_6,K_5$, $4$-cycles, lines, points, all of the form $u\otimes\delta_0$), so
$$\chi(D^{12}_6)\le2+\chi_{\rm tiling}(D^{12}_2)\le2+15=17,\qquad\chi(D^n_{n/2})\le2+\sum_{j\ge1}\chi_{\rm tiling}(D^n_{n/2-4j}).$$
Lower bounds by F1: $\chi(D^{12}_6)\ge\chi(D^8_2)\ge\chi(D^7_2)\ge4$.

### Approximate rank (task 4, formulas; $m\le8$)

Rank-1 fidelity from the parity half-sieve $\mathbf 1_{\{\lvert x\rvert\equiv n/2\ (2)\}}$: $F_1\ge\binom n{n/2}/2^{n-1}=3/4,\,5/8,\,35/64$ for $n=4,6,8$. Rank $2$: $\chi(D^4_2)=\chi(D^6_3)=2$ so $F_2=1$ there; for $n=8$ the sieve pair gives $F_2\ge\binom84/(\binom84+2)=35/36=0.972$ while the exact rank is $3$; in general the mod-4 sieve gives $F_2(D^n_{n/2})\ge\binom n{n/2}/\#\{\lvert x\rvert\equiv n/2\ (4)\}\approx\binom n{n/2}/2^{n-2}=\Theta(n^{-1/2})$, consistent with F5 (no exhaustive optimisation of $F_r$ for $r\ge2$ was run).

## (iii) Methods

**Library (`scripts/dtop_common.py`).** Streaming enumeration of all $2^n\prod_{j\le n}(2^j+1)$ stabilizer states (one per ray; $315\,057\,600$ at $n=6$, $553$ s), Dicke basis, and the *projection-ray hash*: for a subspace $Y$ with orthonormal basis $Q$, the canonical ray of $P_{Y^\perp}s$ (normalise the first nonzero coordinate to $1$, round at $2^{-20}$, hash with random integer weights). Two stabilizer states $s,t$ have $\mathrm{span}(s,t)\cap Y\ne0$ iff they hash to the same bucket, so buckets give *exhaustive* rank-2 tests and the exact $S(m)=m+2$ test below. Candidate buckets are re-verified exactly (least squares residual $<10^{-8}$).

**Exact $S(m)$ (`dtop_sym_span.py`).** (a) $r=m+1$ forces all states symmetric, so $S(m)=m+1\iff\dim V_m=m+1$. (b) Lemma (Proved): if $r=m+2$ states span $\supseteq\mathrm{Sym}_m$ and $k$ of them are non-symmetric with span $N$, the $m+2-k$ symmetric ones span $V'\subseteq V_m$ with $\dim V'\le m+2-k$, and $\mathrm{Sym}_m\subseteq V'+N$ forces $\dim(N\cap\mathrm{Sym}_m)\ge k-1$, i.e. $P_{\mathrm{Sym}^\perp}N$ is one ray: *all $k$ states lie in one hash bucket* of $Y=\mathrm{Sym}_m$. Hence $S(m)=m+2$ iff some bucket $B$ satisfies $\mathrm{span}(B)\cap\mathrm{Sym}_m+V_m=\mathrm{Sym}_m$ (the symmetric part of $\mathrm{span}(B)$ is spanned by $s_i-\lambda_is_1$ with $\lambda_i$ the projection ratio). For $m=6$ all $3.15\times10^8$ states were hashed against $\mathrm{Sym}_6^\perp$ ($179\,049$ nontrivial buckets, largest of size $9$) and each bucket was tested. Validation: for $m=3,4,5$ the code returns $S(m)=m+1$ and finds the known rank-2 symmetric vectors ($W_4$, $D^4_2$, ...) as buckets.

**Exact rank 2 (`dtop_rank2.py`).** Same hash with $Y=\mathbb Cv$; $D^6_3$ is first reduced to $\mathbf 1_{\{\lvert y\rvert\in\{2,3\}\}}$ on $5$ qubits by the parity CNOT map (round 4), $2.4\times10^6$ states, $2$ s: exactly one bucket, the sieve pair above. Also run: $D^4_2$ (rank 2, 4 buckets), $\delta_0+W_n$ for $n=4,5$ (rank $>2$).

**Structured search (`dtop_span_search.py`).** Dictionary: all tensor products $\bigotimes_j s_j$ of symmetric stabilizer states $s_j$ over the blocks of every set partition of $[m]$ into $\le2$ (or $\le3$) blocks (the 18 symmetric states per block, given by the closed-form list above and cross-checked with the enumeration for $b\le5$); sizes $7\,770$ ($m=6$, 2 blocks), $41\,000$ ($m=8$), $158\,000$ ($m=10$), $1.1\times10^6$ ($m=7$, 3 blocks). Target $T$ = $\mathrm{Sym}_m$ (or a Dicke vector). Greedy: add the dictionary state maximising the Frobenius gain $\lVert P_T\tilde s\rVert^2$ of the normalised residual $\tilde s$ until $T\subseteq\mathrm{span}$; prune redundant states; then $40$ rounds of "drop two, complete with the best candidates, prune", with random restarts. Every reported set is verified: $\max\lvert P_{\mathrm{span}^\perp}T\rvert<10^{-8}$.

**Explicit constructions (`dtop_constructions.py`).** Sieve-minus-tails decompositions materialised as vectors and checked: residual $0$ and every term passes `dicke_common.is_stabilizer` (`logs/constructions.log`).

## (iv) Verdict

(pending)
