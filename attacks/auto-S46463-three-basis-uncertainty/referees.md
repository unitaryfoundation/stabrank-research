# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee-s47340-s47341

## Referee report: S47340 (Theorem SF) and S47341 (Corollary)

Fresh-context referee: I did not write the proof. Proof file: `attacks/auto-S46463-three-basis-uncertainty/README.md#02-proof-spread-floor`. I read the two cards, the proof file, S2303, S46460, S46461 (via the S46463 dossier), S46464 and Lemma Q of S36820 (`attacks/round55-beyond-linear/11-polynomial-gap.md` section 1.2). The dossiers of S47340 and S47341 do not exist yet (the ledger has not been rebuilt), so I worked from the cards. I recomputed every step and constant myself.

### Step 1: overlaps and the Frobenius bound

On one qubit the eigenbases of $X$, $Y$ and $Z$ are mutually unbiased, so every cross overlap has modulus $2^{-1/2}$. For product bases this gives $|\langle x|_\sigma|y\rangle_\tau|=2^{-n/2}$ for $\sigma\ne\tau$. In the orthonormal bases $\{|x\rangle_\sigma\}$ and $\{|y\rangle_\tau\}$, $P_{H^\sigma_r}P_{H^\tau_r}=\sum_{x,y\in K_r}\langle x|_\sigma|y\rangle_\tau\,|x\rangle_\sigma\langle y|_\tau$, so $\|\cdot\|_F^2=|K_r|^2 2^{-n}$ and $\|P_{H^\sigma_r}P_{H^\tau_r}\|_{op}\le\|\cdot\|_F=|K_r|2^{-n/2}=\epsilon$. Correct. For $r<n/2$ this $\epsilon$ equals $\epsilon_0$ of S46460, since $|K_r|=2\binom n{\le r}$.

### Step 2: frame inequality for three subspaces

$|\langle a_\sigma,a_\tau\rangle|=|\langle a_\sigma,P_\sigma P_\tau a_\tau\rangle|\le\epsilon\|a_\sigma\|\|a_\tau\|$. Expanding gives $\|u\|^2\ge\sum\|a_\sigma\|^2-2\epsilon\sum_{\sigma<\tau}\|a_\sigma\|\|a_\tau\|$, and $ab+bc+ca\le a^2+b^2+c^2$ gives the factor $1-2\epsilon$. For three subspaces this constant is right: the pairwise sum has three terms, each bounded through the AM-GM inequality, and $3\cdot\frac12\cdot\frac23=1$ is the sharp constant. The dual step takes $u=P_Ug/\|P_Ug\|$ with any decomposition $u=\sum a_\sigma$. Then Cauchy-Schwarz twice and $\sum\|a_\sigma\|^2\le(1-2\epsilon)^{-1}$ give $\|P_Ug\|^2\le(1-2\epsilon)^{-1}\sum_\sigma\|P_{H^\sigma_r}g\|^2$. The case $P_Ug=0$ is trivial. This uses $\epsilon<\frac12$, which the Statement assumes. Correct.

### Step 3: eigenbasis amplitudes as $\mathbb Z_4$-quadratic phases

- *Choice of $U_Y$.* $SH|0\rangle=|{+i}\rangle$ and $SH|1\rangle=|{-i}\rangle$, so $U_Y=(SH)^{\otimes n}$ maps $|x\rangle$ to the $Y$-eigenbasis. The argument does not depend on the labelling convention. Any convention differs by per-qubit $X$'s and phases, still a Clifford product, and Steps 1 and 4 use only mutual unbiasedness and $|K_r|$. The codimension $c_\sigma(s)$ is convention-free.
- *Amplitude form.* $U_\sigma^\dagger s$ is a stabilizer state, so its amplitude is $\lambda i^{l\cdot t+2Q(t)}$ on a flat $P$. Here $t\in\mathbb F_2^{n-c}$ are affine coordinates of $P$, $l$ is a 0/1 vector and $Q$ is an $\mathbb F_2$-quadratic form (Dehaene-De Moor). This is the cited form.
- *Extension off the flat.* With a complement $W$, the map $z\mapsto t(z)$ is $\mathbb F_2$-affine on all of $\mathbb F_2^n$, and it agrees with the coordinates on $P$.
- *Closure under affine substitution.* In integers, $a_1\oplus\dots\oplus a_k\equiv\sum a_i-2\sum_{i<j}a_ia_j\pmod4$, and $1\oplus a=1-a$. So $i^{m\,t_i(z)}$ is a constant times $i^{m'\cdot z+2q'(z)}$, and $2Q(t(z))$ only needs $Q(t(z))$ mod 2, which is $\mathbb F_2$-quadratic in $z$. The proof's identities $i^{a\oplus b}=i^{a+b}(-1)^{ab}$ and $i^{1\oplus a}=i\cdot i^{3a}$ check on all inputs.
- *Indicator.* $\mathbf 1_P(z)=2^{-c}\sum_{a\in V_P^\perp}(-1)^{a\cdot(z+y_0)}$, with $|V_P^\perp|=2^c$. Multiplying by $(-1)^{a\cdot z}$ adds $2a$ to the linear part.

So each $\sigma$-amplitude is a combination of $2^{c_\sigma(s)}$ phases $i^{m\cdot z+2q(z)}$, exactly the class of S2303(2), with the constants absorbed into the coefficients. This is the same expansion as S36820 step (ii). Correct.

### Step 4: use of S2303(2)

S2303(2) is stated with the average: $\max|g|^2\le\mathcal B(s)\,\mathbb E_x|g|^2$, for complex combinations of $s\ge1$ phases. The proof converts it correctly, since $\mathbb E_x|G_\sigma|^2=2^{-n}\sum_x|G_\sigma|^2=2^{-n}\|g\|^2$ by orthonormality of the $\sigma$-basis. $G_\sigma=\sum_jc_jA_j$ is a combination of $s=w_\sigma(\mathcal L)$ phases, repeats allowed. Repeats only lower the number of distinct phases, and $\mathcal B$ is increasing, so $\mathcal B(\text{distinct})\le\mathcal B(w)$. Summing over the $|K_r|$ points of $K_r$ gives $\|P_{H^\sigma_r}g\|^2\le\theta\|g\|^2$. Correct.

### Step 5, $w(\mathcal L)$ and monotonicity of $\mathcal B$

$w(\mathcal L)=\max_\sigma\sum_j2^{c_\sigma(s_j)}\ge k\ge1$ for a nonempty list. $s\log_2(2s)$ is increasing for $s\ge1$, so $\mathcal B$ is increasing. In Step 5, $U_r\cap V_2=0$ when the factor is $<1$. Then $B'=V_2$ in S46461, and $\mu=\min_b(1-\|P_{U_r}b\|^2)\ge1-\frac{3\theta}{1-2\epsilon}$. Correct.

### Corollary S47341

1. *Hypotheses of S46464.* $n\ge300$ gives $J=\lfloor n/240\rfloor\ge1$, so $r=8J\ge8$; the case $r=0$ does not arise. $J\le n/64$, $J$ is an integer and $n\ge6$. $\rho=r/n\le\frac1{30}<1-F=0.146447$. $h(1/30)=0.210843<0.2109$, so $\epsilon_0\le2^{1-0.2891n}\le\frac18$. All hold.
2. *Entropy constant.* My recomputation gives $D(\frac1{30}\|1-F)=0.0709607$ nats $=0.1023748$ bits, the value 0.102374 of S46460. The proof file's claim "$>0.10238$" is false: its second nat term should be 0.120297, not 0.120301. But $D>0.1023$ holds, which is all that Step 6 and the Statement use. $D(\cdot\|p)$ is decreasing on $[0,p]$, so $D(\rho\|1-F)\ge0.1023$.
3. *$k\le w$ and $\mathcal S=\mathcal B$.* Every $2^{c}\ge1$, so $k\le w$. $\mathcal S(k)$ in S46464 and $\mathcal B(k)$ in S2303 are the same function $2^{12\sqrt{k\log_2(2k)}}$. Then $\mathcal S(k)F^n\le2^{(\beta-\eta)n}2^{-\beta n}=2^{-\eta n}$.
4. *Gap.* $\beta=0.228447<0.23$ and $\theta\le2^{1+0.2109n+0.23n-n}=2^{1-0.5591n}$. Theorem SF applies, since $r<n/6$ and $\epsilon<\frac12$, and gives $\mu\ge\frac12$ with a huge margin at $n\ge300$.
5. *Edge cases.* A list containing a state of $U_r$ forces $w$ to be large. Every state of $H^\sigma_r$ has $\sigma$-support inside $K_r$, so it has codimension $\ge n-\log_2|K_r|\ge0.789n-1$. Such a list violates the hypothesis, and Theorem SF itself excludes $V_2\cap U_r\ne0$ under that hypothesis. $V_1$ may be empty or of any length; S46464 allows this.
6. *Total.* $\mathrm{cap}\le2(16\cdot2^{-0.1023n}+2\cdot2^{-\eta n})\le36\cdot2^{-\min(0.1023,\eta)n}\le2^6\cdot2^{-\min(0.1023,\eta)n}$. Correct.

Neither Statement claims more than its proof gives.

### Errors

1. (fixable, outside both Statements) Proof file, Corollary step 3, and S47341 Description: "$D(\frac1{30}\|1-F)>0.10238$" is false; the value is $0.102375$. Fix: write "$>0.1023$" (the value used) and correct the nat term to $0.120297$.
2. (fixable, outside both Statements) Proof file, "Numbers" paragraph: "$\epsilon\le2^{1-0.289n}<\frac14$ for $n\ge10$" fails at $n=10$, where the bound is $2^{-1.89}\approx0.27$. Fix: "for $n\ge11$".
3. (cosmetic) Corollary step 1 writes "$\rho\le\frac1{30}<1-F=\sin^2(\pi/8)>0.1464$". Write "$1-F=\sin^2(\pi/8)>0.1464>\frac1{30}\ge\rho$".

No fatal errors.

Verdict S47340: Correct
Verdict S47341: Correct
