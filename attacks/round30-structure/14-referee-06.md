# Round 30 route 14: referee of route 06 (log enlargement law at bounded multiplicity)

Status: DONE (2026-10-10). Independent referee of `06-log-enlargement.md` and cards S1720 to S1727 in `cards-06/`.

## Verdict table

| card | verdict | notes |
|---|---|---|
| S1720 | Correct | phase stripping and both directions HL$\leftrightarrow$DL re-derived with constants; refereed |
| S1721 | Correct after fixes (Description) | proof and hyperoval re-derived; "equivalent up to factor 2" became the sandwich; refereed |
| S1722 | Correct | every step re-derived; independent literal construction of $V'$ on deep sign chains ($a_{\max}$ 4, 6, 4) and random complex families; refereed |
| S1723 | Correct after fixes (Statement (c), Description, `uses`) | "for integral $t$" made explicit; (c) is S1722 directly; refereed |
| S1724 | Correct | uses S0060 via S0821(ii) (S0620 gives the same order); refereed |
| S1725 | well posed; Description fixed | sandwich, not equivalence; S0989 link one-directional; stays stated |
| S1726 | well posed; Description sharpened | bounded-$\mu$ caveat; towers $\mu=M$ proved for half-rank $\ge2$; stays stated |
| S1727 | Correct | 720-group and generator closure checked, case split complete, validations reproduced; undecided in $[6,9]$; restriction jobs added nothing; refereed |

## S1720

Re-derived. (i) $h=\sum_l(\tau_l-1)\mathbf 1_{A_l}+c$ pointwise. With $\varpi=1+i$: $(i-1)/\varpi=i$, $(-2)/\varpi=i-1$, $(-i-1)/\varpi=-1$, so $\tau_l-1\in\varpi R$ and $\varpi\mid h\iff\varpi\mid c\iff c$ even (an odd integer has valuation $0$). $2/\varpi=1-i=-i\varpi$, so $c/\varpi=-i\varpi(c/2)$. A Clifford phase is $\kappa i^{\lambda}(-1)^q$ with $\lambda$ affine $\mathbb F_2$-valued, so $\{x\in A_l:\tau_l=\zeta\}=A_l\cap\{\lambda=a\}\cap\{q=b\}$ for the unique $(a,b)$ with $\zeta/\kappa=i^a(-1)^b$: a quadric level set on the flat $A_l\cap\{\lambda=a\}$ of dimension $\le\dim A_l$, hence $\le\lfloor\dim A_l/2\rfloor+1$ states with coefficient $1$ by S0822 (empty sets cost $0$). Three nonzero values give $3(\lfloor\dim A_l/2\rfloor+1)$. Correct.

(ii) HL($P$)$\Rightarrow$DL: by S0986(i), $f/\varpi=h/\varpi+\sum_l\beta_ls_l$ with $h$ the sum over $I=\{\alpha_l=1\}$ ($\le K$ states); by (i) and HL applied to the $|I|\le K$ flats, $\chi_R(f/\varpi)\le K+3(\lfloor n/2\rfloor+1)K+PK=(P+3\lfloor n/2\rfloor+4)K$. DL($P$)$\Rightarrow$HL($P^2$): $c$ is a unit combination of $K$ real states divisible by $\varpi$, so $\chi_R(c/\varpi)\le PK$; $2=-i\varpi^2$ gives $c/2=(i\,c/\varpi)/\varpi$, and $i\,c/\varpi$ is an $R$-combination of $\le PK$ states divisible by $\varpi$ ($c/2\in\mathbb Z$), so DL again gives $\le P\cdot PK$. Weak forms: $K(\frac32n+4)+(nK)^C\le(nK)^{C+2}$ since $(nK)^{C+2}-(nK)^C\ge(nK)^2-1\ge4nK-1\ge\frac32nK+4K$ for $n,K\ge2$; and $n^C(nK)^{C^2}\le(nK)^{C^2+C}$. ($K=1$ is trivial on both sides.) Correct.

Frontmatter: `uses` S0100, S0820, S0822, S0986 is complete (DL is defined in S0986's Statement). **Verdict: Correct.**

## S1721

Re-derived. $\varpi\mid f$ forces $\varpi\mid h$ for the unit part $h=\sum_{l\in I}s_l$ (unit $r_l\equiv1$ mod $\varpi$, S0986(i)), so $c_I$ is even by S1720(i); multiplicity $\le3$ gives $c_I\in\{0,2\}$. Every $A_l$ ($l\in I$) lies in $U$ (a point in exactly one would have $c_I=1$), so $U=\bigcup_IA_l$, and the cells $A_l\cap A_{l'}$ are flats partitioning $U$ (a point in two cells is in $\ge3$ pieces of $I$). Colouring identity at a point of the cell $\{a,b\}$: $|\{a,b\}\cap X|-[a,b\in X]+[a,b\notin X]=1$ in all three cases; $0$ off $U$. A maximum cut leaves $\beta(G)$ monochromatic edges, so $\chi_R(\mathbf 1_U)\le|X|+\beta\le|I|+\beta$. Total: $K$ (non-unit part) $+3(\lfloor n/2\rfloor+1)|I|$ (S1720(i)) $+|I|+\beta\le(3\lfloor n/2\rfloor+5)K+\beta$; $\beta\le|E|/2\le K(K-1)/4$. Lower bound: for $f=\sum_I\mathbf 1_{A_l}=2\cdot\mathbf 1_U$, S0988's $e_2=\sum_{l<l'}\mathbf 1_{A_l\cap A_{l'}}$ mod $2$ is $\mathbf 1_U$ (cells disjoint), so $\chi_R(f/\varpi)\ge\frac12\rho_2(\mathbf 1_U)$. Correct.

Dual hyperoval, re-derived: $A_t=\{x=ty+t^2\}$ is an $\mathbb F_2$-flat of dimension $d$; $A_t\cap A_s=\{(ts,t+s)\}$ from $(t+s)y=(t+s)^2$; $A_t\cap A_\infty=\{(t^2,0)\}$; a point with $y\ne0$ lies on the lines with $t^2+yt+x=0$, $0$ or $2$ roots (separable); with $y=0$ on exactly $A_{\sqrt x}$ and $A_\infty$. So an exact $2$-cover with $G=K_{q+1}$. For $c\ne0$, $t=cu$ gives $u^2+u=x/c^2$, solvable iff $\mathrm{Tr}(x/c^2)=0$, an $\mathbb F_2$-hyperplane of the column; the column $y=0$ is all of $U$'s points there. So $\mathbf 1_U$ is a disjoint sum of $1+(q-1)=K-1$ flats. Correct.

Run: `uv run --with numpy python scripts/r30_06_check.py 5 10 3 1` prints "B1, B3: 10 random phased grid 2-covers on 5 bits verified (last: K=17, |E|=28); hyperoval d=2: K=5 pieces on 4 bits, |E|=10 (complete graph), U = 4 flats; hyperoval d=3: K=9 pieces on 6 bits, |E|=36 (complete graph), U = 8 flats; C1: 10 random families (M=8, mu<=3) on 5 bits: atoms and inclusion-exclusion verified (last: 28 atoms, N=34, state bound 22716)"; `... 6 6 2 7` prints the same hyperoval lines and "B1, B3: 6 random phased grid 2-covers on 6 bits verified (last: K=6, |E|=5)", "C1: 6 random families (M=8, mu<=2) on 6 bits ... (last: 21 atoms, N=13, state bound 1568)". I read the script: B1 is checked with floating complex arithmetic (exact on these small Gaussian integers), B3 checks the colouring identity for random $X$ only (not the max cut), and the hyperoval test checks the cover and that each column part is a flat. Adequate for identities proved by hand.

Frontmatter: `uses` S0100, S0820, S0986, S0988, S1720 complete. Statement's "every point in at most 3 of the $A_l$" is over all $K$ pieces; only $I$ matters, harmless. One Description sentence ("equivalent, up to the factor 2 ... to S1725 ... the multiplicity-2 case of S0989") overstated the link; corrected to the sandwich (see S1725 below). **Verdict: Correct after fixes (Description only; applied).**

## S1722 (load-bearing)

Re-derived step by step.
1. *Atoms.* $t\in V$ is $\sum b_ls_l$, so $t(x)$ depends only on the signature $(s_l(x))_l$; an integral $t$ has values in $R$ on each atom and $0$ off $\bigcup A_l$ ([[S0825]]). At multiplicity $\mu$ the signature of $x$ is exactly the pair $(T(x),(\tau_l(x))_{l\in T(x)})$, $|T(x)|\le\mu$, so the nonzero atoms are the nonempty $a(T,\zeta)$, at most $4^{|T|}$ per $T$. No independence of the $s_l$ is used.
2. *Inclusion-exclusion.* $\mathbf 1_{a(T,\zeta)}=\mathbf 1_{A_T\cap\{\tau_l=\zeta_l\}}\prod_{l\notin T}(1-\mathbf 1_{A_l})$, and expanding the product gives $\sum_{S}(-1)^{|S|}\mathbf 1_{A_{T\cup S}}$ restricted to the phase conditions; terms with $A_{T\cup S}=\emptyset$ vanish, so only $T'=T\cup S$ with $A_{T'}\ne\emptyset$ (hence $|T'|\le\mu$) remain, and $A_{T'}\subseteq A_T$ gives $B_{T'}(T,\zeta)=A_{T'}\cap\bigcap_{l\in T}\{\tau_l=\zeta_l\}$. Integer coefficients $\pm1$. Correct.
3. *Ladders.* $A_{T'}\cap\{\tau_l=\zeta_l\}=E_l\cap\{q_l=b_l\}$ with $E_l=A_{T'}\cap\{\lambda_l=a_l\}$ a flat (or empty) and $q_l|_{E_l}$ quadratic: S0822 with $\tau=1$ writes its indicator as a sum with coefficients $1$ of $\le\lfloor\dim E_l/2\rfloor+1\le\lfloor n/2\rfloor+1$ real stabilizer states. The intersection over $l\in T$ is the pointwise product of these indicators; a pointwise product of stabilizer states is $0$ or a stabilizer state ($i^{\lambda}i^{\lambda'}=i^{\lambda\oplus\lambda'}(-1)^{\lambda\lambda'}$, so phases stay Clifford; S0821(iv)). Correct.
4. *Count.* $\sum_{\emptyset\ne T\subseteq T'}(4(\lfloor n/2\rfloor+1))^{|T|}=(4\lfloor n/2\rfloor+5)^{|T'|}-1$ (binomial theorem), summed over the $N$ sets $T'$, each $|T'|\le\mu$. $N\le\sum_{k=1}^\mu\binom Mk<(M+1)^\mu$ since $\binom Mk\le M^k\le\binom\mu kM^k$. $V'$ is the span of the product states; every $s_l\in L_V$ is an $R$-combination of atom indicators, so $V\subseteq V'$; every $t\in L_V$ lies in $L_S(V')$; $\chi(t)\le\chi_R(t)\le\dim V'$ by S0821(i) at exponent $0$, so $K\ge\chi(t)$ as S0741 requires. Correct.

*Independent test* (my code: `scripts/r30_14_lib.py`, a ladder written from scratch by Dickson reduction of the ANF of $q+c+1$ with the telescoping check, and `scripts/r30_14_c1.py`, which builds $V'$ literally as in steps 1 to 4, checks every product state with `r26_04_amax.is_stabilizer`, checks the inclusion-exclusion identity pointwise for every atom, and then checks with `r26_04_amax.smith_exponents` that the pieces, every atom indicator and the target lie in the $R$-span of the product states; deep chains come from `r29_02_chain.build_chain_rec` with exact $a_{\max}$ and $e^{\min}$ from `r29_02_rays.sigma_amax_rays`):
- `uv run --with numpy python scripts/r30_14_c1.py chain 2 1 4 3 0.95`: chain $L=2$, $n=6$, $M=12$, $a_{\max}(V)=4$, $e^{\min}(V,\epsilon_L\mathbf 1_{Z_L})=4$; mult $3$, $16$ atoms, $N=39$, $16$ product states ($\le$ bound $40336$), inclusion-exclusion exact, $L_V\subseteq L_S(V')$ True.
- `... chain 3 2 5 4 0.95`: $L=3$, $n=7$, $M=18$, $a_{\max}(V)=6$, $e^{\min}=6$; $20$ atoms, $N=54$, $20$ product states, True.
- `... chain 4 4 5 4 0.95`: $L=4$, $n=8$, $M=22$, $a_{\max}=4$, $e^{\min}=4$; $24$ atoms, $N=69$, $24$ product states, True (19 s).
- `... rand 5 6 3 1` and `... rand 6 8 3 5` (random complex Clifford phases, multiplicity $3$, so the $\lambda$-split and nontrivial ladders are exercised): $17$ atoms / $31$ product states and $40$ atoms / $138$ product states ($82$ distinct), all identities exact, all stabilizer, $L_V\subseteq L_S(V')$ True.
On sign chains every atom is a flat, so $V'$ has exactly one state per atom; the depth $4$ to $6$ of the chain span disappears at dimension $\le24$.

Frontmatter: `uses` S0100, S0541, S0741, S0820, S0821, S0822, S0825 complete. **Verdict: Correct.**

## S1723

(a) is S1722; $(4\lfloor n/2\rfloor+5)(M+1)\le(2n+5)(M+1)\le7nM\le(nM)^3$ for $n,M\ge2$ (the middle step: $7nM-(2n+5)(M+1)=5nM-2n-5M-5\ge1$ at $n=M=2$ and increasing). Exponent $0$ gives $\varpi^eL_V\subseteq L_V\subseteq L_S(V')$ for every $e$, so S0828 holds on such $V$ with $C=3\mu$. A spanning set of multiplicity $\le\mu$ contains a basis of multiplicity $\le\mu$ (sub-families keep the multiplicity), so the basis case covers all; this also makes "every stabilizer basis of multiplicity $>C/3$" in the Description correct. Scope: sign chains (S0562, multiplicity $\le3$; two-strand chains are sign chains, S0666), S0666's spans (independent multiplicity-$3$ basis), and every rank-attaining decomposition of multiplicity $\le3$ are covered; S0983's conclusion (exponent $0$, polynomial dimension) is reproved with the worse $C=9$. (b) $t-t_W$ has coefficients in $R$, so $t_W\in L_{\mathrm{span}W}$ and S1722 applies; $\chi_R$ is subadditive. (c) is S1722 applied directly to the span of the rank-attaining decomposition ($t\in L_V$); the Description's "(b) with $W$ everything" would give an extra $+M$, so I reworded it. (c) needs $t$ integral, which the Statement's "Hence" inherits from (b) only implicitly; I made it explicit (below).

Fixes: Statement (c) "Hence $\chi_R(t)\le\dots$ whenever $t$ has" became "Hence, for integral $t$, $\chi_R(t)\le\dots$ whenever $t$ has"; Description (c) reworded; S0821 added to `uses` (for $\chi_R\le K\Rightarrow e^{(K)}=0$). **Verdict: Correct after fixes (applied).**

## S1724

The card uses S0060 (the shadow bound $\rho_2(\mathbf 1_{\Lambda_k})\ge N/D_k(a_N+k)=\Omega((n/\log n)^k)$), not S0620. Chain: $\mathbf 1_{\Lambda_k}\in L_V$ for $V$ the span of the pieces (pieces need not be independent); S1722 gives $\chi_R\le(4\lfloor n/2\rfloor+5)^\mu N\le((2n+5)(M+1))^\mu$ ($4\lfloor n/2\rfloor\le2n$); S0821(ii) gives $\chi_R\ge\rho_2$ (S0820 reads S0060's shadow rank as this flat rank, as refereed in S0821's History). The constant: $c_k$ is S0060's asymptotic constant, shrunk to cover the finitely many small $n$ (for $n<k$ the layer is empty and the left side is $\ge1$), so "for every $n\ge2$" is fine. S0620 would give the same order: exponent $0$ in $V'$ of dimension $K$ forces $K\,D_k(a_N-1+\lceil3k/2\rceil)\ge\binom nk$, i.e. $K\ge c'_k(n/\log n)^k$; either source works. The corollary: $M\le n^{2+\epsilon}$ gives $(Cn^{3+\epsilon})^\mu\ge c_kn^k/\log^kn$, so $\mu\ge k/(3+\epsilon)-o(1)$. Frontmatter `uses` S0041, S0060, S0820, S0821, S1722 complete. **Verdict: Correct.**

## S1725, S1726

S1725 is well posed. Two Description sentences overstate the link with the division lemma and with S0989, and S1721's Description and route 06 Section B Reading (2) say the same:
- "a yes is equivalent, up to the factor $2$ and linear terms, to the linear division lemma at multiplicity $\le3$". What holds is a sandwich. The integral-rank form of S1725 implies linear DL at multiplicity $\le3$ (S1721). Linear DL($P$) at multiplicity $\le3$ implies only the **shadow** form, with $2P$, via $\frac12\rho_2(\mathbf 1_U)\le\chi_R(h/\varpi)\le PK$. Getting back to $\chi_R(\mathbf 1_U)$ needs a second division (S1720(ii)), and that second division is applied to a representation whose multiplicity is not controlled.
- "a no for the shadow form answers S0989". Also not exact. A yes to S0989 realised by an exact $2$-cover gives a no here (since $K^{1+\delta}>P(n)K$ once $K=n^{\omega(1)}$). A no here (superpolynomial $\rho_2(\mathbf 1_U)/K$) need not reach $K^{1+\delta}$. Both refute DL($P$) for every polynomial $P$ (S0988).

Fixed in the Descriptions of S1725 and S1721 (the statements are unaffected). S1725 stays `stated`.

S1726 is well posed: $\mu(V)\le M\le nM$, and a larger $e$ only weakens the inclusion, so a yes gives S0828 with the same constants. Two Description points were sharpened:
- "At bounded $\mu$ it holds with exponent $0$": this holds with $C=3\mu_0$ on the class $\mu\le\mu_0$. That is evidence at each fixed bound, not the uniform statement.
- "Towers have $\mu=M$": I re-derived this for half-rank $\ge2$. The atoms of $V=\bigotimes_j\mathrm{span}(\mathbf 1_{E_j},(-1)^{q_j}\mathbf 1_{E_j})$ are products of level sets. A stabilizer support is a flat that is a union of atoms, so it meets each one-block slice in $\emptyset$, $Q_0$, $Q_1$ or $E_j$. Since $|Q_c|=2^{d-1-r}(2^r\pm1)$ is not a power of $2$ for $r\ge2$, that slice is all of $E_j$. Iterating over the blocks, every state of $\Sigma(V)$ has full support $\prod E_j$, so every basis has multiplicity $M$. At half-rank $1$ a level set can be a flat, so the claim needs $r\ge2$, which holds in the regime $r=\sqrt{n/2}$.

Added to the Description; S1726 stays `stated`.

## S1727

(a) My script `uv run --with numpy python scripts/r30_14_s1727.py 1` (own code, imports only route 06's `block_auts`/`generators` to compare):
- flats of $\mathbb F_2^6$: $26387$, of $\mathbb F_2^8$: $7866259$ ($\sum_k2^{n-k}\binom nk_2$), as claimed;
- my brute force over $\mathrm{AGL}(4,2)$ gives $720$ affine maps preserving $\{y_0y_1+y_2y_3=0\}$, the same set as route 06's (by hand: for $A\in\mathrm{Sp}(4,2)$, $q\circ A=q+B(\cdot,c_A)$ with $q(c_A)=0$ by the Arf invariant, so exactly one translation works: $|\mathrm{Sp}(4,2)|=720$);
- the $4+4$ random generators used by `r30_06_orbits.py` (seed 1) generate all $720$ elements on each block, and generator $9$ is the swap. So the union-find classes are exactly the $H$-orbits and "343 orbits under $H$" is what was computed (I did not recount the orbits; the dimension-$0,7,8$ counts $3,4,1$ agree with a hand count by $|Q\cap\cdot|$ invariants).
(b) Case split re-derived: duplicates cancel in a minimal decomposition, so the flats are distinct; $h\in H$ moving $F_0$ to its representative fixes $g$ and dimensions; $g\ne\mathbf 1_{F_0}$ ($100$ is not a power of $2$), so $x_1$ exists and lies in an odd number of the remaining flats; strict lex order on the optional flats is always achievable. The size skip is the cover bound $\sum2^{d_i}\ge100$. Read in `r30_06_sat.py`: codim $\ge n-d_0$ through the nonzero-row prefix, flat $0$ forced through $x_1$, used-prefix, `lex_less_if` on flats $1..k-1$, SAT models decoded and re-verified pointwise. Complete. Re-run on the laptop: `uv run --with numpy python scripts/r30_06_sat.py attacks/round30-structure/logs/r30_06_reps_2020.txt 3 4 20 2:0 2:0` gives all $15$ instances UNSAT ($11$ skipped), and `... 4 4 20 2:0 2:0` gives SAT with a verified $4$-flat decomposition. Box logs: `r30_06_sat_2040_r5.log` ends `done: {'UNSAT': 71}  64s` ($61$ skipped), and `r30_06_sat_2040_r6.log` gives SAT with a verified $6$-flat decomposition in $4$ s.
(c) Lemma E1 re-derived: at $x$, $\{S:x+h_S\in F\}$ is empty or a coset of $\{S:h_S\in\mathrm{dir}F\}$, of size $2^{\dim(H\cap\mathrm{dir}F)}$; so $D_H\mathbf 1_F=\mathbf 1_{F+H}$ if $H\cap\mathrm{dir}F=0$, else $0$. Checked on $300$ random pairs in $\mathbb F_2^6$ ($0$ failures). The derivative data were checked exactly: $|\mathrm{supp}\,D_Hg|/|H|=40,40,16,16$ for $H=\langle(u,0)\rangle$, $P\times0$, $P\times\langle v\rangle$, $P\times Q'$, and $D_{P\times0}g=\mathbf 1\otimes\mathbf 1_{4:0}$, so $\ge3$ surviving flats by $\rho_2(4{:}0)=3$ (S0990). The slice count ($\sum_i\min(10,2^{d_i})\ge30$) and the parity condition are valid. These conditions only prune the `--split` profiles, which were not completed.
- Box logs: `r30_06_sat_4040_r6.log` has only its header (no unsplit instance finished); `r30_06_sat_4040_r6m.log` stops at $572$ UNSAT of $9056$; `r30_06_sat_4040_r6s.log` (unmerged split, $27380$ cubes, not in the route file) stops at $1200$ UNSAT. None decides anything.
- So the Statement is exact: $\rho_2(g)\in[6,9]$, and nothing at $R=6,7,8$ was decided.

## Box logs

`ssh stabrank-r28 'ls ~/stabrank-research/logs'` lists `r30_06_orbits_{2040,4040}.log`, `r30_06_sat_2040_{r5,r5m,r6}.log`, `r30_06_sat_4040_{r6,r6m,r6s}.log`, `r30_06_restrict_4040_{d6,d7}.log`, `r30_06_reps_{2040,4040}.txt`. Orbits: `orbits: 132 (by dim [(0, 4), (1, 17), (2, 40), (3, 41), (4, 23), (5, 6), (6, 1)]), sizes sum 26387  3s`; `orbits: 343 (by dim [(0, 3), (1, 13), (2, 49), (3, 95), (4, 104), (5, 55), (6, 19), (7, 4), (8, 1)]), sizes sum 7866259  797s`.

**Restriction jobs.**
- `r30_06_restrict_4040_d7.log` **finished** (20:00 UTC). Its final lines: `rep 1 (|supp| 60): r = 5 TIMEOUT 3600.0s`, the same for reps 2, 3, 4 (supports $40,52,48$), then `summary rho_2(g|_A): rep 1 > 4 (TIMEOUT at 5), rep 2 > 4 (TIMEOUT at 5), rep 3 > 4 (TIMEOUT at 5), rep 4 > 4 (TIMEOUT at 5)` and `done  3601s`. So no seven-dimensional restriction with $\rho_2\ge7$ was found; S0990's lower bound $6$ stands.
- `r30_06_restrict_4040_d6.log` was **still running** at 20:06 UTC (one process, 1 h 06 min elapsed). Exact values:
  - $3$: reps 6, 7, 8;
  - $4$: reps 9, 10, 11, 15, 16, 17;
  - $5$: reps 13, 14.
  Reps 5 and 12 (support $30$) give `r = 5 TIMEOUT` (bound $>4$). Reps 18 and 19 are UNSAT at $r=4$, with $r=5$ running; reps 20 to 23 are untested.

  Its last line is `rep 19 (|supp| 24): r = 4 UNSAT  36.1s  [elapsed 3764s]`. A six-dimensional restriction cannot beat $6$ unless $\rho_2\ge7$ on $\mathbb F_2^6$, and with timeouts at $r=5$ this job will not exceed the known bound.

## Edits applied

All edits are to `cards-06/` only.
- **S1723 Statement** (before first build). Old: "(c) Hence $\chi_R(t)\le(4\lfloor n/2\rfloor+5)^\mu\sum_{k=1}^\mu\binom{\chi(t)}k$ whenever $t$ has a rank-attaining decomposition of multiplicity $\le\mu$." New: "(c) Hence, for integral $t$, $\chi_R(t)\le(4\lfloor n/2\rfloor+5)^\mu\sum_{k=1}^\mu\binom{\chi(t)}k$ whenever $t$ has a rank-attaining decomposition of multiplicity $\le\mu$."
- **S1723**: Description (c) changed to "S1722 applied directly"; the basis sentence added; S0821 added to `uses`.
- **S1721, S1725**: the "equivalent up to factor 2" and "answers S0989" sentences were replaced by the sandwich (old text quoted in each card's History).
- **S1726**: the bounded-$\mu$ caveat and the tower $\mu=M$ argument were added.
- **S1727**: the restriction results were added to the Description and my checks to Evidence.
- **S1724**: S0620 added to `related`.
- **Status and referees**: S1720 to S1724 and S1727 set to `status: refereed` with `referees: [attacks/round30-structure/14-referee-06.md]`. S1725 and S1726 stay `stated`, with the referee pointer.

Each card has a History line. Not edited: route 06's own file (its B3 Reading (2) carries the same "equivalent up to factor 2" wording). No ids from S1880 to S1899 were used. No ledger edits, no git.

Scripts written: `scripts/r30_14_lib.py`, `scripts/r30_14_c1.py`, `scripts/r30_14_s1727.py` (all laptop, each run under 30 s).

## Hand-back

**Status: DONE.** No ledger edits, no git; ids S1880 to S1899 unused. Remote commands included `sleep` (waiting for the restriction job) and `ps`/`awk`.

1. **S1720 Correct.** $(\zeta-1)/\varpi\in\{0,i,i-1,-1\}$. The phase level sets are quadric level sets on flats, so the ladder applies. Both directions were re-derived: HL$(P)\Rightarrow$DL$(P+3\lfloor n/2\rfloor+4)$ and DL$(P)\Rightarrow$HL$(P^2)$. The weak-form exponents $C+2$ and $C^2+C$ were checked.
2. **S1721 Correct after a Description fix.** The bound $(3\lfloor n/2\rfloor+5)K+\beta(G)$ and the dual-hyperoval cover ($K-1$ flats) were re-derived. `r30_06_check.py 5 10 3 1` and `6 6 2 7` were re-run and pass. The "equivalent up to factor 2" link to S1725 is only a sandwich: the integral-rank form of S1725 implies linear DL at multiplicity $\le3$, which implies only the shadow form with $2P$.
3. **S1722 Correct, the load-bearing card.** Re-derived:
   - atoms are the $a(T,\zeta)$, with no independence needed;
   - the $\pm1$ inclusion-exclusion over $T'\supseteq T$;
   - $A_{T'}\cap\{\tau_l=\zeta_l\}$ is a quadric level set on $A_{T'}\cap\{\lambda_l=a_l\}$;
   - products of stabilizer states are stabilizer states or $0$;
   - the count $(4\lfloor n/2\rfloor+5)^{|T'|}-1$.

   An independent literal build (`scripts/r30_14_c1.py`, own Dickson ladder, `is_stabilizer`, Smith exponents) puts $L_V$ in $L_S(V')$ on sign chains with $a_{\max}=4,6,4$ ($n=6,7,8$; $V'$ of $16$, $20$, $24$ states) and on random complex multiplicity-$3$ families.
4. **S1723 Correct after fixes.** Statement (c) now says "for integral $t$". (c) is S1722 applied directly ((b) would add $+M$). S0821 was added to `uses`. Checked:
   - $C=3\mu$ via $(2n+5)(M+1)\le7nM\le(nM)^3$;
   - a multiplicity-$\le\mu$ spanning set contains such a basis;
   - the scope: sign chains, S0666, rank-attaining decompositions of multiplicity $\le3$; S0983 is reproved with $C=9$.
5. **S1724 Correct.** It uses S0060 via S0821(ii), not S0620 (which gives the same order); $c_k$ comes from S0060.
6. **S1725, S1726: well posed, stay stated.**
   - S1725 Description fixed: a sandwich, and S0989 implies a no here only one way.
   - S1726 Description sharpened: bounded $\mu$ needs $C=3\mu_0$. Towers have $\mu=M$ at half-rank $\ge2$, proved by a slice argument: every stabilizer state of the span has full support.
7. **S1727 Correct.** Checked:
   - the $720$-element group (brute force);
   - the route's $4+4$ random generators generate it fully, so the $343$ classes are $H$-orbits;
   - the flat counts, Lemma E1 and the derivative data $40,40,16,16$;
   - the case split is complete, and the validations `2:0 2:0` ($4$) and `2:0 4:0` ($6$) were reproduced or read.

   $\rho_2(4{:}0\times4{:}0)\in[6,9]$ is undecided.
8. **Restriction jobs.**
   - d7 finished: all four 7-dimensional representatives give `r = 5 TIMEOUT`, summary "> 4" each.
   - d6 is still running: values $3$ to $5$ so far, reps 5 and 12 TIMEOUT at $r=5$.
   - Neither improves S0990; S0991 is not tested.
