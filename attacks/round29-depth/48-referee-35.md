# Route 48: referee of route 35 (pi-adic depth of T-state decompositions)

Status: DONE (2026-10-10). S1301, S1302, S1305, S1306, S1308 Correct; S1303, S1304, S1307 Correct after fixes (applied; one Statement fix in S1304: the 18-ray $T^{\otimes5}$ span has bases of depth 2, 3, 5, not all 2); S1300, S1309 well-formed, kept `stated`. All of $n=3$, $n=4$ (all 225 spans), cat_6, cat_7, QPG $T^{\otimes6}$ reproduced by independent exact code.

## Verdict table

| card | verdict | notes |
|---|---|---|
| S1300 definition | Correct | well-formed, consistent with S0100; stays `stated` |
| S1301 | Correct (Description fixed) | (a)-(d) re-derived; parity formula checked against norms on all own runs; list of observed $\delta$ corrected |
| S1302 | Correct | symmetrisation, $4M+4$, $+6=v_\varpi(8)$ checked |
| S1303 | Correct after fix (applied) | Statement right; Description's "every known optimal decomposition contains a two-point state" false at $n=4$, replaced |
| S1304 | Correct after fix (Statement edited, applied) | "all 3375 bases of depth 2" false (depths 2, 3, 5; $e^{\min}_\pi=2$ stands); $n=2,3,6$, $n=7$ presented data re-derived by own code; the two $n=6$ spans are equal |
| S1305 | Correct | all 225 spans and every invariant reproduced by independent code; completeness via S0010 |
| S1306 | Correct | own code and by hand |
| S1307 | Correct after fixes (applied) | independent of, consistent with S1345; `related` and Description extended |
| S1308 | Correct | identity and depth bookkeeping re-derived |
| S1309 question | well-posed | stays `stated` |

## Re-derivations

### S1300 definition

$\Phi_8(x)=x^4+1$, $N_{K/\mathbb Q}(1-\omega)=\prod_{k\ \mathrm{odd}}(1-\omega^k)=\Phi_8(1)=2$, and $(2)=(\pi)^4$ (total ramification), so $v_\pi=v_2\circ N_{K/\mathbb Q}$, $v_\pi(2)=4$, $v_\pi(1+i)=v_2(N_{\mathbb Q(i)/\mathbb Q}(1+i)^2)=2$, $v_\pi|_{\mathbb Q(i)}=2v_\varpi$. Consistent with S0100: same unnormalised states $\tau\mathbf 1_A$, same $\max(0,-\min v)$, same min over bases of $V$ and over rank-attaining $V$; only the valuation is refined. Any minimal decomposition of $T^{\otimes n}$ is linearly independent, its states are $\mathbb Q(i)$-rational, so its coefficients are in $K$ and the span is a $\mathbb Q(i)$-space $V$ with $t_n\in V\otimes K$: the min over $V$ covers every optimal decomposition. A stabilizer state lying in $V\otimes K$ is $\mathbb Q(i)$-rational, hence lies in $V$, so "stabilizer bases of $V$" is the right index set. The scale remark ($2^{n/2}$ costs $2n$ in $\pi$-units) is correct. **Correct.**

### S1301 cat-pair reduction and parity bit

(a) $S^\dagger(|0\rangle+\omega|1\rangle)=|0\rangle+\omega\cdot\omega^{-2}|1\rangle$, then $X$: $\omega^{-1}|0\rangle+|1\rangle=\omega^{-1}(|0\rangle+\omega|1\rangle)$, so $C_1t=\omega^{-1}t$. $X_1$ anticommutes with $Z_1$, $S_1^\dagger$ commutes with $Z^{\otimes n}$, so $C_1\Pi_+=\Pi_-C_1$ and $C_1t^+=\Pi_-C_1t=\omega^{-1}\Pi_-t=t^-$. Entry check: for $|y|$ odd, $y_1=1$: $(C_1t^+)(y)=t^+(y+e_1)=i^{(|y|-1)/2}$; $y_1=0$: $(-i)\,i^{(|y|+1)/2}=i^{(|y|-1)/2}$. Both equal $t^-(y)$.

(b) $K=\mathbb Q(i)\oplus\omega\mathbb Q(i)$, so $V\otimes K=V\oplus\omega V$ inside $K^{2^n}=\mathbb Q(i)^{2^n}\oplus\omega\mathbb Q(i)^{2^n}$, and the decomposition $t=t^++\omega t^-$ is the unique one. Correct.

(c) Unequal $\varpi$-valuations: the two terms have distinct even $\pi$-valuations. Equal $m$: $a'+\omega b'=(a'+b')+(\omega-1)b'$, $a'\equiv b'\equiv1\bmod\varpi$ (residue field $\mathbb F_2$), so $v_\pi(a'+b')\ge2>1=v_\pi((\omega-1)b')$. Then $\min_s v_\pi(c_s)=\min_s(2m_s+\delta_s)$ with $m_s=\min(v(a_s),v(b_s))$; if $e=-\min_sm_s>0$ the minimum is $-2e+\delta$ with $\delta=1$ iff all $s$ with $m_s=-e$ have $\delta_s=1$ (rows with $m_s\ge-e+1$ give $\ge-2e+2$); if $e=0$ all $v_\pi\ge0$ and $d_\pi=0$. Correct, including the clause "$\delta=1$ iff $e>0$ and ...".

(d) $\mathcal O_{(\pi)}=\mathbb Z[\omega]\otimes_{\mathbb Z[i]}R=R\oplus R\omega$ (one prime above $\varpi$, so this semilocal ring is the DVR). It is free, hence flat, over $R$: $L_V\otimes\mathcal O_{(\pi)}=L_V\oplus\omega L_V=(V\otimes K)\cap\mathcal O_{(\pi)}^{2^n}$ (saturation kept), and $(L_V/L_S)\otimes\mathcal O_{(\pi)}=\bigoplus\mathcal O_{(\pi)}/\varpi^{a_i}=\bigoplus\mathcal O_{(\pi)}/\pi^{2a_i}$. A lattice-maximal $R$-basis $B$ (S0101) is an $\mathcal O_{(\pi)}$-basis of $L_S\otimes\mathcal O_{(\pi)}$, so $d_\pi(B)=\min\{d:\pi^dt\in L_S\otimes\mathcal O_{(\pi)}\}$, and every other basis $B'$ has $L_{B'}\otimes\mathcal O\subseteq L_S\otimes\mathcal O$, so $d_\pi(B')\ge$ that number. Correct. Side remark (true, not stated): with $B$ lattice-maximal, $e(B,t^\pm)=e^{\min}(V,t^\pm)$, so $e^{\min}_\pi(V,t)=2\max(e^{\min}(V,t^+),e^{\min}(V,t^-))-\delta_B$.

Frontmatter fine (`uses` S0002, S0100, S0101, S1300). The Description's "parity bit 1 at $n=3$" and "$\delta=0$ at $n=5,6$" are data from S1304. **Correct.**

### S1302 layer classes

(i) $\Sigma(V_k)\subseteq\Sigma(V)$ gives $L_S(V_k)\subseteq L_S(V)$; $\varpi^e\mathbf 1_{\Lambda_k}\in L_S(V_k)$ (S0101) and $\varpi^e=\pi^{2e}u$, $u\in\mathcal O_{(\pi)}^\times$, so $\pi^{2e}t_n=u^{-1}\sum_k\omega^k\varpi^e\mathbf 1_{\Lambda_k}\in L_S(V)\otimes\mathcal O_{(\pi)}$; S1301(d) gives $e^{\min}_\pi(V,t_n)\le2e$. Correct.

(ii) Symmetrisation operator: $S=\mathrm{diag}(1,i)$, so $(S^c)^{\otimes n}e_x=i^{c|x|}e_x$ and $(S^{(b-1)/2})^{\otimes n}t_n(x)=\omega^{(b-1)|x|}\omega^{|x|}=\omega^{b|x|}$ for $b$ odd; $p_c(x)=i^{c|x|}=\omega^{2c|x|}$ covers $b=2c$ even. Together $b$ runs over $\mathbb Z/8$ and $\sum_b\omega^{b(|x|-j)}=8[|x|\equiv j\ (8)]$: the displayed formula is right. Dimension: $S^{\otimes a}V$ ($a=0..3$) is stabilizer-spanned of dimension $M$, plus four product states: $\le4M+4$. Depth: $S^{\otimes a}$ is a monomial Clifford, $S^{\otimes a}L_S(V)\subseteq L_S(V')$, so $\pi^d(S^{\otimes a}t_n)\in L_S(V')\otimes\mathcal O$; with $\omega^{-bj}$ units and $p_c\in L_S(V')$, $\pi^{d}\cdot8L_j\in L_S(V')\otimes\mathcal O$, i.e. $\pi^{d+12}L_j\in L_S(V')\otimes\mathcal O$ ($v_\pi(8)=12$). $L_j$ is a $0/1$ vector in $V'$ (it is $\mathbb Q(i)$-rational and in $V'\otimes K$), so it lies in $L_{V'}$, and its $\pi$-order in $(L_{V'}/L_S)\otimes\mathcal O\cong\bigoplus\mathcal O/\pi^{2a_i}$ is twice its $\varpi$-order in $\bigoplus R/\varpi^{a_i}$ (coordinatewise $\max_i(2a_i-2v(x_i))$). Hence $2e^{\min}(V',L_j)\le d+12$, $e^{\min}\le\lfloor d/2\rfloor+6$. The "+6" is exactly $v_\varpi(8)=6$. For $n\le7$ only $k=j$ has $k\equiv j\bmod8$ in $[0,n]$. **Correct.** (The bound is not claimed sharp; it need not be.)

### S1303 covering bound

(a) $\omega^{x_j}=1+(\omega-1)x_j$, so $t_n(x)=\sum_R(\omega-1)^{|R|}\mathbf 1[x_R=1]$. $\{x\in F:x_R=1\}$ is empty or an affine sub-flat of dimension $\ge f-|R|$; $\bar\sigma$ restricted to it is a Clifford phase. A Clifford Gauss sum $G$ over a $g$-flat lies in $\mathbb Z[i]$ with $|G|^2\in\{0\}\cup\{2^{g+r}\}$ ($r$ the radical dimension), so $v_\varpi(G)=v_2(|G|^2)\ge g$, i.e. $v_\pi(G)\ge2g$ (this is the untwisted case of 04 Lemma 4.1, also elementary). $R$-term: $\ge|R|+2\max(0,f-|R|)\ge f$ in both cases $|R|\le f$, $|R|>f$. Equality: $\sum_x\omega^{|x|}=(1+\omega)^n$, $N(1+\omega)=\Phi_8(-1)=2$. Correct.

(b) Pairing with $\bar\sigma\mathbf 1_F$: $\sum_Ft\bar\sigma=\sum_lc_l\sum_{A_l\cap F}\tau_l\bar\sigma$, the inner sum a Clifford Gauss sum on $A_l\cap F$ (product of two Clifford phases restricted to a flat is Clifford), of $\pi$-valuation $\ge2\dim(A_l\cap F)$. So $v_\pi(\mathrm{LHS})\ge-d+2\min\dim(A_l\cap F)$. Correct; if the target sum vanishes the bound is vacuous, and since $t_n$ has full support every $F$ meets some $A_l$, so the min is over a non-empty set. Consequences: $F=\mathbb F_2^n$, $\sigma=1$ gives $d\ge2\min_l\dim A_l-n$; full support gives $d\ge n$ (demo D's $n/4$ in $v_2$-units, since $v_\pi(2)=4$); the right side is $\le2f-f=f\le n$. Correct.

Tightness on QPG $T^{\otimes6}$: pieces $|0^6\rangle-i|1^6\rangle$ and $C_1$ of it ($|10^5\rangle-|01^5\rangle$, computed $S_1^\dagger$ then $X_1$), and the four parity pieces of dimension $5$. $F=\{x_2=1,x_3=0\}$ (dimension $4$) misses $0^6,1^6$ ($x_2$, resp. $x_3$) and $10^5,01^5$; each parity piece meets it in dimension $3$; $\sum_Ft=\omega(1+\omega)^4$, valuation $4$; so $d\ge2$, and $d=2$ (S1304; the deepest coefficients come from one cat part only, $\delta=0$). Correct. Hygiene: Description cites 04 Lemma 4.1 "via S0052"; fine. **Correct.**

### S1307 closure void

Re-derivation in $\pi$-units. High side of 04 Thm 4.2: a piece with $d_l>T$ contributes $c_l\sum_{A_l\cap\{p_2=1\}}p_1\tau_l$ with $p_1=\frac12(1-(-1)^{p_1})$; the flat has dimension $\ge T+1-a$, the twisted Gauss sum has $\varpi$-valuation $\ge\frac2k(T+1-a)$ (04 Lemma 4.1), i.e. $\pi$-valuation $\ge\frac4k(T+1-a)$, the untwisted one more, and $v_\pi(\frac12)=-4$: the term is $\ge-e+\frac4k(T+1-a)-4$. Low pieces vanish ($p_1|_U=0$). A contradiction (hence closure) needs $v_\pi(\sum_xp\,t_n)<-e+\frac4k(T+1-a)-4$. Target side: $\sum_xp\,t_n=\sum_{x\in F}p_1t_n$ over the flat $F=\{p_2=1\}$ of dimension $f\ge n-a$ (or empty: sum $0$). Twisted Lemma 5.0: the $R$-term is $\ge|R|+\frac4k\max(0,f-|R|)\ge\frac4kf$ when $k\ge4$ (as $\frac4k\le1$); so $v_\pi(\sum p\,t_n)\ge\frac4k(n-a)-4$. Then the contradiction needs $\frac4k(n-a)-4<-e+\frac4k(T+1-a)-4$, i.e. $e<\frac4k(T+1-n)\le0$ for $T\le n-1$: impossible. The statement is correct as a statement about this argument. (Card's phrase "the high side ... bounded below only by" means "the proof uses only this lower bound"; fine.) The Description's remark on $k\le3$ is a sketch and is not part of the Statement.

Relation to S1345 (route 37, refereed). S1345(1) concerns $\mathbb Q(i)$-valued unit targets $f$ with support $|S|>2^{n-\lceil3j/2\rceil}$ and says the per-piece closure inequality of S1344 is met by one piece of dimension $n$ and valuation $0$, for every depth $e$: so closure forces neither rank nor depth for such targets, at every degree $j\ge2$. $t_n$ itself is not $\mathbb Q(i)$-valued, so S1345 does not literally apply to it; but S1301(b) gives decompositions of $t^+_n=\mathrm{cat}_n$ (support $2^{n-1}>2^{n-3}$, unit entries) with the same pieces and $\varpi$-depths $\le\lceil d_\pi/2\rceil$, and S1345(1) applies to $\mathrm{cat}_n$ (and to $t^-_n$). So the *conclusion* "the closure method forces nothing through the $\mathbb Q(i)$-rational parts of $t_n$" follows from S1345(1) + S1301, at every $j\ge2$; S1307 is an independent, slightly different statement (the target $t_n$ over $K$ with $\pi$-adic bookkeeping, every single test $p$, any $T$, $U$, but only $k\ge4$). They are consistent: both say full-support unit targets get nothing from closure. Fix applied: S1345 and S1344 added to `related`, one sentence added to the Description. **Correct after fixes (applied).**

### S1308 QPG recursion

Identity: at $(y,z)$, $y\in\mathbb F_2^{m-1}$, $z\in\mathbb F_2^5$: $t_m(y0)t^+_6(0z)-i\,t_m(y1)t^+_6(1z)$; for $|z|$ even only the first term, $\omega^{|y|}i^{|z|/2}=\omega^{|y|+|z|}$; for $|z|$ odd only the second, $-i\,\omega^{|y|+1}i^{(|z|+1)/2}=-i\cdot\omega^2\,\omega^{|y|+|z|}=\omega^{|y|+|z|}$. Correct. Depth: take a basis of $V$ attaining $d$ (exists by S1301(d)), $t_m=\sum_kd_ku_k$, $v_\pi(d_k)\ge-d$; $t^+_6=\sum_ja_js_j$ with $v_\pi(a_j)\ge-2$ (S1306: $\varpi$-valuations $2,-1,-1$). $\langle\mathrm{cat}_2|(u_k\otimes s_j)$ has entries in $\mathbb Z[i]$ (sums of two $\mu_4\cup\{0\}$ terms) and is zero or a multiple of a unit-entry stabilizer state $\tilde u_{kj}$ (contraction of a stabilizer state with a stabilizer bra), with multiplier $\lambda_{kj}\in\mathbb Z[i]$. So $\pi^{d+2}t_{m+4}\in\sum\mathcal O\tilde u_{kj}\subseteq L_S(V')\otimes\mathcal O$, $V'=\mathrm{span}\{\tilde u_{kj}\}$, $\dim V'\le3M$, and S1301(d) concludes. Iteration from $t_3$ ($M=3$, $d=3$) gives $3^{l+1}$, $2l+3$; from $t_1,t_2$ ($M=2$, $d=0$) gives $2\cdot3^l$, $2l$. Title: $2\log_3(3^{l+1})+1=2l+3$. Attainment at $m=1$, $m=3$ is computed data (S1304, logs). **Correct.**

## Computed cards S1304, S1305, S1306

**S1304.** $n=2$: trivial (one decomposition, the two states are the unit-entry rays of a 2-dim span with $L_S=L_V$; coefficients $1,\omega$). $n=3$: re-run of route 35's script and my independent search and exact code agree on everything (16 spans, 3 rays, exponents $[0,0,2]$, $d_\pi=e^{\min}_\pi=3$, $(2,2)$, $\delta=1$; Commands 1, 2). My search is a second exhaustive enumeration (different formulation, own stabilizer list) and also finds exactly 16, so the $n=3$ completeness no longer rests only on round 10 (S0005 is `proved`, not refereed). $n=6$: my own code confirms the cat-adapted QPG span (6 rays, $\pi$-exponents $[0^4,4,4]$, one basis, $e^{\min}_\pi=2$; Command 4), and the wrapper re-run of route 35's `t6` mode reproduces both lines. The two $n=6$ constructions give **the same span**: contracting $\langle00|-i\langle11|$ with $(|00\rangle+i|11\rangle)\otimes s$ returns $s$, and with $(|01\rangle+|10\rangle)\otimes s$ returns $(y,z)\mapsto(-i\,s(1z),\,s(0z))=C_1s$; so the recursion span is $\mathrm{span}\{s_j,C_1s_j\}$ (route 35 left this open; recorded in the card's Description). $n=7$: box logs read (Command 3); not recomputed by me (7-qubit ray enumeration needs the atom-based enumerator of `r26_04_amax.py`); the presented depth $5$ of the SA decomposition follows from the exponents and $\delta=1$ as printed, and $e^{\min}_\pi=5$ needs that the span has only its $9$ basis rays, which is what `sigma_and_amax` reports. $n=5$: see Command 7.

**S1305.** Completeness: every $4$-dimensional stabilizer-spanned $V\ni t_4$ has a stabilizer basis, and that basis is an optimal decomposition (a zero coefficient would give rank $3<\chi$), so the spans are exactly the spans of the 449 decompositions of S0010 (refereed by the user). Route 35's port reproduces 225/9 orbits/449 and the orbit sizes. That suffices for the completeness clause, with the caveat (now in the card) that both enumerations are float searches with exact verification of what is found. Exact data: independently confirmed on 19 spans (orbit of size 3, $L_S=L_V$, $e^{\min}_\pi=0$; all sixteen 8-ray spans, Command 5) and on the spans of Command 6.

**S1306.** Fully confirmed by own code and by hand (Command 4).

## Commands and outputs

Own code (no import from route 35 or `r26_04_amax.py`): `scripts/r29_48_lib.py` (arithmetic in $\mathbb Q(\zeta_8)$ as 4-tuples of Fractions, $v_\pi=v_2\circ N$ via the four conjugates), `scripts/r29_48_la.py` (exact solve over $K$; Smith exponents over the DVR $\mathcal O_{(\pi)}$ by min-valuation pivoting, so the $\pi$-exponents are measured directly, not doubled; exact stabilizer test: flat support and $i^{l(y)}(-1)^{q(y)}$ in flat coordinates), `scripts/r29_48_span.py` (own stabilizer list from subspaces and cosets; rays by float prefilter over the full list plus exact solve; $d_\pi$ from the norm valuation of every coefficient, with the parity formula of S1301(c) asserted coefficient by coefficient against it).

1. `uv run --with numpy python scripts/r29_35_enum3.py` (route 35's script, re-run): 16 float triples, 16 exact, 16 distinct spans, each `nrays 3, exps [0,0,2], pres 3, emin 3, emin_pm (2,2), nbases 1`; distribution `{3: 16}`. Matches S1304.
2. `uv run --with numpy python scripts/r29_48_n3.py` (own search: $t\in\mathrm{span}(a,b,c)$ iff the images in $\mathbb C^8/\mathbb Ct$ have rank $2$; 12 s):
```
stabilizer states: 1080 distinct: 1080 all pass is_stab: True
float triples: 16 exact decompositions: 16
distinct spans: 16
span invariants: Counter({(3, (0, 0, 4), 3, ((3, 2, 2, 1),)): 16})
decompositions (d, e+, e-, delta): {(3, 2, 2, 1): 16}
```
i.e. every span: 3 rays, $\pi$-exponents $[0,0,4]$ (twice $[0,0,2]$, as S1301(d) says), one basis, $d_\pi=3$, $(e(t^+),e(t^-))=(2,2)$, parity bit $\delta=1$; the parity formula held on all 48 coefficients against the norm. $e^{\min}_\pi(t_3)=3$ confirmed.
3. Box logs (read only): `ssh stabrank-r28 'cat ~/stabrank-research/logs/r29_35_t7sa.log'`: `M 9, nrays 9, exps [0,0,0,0,0,1,2,2,3], pres 5, pres_pm (3,3), emin 5, emin_lat (5,3,3), nbases 1`. `... r29_35_t7rec.log`: 16 lines, each `nrays 9, exps [0,0,0,0,2,2,2,2,4], pres 5, pres_pm (3,3), emin 5, emin_lat (5,3,3), nbases 1`. Both match S1304.
4. `uv run --with numpy python scripts/r29_48_cat.py` (own; rays complete by the arguments in the script docstring: vectors of $V_6$ are weight-symmetric on even weights, so $5^4$ candidates; for the two direct sums a stabilizer state restricts to stabilizer states or $0$ on the two halves, so $u+\lambda w$ candidates):
```
cat_6 = 2 s1 + (i-1)/2 s2 - (1+i)/2 s3 exactly: True  pi-vals [4, -2, -2]
V_6 rays: 3  = basis up to phase: True
cat_6 span: rays 3 pi-exps [0, 0, 4] bases 1 e_min (varpi) 1 depths [1]
T^6 coefficients = (a_j, w a_j): True  pi-vals [4, -2, -2, 4, -2, -2]
T^6 QPG span: rays 6 pi-exps [0, 0, 0, 0, 4, 4] bases 1 e_min (pi) 2 depths [2]
cat_7 coefficients = (a_j, a_j): True
cat_7 span: rays 6 pi-exps [0, 0, 0, 0, 4, 4] bases 1 e_min (varpi) 1 depths [1]
```
By hand for $V_6$: in coordinates $(a_0,a_2,a_4)$ (values on weights $0,2,4$; $a_6=a_2-i(a_0-a_4)$ on $V_6$) the rays are $(1,0,0),(1,1,1),(1,-1,1)$, determinant $2$, reduction mod $\varpi$ of rank $2$: exponents $[0,0,2]$; the symmetric Clifford phases on the even code are only the constants and $(-1)^{|x|/2}$, which gives the two full-support rays. All of S1306 and the $n=6$ QPG line of S1304 confirmed. The odd value $1$: S0763(c) needs real pieces ($\tau_j\in\{\pm1\}$); $|0^6\rangle-i|1^6\rangle$ is not real, so no conflict.
5. $n=4$ sample, first run: `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_48_n4.py > attacks/round29-depth/logs/r29_48_n4.log 2>&1 &` (20 s, peak 0.13 GiB). Seeds: the three products of the $n=2$ decomposition and all one-kill lifts through $\Pi_{+X}$ on the last qubit (own lift over my own 16 $T^{\otimes3}$ decompositions), closed under $\langle C_i,\ \text{swaps},\ S^{\otimes4}\circ\mathrm{conj}\rangle$:
```
states 36720 distinct 36720 ; is_stab on 4000 random 3-qubit full-support mu4 patterns: 135 (expect about 4000/32 = 125)
product seeds: 3  X-lift decompositions: 195  (18s)
distinct seed spans: 11
orbits: [3, 16]  spans: 19
orbit size 3: (nrays, pi-exps, emin) {(4, (0, 0, 0, 0), 0): 3}; bases (d,e+,e-,delta) {(0, 0, 0, 0): 3}
orbit size 16: (nrays, pi-exps, emin) {(8, (0, 0, 0, 4), 2): 16}; bases (d,e+,e-,delta) {(2, 0, 1, 0): 72, (4, 1, 2, 0): 32, (6, 2, 3, 0): 16, (2, 1, 0, 0): 72, (4, 2, 1, 0): 32, (6, 3, 2, 0): 16}
decompositions in sample: 243 {0: 3, 2: 144, 4: 64, 6: 32}  e_min over spans: {0: 3, 2: 16}  time 20s
```
Both orbits agree entry by entry with route 35's log (orbit 0; orbit 2 = the sixteen 8-ray spans, with exactly the same $(d,e^+,e^-)$ multiset $72,72,32,32,16,16$). So the whole 8-ray part of S1305 (16 spans, 144+64+32 bases, $e^{\min}_\pi=2$, presented depths $2,4,6$) is independently confirmed.
6. $n=4$, second run (one-kill lifts through $\Pi_{-X_3X_4}$, own triple search inside the 1080-state eigenfamily, own fibres): `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_48_n4b.py 12 0 -1 > attacks/round29-depth/logs/r29_48_n4b.log 2>&1 &` (about 6 min, peak 0.13 GiB):
```
Q x=12 z=0 eps=-1: family 1080, rank-3 decompositions of the projection 2111 (14s)
distinct lifted spans: 100  (250s)
orbits: [6, 16, 16, 24, 32, 32, 48, 48]  spans: 222
orbit size 6:  {(4, (0,0,0,0), 0): 6};   bases {(0,0,0,0): 6}
orbit size 16: {(8, (0,0,0,4), 2): 16};  bases {(2,0,1,0): 72, (4,1,2,0): 32, (6,2,3,0): 16, (2,1,0,0): 72, (4,2,1,0): 32, (6,3,2,0): 16}
orbit size 16: {(4, (0,0,4,4), 2): 16};  bases {(2,1,1,0): 16}
orbit size 24: {(4, (0,0,0,4), 2): 24};  bases {(2,1,0,0): 12, (2,0,1,0): 12}
orbit size 32: {(4, (0,0,0,0), 0): 32};  bases {(0,0,0,0): 32}
orbit size 32: {(4, (0,0,0,0), 0): 32};  bases {(0,0,0,0): 32}
orbit size 48: {(4, (0,0,0,0), 0): 48};  bases {(0,0,0,0): 48}
orbit size 48: {(4, (0,0,0,4), 2): 48};  bases {(2,0,1,0): 24, (2,1,0,0): 24}
decompositions: 446 {0: 118, 2: 232, 4: 64, 6: 32}  e_min over spans: {0: 118, 2: 104}
```
(columns: nrays, $\pi$-exponents, $e^{\min}_\pi$; bases: $(d_\pi,e^+,e^-,\delta)$.) With the size-3 orbit of run 5 this is **all 225 spans** in exactly the 9 orbits $3,6,16,16,24,32,32,48,48$, $449$ decompositions, depth distribution $\{0:121,2:232,4:64,6:32\}$, $e^{\min}_\pi$ distribution $\{0:121,2:104\}$, $\delta=0$ everywhere: every line of S1305 and of route 35's orbit table is reproduced by independent code. (My two lift classes do not by themselves prove completeness; that is S0010.)
7. $n=5$: `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_48_wrap35.py t5 > attacks/round29-depth/logs/r29_48_wrap35_t5.log 2>&1 &` (route 35's code unchanged, about 20 min, peak 0.10 GiB). Output: recursion and both $x_1$-restrictions: `nrays 18, exps [0,0,0,0,2,2], pres 2, pres_pm (1,1), emin 2, emin_lat (2,1,1), nbases 3375`; both $x_2$-restrictions: `nrays 10, ..., emin 2, nbases 15`; all 16 products: `nrays 6, exps [0,0,0,0,2,2], pres 3, pres_pm (2,2), emin 3, nbases 1`. Matches S1304 except that `show` prints only the minimum over bases, so the claim "all 3375 (resp. 15) bases have depth 2" is not in the output; checked separately in item 11.
8. `uv run --with numpy python scripts/r29_48_t7.py` (own exact code on the round-11 SA terms):
```
data module equals the round-11 JSON: True ; terms: 9 ; all stabilizer: True ; supports: [128, 128, 128, 128, 16, 16, 4, 8, 8]
d_pi: 5  (e+, e-): (3, 3)  delta: 1  v_pi of coefficients: [-5, -5, -5, -5, -1, -1, 3, 1, 1]
pi-exponents of L_V/L_B: [0, 0, 0, 0, 0, 2, 4, 4, 6]
```
So presented $d_\pi=5$ with parity bit $1$ and $L_V/L_B$ exponents $2\times[0^5,1,2,2,3]$ confirmed; $e^{\min}_\pi(V,t_7)=5$ then needs $L_S(V)=L_B$, i.e. no tenth ray, which rests on route 35's `sigma_and_amax` run (box log). Remark: this decomposition has four full-support pieces (coefficient valuation $-5$), so it is not true that every known rank-attaining decomposition avoids full-support pieces; S1303 still gives nothing here because the smallest pieces have dimension $2$ (S1303: $d\ge2\cdot2-7$).
9. `uv run --with numpy python scripts/r29_48_wrap35.py t6`: reproduces route 35's two $n=6$ lines (`nrays 6, exps [0,0,0,0,2,2], pres 2, pres_pm (1,1), emin 2, emin_lat (2,1,1)`, both constructions).
11. `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_48_t5r.py rec > attacks/round29-depth/logs/r29_48_t5r.log 2>&1 &` (route 35's functions, all bases of the 18-ray span; also `scripts/r29_48_t5dist.py`, log `r29_48_t5dist.log`, same distinct values):
```
rec rays 18 exps [0, 0, 0, 0, 2, 2] bases 3375
(d, e+, e-, lattice-maximal): count {(2, 1, 1, True): 729, (3, 2, 2, False): 1320, (5, 3, 3, False): 840, (2, 1, 1, False): 486}
```
**So S1304's "3375 stabilizer bases, all of $\pi$-depth $2$" is false**: $1215$ bases have depth $2$ (all $729$ lattice-maximal ones among them), $1320$ have depth $3$, $840$ depth $5$. $e^{\min}_\pi=2$ is unaffected. (Route 35's `show` printed only the minimum.) The same claim is in route 35's Computed 2.4(a) and Hand-back item 3; the route file is not mine to edit, so the coordinator should note it.
12. `uv run --with numpy python scripts/r29_48_t5r.py q1` (10-ray span): `bases 15`, counts `{(2,1,1,True): 9, (2,1,1,False): 6}`: all depth $2$, as claimed.
10. `uv run --with numpy python scripts/r29_48_sanity.py`: `is_stab` finds exactly 60 two-qubit stabilizer states among all patterns and 512 full-support three-qubit ones ($4^3\cdot2^3$); $v_\pi(2),v_\pi(1+i),v_\pi(1-\omega),v_\pi(1+\omega)=4,2,1,1$.

## Edits applied to cards-35

One Statement changed (S1304, unbuilt card). Old: "span a space with $18$ rays and $3375$ stabilizer bases, all of $\pi$-depth $2$;". New: "span a space with $18$ rays and $3375$ stabilizer bases, of $\pi$-depths $2$ ($1215$ bases, among them all $729$ lattice-maximal ones), $3$ ($1320$) and $5$ ($840$), so $e^{\min}_\pi=2$;". S1301's Description was adjusted accordingly ($\delta=0$ only on the depth-2 bases there). Frontmatter: every card got `referees: [attacks/round29-depth/48-referee-35.md]`; S1301-S1308 `status: refereed` (S1300, S1309 stay `stated`); S1307 `related` += S1344, S1345. All ids cited in the cards exist in `ledger/cards/` (checked by listing). Description edits:
- S1301, old: "Observed: $\delta=1$ at $n=3$ (all 16 optimal decompositions) and for the rank-9 SA decomposition of $T^{\otimes7}$; $\delta=0$ at $n=5,6$ (S1304)." New: $\delta=1$ also on the 16 product spans at $n=5$ ($d_\pi=3$) and the $T^{\otimes7}$ recursion spans; $\delta=0$ on the 18- and 10-ray $n=5$ spans, at $n=6$ and at $n=4$; plus the corollary $e^{\min}_\pi=2\max(e^{\min}(V,t^+),e^{\min}(V,t^-))-\delta_B$ for a lattice-maximal $B$.
- S1303, old: "small pieces (two-point states, which every known optimal decomposition contains) defeat it." New: two-point states occur at $n=3$ and in the QPG-derived decompositions; at $n=4$ every decomposition has a piece of support $\le8$, and the orbit with four support-8 pieces is forced to $d\ge2$ by the bound itself (consistent with S1305). (Round 10: 49 of the 449 decompositions have no two-point term.)
- S1304: added that the two $n=6$ constructions give one span, the completeness status per $n$, and that the $n=7$ values rest on the ray count of `sigma_and_amax`.
- S1305: added the completeness argument (spans = spans of the 449 decompositions of S0010) and the independent reproduction.
- S1307: added a paragraph on the relation to S1345/S1344.
History lines added to every card.

## Hand-back

Route 48 referee of route 35 (cards S1300-S1309 in `cards-35/`; no new ids used, S1560-S1579 untouched).
1. Verdicts: S1301, S1302, S1305, S1306, S1308 Correct; S1303, S1307 Correct after fixes (Description/`related` only, applied); S1304 Correct after a Statement fix (applied, old and new text above): the 18-ray $T^{\otimes5}$ span has 3375 bases of depths $2$ (1215), $3$ (1320), $5$ (840), not "all depth 2"; $e^{\min}_\pi=2$ unchanged. S1300 (definition) and S1309 (question) well-formed, kept `stated`. S1301-S1308 set to `refereed` with this file as referee. The same false sentence is in route 35's Computed 2.4(a) and Hand-back item 3 (not edited by me).
2. Theory re-derived: $v_\pi$ conventions; cat-pair reduction $t^-=C_1t^+$; the valuation formula with the parity bit ($a'+\omega b'$ has valuation exactly $1$); base change to $\mathcal O_{(\pi)}=R\oplus R\omega$ (Smith exponents double, $e^{\min}_\pi$ is the order of $t$ modulo $L_S\otimes\mathcal O$); the mod-8 symmetrisation (characters $\omega^{b|x|}$ are $S$-powers of $t_n$ for odd $b$ and product states for even $b$; $+6=v_\varpi(8)$); the covering bound and its tightness on QPG $T^{\otimes6}$; the closure computation ($e<\frac4k(T+1-n)\le0$); the QPG recursion identity and $+2$.
3. S1307 vs S1345: not a corollary. S1345(1) is about $\mathbb Q(i)$-valued unit targets and gives, via S1301(b), the same conclusion for the cat parts $t^\pm_n$ at every degree $j\ge2$; S1307 treats $t_n$ over $\mathbb Q(\zeta_8)$ and every single test at $k\ge4$. Consistent; cross-reference added.
4. Computations, own exact code (`scripts/r29_48_*.py`, no shared code with route 35): $n=3$ second exhaustive search gives the same 16 spans, $\pi$-exponents $[0,0,4]$, $d_\pi=3$, $\delta=1$. $n=4$: my lifts and products recover all 225 spans in the 9 orbits and every invariant of S1305 ($\{0:121,2:232,4:64,6:32\}$, $e^{\min}_\pi(t_4)=0$). cat_6, cat_7, QPG $T^{\otimes6}$: rays complete by hand-checkable arguments, values $1,1,2$ confirmed. $T^{\otimes7}$ SA: presented $d_\pi=5$, $\delta=1$, $L_V/L_B$ exponents $2\times[0^5,1,2,2,3]$ confirmed; $e^{\min}=5$ then rests on route 35's ray count. $n=5$: route 35's code re-run, all lines reproduced, plus the full basis-depth counts (Commands 7, 11, 12).
5. Findings beyond the cards: the two $n=6$ constructions span the same space (a two-line computation); the $T^{\otimes7}$ SA decomposition has four full-support pieces; S1303's old remark that every known optimal decomposition contains a two-point state was false at $n=4$.
6. Completeness: $n=4$ rests on S0010 (refereed) and that suffices, since every rank-attaining span has a stabilizer basis that is an optimal decomposition; $n=3$ now has two independent exhaustive searches.
