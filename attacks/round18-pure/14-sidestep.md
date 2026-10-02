# Route 14 (round 18): sidesteps (catalysts, postselected targets, Clifford-orbit Waring)

Started 2026-09-19. Pure math, no computation.

## Plan

1. (a) Postselected / Clifford-equivalent targets $\Psi_N$ with $\langle s\rvert\Psi_N=T^{\otimes n}$: decide exactly what they can and cannot buy.
2. (b) Catalysts $R$: the literal tensor-power trick, then the *catalysed heterogeneous recursion* $T^{\otimes n}\otimes R=\sum_jF_j(T^{\otimes m_j}\otimes R)$. Rate formula, and which of the README obstructions (counting test, complement bound, Fibonacci kill) survive a catalyst.
3. (c) Waring identities over the Clifford orbit of $T$ with site-dependent points. Classify the cheap groupings (Pauli-orbit sums, two-term pieces) and check them against route 14 of round 16 and the complement bound.
4. Verdict.

## Entry 1 (2026-09-19): (a) postselected targets are the original problem

**Lemma 1.1 (monotonicity under stabilizer maps, Proved).** If $F$ is a stabilizer map (Choi state stabilizer; this includes Cliffords, adjoining stabilizer ancillas, and postselection $\langle s\rvert$ on stabilizer bras) and $F(\Psi)=v$, then $\chi(v)\le\chi(\Psi)$.

*Proof.* $F$ sends each stabilizer state to a multiple of a stabilizer state or to $0$; apply it termwise to an optimal decomposition of $\Psi$. $\square$

**Proposition 1.2 (Proved).** Let $\alpha^*=\lim\frac1n\log_2\chi(T^{\otimes n})$ (exists by submultiplicativity). For any family $\Psi_{N(n)}$, $N=n+k(n)$, with $F_n(\Psi_{N})=T^{\otimes n}$ for stabilizer maps $F_n$:
$$\liminf_n\tfrac1n\log_2\chi(\Psi_{N(n)})\ \ge\ \alpha^* ,$$
with equality for $\Psi_N=T^{\otimes n}$. So the "postselected target" class has the **same** optimal rate; it is a change of search space, never of the answer. In particular no $\Psi$ with $k=o(n)$ or $k=\varepsilon n$ can have a better rate *per output $T$* than $T^{\otimes n}$ itself; a rate $\beta$ per input qubit gives $\alpha\le\beta(1+k/n)$, which is only useful if $\beta(1+\varepsilon)<0.3963$.

*Remark (what the class does contain).* QPG itself is of this form: $\Psi=T^{\otimes a}\otimes\mathrm{cat}_6^{\otimes t}$, $F=$ product of $\langle\mathrm{cat}_2\rvert$ bras, $k=2t$ extra qubits, $\beta=\log_23/6$ per input qubit on the cat part, $\alpha=\beta\cdot6/4$. Code states (routes 03/10 of round 16), gluing networks (round 16 routes 06, 14) and the heterogeneous recursions of the README are all instances. So (a) is not a new object; its value is purely heuristic (a cheaper-looking $\Psi$ to search), and every structured $\Psi$ family studied so far (cats, code states, symmetric Waring pieces, Young blocks) is already capped at or above QPG. **Nothing to gain here beyond the known catalogue (Proved as a reduction).**

## Entry 2 (2026-09-19): (b) catalysts; catalysed heterogeneous recursions

**Lemma 2.1 (catalysts are neutral for the rate, Proved).** For every nonzero state $R$ on $r$ qubits,
$$\chi(T^{\otimes n})\ \le\ \chi(T^{\otimes n}\otimes R)\ \le\ \chi(R)\,\chi(T^{\otimes n}).$$
*Proof.* Some computational bra $\langle y\rvert$ has $\langle y\vert R\rangle\ne0$, and $(I\otimes\langle y\rvert)(T^{\otimes n}\otimes R)=\langle y\vert R\rangle T^{\otimes n}$; apply Lemma 1.1. The upper bound is the product decomposition. $\square$

So every $R$ is "removable by a stabilizer bra", and the literal tensor-power trick of the prompt changes nothing: $\chi(T^{\otimes n}\otimes R)\le C2^{\alpha n}$ iff $\chi(T^{\otimes n})\le C'2^{\alpha n}$. **(b) in its literal form is empty (Proved).** The catalyst can only matter through *which identities exist*.

**Definition (catalysed recursion).** A catalyst $R$ ($r$ qubits) and stabilizer maps $F_j:(m_j+r)\to(n+r)$ qubits with
$$T^{\otimes n}\otimes R=\sum_{j=1}^kF_j\big(T^{\otimes m_j}\otimes R\big),\qquad d_j=n-m_j\ge1. \tag{C}$$
Put $f_R(m)=\chi(T^{\otimes m}\otimes R)$.

**Proposition 2.2 (rate, Proved).** (C) implies $f_R(N+n)\le\sum_jf_R(N+m_j)$ for all $N\ge0$, hence $\chi(T^{\otimes N})\le f_R(N)=O(\lambda^N)$ with $\sum_j\lambda^{-d_j}=1$ (same rate formula as README Prop. 1.1).
*Proof.* Tensor (C) with $T^{\otimes N}$ on the left; $F_j\otimes I$ is a stabilizer map. $\square$

(C) with $R=1$ is README's framework, and (C) with $R=T^{\otimes K}$ is a direct heterogeneous identity at size $n+K$ with the same savings. So catalysed recursions contain the heterogeneous ones, and a priori strictly more. Note that by round 16 route 07 (uniform fixed-map recursions $=\nu_w$, $\nu_w(T^{\otimes(w+b)})=\nu(T^{\otimes(b+1)})$ for $b\le4$), **the catalyst $T^{\otimes K}$ buys nothing for uniform patterns with $b\le4$, for any $K$** (Proved there, 90-93%).

**Lemma 2.3 (WLOG the catalyst is Pauli-free, Proved).** Call $R$ Pauli-free if no signed Pauli $\sigma Q\ne\pm I$ satisfies $\sigma QR=R$. If $R$ is fixed by a maximal independent commuting set of $s$ signed Paulis, then $R=C(\ket{0^s}\otimes R')$ with $C$ Clifford and $R'$ Pauli-free, and (C) for $R$ is equivalent to (C) for $R'$ with maps $F'_j=(I\otimes\langle0^s\rvert C^\dagger)\,F_j\,(I\otimes C(\cdot\otimes\ket{0^s}))$; $f_R=f_{R'}$.
*Proof.* Standard: conjugate the stabilizing group to $\langle Z_1,\dots,Z_s\rangle$. If $R'$ were fixed by some $P'\ne\pm I$, then $R$ would be fixed by $C(I\otimes P')C^\dagger$, independent of the others, contradicting maximality. The maps $F'_j$ are compositions of stabilizer maps. $\square$

**Lemma 2.4 (catalysed Pauli projections, Proved).** Let $R$ be Pauli-free, $n\ge3$, and $\sigma Q=\sigma\,Q_T\otimes Q_R$ a signed Pauli on the $n+r$ qubits ($Q_T,Q_R$ Hermitian), $Q\ne I$.
1. If $Q_T=I$: $\chi(\Pi_{\sigma Q}(T^{\otimes n}\otimes R))\ge\chi(T^{\otimes n})$.
2. If $Q_T$ has weight $1\le w\le n-1$, or full weight with at least two $X/Y$ sites: $\chi(\Pi_{\sigma Q}(T^{\otimes n}\otimes R))\ge f_R(n-2)$.
3. If $Q_T=Z^{\otimes n}$ or $Q_T$ is full weight with exactly one $X/Y$ site: $\ge c_n=\chi(\mathrm{cat}_n)$.

*Proof.* (1) $\Pi_{\sigma Q}(T^{\otimes n}\otimes R)=T^{\otimes n}\otimes\Pi_{\sigma Q_R}R$ and $\Pi_{\sigma Q_R}R\ne0$ because $-\sigma Q_R$ does not fix $R$; a computational bra on the $R$ register with nonzero overlap leaves $T^{\otimes n}$.
(2a) Full weight, two $X/Y$ sites $j,k$: by $K=(X+Y)/\sqrt2$ ($KT=T$) make them $X_jX_k$; README Lemma 3.1 goes through verbatim with $Q_r$ now a Pauli on the remaining $n-2$ $T$-qubits **and** the $R$ register: $\langle00\rvert_{jk}\Pi_{\sigma Q}(T^{\otimes n}\otimes R)=\tfrac1{\sqrt2}e^{i\sigma\pi Q_r/4}(T^{\otimes(n-2)}\otimes R)$, a Clifford image, rank $f_R(n-2)$.
(2b) Weight $1\le w\le n-1$ on the $T$ register: take $j\in\mathrm{supp}\,Q_T$, $k\notin\mathrm{supp}\,Q_T$ and the stabilizer bra $\langle\beta\rvert=\bra{01}-\bra{10}$ on $(j,k)$. It kills $T\otimes T$ (both amplitudes are $\omega$), while $\langle\beta\vert(PT\otimes T)\rangle\ne0$ for $P=Z$ ($\omega+\omega=2\omega$), $P=X$ ($XT=\omega\ket0+\ket1$: $\omega\cdot\omega-1=i-1$), $P=Y$ (same up to $K$). Hence $\langle\beta\rvert_{jk}\Pi_{\sigma Q}(T^{\otimes n}\otimes R)=c\,\sigma\,Q'(T^{\otimes(n-2)}\otimes R)$ with $c\ne0$ and $Q'$ the rest of $Q$: rank $f_R(n-2)$. (This is route 20's Lemma R, re-derived by hand; the $R$ register is a spectator.)
(3) Take an eigenbasis of $Q_R$ (a stabilizer basis) and a basis bra $\langle b\rvert$ with $\langle b\vert R\rangle\ne0$, $\langle b\rvert Q_R=\varepsilon\langle b\rvert$. Then $\langle b\rvert\Pi_{\sigma Q}(T^{\otimes n}\otimes R)=\langle b\vert R\rangle\,\Pi_{\sigma\varepsilon Q_T}T^{\otimes n}$, which has rank $\ge c_n$ by README Lemma 3.2 (both signs). $\square$

**Theorem 2.5 (catalysed complement bound, Proved).** Let $R$ be Pauli-free, $T^{\otimes n}\otimes R=A+B$, and let $A$ be fixed by a group $G$ of commuting signed Paulis with $\dim G\ge2$. Then
$$\chi(B)\ \ge\ \min\big(f_R(n-2),\ \chi(T^{\otimes n})\big),$$
unconditionally. Moreover $\chi(B)\ge f_R(n-2)$ unless some element of $G$ acts on the catalyst alone ($Q_T=I$).
*Proof.* For $\sigma Q\in G$, $\Pi_{-\sigma Q}(T^{\otimes n}\otimes R)=\Pi_{-\sigma Q}B$ and a Pauli projection does not raise $\chi$; use Lemma 2.4 on a well-chosen element. If some element has $Q_T=I$, case 1 gives $\ge\chi(T^{\otimes n})$. Otherwise the $T$-part map is injective on $G$ mod signs (two elements with equal $T$-part multiply to one with $Q_T=I$), so there are $\ge3$ distinct non-identity $T$-parts closed under products; by the product rule of README Thm 3.3 ($Z^{\otimes n}$ times a full-weight single-$X/Y$ string has weight 1; two full-weight single-$X/Y$ strings multiply to a $b=2$ string or to weight $\le1$), at most two of them are exceptional, so some element falls in case 2. $\square$

(Correction during writing: a first version had a vacuous "unless" clause with the weaker bound $c_n$; the case-1 bound $\chi(T^{\otimes n})$ always covers it.) So the **only escape from the $f_R(n-2)$ bound is a fixing group containing elements that act on $R$ alone** (and then the bound is $\chi(T^{\otimes n})$ from case 1 instead).

**Corollary 2.6 (what a catalyst can and cannot relax, Proved).** In (C) with $R$ Pauli-free, a term with $d_j\ge2$ is fixed by $\ge d_j$ independent Paulis (normal form of $F_j$), so
$$\sum_{i\ne j}f_R(n-d_i)\ \ge\ \min\big(f_R(n-2),\ \chi(T^{\otimes n})\big).$$
Since $f_R$ is nondecreasing ($\langle0\rvert T=1$), for the **Fibonacci pattern $\{2,4\}$** this reads $f_R(n-4)\ge\min(f_R(n-2),\chi(n))$: either the plateau $f_R(n-4)=f_R(n-3)=f_R(n-2)$, or $f_R(n-4)\ge\chi(n)$. Tensoring (C) with $T^{\otimes N}$ gives a catalysed identity at size $n+N$, so this must hold for **all** sizes $M\ge n$. A plateau at every $M$ would make $f_R$ bounded, impossible. Hence:

**Corollary 2.7 (Proved).** A catalysed Fibonacci identity forces $f_R(M-4)\ge\chi(T^{\otimes M})$ for infinitely many $M$, and at those $M$ the $d=2$ term's fixing group must contain an element $I_T\otimes Q_R$ acting on the catalyst alone (otherwise the bound $f_R(M-2)>f_R(M-4)$ applies). In words: **the catalyst must carry at least four $T$-qubits' worth of rank at every such level, and the greedy term must dump an ancilla check into the catalyst.** For $R=1$ and $R=T^{\otimes K}$ this is impossible (README's kill, since then the Lemma 2.4 bounds hold with $\chi(n+K-2)$), but for a general Pauli-free $R$ with $\chi(R)\ge\sup_M\chi(M)/\chi(M-4)$ it is **not excluded** by any tool in the repo.

Comment. This is the honest content of the "catalyst version of heterogeneous recursion": the exact small-$n$ kills of the README (counting test $\chi(n)\le\sum\chi(n-d_j)$, Fibonacci, $\{1,6\}$, $\{2,6,6\}$, ...) all use exact values of $\chi$ and are **not catalyst-robust**; Lemma 2.4 / Thm 2.5 are the catalyst-robust part, and they lose exactly the case "check on the catalyst alone". Heuristic: with $\chi(M)\approx C\mu^M$ the relaxation is a factor $\le\chi(R)$, which never changes an exponent by itself, so a catalyst can at best *enable* an identity that fails at small $n$ for arithmetic reasons.

**Corollary 2.8 (the catalyst must be a 4-$T$ resource, Proved).** At a level $M$ as in Cor. 2.7 (catalysed Fibonacci), let $I_T\otimes\sigma Q_R$ fix the $d=2$ term $A_1$. Then $\Pi_{-\sigma Q}(T^{\otimes M}\otimes R)=T^{\otimes M}\otimes\Pi_{-\sigma Q_R}R$ equals $\Pi_{-\sigma Q}A_2$, $A_2=F_2(T^{\otimes(M-4)}\otimes R)$. Applying a computational bra on the catalyst register with nonzero overlap with $\Pi_{-\sigma Q_R}R$:
$$T^{\otimes M}=G\big(T^{\otimes(M-4)}\otimes R\big)\qquad\text{for a stabilizer map }G .$$
So $R$ must convert, together with $M-4$ copies of $T$, into $M$ copies by stabilizer operations with postselection. Monotones then bound $R$ from below: $\chi(T^{\otimes M})\le f_R(M-4)\le\chi(R)\chi(T^{\otimes(M-4)})$. (Self-correction: I first wrote $\xi(R)\ge\xi(T)^4$ for the stabilizer extent; that is **not justified**, because $G$ inherits the arbitrary scalar of $F_2$ and extent is only monotone under norm-nonincreasing maps. Only the rank statement stands.) **Heuristic reading:** a catalysed Fibonacci step is "spend a catalyst worth $\ge4$ $T$'s to save 2 or 4", i.e. the catalyst is a hidden copy of $T^{\otimes4}$ (or something at least as magic), which is exactly the $R=T^{\otimes K}$ case where the README kill applies. I could not close the gap between "at least as magic as $T^{\otimes4}$" and "equal to $T^{\otimes4}\otimes$junk" by hand; this is the one open lever of (b).

## Entry 3 (2026-09-19): (c) Waring over the Clifford orbit of $T$, beyond symmetric

**Lemma 3.1 (every term costs full price, Proved).** For single-qubit Cliffords $C_i$, $\chi(\bigotimes_iC_iT)=\chi(T^{\otimes n})$. So in any identity $T^{\otimes n}=\sum_kc_k\bigotimes_iC_{k,i}T$ the gain must come entirely from grouping terms into cheap pieces.

**Proposition 3.2 (the $Z$-orbit Waring class is the original problem, Proved).** Every stabilizer decomposition $T^{\otimes n}=\sum_jc_js_j$ is a Waring identity over the $Z$-Pauli orbit $\{Z^aT^{\otimes n}:a\in\mathbb F_2^n\}$, grouped into pieces $c_js_j$; conversely every such grouping with stabilizer pieces is a stabilizer decomposition.
*Proof.* $T^{\otimes n}$ has no zero amplitude, so $s_j=h_j\cdot T^{\otimes n}$ pointwise with $h_j(x)=s_j(x)\,\omega^{-\lvert x\rvert}$. Expanding $h_j=\sum_a\hat h_j(a)(-1)^{a\cdot x}$ gives $c_js_j=\sum_a c_j\hat h_j(a)\,Z^aT^{\otimes n}$, a combination of products of $T$ and $ZT$. $\square$
The same holds for the full Pauli orbit (the prompt's $T$, $ZT$, $\overline T\propto XT$ mixtures): $\mathrm{span}\{PT^{\otimes n}\}=\{MT^{\otimes n}\}$ is everything. **So (c) is not a restriction; it is a re-bookkeeping of the original problem, and all content is in the grouping rule.**

**The natural grouping rules and their status.**
1. *Character sums over an abelian Pauli group* $G$: $\sum_{g\in G}\chi(g)\,gT^{\otimes n}=\lvert G\rvert\,\Pi_{G,\chi}T^{\otimes n}$, a (twisted) code state. Pieces of this kind are capped by round 16 routes 03/10 (code states reduce to $\mathrm{cat}_{d+2}$ / $T^{\otimes d}$), and any piece with $\dim G\ge2$ forces its complement to rank $\ge\chi(n-2)$ (README Thm 3.3). One-dimensional $G$ gives $\Pi_{\pm Q}T^{\otimes n}$, rank $\ge\min(c_n,\chi(n-2))$ (README Lemma 3.2), so two such pieces already cost $\ge2\min(c_n,\chi(n-2))$; with $\chi(n)\approx C\mu^n$, $\mu\le3^{1/4}$, and $c_n\ge\chi(n)/2$ this is $\ge\chi(n)\min(1,2\mu^{-2})\ge\chi(n)$ asymptotically (a one-shot count, Heuristic as a recursion statement: code-state pieces are not images of smaller $T$-powers, so they feed no recursion except through cat gluing, which is QPG). No gain.
2. *Galois orbits* ($\omega\mapsto\omega^3,-\omega,\bar\omega$ send $T\mapsto ST,ZT,\overline T$ sitewise): the Galois trace is $4Q_n$ (round 16 route 14, dominated by cat).
3. *Global Clifford orbits* $\sum_kc_k(C_kT)^{\otimes n}$: round 16 route 14 (Theorem 7, Cor. 9), capped at QPG.

**Proposition 3.3 (two-term pieces, Proved for $\lambda\in\mathbb Q(i)$).** Let $P=\bigotimes_iu_i+\lambda\bigotimes_iv_i$ with $u_i,v_i$ H-type. Sites with $u_i\propto v_i$ factor out as a product of $T$'s (Clifford), so $P\cong T^{\otimes a}\otimes P_B$. If all remaining sites are antipodal pairs ($v_i\propto Z u_i$ after a local Clifford fixing $u_i=T$), then $P_B\propto T^{\otimes b}+\lambda'(ZT)^{\otimes b}=(1+\lambda')\mathrm{cat}_b+\omega(1-\lambda')D_b$. For $\lambda'\in\mathbb Q(i)\setminus\{\pm1\}$ both Galois parts are nonzero $\mathbb Q(i)$-multiples of $\mathrm{cat}_b$, $D_b$, so README Lemma 2.1 gives $\chi(P_B)\ge\chi(\mathrm{cat}_b+\omega D_b)=\chi(T^{\otimes b})$: **no saving at all**; the only cheap antipodal two-term pieces are the cats ($\lambda'=\pm1$). Mixed-angle pieces ($90^\circ$ or $120^\circ$ sites, i.e. $v_i\propto Su_i$ or $\propto Fu_i$-type) are symmetric-type pieces on each angle class; in the fully symmetric case round 16 route 14 gives $\chi_{\rm sym}=4,5$ at $m=6$ (worse than cat). (Heuristic: mixing angle classes does not help, since a bra on a $90^\circ$ site cannot kill either branch, stabilizer bras never annihilate H-type states.)

So (c) reduces to "find a non-symmetric, non-character grouping", which is literally the search for a good stabilizer decomposition. **Nothing new beyond the known catalogue (Proved as reductions; Prop. 3.3 is a small new exact fact).**

## Entry 4 (2026-09-19): what a winning catalysed identity would have to look like

Putting Thm 2.5 and Cor. 2.7/2.8 together, for any catalysed pattern that beats QPG (all such patterns have a term with $d_j\le4$; by README's heuristic the dangerous ones have $d=2,3$ terms):
- the catalyst is WLOG Pauli-free (Lemma 2.3);
- every greedy term ($d_j\ge2$) whose complement is lighter than $f_R(n-2)$ has a fixing group whose $T$-parts lie in $\{I\}\cup\mathcal E$ and which contains a check $I_T\otimes Q_R$ on the catalyst alone;
- such a check turns the complement into a stabilizer-map conversion $T^{\otimes n}=G(T^{\otimes m_i}\otimes R)$ from the lighter terms, so $R$ must be at least "$d$ $T$'s worth" of rank-resource at every level.

The shape is therefore: **the catalyst absorbs the greedy term's ancilla and is regenerated by the other terms.** No explicit instance found. The obvious candidates fail: $R=T^{\otimes K}$ (README kill applies at size $n+K$), $R$ = code states / cats (not Pauli-free; after Lemma 2.3 they become phase-gadget states $T^{\otimes(a-1)}$ + one parity gadget, and a check on $R$ alone must then be a Pauli stabilizer of that gadget state, of which there are none, so the escape is unavailable and Thm 2.5 case 2 applies with $f_R$; the question becomes an ordinary heterogeneous identity with a cat side-register, which I could not construct).

## Verdict

- **(a) postselected / Clifford-equivalent targets (Proved reduction):** by monotonicity (Lemma 1.1) the class has exactly the same optimal rate as $T^{\otimes n}$; QPG, code states, gluing networks and heterogeneous recursions are all instances. Nothing new to gain.
- **(b) catalysts:** literal tensor-power trick is empty ($\chi(T^{\otimes n})\le\chi(T^{\otimes n}\otimes R)\le\chi(R)\chi(T^{\otimes n})$, Proved). The genuine object is the **catalysed recursion** $T^{\otimes n}\otimes R=\sum_jF_j(T^{\otimes m_j}\otimes R)$ (same rate formula, strictly contains README's framework). New Proved results: WLOG $R$ Pauli-free (2.3); catalysed Pauli projection bounds (2.4, Lemma R and $XX$-contraction with $R$ as spectator); **catalysed complement bound** $\chi(B)\ge\min(f_R(n-2),\chi(n))$ (2.5). Consequence: README's exact kills (Fibonacci $\{2,4\}$, $\{1,6\}$, ...) are **not catalyst-robust**; a catalysed Fibonacci survives only if, infinitely often, the greedy term's ancilla check acts on the catalyst alone and $T^{\otimes M}$ is a stabilizer image of $T^{\otimes(M-4)}\otimes R$ (2.7, 2.8). Open, no instance.
- **(c) Clifford-orbit Waring (Proved reduction):** the $Z$-orbit (and Pauli-orbit) Waring class *is* the stabilizer-rank problem (Prop 3.2); character groupings are code states (capped), Galois/global-Clifford groupings are round 16 route 14 (capped); antipodal two-term pieces with $\lambda\in\mathbb Q(i)\setminus\{\pm1\}$ cost the full $\chi(T^{\otimes b})$ (Prop 3.3, new small fact).
- **No exponent improvement.** Confidence in the proved statements: 90% (Lemma 2.4(2b) re-derives route 20's Lemma R by hand; Thm 2.5 relies on README Lemma 3.2). Confidence that sidesteps (a)/(c) can beat QPG: ~0% beyond the original problem; (b) catalysed recursions: under 3%, but it is the one framework in which the small-$n$ kills genuinely weaken.

**Small computations that would settle things.** (1) For Pauli-free $R$ on $r\le3$ qubits and $n\le6$: does any catalysed identity with pattern $\{2,4\}$ or $\{4,5,5\}$ exist? This is a joint-rank / subspace search like round 13's $\nu$ machinery with $f_R$ in place of $\chi$. (2) Is there a Pauli-free $R$ and stabilizer map $G$ with $G(T\otimes R)=T^{\otimes5}$ and $\chi(T^{\otimes m}\otimes R)<\chi(T^{\otimes(m+4)})$ for some $m$? (The necessary condition of Cor. 2.8 combined with a strict rank saving.)
