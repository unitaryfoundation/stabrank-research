# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s44460

## 02 - Referee report on S44460

Referee (independent of the prover), 2026-12-03. Proof checked: `README.md#01-independent-letters`.

### Summary

Every step of the proof checks out. Step 1 (the splitting identity), Step 2 (the induction and the reduction to the point condition (P)), Lemma 1 (both cases), Lemma 2 (including $A''$), Lemma 3, the sharpness examples and the stabilizer consequences are correct as written. All parts of the card's Statement are proved, including the explicit $C=\max_j(1+\log_2L_j+2\log_2(1/\mu_j))$, the finiteness of $C_b$, the two-ray exponent $\log_2(2+\sqrt2)$, and the fact that this exponent is attained for $\lambda_{\min}$. The issues below are presentational only.

### Step-by-step check

#### Step 1: splitting identity (1)

- $v=\sum_ae_{1,a}\otimes v_a$ gives $\|v\|^2=\sum_{a,b}\langle e_{1,a}|e_{1,b}\rangle\langle v_a|v_b\rangle=\sum_{a,b}(g_1)_{ab}\langle v_a|v_b\rangle$. Correct.
- $R=g_1-\mu I\succeq0$ because $\mu=\lambda_{\min}(g_1)$. With $R=\sum_t\rho_t\omega_t\omega_t^*$ we get $R_{ab}=\sum_t\rho_t\omega_{t,a}\overline{\omega_{t,b}}$. With the inner product antilinear in the first slot, $\langle\overline{\omega_a}v_a|\overline{\omega_b}v_b\rangle=\omega_a\overline{\omega_b}\langle v_a|v_b\rangle$, so $\sum_{a,b}\omega_{t,a}\overline{\omega_{t,b}}\langle v_a|v_b\rangle=\|\sum_b\overline{\omega_{t,b}}v_b\|^2$. Checked.
- $\sum_b\overline{\omega_{t,b}}v_b=\sum_{x'\in U}\bigl(\sum_b\overline{\omega_{t,b}}c_{b,x'}\bigr)\psi'_{x'}=\sum_{x'}(\omega_t^*c_{\cdot,x'})\psi'_{x'}$, after extending $c$ by zero. The $\mu I$ part gives $\mu\sum_a\|v_a\|^2$. So (1) holds exactly.

#### Step 2: induction and point condition (P)

- The admissibility of $C$ is a per-block condition, so it passes to blocks $2,\dots,N$. Every block is split off at some depth of the recursion, so the admissibility of each block is used exactly once. The letters on blocks $2,\dots,N$ are still independent. $S_a\subseteq X'$ and $U\subseteq X'$ are finite sets, and $U\ne\emptyset$. So the hypothesis applies to each nonempty $S_a$ and to $U$ with arbitrary coefficient vectors, in particular $w_{x'}=\omega_t^*c_{\cdot,x'}$.
- $\sum_a|S_a|^{-C}\|c_{a,\cdot}\|^2=\sum_{x'}\sum_{a\in A(x')}|S_a|^{-C}|c_{a,x'}|^2$, and $\sum_t\rho_t|\omega_t^*c_{\cdot,x'}|^2=c_{\cdot,x'}^*Rc_{\cdot,x'}=c_A^*R_Ac_A$. Correct.
- Direction of the inequalities: $|U|\le|S|$ and $C>0$ give $|U|^{-C}\ge|S|^{-C}$, and $R_A\succeq0$, so $|U|^{-C}R_A\succeq|S|^{-C}R_A$. Correct. Multiplying by $|S|^C$ gives $\mu\,\mathrm{diag}(s_a^{-C})+R_A$, with $s_a=|S_a|/|S|$ and $\sum_{a\in A}s_a\le1$. The case $|A|=1$, $s_a=1$ is included. If (P) holds, the bound for each column $x'$ sums to $|S|^{-C}\|c\|^2$. Correct.
- Rewriting: $\mu\,\mathrm{diag}(s^{-C})+g_A-\mu I\succeq I\iff\mathrm{diag}(\mu(s_a^{-C}-1))\succeq I-g_A$. $E$ has zero diagonal, and $E\preceq(1-\mu)I$ follows from Cauchy interlacing. Correct.
- Base case $N=0$ (an empty product, one point, $G=(1)$): fine.

#### Step 3: Lemma 1 (general letters)

- $\log_2(K/\mu)=\log_2((\mu+2\nu)/\mu^2)$ with $K=1+2\nu/\mu$: checked. The hypothesis is equivalent to $\mu2^C\ge K$.
- Case $\nu=0$: $g_1=I$, so $E=0$. Fine.
- Case 1 (all $s_a\le\frac12$): $d_a\ge\mu(2^C-1)\ge K-\mu\ge1-\mu$, because $K>1$. Then $D\succeq(1-\mu)I\succeq E$. Correct.
- Case 2: $a_*$ is unique because $\sum s\le1$. Every other $s_b\le\sigma=1-s_{a_*}<\frac12$, and $\sigma>0$ when $|A|\ge2$.
  - The sign convention $e=(E_{b,a_*})=-(g_1)_{b,a_*}$ is consistent with the off-diagonal block $-e$ of $D-E$.
  - $\|e\|^2\le\sum_{b\ne a_*}|(g_1)_{ba_*}|^2=(g_1^2)_{a_*a_*}-1$. Since $g_1\succeq0$, $g_1^2\preceq\lambda_{\max}g_1$, so this is $\le\lambda_{\max}-1=\nu$. Correct.
  - $D'\succeq\mu(\sigma^{-C}-1)I$ (since $d$ decreases in $s$) and $E'\preceq(1-\mu)I$, so $D'-E'\succeq(\mu\sigma^{-C}-1)I$. From $\mu\sigma^{-C}>\mu2^C\ge K$ we get $\mu\sigma^{-C}-1\ge(1-1/K)\mu\sigma^{-C}>0$. Correct.
  - $(1-\sigma)^{-C}=e^{-C\ln(1-\sigma)}\ge1-C\ln(1-\sigma)\ge1+C\sigma$, so $d_*\ge\mu C\sigma$. Correct.
  - Schur complement: since $D'-E'\succ0$, $D-E\succeq0\iff d_*\ge e^*(D'-E')^{-1}e$, and the right side is $\le\nu\sigma^C/((1-1/K)\mu)$. Correct.
  - Arithmetic: we need $\mu^2C(1-1/K)\ge\nu\sigma^{C-1}$. Since $C\ge1$ and $\sigma<\frac12$, $\sigma^{C-1}\le2^{1-C}$ (at $C=1$ both sides are $1$), and $2^{1-C}\le2\mu/K$. The condition reduces to $\mu C(K-1)\ge2\nu$, that is $2C\nu\ge2\nu$, that is $C\ge1$. Checked.
- The bound in "In particular": $\mu+2\nu\le2(1+\nu)$ needs $\mu\le2$, which holds because $\mu\le1$ (since $\mathrm{tr}\,g=L$). $\lambda_{\max}\le L$. So $\max_j(1+\log_2L_j+2\log_2(1/\mu_j))$ is $\ge1$ and admissible for every block. Correct.
- Sanity check: two letters with $r=2^{-1/2}$ through Lemma 1 give $C\approx\log_2(19.9)\approx4.3$, weaker than Lemma 3's $1.77$, as expected.

#### Step 4: Lemmas 2 and 3 (two letters)

- Lemma 2, substitution: with $x=(1-s)/s$, we have $s^{-1}=1+x$ and $(1-s)^{-1}=1+1/x$, so $\log\Phi_C=A(t)+A(-t)$. If $A$ is convex, then $A(t)+A(-t)\ge2A(0)=2\log(2^C-1)$. Correct.
- $A''$ recomputed. $F'=CF\sigma$, and $(\sigma F)'=\sigma F(1-\sigma+C\sigma)$. The numerator of $A''/C$ is $\sigma F[(1-\sigma+C\sigma)(F-1)-C\sigma F]=\sigma F[(1-\sigma)(F-1)-C\sigma]$. This matches the proof. The bracket condition $F-1\ge Ce^t$ is Bernoulli's inequality for $C\ge1$. Correct.
- Check at $C=1$: $\Phi_1\equiv1=(2^1-1)^2$, so the inequality is an equality, consistent with $A(t)=t$ being linear.
- Lemma 3: $\mu=1-r$ for a $2\times2$ Gram matrix. $D-E=\begin{pmatrix}d_1&z\\\bar z&d_2\end{pmatrix}$, which is $\succeq0$ iff $d_1,d_2\ge0$ and $d_1d_2\ge r^2$. Both $d_a$ are nonnegative and decreasing, so the minimum of $d_1d_2$ under $s_1+s_2\le1$ occurs at $s_2=1-s_1$, with $s_1\in(0,1)$, where Lemma 2 applies. Both cases of $2^C-1\ge r/(1-r)$ are correct.
- Hand test: two blocks, two letters, $r=2^{-1/2}$, $S=\{11,12,21\}$. $\lambda_{\min}$ solves $\lambda^2-(2+r^2)\lambda+1-r^2=0$ (the other eigenvalue is $1-r^2$). This gives $\lambda_{\min}\approx0.219\ge3^{-1.7716}\approx0.143$. Consistent.

#### Steps 5 and 6, and coverage of the Statement

- Sharpness: $G_{\{1,2\}^m}=g^{\otimes m}$ has $\lambda_{\min}=(1-r)^m=k^{-\log_2(1/(1-r))}$ with $k=2^m$. So the exponent cannot be lowered, and with $|0\rangle,|{+}\rangle$ it equals $\log_2(2+\sqrt2)$ exactly. The grid $[L]^m$ gives $\mu^m=k^{-\log_L(1/\mu)}$. Both correct.
- Step 6: the points $x(i)$ are distinct by non-proportionality. The Gram matrix is $\Theta^*G_S\Theta$ with $\Theta$ a diagonal unitary, and $F$ preserves inner products.
  - $\|c\|^2\le k^C\|v\|^2$ holds.
  - $\xi(v)=\Lambda_S(v)^2\le\|c\|_1^2\le k\|c\|_2^2$ holds, since the $Fs_i$ are normalized stabilizer states (S2301, S0001).
  - $\tau_{\rm stab}(V)\le\dim V/\lambda_{\min}\le k\cdot k^C$ with $W=V$ follows from the definition in S40887.
- Distinct stabilizer rays have overlap $0$ or $2^{-d/2}\le2^{-1/2}$, and $1/(1-2^{-1/2})=2+\sqrt2$. Blocks with one ray have $L_j=1$ and admit every $C\ge1$. Correct.
- $C_b$: on at most $b$ qubits there are finitely many stabilizer rays, so there are finitely many independent sets of rays. $\mu$ and $\nu$ do not depend on the phases. The maximum of $C^{\rm gen}$ over these sets is finite and $\ge1$. Correct.

### Issues

Required fixes: none.

Optional:
1. Step 2: $|S_a|^{-C}$ is undefined for an empty slice. Say that only $a$ with $S_a\ne\emptyset$ occur, which is already implicit because $a\in A(x')$.
2. Step 6: say that $\bigotimes_j(\mathbb C^2)^{\otimes B_j}\cong(\mathbb C^2)^{\otimes n}$ by a qubit permutation, which is unitary.
3. "In particular": name the fact $\mu_j\le1$ used for $\mu+2\nu\le2(1+\nu)$.
4. Card, last sentence of the Statement: "this exponent is attained" refers to the $\lambda_{\min}$ exponent. Sharpness of $1+C$ for $\xi$ or $\tau_{\rm stab}$ is not shown, and none is claimed. A clearer wording is recommended in a successor card.

### Verdict

The proof is complete and correct. Every claim in the Statement is established.

Verdict: Correct
