# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s42901-s42902

## Referee report on S42901 and S42902

I am a fresh-context referee; I did not write the proofs or the cards refereed here.

Scope: the `## Statement` of S42901 and S42902, Section 4 of `README.md#01-merge-bound` (Propositions 2 and 3), and the factual claims in the Description of S42900. Sections 1 to 3 (Theorem 1) were not refereed. Cards read: S41671, S41800, S39565, S2300, S2301, S2305, S4550, S41819.

### S42901

Statement: if CAP_gamma (S42900) holds with $\gamma<\frac12$ and $C$, then for every $0<\delta<1$ and $0<\epsilon<\frac1\gamma-2$, $\chi_\delta(T^{\otimes m})\ge m^{2+\epsilon}$ for large $m$; hence S41800.

Checks.

1. *Constants.* $L=m\log_2(1/F)=m\log_2\xi>0$ and $F^m=2^{-L}$. The hypothesis forces $C>0$: for $n=1$ the span $W=\mathbb C^2$ has $\mathrm{cap}_W=1$, so $f^*(2)\ge1/F>1$ and $0<\log_2f^*(2)\le C2^\gamma$. (Also $f^*(d)\ge1$ for every $d$, so $\log_2f^*$ is a nonnegative real; $f^*(d)<\infty$ by S2305(1).)
2. *Case 1, $Cd^\gamma\le L/2$.* $W$ is an $m$-qubit stabilizer span of dimension exactly $d$, so by the definition of $f^*$, $\mathrm{cap}_W\le f^*(d)F^m\le2^{Cd^\gamma}2^{-L}\le2^{-L/2}$, and $\varrho(W)=d/\mathrm{cap}_W\ge2^{L/2}$ since $d\ge1$. Correct.
3. *Case 2, $Cd^\gamma>L/2$.* With $C>0$ and $\gamma>0$, $d^\gamma>L/(2C)$ gives $d>(L/2C)^{1/\gamma}$, and $\varrho(W)\ge d$ because $\mathrm{cap}_W\le\|T^{\otimes m}\|^2=1$. Correct for $\gamma>0$ (see the fix below for $\gamma\le0$).
4. *$\varrho_m$.* $\varrho_m$ (S41671) is a minimum over spans with positive capture, each of which falls in one case, so $\varrho_m\ge\min(2^{L/2},(L/2C)^{1/\gamma})$. The second term is polynomial in $m$ and the first exponential, so for large $m$ the minimum is $(m\log_2\xi/2C)^{1/\gamma}$. Correct.
5. *Final inequality.* S41671's Statement gives $(1-\delta^2)\varrho_m\le\chi_\delta(T^{\otimes m})$ for every $m\ge1$, $0<\delta<1$ (the citation matches; that bound in S41671 is unconditional). So $\chi_\delta(T^{\otimes m})\ge(1-\delta^2)(\log_2\xi/2C)^{1/\gamma}m^{1/\gamma}$. If $2+\epsilon<1/\gamma$, then $m^{1/\gamma-2-\epsilon}\to\infty$ swallows the constant $(1-\delta^2)(\log_2\xi/2C)^{1/\gamma}>0$, so $\chi_\delta\ge m^{2+\epsilon}$ for $m\ge m_0(\delta,\epsilon,C,\gamma)$. Correct. The range of $\epsilon$ is nonempty exactly when $0<\gamma<\frac12$.
6. *"In particular S41800".* S41800 asks for some $\delta\in(0,1)$ and some $\epsilon>0$; take any $\delta$ and $\epsilon=\frac12(\frac1\gamma-2)$. Correct for $0<\gamma<\frac12$.

*The case $\gamma\le0$.* The Statement allows any $\gamma<\frac12$, as does S42900. For $\gamma<0$ the interval $0<\epsilon<\frac1\gamma-2$ is empty, and for $\gamma=0$ the expression $1/\gamma$ is undefined, so the main clause is vacuous or ill-formed and "in particular S41800" does not follow from it as written. The proof's Case 2 also breaks for $\gamma<0$ (raising to the power $1/\gamma$ reverses the inequality). The implication itself is fine: since $C>0$ (item 1) and $d^\gamma\le d^{\gamma'}$ for $d\ge1$, $\gamma\le\gamma'$, CAP_gamma with $\gamma\le0$ implies CAP_{gamma'} with the same $C$ for every $\gamma'\in(0,\frac12)$, and then the argument above gives S41800. (Directly: for $\gamma\le0$, $Cd^\gamma\le C<L/2$ for large $m$, Case 2 is empty, and $\varrho_m\ge2^{L/2}$.)

Fixes (minor, no change to the mathematics):
- (a) In the proof (and preferably the Statement), add one sentence: "We may assume $0<\gamma<\frac12$: the hypothesis forces $C>0$ (as $f^*(2)\ge1/F>1$), so CAP_gamma for $\gamma\le0$ implies CAP_{gamma'} for every $\gamma'\in(0,\frac12)$." Since the Statement is immutable, either record this in the Description/History (the clause "for every $0<\epsilon<1/\gamma-2$" is then read with $\gamma$ replaced by $\max(\gamma,\gamma')$), or deprecate and restate with "$0<\gamma<\frac12$" plus the remark. The "in particular S41800" clause is true for every $\gamma<\frac12$.
- (b) Proposition 2 in the proof file writes "$\epsilon<1/\gamma-2$" without $\epsilon>0$; harmless, but match the card.

Verdict: Correct with minor fixes (a) the case $\gamma\le0$ needs the one-line reduction to $\gamma>0$ (using $C>0$); (b) cosmetic.

### S42902

Statement: $f^*(d)\le\mathcal S_{\rm opt}(d)$ for every $d\ge1$; hence EXT_gamma (S39565) with $(\gamma,C)$ gives CAP_gamma (S42900) with the same $(\gamma,C)$.

Checks.

1. *Capture as a maximum over unit vectors.* For $\psi=T^{\otimes n}$ and a subspace $W$, $\mathrm{cap}_W=\|P_W\psi\|^2=\max_{v\in W,\|v\|=1}|\langle v|\psi\rangle|^2$ (attained at $v=P_W\psi/\|P_W\psi\|$; trivial if $P_W\psi=0$). So it suffices to bound $|\langle v|\psi\rangle|^2$ for unit $v\in W$.
2. *$|\langle v|T^{\otimes n}\rangle|^2\le\xi(v)F^n$.* For a normalised stabilizer state $t$ with stabilizer group $H$ ($|H|=2^n$, $-I\notin H$), $P_H=|t\rangle\langle t|$, so S4550 at $\ell=n$, $\phi=T$, gives $|\langle t|T^{\otimes n}\rangle|^2\le\cos^{2n}(\pi/8)=F^n$. The citation matches S4550's Statement. For any finite decomposition $v=\sum_ic_it_i$ into normalised stabilizer states, the triangle inequality gives $|\langle v|\psi\rangle|\le\|c\|_1F^{n/2}$. Taking the infimum over decompositions, $|\langle v|\psi\rangle|^2\le\Lambda_S(v)^2F^n=\xi(v)F^n$, with $\xi=\Lambda_S^2$ as written in S2301 (and S2300(1)): $\Lambda_S$ is the least $\ell_1$ norm of coefficients over decompositions into normalised stabilizer states. Correct. (S2301's Statement writes $\xi=\Lambda_S^2$ without defining $\Lambda_S$; the definition is the standard one and is what S2300(1) and S2305(1) use. Not a defect of S42902.)
3. *$\chi(v)\le\dim W$.* $W$ is spanned by stabilizer states, so a basis can be chosen among them, $d=\dim W$ of them; every $v\in W$ is a combination of these $d$ states, so $\chi(v)\le d$. Correct.
4. *$\xi(v)\le\mathcal S_{\rm opt}(d)$.* S39565 defines $\mathcal S_{\rm opt}(k)=\sup\{\xi(v)/\|v\|^2:n\ge1,v\ne0,\chi(v)\le k\}$, the supremum over all $n$. A unit $v$ on $n$ qubits with $\chi(v)\le d$ is in the set, so $\xi(v)\le\mathcal S_{\rm opt}(d)$. Correct.
5. *Conclusion.* Steps 1 to 4 give $\mathrm{cap}_W(T^{\otimes n})\le\mathcal S_{\rm opt}(d)F^n$ for every $n$ and every $d$-dimensional stabilizer span $W$; taking the suprema, $f^*(d)\le\mathcal S_{\rm opt}(d)$. Correct. This is exactly the argument of S2305(1) (whose Description proves $\|P_V\phi\|^2\le F_S(\phi)\xi(v)$ the same way), with $\mathcal S_{\rm opt}$ in place of $\mathcal S$; the remark in the card is accurate.
6. *Same constants.* EXT_gamma: $\log_2\mathcal S_{\rm opt}(d)\le Cd^\gamma$ for all $d\ge1$ with $\gamma<\frac12$. Since $\log_2$ is increasing and $1\le f^*(d)\le\mathcal S_{\rm opt}(d)$, $\log_2f^*(d)\le Cd^\gamma$ for all $d\ge1$: CAP_gamma with the same $\gamma$ and $C$. Correct, with no restriction on the sign of $\gamma$ (none is needed here).

Remarks (not defects).
- `uses: [S2301, S4550]` is right; S2301 is used only for the definition of $\xi$, not for any bound.
- Proposition 3 in the proof file also says SA_T gives $f^*(d)\le d$; that is immediate from S41673's question ($\mathrm{cap}_W\le F^n\dim W$), and $\log_2d\le C_\gamma d^\gamma$ for any $\gamma>0$, so SA_T implies CAP_gamma for every $\gamma\in(0,\frac12)$. This is not part of the S42902 Statement and is fine as stated in S42900's Description.
- S42901 composed with S42902 recovers S41811 (EXT_gamma implies S41800); no conflict.

Verdict: Correct

### S42900 (Description check)

*Statement well defined.* $\mathrm{cap}_W$ is as in S41671 and $T^{\otimes n}$ is a unit vector. For $n$ with $2^n<d$ the inner supremum is over the empty set and those $n$ simply contribute nothing. $f^*(d)\ge1$ (take $n$ large and a stabilizer basis containing an optimal product stabilizer state, which has overlap $F^n$ by the equality case of S4550) and $f^*(d)\le\mathcal S(d)<\infty$ by S2305(1), so $\log_2f^*(d)$ is a finite nonnegative real. Well defined. Note for S42901: the Statement allows $\gamma\le0$; as shown there, CAP_gamma then forces $C>0$ and implies CAP_{gamma'} for $\gamma'\in(0,\frac12)$, so nothing is lost, but a one-line remark would help.

*Known facts.*
- $f^*(1)=1$: a 1-dimensional span is $\mathbb Cs$, $\mathrm{cap}=|\langle s|T^{\otimes n}\rangle|^2\le F^n$ by S4550 ($\ell=n$), with equality for $s$ a product of $|+\rangle$'s. True; no card is cited, S4550 is the right one.
- $f^*(2)=2$ ([[S41819]]): S41819(1) gives only $\mathrm{cap}_W\le2F^n$ for every 2-dimensional stabilizer span, i.e. $f^*(2)\le2$. The reverse inequality is not in S41819's Statement. It is true as a supremum: for $W_k=\mathrm{span}(|+\rangle^{\otimes k},|{+i}\rangle^{\otimes k})$ (tensored with $|+\rangle^{\otimes(n-k)}$ if wanted), both states have overlap $F^k$ with $T^{\otimes k}$ (since $|\langle{+}|T\rangle|^2=|\langle{+i}|T\rangle|^2=\frac{1+\cos(\pi/4)}2=F$), their mutual overlap has modulus $|(1+i)/2|^k=2^{-k/2}$, and $\mathrm{cap}=x^*G^{-1}x\ge\|x\|^2/\lambda_{\max}(G)\ge2F^k/(1+2^{-k/2})$. So $f^*(2)\ge\sup_k2/(1+2^{-k/2})=2$, and $f^*(2)=2$, possibly not attained. The claim is true but the citation covers only "$\le2$".
- $\log_2f^*(d)\le12\sqrt{d\log_2(2d)}$ from S2305(1) and $F_S(T^{\otimes n})=F^n$: S2305(1) applies to any subspace spanned by at most $k$ stabilizer states, and a $d$-dimensional stabilizer span is spanned by $d$ of them, so $\mathrm{cap}_W\le\mathcal S(d)F_S(T^{\otimes n})$ with $\mathcal S(d)=2^{12\sqrt{d\log_2(2d)}}$. $F_S(T^{\otimes n})=F^n$ is S4550 at $\ell=n$ with its equality case (also S41819's $F_1(n)=F^n$, and the [BBC+19] fact quoted in S2305(3)). Correct. It also follows from S42902 and S2301(3).
- "Implied by SA_T (S41673: $f^*(d)\le d$)": correct, as $\log_2d=O_\gamma(d^\gamma)$ for any $\gamma>0$.
- "Implies S41800 at every constant error (S42901)" and "implied by S39565 (S42902)": consistent with the verdicts above.
- Theorem 1 giving $2^{O(d\log d)}$: the displayed bound $2((2d-2)^{2(d-1)\log_2\xi}+d-1)$ is indeed $2^{O(d\log d)}$; Theorem 1 itself was not refereed here.

Fixes:
- (i) Replace "$f^*(2)=2$ ([[S41819]])" by "$f^*(2)=2$: $\le2$ is [[S41819]](1), and $\ge2$ (as a supremum) from $\mathrm{span}(|+\rangle^{\otimes k},|{+i}\rangle^{\otimes k})$, $k\to\infty$", or simply "$f^*(2)\le2$".
- (ii) Optional: cite [[S4550]] for $f^*(1)=1$ and for $F_S(T^{\otimes n})=F^n$ (and add S4550 to `related`).

Description: needs fixes (i) the citation of S41819 supports only $f^*(2)\le2$; equality needs the limiting family above (the claim itself is true); (ii) optional S4550 citations.
