# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee-s43190-s43191

## Referee report: S43190, S43191

Referee: fresh-context agent (not the prover), 2026-12-02.
Scope: cards S43190, S43191; proof in README sections 01 and 02;
scripts rank2_certificate.py, rank2_fidelity.py; literature arXiv:1808.00128 Sec. 6.

Method: every step redone by hand; the scripts were read line by line (not re-run;
the referee had no shell). The value $F(|0^4\rangle-|{+}^4\rangle)=3/8$ was re-derived
by hand through a Gauss-sum argument independent of the script (section (f)).

### (a) Lemma 1.2 pair normal form

Correct.
- The Dehaene-De Moor form $\gamma 2^{-k/2}\sum_y i^{l\cdot y}(-1)^{q(y)}|t+Ry\rangle$, $l\in\{0,1\}^k$ with $l\cdot y$ an integer sum and $q$ an $\mathbb F_2$-quadratic, covers every stabilizer state: for $x=t+Ry$ the function $i^{|l\wedge x|}$ expands, by $|a\oplus b|=|a|+|b|-2|a\wedge b|$, into a constant times $i^{l'\cdot y}(-1)^{q''(y)}$. Conversely every such function is realised (apply $S$, $Z$, $CZ$ to a subspace state).
- Non-orthogonality gives a nonzero amplitude at $0$, so $t\in\operatorname{im}R$. The reindexing identity is exact over $\mathbb Z$: $(y\oplus y_0)_j=y_j+y_{0,j}-2y_jy_{0,j}$, so $l\cdot(y\oplus y_0)=l\cdot y+l\cdot y_0-2\sum_jl_jy_{0,j}y_j$; the last term contributes $(-1)^{\text{linear}}$, absorbed in $q'$. Constants go into the global phase.
- $|\langle0^n|U_1\phi_2\rangle|=2^{-k/2}$ forces $k=d$.
- $x\mapsto Mx$ with $M\in GL_n(\mathbb F_2)$ is a CNOT circuit; $M$ with $MR=\binom{I_d}{0}$ exists since $R$ is injective (complete its columns to a basis). It fixes $|0^n\rangle$.
- $S^{-1}$ on qubit $j$ multiplies by $i^{-y_j}$, so the product over $l_j=1$ gives $i^{-l\cdot y}$ with the integer sum, as needed; $Z$ and $CZ$ remove $(-1)^{q}$ (with $q(0)=0$). All three gates are diagonal with entry $1$ at $|0\cdots0\rangle$, so $U\phi_1=\gamma_1|0^n\rangle$ is preserved exactly. The result is $|{+}^d\rangle|0^{n-d}\rangle$ up to phase.

### (b) Lemma 1.3(b)

Correct. $\Pi=I\otimes|0^m\rangle\langle0^m|$ is a product of Pauli projectors $(I+Z_j)/2$; each sends a stabilizer state to $0$, to itself, or to $2^{-1/2}$ times a stabilizer state. So $\Pi\phi=c\,\phi''\otimes|0^m\rangle$ with $|c|\le1$ (or $0$), and $\langle\phi|g\otimes0^m\rangle=\langle\Pi\phi|g\otimes 0^m\rangle=\bar c\langle\phi''|g\rangle$. With $\|g\otimes0^m\|=\|g\|$ this gives $\le$; $\ge$ is immediate. (a) is immediate because Cliffords permute stabilizer states.

### (c) Reduction, orthogonal and degenerate cases

Correct.
- $f\ne0$ and $\chi(f)\le2$ give $f=a\phi_1+b\phi_2$ (with $b=0$ allowed). If $ab=0$ or $\phi_1\parallel\phi_2$, $f$ is a nonzero multiple of a stabilizer state and $F=1$.
- Orthogonal: $\|f\|^2=|a|^2+|b|^2$ and $|\langle\phi_1|f\rangle|^2=|a|^2$, so $F\ge1/2$.
- Otherwise $|\langle\phi_1|\phi_2\rangle|=2^{-d/2}$ with $1\le d\le n$, and $Uf=(a\gamma_1|0^d\rangle+b\gamma_2|{+}^d\rangle)\otimes|0^{n-d}\rangle$, so $F(f)=G_d(z)$ with $z=b\gamma_2/(a\gamma_1)\in\mathbb C^\times$ by Lemma 1.3. The qubit placement is the one Lemma 1.2 produces, so no permutation is needed.

### (d) Lemma 1.4 and equality case

Correct. Recomputed: $\|g\|^2=s+2tr$, $N_0=|1+tz|^2$, $N_1=|t+z|^2$, $N_0+N_1=(1+t^2)s+4tr$.
- $r\ge0$: $(N_0+N_1)/2-\|g\|^2/2=(t^2s+2tr)/2\ge0$, so the ratio is $\ge\frac12>\frac{1-t}2$; no equality here.
- $r=-u<0$: the denominator $s-2tu\ge2|z|(1-t)>0$. With $a=(1+t^2)s$, $h'(u)=(4ta-8ts)/(2(s-2tu))^2=4ts(t^2-1)/(2(s-2tu))^2<0$ (recomputed, $s$ held fixed). With $u\le|z|\le s/2$, $h(u)\ge h(s/2)=(1-t)/2$.
- Equality forces $N_0=N_1$ and $u=s/2$, i.e. $u=|z|$ and $|z|=1$, so $z=-1$; there $N_0=N_1=(1-t)^2$, $\|g\|^2=2(1-t)$, ratio $(1-t)/2$.
- Consequence: $(1-t)/2>3/8$ iff $t<1/4$ iff $d\ge5$; at $d=4$, $G_4(z)\ge3/8$ and $G_4(z)=3/8$ forces $z=-1$. Correct.
- Wording nit: "with equality only at $z=-1$" is the equality case of the two-state lower bound; whether $G_d(-1)$ itself equals $(1-t)/2$ is a separate fact (it is, at $d=4$ by Prop. 1.6; the script suggests also at $d=5$). The proof uses it correctly.

### (e) SDP certificate logic and script

Logic: correct. For $c\ne0$, $\langle\phi|g\rangle=v_\phi c$, so $|\langle\phi|g\rangle|^2=c^\dagger M_\phi c$ with $M_\phi=\bar v_\phi v_\phi^T$, and $\|g\|^2=c^\dagger Gc$ ($t$ real). If $w\ge0$, $\sum w=1$ and $R=\sum w_\phi M_\phi-\mu G\succ0$, then $\max_\phi c^\dagger M_\phi c\ge\sum_\phi w_\phi c^\dagger M_\phi c>\mu\,c^\dagger Gc$. Only soundness of the pairs matters here (every pair used must come from a real stabilizer state), and it holds:
- $(k,h{=}1,s)$: the state $2^{-k/2}\sum_y f(y)|Ry\rangle$ with $f(0)=1$ has $\langle\phi|0^d\rangle=2^{-k/2}$ and $\langle\phi|{+}^d\rangle=\overline{2^{-(d+k)/2}s}$.
- $(k<d,h{=}0,s)$: a coset not containing $0$, any phase function, global phase irrelevant since $A=0$.
- `phase_sums`: $i^{(l\cdot y\bmod4)+2(c\cdot y+\sum Q_{ij}y_iy_j)}$ with $f(0)=1$; the lookup tables for $i^e$ are right. `exact` builds $A=h2^{-k/2}$, $B=2^{-(d+k)/2}(\mathrm{re}-i\,\mathrm{im})$; `a.H*a` is $\bar v^Tv$. Weights are rationalised and renormalised to sum exactly $1$; negative or tiny SDP weights are dropped, which is harmless.

Script issues (minor, no effect on the conclusion):
1. The test is `>= 0` for trace and determinant, which proves PSD, i.e. $G_d\ge3/8$, not $>3/8$. The strict claim (needed for the equality case of S43190) rests on the printed values, which are strictly positive: det $=0.0078$, $0.0117$, $0.0015$, trace $\ge0.083$. For a $2\times2$ Hermitian matrix, trace $>0$ and det $>0$ is PD, so the claim holds; the script should test `> 0`.
2. The signs are decided by 50-digit evaluation of exact elements of $\mathbb Q(\sqrt2)$, and the trace is passed through `nsimplify`, which may replace an exact number by a nearby identified one (tolerance about $10^{-15}$). With margins $\ge10^{-3}$ this is rigorous in substance, but "exact" overstates it slightly. Suggest dropping `nsimplify` and deciding the sign of $p+q\sqrt2$ exactly.
3. I did not re-run the script; the verdict relies on the quoted output for $d\le3$. The method is sound and the quoted numbers are plausible (relaxed values $\approx1/2,1/2,5/12$; the last matches S42214).

### (f) F(|0^4> - |+^4>) = 3/8

Correct; verified independently by hand. $\|w\|^2=2-2\cdot\frac14=\frac32$ and $16\cdot2^k|\langle\phi|w\rangle|^2=|4h-\bar s|^2=|4h-s|^2$. The script's enumeration is complete (every $(k,h)$, every $f$ with $f(0)=1$; see (a)), so its maximum is the true one.

Hand check. Write $f(y\oplus a)=f(y)f(a)(-1)^{B(a,y)}$ with $B(a,y)=\sum_jl_ja_jy_j+\beta_q(a,y)$ symmetric bilinear, and let $j=\dim\operatorname{rad}B$. If $s\ne0$ then $f\equiv1$ on the radical and $s=2^js'$ with $s'$ a nondegenerate sum on $m=k-j$ variables, $|s'|^2=2^m$, so $s'=u(1+i)^m$ with $u$ a unit. Taking the worst unit in each case:
- $k=4$: $s\in\{16\}\cup8(1\pm i)\cup\{\pm8,\pm8i\}\cup\{\pm4\pm4i\}\cup\{\pm4,\pm4i\}\cup\{0\}$ (for $m=1$, $s'=1+f(e)$ with $f(e)=\pm i$). Max $|4-s|^2=144$ at $s=16$ and $s=-8$.
- $k=3$: max $|4-s|^2=64<72$. $k=2$: max $36=9\cdot4$ at $s=-2$. $k=1$: max $16/2=8$. $k=0$: $9$.
- $h=0$, $k\le3$: $|s|^2/2^k\le2^k\le8$.

So $\max|4h-s|^2/2^k=9$, attained at $|0^4\rangle$, $|{+}^4\rangle$ and others, and $F(w)=\frac{9/16}{3/2}=\frac38$. Matches the script's output.

### (g) Equality characterisation in S43190

Correct. If $F(f)=3/8$, the orthogonal case ($\ge1/2$), $d\le3$ (strict, by (e) item 1), and $d\ge5$ ($\ge0.4116$) are excluded. So $d=4$ (hence $n\ge4$), and Lemma 1.4 forces $z=-1$, i.e. $f=a\gamma_1U^{-1}\big((|0^4\rangle-|{+}^4\rangle)\otimes|0^{n-4}\rangle\big)$. Conversely, such $f$ has $\chi\le2$, and $F=3/8$ by Lemma 1.3 and Prop. 1.6. Qubit placement is absorbed into the Clifford. Note that the "only if" direction depends on the strictness in (e) item 1.

### (h) S43191 against the paper

I read pp. 38-42 of the published version (Quantum 3, 181).
- Definition 9: $F_m(\phi)=2^{-m/2}\max_{\Pi\in S_{n,m}}\langle\phi|\Pi|\phi\rangle$, $S_{n,m}$ the stabilizer projectors of trace $2^m$; aligned means $F_m\le F_0$ for all $m$; $F_0=F$. The README quotes this correctly.
- Theorem 5, first part: aligned $\phi,\psi$ give aligned $\phi\otimes\psi$ and $F(\phi\otimes\psi)=F(\phi)F(\psi)$. Corollary 1: the $L$-fold product. Quoted correctly.
- I re-checked the proof of Theorem 5: (142) is Cauchy-Schwarz over $\delta$; in (145) one bounds $\langle\psi|\sum_\beta\Pi^B_{\beta\gamma}|\psi\rangle$ by its maximum over $\gamma$ and uses alignment at rank $2^{b+d}$ (this is a $Z$-type stabilizer projector), then alignment of $\phi$ at rank $2^{a+c+d}$; total $2^{(a+b+c)/2}F_0F_0$ with $m=a+b+c$. Sound, given Lemma 9 / Corollary 2 (cited from Bravyi-Fattal-Gottesman, not re-checked).
- Lemma 11 proof: $\sum_{P\ne I}\langle\omega|P|\omega\rangle^2=2^m-1$ for pure $\omega$, a sign choice gives (152), and $\Pi''=\frac12(I+P)\otimes|0\rangle\langle0|^{\otimes(n-m)}$ gives $F_{m-1}\ge2^{-1/2}(1+\langle P\rangle)F_m$. The factors $1.115$, $1.141$, $1.076$ are recomputed and are $\ge1$. (At $m=4$ the product would be $0.946$, which is why Corollary 4 is needed.)
- Corollary 4: for $m\ge4$, $F_m\le2^{-m/2}\le1/4\le F_0$ (normalised $\psi$), with Lemma 11 for $m\le3$. Correct. The paper states everything for normalised states; $F_m$ and alignment are invariant under scaling, so applying them to unnormalised $f$ through $f/\|f\|$ is harmless.

Proof of Theorem 2.1:
1. $F\ge3/8>1/4$ (S43190) gives alignment by Corollary 4; Corollary 1 gives the product formula. Correct.
2. $w^{\otimes L}$ is a sum of $2^L$ product stabilizer states, so $\chi\le2^L$. $F(w^{\otimes L})=(3/8)^L$ by part 1 and Prop. 1.6. For unit $\psi=\sum c_i\phi_i$: $1=\sum_ic_i\langle\psi|\phi_i\rangle\le\|c\|_1\sqrt{F(\psi)}$, so $\xi(\psi)\ge1/F(\psi)$. With $\xi$ of S2301 ($=\Lambda_S^2$, homogeneous of degree 2), $\xi(w^{\otimes L})\ge\|w\|^{2L}/F(w^{\otimes L})=(8/3)^L\|w\|^{2L}$. Correct. (Consistent with S42214's Prop. B10, $\xi(w)=\frac83\|w\|^2$.)
3. $(3/8)^L\ge A^{-1}\chi(w^{\otimes L})^{-C}\ge A^{-1}2^{-CL}$ uses $C>0$, which S43021 assumes; letting $L\to\infty$ gives $C\ge\log_2(8/3)$. For $k\ge1$, $L=\lfloor\log_2k\rfloor$ gives $\chi(w^{\otimes L})\le2^L\le k$, so $\mathcal S_{\rm opt}(k)\ge(8/3)^L\ge(8/3)^{\log_2k-1}=\frac38k^{\log_2(8/3)}$. At $k=1$ ($L=0$) the bound is $\mathcal S_{\rm opt}(1)\ge1$, which holds for any stabilizer state. "Monotonicity" is not really needed, since $w^{\otimes L}$ is directly admissible; harmless. Correct.

Calibration $\theta=\log_2(4-2\sqrt2)=0.2284$, $\theta/0.07=3.26$: recomputed, correct.

### Statements versus proofs

S43190: the Statement says exactly what is proved, including the equality case (which needs the strict inequality at $d\le3$; see (e)). The Description's "true minima $0.789$, $0.622$" are numerical (Nelder-Mead), and "$5/12$" at $d=3$ is exact as an upper bound (S42214) but only numerical as a minimum (SDP value $0.4166617$ is a float). These are not in the Statement; they should be labelled "numerical".

S43191: the Statement is proved as written. One overclaim, in the Description and in README Calibration bullet 4, not in the Statement:
- The Description says: "A superpolynomial counterexample to [[S43021]] cannot come from tensor products of aligned states ... their fidelity is multiplicative, so the degree stays bounded by $\log_2(1/F)$ over the amortised rank rate." This is not proved and is open in general. For aligned $\psi$, $F(\psi^{\otimes m})=F(\psi)^m$, and the degree is $m\log_2(1/F(\psi))/\log_2\chi(\psi^{\otimes m})$. That is bounded only if $\chi(\psi^{\otimes m})$ grows exponentially, i.e. the amortised rank rate is positive.
- For $\psi=|T\rangle$, which is aligned, positivity of that rate is essentially the project's goal and is open. If $\chi(T^{\otimes m})$ were subexponential, $T^{\otimes m}$ would be exactly a superpolynomial counterexample to S43021.
- So products of aligned states are where FID_poly has teeth, not where it is safe. The sentence must be restricted to products whose amortised rank rate is positive (for example rank-2 vectors whose tensor powers have $\chi$ growing as $2^{\Omega(m)}$, which is not known either), or removed. README Calibration bullet 4 ("A superpolynomial adversary for [[S43021]] must use states that are not aligned ... or families that are not products at all") must be fixed the same way.

Unchecked side claims (outside both Statements): the previous floor "1 (Kerdock, S41480(1))".

### Verdicts

Required fixes.

S43190:
1. `rank2_certificate.py`: test `> 0` (strict) for trace and determinant. Preferably also drop `nsimplify` and decide signs exactly in $\mathbb Q(\sqrt2)$. The README's "the trace and the determinant are positive" is then literally what is checked.
2. Description and README Prop. 1.5: label the minima $0.7887$, $0.6220$ (and $5/12$ as a minimum) as numerical.

S43191:
3. Description ("Meaning for adversaries") and README Calibration bullet 4: drop the claim that counterexamples to S43021 cannot come from products of aligned states, or condition it on a positive amortised rank rate, noting that this is open even for $T$.

- S43190: Correct with minor fixes
- S43191: Correct with minor fixes
