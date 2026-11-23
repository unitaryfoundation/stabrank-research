# Round 52: the first rungs at the second layer (2026-11-21), closed

Brief: `00-brief.md`. Four attack lines (01–04), four referees (05–08). Pure reasoning, no code, no 2-adic depth. Nothing is in `ledger/` yet; the cards below wait for the user's OK.

## Outcome

Neither rung is reached: $\lambda(3)>\frac12$ (R1) and slope $>\frac12$ for $\chi(D^n_2)$ (R2) stay open. All four lines hit the same wall: terms of Schmidt rank 4 (maximally entangled across $L\mid R$) with high-dimensional $R$-support. Every functional found kills such a term with probability only $2^{-\dim}$.

## Refereed results (referee file in brackets)

- **S32860** $\chi(D^n_2)\ge\lfloor n/2\rfloor+1$ for $n\ge7$, one above S0311 [07]. A corollary of S0320, S0366, S0323; for $n\ge8$ it rests on the computation S0323 (unrefereed). Row step split off as S32960.
- **S32800** (Theorem A) $51|T|\ge56\chi(\phi)-5t_4$ for every decomposition of $W_3\otimes\phi$ into $Z_L$-odd states, $t_4$ = number of Schmidt-rank-4 terms [06]. Implies S0367 and line 02's S32830 at $a=3$. Cite the unadopted S4812 (round 42, weaker constant).
- **S32802** (Prop B) $\sum_{s\in T_4}2^{-\tilde d_s}\le14e$, $e=|T|-\chi(\phi)$ [06]. So if $\lambda(3)=\frac12$, optimal decompositions are Schmidt-rank-4 terms of unbounded $R$-dimension up to $o(b)$ terms.
- **S32801** anatomy of Schmidt-rank-4 terms; **S32803** two such terms never sum to $W_3\otimes\phi$ [06].
- **S32830** (general $a$) $(a-1+K_a)|T|\ge aB+K_a\gamma(a-2,b)-|T_{\max}|$; **S32920** optimal $T$ has $|T\setminus T_{\max}|\le(a+K_a)(\gamma(a,b)-B)$ [05].
- **S32861–S32863** averaging lemma, cheap maps for $\delta_{n,2}$, low-dimensional terms are rare [07]; **S32961** profile caps [07].
- **S32890** sign twist: the twisted $\psi_{3,6}$ has an optimal decomposition with $|T_E|=4>b/2$, so a proof of S0368 must use the all-ones signs [08].
- **S32891** random-twist bound (new for signed targets) [08]; **S32892** $\gamma(3,b)\ge\chi((|0\rangle+2|1\rangle)\otimes W_b)$, new [08]; **S32894** the block decomposition is optimal in its product family [08]; **S32980** corrected block-scheme bounds (replaces S32895, whose junk-rank step was false) [08]; **S32981** $\sum_{T_Z}2^{-k_s}\le23.2e$ [08].

## Refereed reductions

- S32806: S32805 (Schmidt-rank-4, high-dimension decompositions) is equivalent to R1 [06].
- S32833 / S32834: Q1($a$) (few maximally entangled terms) implies $\lambda(a)>\frac12$ and R2 [05].
- S32866, S32867, S32868, S32870: $W$-stability (S32865, S32869) implies $\chi(D^n_2)-\frac n2\to\infty$, resp. R2 [07].
- S32872: S0368 for one well-chosen 3-set implies R2 [07]. S32874: superadditivity (S32873) implies slope $\ge\frac47$ [07].

## Smallest open statements

- **S32940** (restated S32807): pure Schmidt-rank-4 decompositions of $\psi_{3,b}$ over $\mathcal D(3,b)$, is $N\ge(\frac12+\varepsilon)b$? The common wall.
- S32831 Q1($a$); S32865 $W$-stability; S32893 slope of $\chi((|0\rangle+2|1\rangle)\otimes W_b)$; S32873 superadditivity.
- Finite checks that need computation (user's no-numerics rule): S32982 at $c=4$ (scan the S0325 list for optimal $\psi_{3,4}$ decompositions with two basis-state terms; a yes gives $\lambda(3)\le\frac34$), S32897.

## Wave 2 (lines 09–18, referees 19–28), all refereed, no Statement wrong except where noted

- **Reductions to W-stability.** S32869 implies R1 (S33030) and R2; the basis-free form WS (S33037) implies R1 (S33036); the computational mass form WM (S33122) implies $\chi(\phi\otimes W_b)\ge(\frac12+c)b$ for every non-stabilizer $\phi$, hence R1, R2 (S33127). Weakest useful form S33230: $\mathrm{ex}_w(m)\to\infty$ for some $w$ (implies $\chi(D^n_2)-\frac n2\to\infty$, S33062). The pure case S32940 is equivalent to R1 (S33251).
- **Gadgets.** 5-gadget $\frac12\mathbf 1_{O_5}(1+(-1)^{e_2})=\mathbf 1_{E_5}+\delta_{11111}$ gives optimal decompositions of $W_{5^H}$ by dimension-4 terms (S33000, S33001), so W-stability needs $w\ge4$; gadgets with $\le2$ terms have dimension $\le4$ (S33003, S33211); dimension-5 gadgets open (S33004).
- **Unconditional.** $\chi(\phi\otimes W_b)\ge\lceil b/2\rceil+1$ for every non-stabilizer qubit $\phi$ and $\sum2^{-d}\le6e$ (S33120); same mass bound for $\psi_{3,b}$ (S33121); $\chi(D^n_2)\ge\chi(D^{n-3}_2)+1$ (S33093, new to the ledger, known in round 21); Sylvester cut bound (S33090); $\chi(D^n_k)\ge\lfloor\frac{n-k}2\rfloor+2$ (S33280, first new value $\chi(D^{11}_3)\ge6$); junk-space Theorem C (S33033); rigidity of optimal $W_m$ decompositions (S33313, S33402); Theorem A and Prop B at every $a$ (S33372, S33374); pencil $\sigma(b)\ge\lceil b/2\rceil+2$ and $\chi(T\otimes W_b)=\sigma(b)$ (S33460, S33461); R1 for Young-invariant spans with blocks $\ge6$ (S33343); $\pi(3)=4$ pure decomposition of $\psi_{3,3}$ (S33252).
- **Barriers.** Folds are dimension-blind (S33002); $t$-local maps miss locally generic terms (S33315); single-$L$-bra counting is capped (S33373, S33440); stability statements cannot change exponents (S33288).
- **Exponents (line 15, refereed).** S0351 iff S0338 and IIL3 (S33421–S33427); S1125 plus IIL3, MW(1) or DD gives S0622. IIL3 alone gives a quadratic third layer, hence $\chi(T^{\otimes m})=\Omega(m^2)$.
- **Corrected.** S33095 and S33098 wrong as stated, repaired with independence (S33190–S33193); S33317 refuted (S33403); Prop 10 of line 04 repaired (S32980).

## Wave 3 (lines 29–33, referees 34–38), all refereed

- **Gadgets (29/34).** A gadget with $s\ge3$ terms has $D\le F(s-1)+2$ (S33504), so $D\le4$ for $s\le4$ (attained by two disjoint 5-gadgets, S33650); a dimension-5 gadget needs $s\ge5$, $a\ge10$ (S33506 open). $F(2)=F(3)=2$, $F(4)=4$ (S33501); $Q(n)\ge\lceil n/2\rceil+2$, new for $7\le n\le131$ (S33502).
- **Adaptive (30/35).** Every optimal decomposition of $W_m$ has a term of dimension $<\max(7,\lceil2\log_2(m-1)\rceil)$ (S33532); overlap lemma S33530; gadgets with $D\ge7$ need $a>2^{D/2}$ (S33533). (L2$_\epsilon$) S33538 is **refuted** (S33680); (L2$_K$) S33537 open and implies S33230 (S33681, replaces S33536).
- **Third layer (31/36).** Exact lifting identity S33560 and Pascal-step formula S33561 (IL3 iff twist rigidity); odd Hamming halves (S33563) are a counting barrier at all lengths (S33710); Jamison junk lemma S33564; HW S33565 open.
- **Products (32/37).** $P_j$ basics S33590; peel lemma S33592; basis theorem S33593, whose main form is one-sided (S33740) and lies under the cap; precise batch form S33741; small cells $P_0=\gamma$ (S33594); milestone S33596 open.
- **Young spans (33/38).** S33343 extended to all blocks $\ge3$ (S33620); invariant-state structure S33621; pencil reduction S33622, $\tau_3$ (S33623), Q$\tau$ S33624 open; relative symmetrisation route is stronger than R1 (S33771); Qsym corrected (S33770).

## Waves 4–5 (lines 39–63), refereed unless marked

- **Quadratic third layer: the chain to the goal.** Exact lifting identity (S33560/S33561); twists are shared stabilizers (S33800); sharing bounds for every non-diagonal Pauli, including weight 2 by untwisting (S33801, S34100, S34101). Reductions: TD$_\epsilon$ (S33803) and TD$^\star_\epsilon$ (S34104) imply W$_\epsilon$ (S34220): $\chi(D^n_3)-\chi(D^{n-5}_3)\ge\epsilon(n-1)$; W$_\epsilon$ gives $\chi(D^n_3)\ge\frac\epsilon{10}n^2$ and $\chi(T^{\otimes M})\ge\frac\epsilon{160}M^2-O(M)$ (S34102, S34221), beating the published $M^2/\log M$. In a counterexample every near-optimal decomposition is strongly diverse (Prop 5 of line 46). Barriers: scaled odd-Hamming systems meet every linear constraint (S33951, S34105); only cancellation on $E=L_7\cup L_{11}\cup\cdots$ carries power (S34132); dense terms carry $\ge2^{d-5}-1$ junk points per covered triple (S34131).
- **Cancellation rigidity (52/60).** Two-term spectrum and shared stabilizers (S34250, S34251); three terms vanish on $\le\frac34$ of a common flat, exact relations are Pauli pairs (S34252); $k$-term bounds (S34253); four terms (S34255 question); cell rigidity (S34490). Missing for W$_\epsilon$: a collective statement (line 62 running).
- **Junk charges.** Parity charge for unit terms (S33890), $h(n)\ge n-1$, $h(n)\ge n$ for even $n\ge8$ (S33891, S34190); HW reduces to HW$_2$ (S33895); $h_2(6)=6$, $h_2(n)\le\frac25\binom n2+O(n)$ (S34340, S34341); window lemma and $\rho(\mu)$ (S34342, S34343), weak HW$_2$ from $\rho(\mu)-2\mu\to\infty$ (S34344, S34345, S34520; line 63 running).
- **W side.** (L2$_K$) is stronger than W-stability and adds gadget questions (S33830–S33835, S33980); line 40 advises dropping it.
- **Products.** $P_0(4,5)=P_0(4,6)=6$ and $P_0(4,b)\ge\lceil b/2\rceil+3$ for $b\ge5$ (S34160, S34161, S34280; refereed twice/once): $\gamma\ge ab/4$ holds in the product class along row 4 for $b\le7$. Robust rank $\chi^{(A)}$ (S33862, Q4 S33863; line 59 running).
- **Pencils.** NC3 proved by hand, $\tau_3(3)=6$, $\tau_3(\ell)=2\ell$ for $\ell\le3$ (S34072–S34074, refereed); growth open (line 58 running).
- **Other.** $\chi(D^n_k)\ge\chi(W_{a_1}\otimes\cdots\otimes W_{a_k})$ (S34130); no exact pull-back of $T$ bounds to $\mathbb Q(i)$-rational Dicke targets (S34133).
- **Later lines (58–73), all refereed.** $\tau_3(\ell)\ge\lceil3\ell/2\rceil+1$, drop-2 killer (S34431–S34433), $\chi(\phi\otimes\mathbb C^\ell_{(1)})\ge\frac32\ell$ for every non-stabilizer $\phi$ (S34434); $\tau_3(4)=8$, $\tau_3(\ell)\ge\lfloor3\ell/2\rfloor+2$ (S34642, S34644). Robust rank: $\chi^{(2)}(W_b)\ge\lceil b/2\rceil+2$ for $b\ge4$, exact values $b\le7$ (S34462, S34463); the uniform form $\chi^{(A)}\ge cAb$ is false (S34465). CR (S34555) is equivalent to the quadratic third layer (S34556, S34670); E-cancellation spreads to $M$ (S34550), aligned or sieve-aligned pairs (S34552); E-free decompositions need $\ge\binom n3/26$ (S34733); junk budget gives $\Omega(n^3/\log^3n)$ for polynomial junk per term (S34733); bounded cancelling groups are cubic (S34730, S34731); PG$(\beta)$ (S34739) gives $\chi(D^n_3)\ge cn^{3/\beta}$ (S34740), quadratic at $\beta=\frac32$. Window charge: $\rho(\mu)\le2\mu-6$ for $4\le\mu\le8$, $\rho(7)\ge6$ (S34583, S34790). New record $c^*_3\le\frac1{15}$ (S34761, hexad tile); no sub-cubic construction; cleaning a Hamming large set costs the whole problem (S34763, S34880).
- **Numerics (2026-11-22, box `stabrank-r52`; `numerics/`, all refereed).** NV: eleven hand constructions verified exactly over $\mathbb Q(i)$ at every point (hexad tile, 5-gadget up to 626 qubits, $h_2(6)$, robust $W_7$, $P_0(4,b)$ decompositions, $\rho(\mu)$ families, ...), L5 confirmed by exhaustive search (S35000, S35150, S35002). NC3: no amplifier gadget with $\le3$ terms (S35090); three-term gadgets have dimension $\le2$ (S35091); $W_4,W_5,W_6$ have exactly 15, 197, 827 optimal decompositions (S35092); no dimension-5 gadget in the Young classes with $\le3$ blocks (S35094); S35093 corrected to S35210. NC4: $c^*_2\le\frac{19}{120}$ (S35120; same tile as round 21's unrecorded $19/240$ per $n^2$), products give new records $c^*_k$ for $k\in\{4,\dots,10\}$ (S35121), star tiles classified (S35122, S35180, S35181), decay rate 1.6617 unchanged. NC1 and NC2 were stopped by the user (finite cells without asymptotic content).
- **Format note for adoption.** Several cards use `kind: reduction`, which `build.py` rejects; use `kind: theorem`. Cards with an open card in `uses` must move it to `related`.

## Fixes to apply at adoption

Referee files list them: 05 (F1–F5), 06 (A3 wording, S32803 uses, S32805/S32806 descriptions), 07 (F1.1–F7.3), 08 (Cor 4 wording, Prop 5 hypotheses, S32898 "all", S32896 "near-optimal").
