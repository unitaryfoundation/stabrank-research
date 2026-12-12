# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee-s47820-s47821

## Referee report: S47820 and S47821

Referee: fresh-context agent, 2026-12-09. Proof checked: `attacks/auto-S46463-sum-gap-windows/README.md#02-proof-sum-gap`. Cards read: S46460, S46461, S46466, S43461, S47581, S47620 (with the Lemma and Step 2 in `attacks/auto-S46463-dimension-windows/README.md#02-proof-dimension-windows`), S47660.

### Verdict per card

- **S47820: Wrong as stated, but only in a degenerate case. Correct once $0\le\theta<1$ is required.** If $V_2=0$, the hypothesis holds for every $\theta$, and $\theta<-15$ makes the claim false. Example: $A=W=V_1=V_2=0$, $\theta=-100$. Then $\mu=1$, and the claim reads $1\ge101/16$. The proof uses $\theta\ge0$ silently in the case $t<s/4$, at the step $s/4\ge\frac s4\sqrt{1-\theta}$. When $V_2\ne0$, the hypothesis already forces $\theta\ge0$. With $0\le\theta<1$ every step is correct.
- **S47821: Correct with minor fixes.** It uses S47820 only with $\theta=\theta_i\ge0$, so the defect above does not reach it. The Statement and the Corollary are proved.

### Checked

**S47820.**
1. *$V_2\cap W=0$.* For $b\in V_2\cap W$, $\|b\|^2=\|P_Wb\|^2\le\theta\|b\|^2$, so $b=0$. Since $V_1\subseteq W$, also $V_1\cap V_2=0$, so the decomposition $a=a_1+a_2$ exists and is unique.
2. *Bound 1.* Since $W^\perp\subseteq A^\perp$, $P_{W^\perp}=P_{W^\perp}P_{A^\perp}$. Since $a_1\in W$, $P_{W^\perp}a=P_{W^\perp}a_2$. And $\|P_{W^\perp}a_2\|^2=t^2-\|P_Wa_2\|^2\ge(1-\theta)t^2$. Correct.
3. *$\|p\|\le t$.* $p\in A\cap V_1\subseteq A\cap V$ and $a\perp A\cap V$. Also $\langle p,q\rangle=0$. So $\|p\|^2=-\langle p,a_2\rangle\le\|p\|t$. Correct.
4. *Bound 2.* $\|q\|\ge1-2t$, and $\|P_{A^\perp}q\|\ge s\|q\|$ by the definition of $\mu(A,V_1)$ on $V_1\ominus(A\cap V_1)$. This is trivially true when that space is $0$ ($q=0$, $s=1$). The bound $s(1-2t)-t$ also holds when $1-2t<0$. Correct.
5. *Case split.* For $t<s/4$: $s(1-2t)-t>s(\frac34-\frac s2)\ge\frac s4$, using $s\le1$. For $t\ge s/4$, Bound 1 gives the claim. So the constant $1/16$ is right, given $\theta\ge0$.
6. *Conventions.*
   - If $V\ominus(A\cap V)=0$, then $\mu(A,V)=1\ge\frac1{16}\mu(A,V_1)(1-\theta)$ for $\theta\ge0$. The proof does not say this, but it is immediate.
   - If $V_1\ominus(A\cap V_1)=0$, then $s=1$, which is covered by item 4.
   - If $s=0$, the claim is trivial.

**(T1), three bases with arbitrary sets.**
- In the bases $\{|x\rangle_\sigma\}_{x\in R}$ and $\{|y\rangle_\tau\}_{y\in R'}$, the operator $P_{C_\sigma(R)}P_{C_\tau(R')}$ is the $|R|\times|R'|$ block of overlaps. These have modulus $2^{-n/2}$, since the three product bases are mutually unbiased qubit by qubit. Operator norm $\le$ Frobenius norm $=\sqrt{|R||R'|}\,2^{-n/2}\le\epsilon$.
- The decomposition $P_Wa=\sum w_\sigma$ need not be unique, and any choice works. $|\langle w_\sigma,w_\tau\rangle|=|\langle w_\sigma,P_\sigma P_\tau w_\tau\rangle|\le\epsilon\|w_\sigma\|\|w_\tau\|$. For three terms, $\sum_{\sigma\ne\tau}x_\sigma x_\tau\le2\sum x_\sigma^2$, which gives $1-2\epsilon$.
- The Cauchy–Schwarz step and the combination are correct. The case $P_Wa=0$ is trivial.
- With $R_\sigma=K_r$ we get $\epsilon=|K_r|2^{-n/2}=2\binom n{\le r}2^{-n/2}=\epsilon_0$ for $r<n/2$. This is S46460 and Step 2 of S47581/S47620.

**(T2), coefficient bound.**
- $\|b\|^2=\beta^*G\beta\ge\lambda\|\beta\|^2$.
- The $\sigma$-amplitudes of a stabilizer state have constant modulus $2^{-\ell/2}$ on the flat $A_\sigma$ and vanish off it.
- Cauchy–Schwarz over $\{i:x\in A_\sigma(u_i)\}$, then a sum over $x\in R$. Correct.

**S47821.**
1. *Counting.* The Lemma of S47620 gives $|K_r\cap A|\le2V(\ell,r)$. For $\ell\ge2r$, $V(\ell,r)\le2^{\ell h(r/\ell)}$ (standard, $r/\ell\le\frac12$). We have $\ell_\sigma(u)\ge m(u)\ge M_i\ge M_1\ge2r$.
2. *Monotonicity.* $\frac{d}{d\ell}[\ell h(r/\ell)]=h(p)-p\,h'(p)=-\log_2(1-p)$ with $p=r/\ell$. So $f_r'=1+\log_2(1-p)\ge0$ for $p\le\frac12$. Correct.
3. *Base.* With $R_\sigma=K_r$, (T2) gives $\|P_{H^\sigma_r}b\|^2\le\|b\|^2N_1\cdot2\cdot2^{-f_r(M_1)}/\lambda_1$ for each $\sigma$. Three bases and (T1) give $\theta_1$ exactly. Then $\mu(U_r,V_{\le1})\ge1-\theta_1$ because $\|P_{U_r^\perp}b\|^2=\|b\|^2-\|P_{U_r}b\|^2$.
4. *Enlarged sets.*
   - $U_r=\sum_\sigma C_\sigma(K_r)\subseteq W_i$.
   - Each lower state lies in $C_{\sigma(u)}(A_{\sigma(u)}(u))$, so $V_{<i}\subseteq W_i$.
   - $|R^{(i)}_\sigma|\le|K_r|+\#\{\text{lower }u\}\cdot2^{L_{i-1}}$, since $m(u)\le L_j\le L_{i-1}$ for $u\in G_j$, $j<i$ (the $L_j$ are nondecreasing by the chain of inequalities).
   - $\max_{\sigma\ne\tau}\sqrt{|R_\sigma||R_\tau|}\le\max_\sigma|R_\sigma|$, so the $\epsilon$ of (T1) is at most $\epsilon_i$.
5. *Far bound.* $|R^{(i)}_\sigma\cap A_\sigma(u)|\le|K_r\cap A_\sigma(u)|+\sum_{u'}|A_\sigma(u')|$ with at most $k$ terms $u'$, each at most $2^{L_{i-1}}$. Multiplying by $2^{-\ell_\sigma(u)}\le2^{-M_i}$ and using item 2 gives the displayed bound. (T2), summed over the three bases, then (T1), give $\theta_i$ exactly.
6. *Induction.* S47820 applies with $A=U_r$, $W=W_i$, $V_1=V_{<i}$, $V_2=\mathrm{span}\,G_i$, $\theta=\theta_i\in[0,1)$. The lemma itself gives $V_2\cap W_i=0$, so the groups need not be jointly independent. The product $16^{-(p-1)}\prod(1-\theta_i)$ follows. The strict inequality $L_{i-1}<M_i$ is never used.
7. *Corollary.*
   - $M_1\ge n/10\ge2r$ and $r<n/6$.
   - $|K_r|\le2\cdot2^{h(1/30)n}$ and $\frac12-0.21084=0.28916$, so $\epsilon_0\le2^{1-0.289n}$. Since $k2^{L_{i-1}}\le k2^{L_{p-1}}\le2^{n/2-3}$, $\epsilon_i\le\epsilon_0+\frac18\le\frac14$ for large $n$.
   - $f_r(n/10)=\frac n{10}(1-h(10r/n))\ge\frac n{10}(1-h(\frac13))$, with $h(\frac13)=0.91830$, so the bound is $0.008170n$. The "$-O(1)$" is not needed.
   - $3N_ik2^{L_{i-1}-M_i}/\lambda_i\le3k^2\cdot2^{-5}\lambda_ik^{-2}/\lambda_i=\frac3{32}$.
   - The first term is $\le6k2^{-0.00817n}/\lambda_i=2^{-0.00817n+o(n)}$, uniformly in $i$.
   - So $\theta_i\le2(\frac3{32}+o(1))\le\frac14$, and $\theta_1=o(1)$.
   - $16^{-(p-1)}(\frac34)^p=16\cdot(\frac3{64})^p$, and $\log_2(3/64)=-4.415>-4.5$. So the bound is $\ge2^{-4.5p}$. Correct.

**Descriptions.** Both are accurate.
- S47820 says "$p$ nested applications lose $16^{-p}$". S47821 loses $16^{-(p-1)}$, so this is harmless.
- The comparison with S47660/S47701 ("gaps of order $\sqrt{k\log k}$") is consistent with the proof file. I did not re-derive it, and nothing in the Statements depends on it.

### Issues

1. **S47820, Statement false for $V_2=0$, $\theta<-15$.**
   - Required fix: the hypothesis must read $0\le\theta<1$ (or the conclusion must use $\min(1,1-\theta)$). The Statement is immutable, so:
     - either the coordinator rewrites it before the first merge, if the ledger accepts that for a card not yet on main (PR 228 is unmerged);
     - or S47820 is deprecated with `superseded_by` a new card carrying $0\le\theta<1$, and S47821's `uses` is repointed to the new card.
   - Add the line "$\theta\ge0$ is used in the case $t<s/4$" to the proof file.
2. **S47821, minor: $A_\sigma(u)$ is not defined in the Statement of S47620.** S47620's Statement defines only $\ell_\sigma$. $A_\sigma$ appears in its proof notation, and in the Statement of S47660. Required fix: in the Description of S47821 (or in the successor, if one is written), say that $A_\sigma(u)\subseteq\mathbb F_2^n$ is the support of $u$ in the $\sigma$-eigenbasis, an affine flat of dimension $\ell_\sigma(u)$, or cite S47660 for it.
3. **S47821, minor: $f_r(0)$ is undefined when $r=0$ and $M_1=0$** (the term $h(0/0)$). Required fix: add the convention $f_0(\ell)=\ell$ to the Description. Nothing in the proof changes.
4. **Cosmetic.**
   - The Corollary's "$-O(1)$" in $f_r(n/10)$ can be dropped.
   - "$=2^{-0.00817n+o(n)}$" should read "$\le$".
   - In the Statement, "$\epsilon_i<\frac12$ for all $i$" means $i\ge2$, since $\epsilon_1$ is not defined. Read it that way, and state it so if a successor is written.

### Novelty

I searched `ledger/cards` for "gap of a sum", "Friedrichs gap", "sum of subspaces", "V_1+V_2", "mu(A, V_1" and "glue". The only hits for a gap-of-a-sum statement are S47820 and S47821 themselves. The close cards are different:
- S46466(1) bounds the gap by a product of distances, through determinants;
- S43461 and S46461 use the angle inequality $P_{A+B}\preceq(P_A+P_B)/(1-c)$, which bounds a capture, not a gap of a sum;
- S4460(f), S40483 and S40560 concern peak kernels and Loewner recursions;
- S47660 and S47701 glue groups by peak bounds, with no conditioning.

No card states the per-window conditioned floor. S47780 (PR 227) is a whole-list version and is not on main. Both cards are new within the ledger.

Note: the lookup subagent ran read-only `grep` through Bash to list the files; this referee used no shell.
