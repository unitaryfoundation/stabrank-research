# Pauli sign splits and the two-scale split are vector-blind (run 136; notes)

## Pauli sign-split induction (checked, correct, not new enough to card)

Let $f=\sum_{i\le k}c_is_i$ be a minimal counterexample to $\Psi_2\ge A^{-1}\chi^{-C}$, with $C>3$ and $p=C/3$. Take a Hermitian Pauli $P$, and let $i_\pm$ count the terms with $Ps_i=\pm s_i$ and $i_0$ the terms with $\langle s_i|P|s_i\rangle=0$.
- For $i\in I_0$, $\Pi_\pm s_i$ is $2^{-1/2}$ times a stabilizer state. So $\Pi_\pm f$ has rank at most $k_\pm=i_\pm+i_0$.
- If $i_+,i_-\ge1$, both projections are nonzero: if one vanished, $f$ would have rank $<k$.
- By the single-Pauli splitting law [[S41165]](3) and the parallel-sum minimum ([[S46860]](4)), $\Psi_2(f)\ge A^{-1}(k_+^p+k_-^p)^{-3}$.

So a minimal counterexample satisfies $k_+^p+k_-^p>k^p$ for every $P$ with $i_+,i_-\ge1$. In particular:
- $i_0=0$ is impossible (superadditivity of $x^p$). Every Pauli that is an eigen-operator of all terms has one sign on all of them.
- If $P$ isolates one term, then $i_0+1>(p(k-1)^{p-1})^{1/p}$, about $1.36\,k^{2/5}$ at $C=5$.

**Why it stalls.** This is a vector-blind recursion: it uses only the ranks $k_\pm$. [[S41402]](2) is a barrier for every vector-blind multi-coset recursion over every isotropic $H$, single Paulis included. On the compressed chain of [[S40641]], every Pauli has $i_0\ge k-12n$, so the constraint above is met trivially. The same barrier covers the two-scale split of `02-split-fidelity.md`. Coset counting pays $m^{-3}$ and, for tight lists, $m\ge k2^{a^*}$ with $a^*=(2+\frac C2)\log_2k$. That gives degree $\ge3+3(2+\frac C2)>C$, so it can never close the induction.

## Consequence for the claim

Tightness ([[S46861]]) and splitting (S41400(3), [[S41165]](3)) are both vector-blind once the far-sum error is paid. A proof of SRE_5 on tight lists needs a vector-aware input, as the Description of [[S41402]] says. The candidates are:
1. the actual coset masses $p_\alpha=\|P_{\mathcal C_\alpha}f\|^2$ for a minimal decomposition;
2. off-diagonal Pauli interference;
3. the structure of the linear dependencies among the terms.

## Plan for runs 137-139

- (a) *Mass-aware Pauli choice.* For a tight minimal decomposition, show there is a Pauli $P\in L(s_i)\cap L(s_j)$ with opposite signs on two terms, with $i_0$ small *weighted by* $|c_i|^2$. Then $\|\Pi_+f\|^2$ and $\|\Pi_-f\|^2$ are both bounded below, and the induction uses $w_\pm$ instead of rank only.
- (b) *Test first.* Compute $\Psi_2$ on vectors in the span of the compressed chain of [[S40641]] at small $s$, with the minimum over the span found numerically. If those vectors already have $\Psi_2\ge s^{-4}$, the barrier list is not a counterexample, and that is where a vector-aware argument must look.
- If (a) and (b) give nothing by run 139, close as `[attempts] S43108` under the six-run rule.
