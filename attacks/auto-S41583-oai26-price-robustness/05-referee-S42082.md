# Referee report: S42082 (converse dictionary)

Referee: fresh-context subagent, 2026-12-02. Proof checked: `01-wte-dictionary.md`, Lemma 1 and
Theorem B. Inputs taken as given: S0001, S0040, S41581. Notation: $L=\log_215$.

## Statement checked

Given $A>0$, $\beta\ge0$, $0<\delta\le\frac14$ and $\chi_\delta(T^{\otimes n})\le n^\beta$ for all large $n$:
for every $\kappa>\beta\sqrt{2AL}$ there is $k_0$ with $\chi_{2^{-Ak}}(T^{\otimes k})\le2^{\kappa\sqrt k}$
for all $k\ge k_0$.

## Step-by-step check

1. **Lemma 1, recomputed** (as in `04-referee-S42081.md`, item 4):
   $\delta_\ell=7\delta\cdot15^{-\ell^2/2}(\sqrt{56/15}/m)^\ell$, $\sqrt{56/15}=1.9322<2$, $7\delta\le\frac74<2$,
   so $\delta_\ell<2^{1-L\ell^2/2}$ for $m\ge2$, $\ell\ge1$, $0<\delta\le\frac14$. Correct.
2. **Choice of $\ell$.** For $k\ge\max(2,n_0)$, $\ell=\lceil\sqrt{2(Ak+1)/L}\rceil$. The radicand is
   positive, so $\ell\ge1$; and $\ell\ge\sqrt{2(Ak+1)/L}$ gives $L\ell^2/2\ge Ak+1$, i.e.
   $2^{1-L\ell^2/2}\le2^{-Ak}$. With Lemma 1 ($m=k\ge2$): $\delta_\ell<2^{-Ak}$. Correct.
3. **(M1), direction.** $\chi_\epsilon$ is nonincreasing in $\epsilon$ (S0040: larger $\epsilon$ weakens
   $\mathrm{cap}_M\ge1-\epsilon^2$). Since $\delta_\ell<2^{-Ak}$, $\chi_{2^{-Ak}}(T^{\otimes k})\le\chi_{\delta_\ell}(T^{\otimes k})$:
   the larger error has the smaller rank. Right way round.
4. **(ER).** S41581 with $m=k\ge1$, $\ell\ge1$, $n=15^\ell k$, $0<\delta\le\frac14$, all within its
   hypotheses: $\chi_{\delta_\ell}(T^{\otimes k})\le2\chi_\delta(T^{\otimes15^\ell k})$. Correct.
5. **Using the hypothesis.** $15^\ell k\ge15k>k\ge n_0$, so $\chi_\delta(T^{\otimes15^\ell k})\le(15^\ell k)^\beta$.
   Note that no monotonicity in the number of qubits is needed here (the card's `uses` rightly omits
   S41577).
6. **Logarithms.** $\log\chi_{2^{-Ak}}(T^{\otimes k})\le1+\beta(\ell L+\log k)$ and
   $\ell\le\sqrt{2(Ak+1)/L}+1$, so $\ell L\le\sqrt{2L(Ak+1)}+L$. Dividing by $\sqrt k$:
   $\sqrt{2L(Ak+1)}/\sqrt k\to\sqrt{2AL}$, and $(1+\beta L+\beta\log k)/\sqrt k\to0$. The upper bound
   $u(k)=(1+\beta(\sqrt{2L(Ak+1)}+L+\log k))/\sqrt k$ tends to $\beta\sqrt{2AL}$. (The file writes
   $L\sqrt{2(Ak+1)/L}$, which equals $\sqrt{2L(Ak+1)}$.)
7. **Conclusion with quantifiers.** For $\kappa>\beta\sqrt{2AL}$, $u(k)\le\kappa$ for $k\ge k_0$ (some
   $k_0\ge\max(2,n_0)$), hence $\chi_{2^{-Ak}}(T^{\otimes k})\le2^{\kappa\sqrt k}$ for $k\ge k_0$. The case
   $\beta=0$ is included ($u(k)\to0<\kappa$). The file's form $\kappa_A^+\le\sqrt{2AL}\,\beta_\delta^+$
   (via any $\beta>\beta_\delta^+$) is equivalent; the card's direct form follows from the same
   computation with the given $\beta$. Matches the Statement exactly.
8. **Description checks.** $\log_2(15^\ell k)=\ell L+\log k=\sqrt{2ALk}\,(1+o(1))$: correct. The barrier
   remark ("if $\chi_\delta(T^{\otimes n})=n^{2+o(1)}$, no bound $2^{c\sqrt{Ak}}$ with $c>2\sqrt{2L}$ holds at
   error $2^{-Ak}$"): with $\beta=2+\eta$, $\eta>0$ small, $c\sqrt A>(2+\eta)\sqrt{2AL}$, so the Statement
   gives the upper bound $2^{c'\sqrt k}$ with $c'<c\sqrt A$ for large $k$, contradicting a lower bound
   $2^{c\sqrt{Ak}}$. Correct (only the upper half $n^{2+o(1)}$ is used).
9. **Constant.** $2\sqrt{2L}=5.5906$; consistent with S42080's threshold.

## Errors and gaps

None. Minor: the Description's "the threshold in S42080 cannot be lowered" is a statement about
what S41581 can deliver, not about the truth of S42080; the card words it that way ("through S41581").

Verdict: Correct
