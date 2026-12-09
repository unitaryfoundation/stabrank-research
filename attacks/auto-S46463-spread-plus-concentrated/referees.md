# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee-s47540

## Referee report on S47540 (fresh context, 2026-12-09)

Card: `ledger/cards/S47540-Friedrichs-floor-for-stabilizer-lists-mixing-spread-terms-with-concentrated-groups.md`.
Proof: `attacks/auto-S46463-spread-plus-concentrated/README.md#02-proof-spread-plus-concentrated`.
Read: the Statements of [[S2303]], [[S46460]], [[S46461]], [[S47340]], [[S47420]]. No dossier for S47540 exists yet.

### Verdict

**Correct.** The proof establishes the Statement exactly as written, including the two structural claims ($W=A\oplus V_X\oplus V_Y\oplus V_Z$ and $U_r\cap W=\bigoplus_\sigma(H^\sigma_r\cap V_\sigma)$) and the displayed bound. The only gaps are trivial degenerate cases that the proof leaves implicit (see Remarks).

### Checks

**Hypotheses used.** The hypotheses of [[S47420]] include $\epsilon_0<\frac12$, $\kappa<\frac12$, $\varphi>\eta+2\kappa+2\epsilon_0$ and $\sum_{s\in L_\sigma}\ell_\sigma(s)\le\delta n$. The Statement adds $\kappa_E<\frac12$ and $\rho_0>0$. All of these are used, and nothing else is.

**Step 1.**
- $C_\sigma$ (a product of single-qubit Cliffords with $C_\sigma|x\rangle_\sigma=|x\rangle_Z$) exists for $\sigma=X,Y,Z$, and $\langle x|_\sigma s\rangle=\langle x|_ZC_\sigma s\rangle$. So the computational support of $C_\sigma s$ is the $\sigma$-support of $s$, of codimension $c=c_\sigma(s)$.
- On $x_0+S$ the amplitude is $\omega\,2^{-(n-c)/2}i^{q(x)}$, with $q$ $\mathbb Z_4$-quadratic. The proof drops the global phase $\omega$, which is harmless because it goes into the coefficients.
- Extension: the class $\{m\cdot x+2q(x)\bmod4\}$ is invariant under affine changes of $\mathbb F_2$-coordinates. These are the diagonals of the diagonal Clifford group, and an affine map is a CNOT/X circuit, which conjugates that group into itself. So "a function of the first $n-c$ new coordinates" is again $\mathbb Z_4$-quadratic in the original coordinates.
- $1_{x_0+S}(x)=2^{-c}\sum_{u\in S^\perp}(-1)^{u\cdot(x+x_0)}$ holds, with $|S^\perp|=2^c$. Each term $(-1)^{u\cdot x}i^{\tilde q}=i^{\tilde q+2u\cdot x}$ is a full-support $\mathbb Z_4$-quadratic phase. So $s$ contributes $2^{c_\sigma(s)}$ phases, and $a\in A$ gives at most $\sum_s2^{c_\sigma(s)}\le w_S$ for every $\sigma$.
- S2303(2) applies to a combination of at most $w_S$ phases: pad with zero coefficients, or use that $\mathcal B$ is increasing on $k\ge1$. With $\mathbb E_x|g|^2=2^{-n}\|a\|^2$ (the $\sigma$-basis is orthonormal), this gives (1), and $g\neq0$ whenever $a\neq0$.
- [[S47340]] with $\mathcal L=L_S$ gives $w(\mathcal L)=w_S$ and $\theta=|K_r|\mathcal B(w_S)2^{-n}$. Its $\epsilon=|K_r|2^{-n/2}$ equals $\epsilon_0=2\binom n{\le r}2^{-n/2}$, because $|K_r|=2\binom n{\le r}$ for $r<n/2$ (the two halves of $K_r$ are disjoint). Its hypothesis $\epsilon<\frac12$ is the hypothesis $\epsilon_0<\frac12$ of S47420. So $\|P_{U_r}a\|^2\le\epsilon_S\|a\|^2$.

**Step 2.**
- $|S_\sigma|\le\sum_{s\in L_\sigma}2^{\ell_\sigma(s)}=w_\sigma$, and $V_\sigma\subseteq E_\sigma$.
- The single-qubit eigenbases of distinct Paulis are mutually unbiased, so $|\langle x|_\sigma|y\rangle_\tau|=2^{-n/2}$.
- $|\langle e|f\rangle|\le2^{-n/2}\|e\|_1\|f\|_1\le2^{-n/2}\sqrt{w_\sigma w_\tau}\|e\|\|f\|$ by Cauchy–Schwarz on supports of size at most $w_\sigma,w_\tau$, and $\sqrt{w_\sigma w_\tau}\le w$.
- Frame bound: $\|b\|^2\ge\sum\|b_\sigma\|^2-2\kappa_E\sum_{\sigma<\tau}\|b_\sigma\|\|b_\tau\|$, and $pq+qr+rp\le p^2+q^2+r^2$. This gives the factor $(1-2\kappa_E)$. Step 3 can use any decomposition $b=\sum b_\sigma$; uniqueness is not needed.

**Step 3.**
- $\langle a|b_\sigma\rangle=\sum_{x\in S_\sigma}\overline{\langle x|_\sigma a\rangle}\langle x|_\sigma b_\sigma\rangle$, which is at most $\|b_\sigma\|(w_\sigma\mathcal B(w_S)2^{-n})^{1/2}\|a\|$ by (1).
- Summing over $\sigma$ with Cauchy–Schwarz gives $\sqrt{w}(\sum\|b_\sigma\|^2)^{1/2}$, and Step 2 gives $(\sum\|b_\sigma\|^2)^{1/2}\le\|b\|/\sqrt{1-2\kappa_E}$. So $|\langle a|b\rangle|\le\kappa'\|a\|\|b\|$, with exactly the Statement's $\kappa'$.

**Step 4.**
- $C=U\cap B=\bigoplus_\sigma(H^\sigma_r\cap V_\sigma)$ is [[S47420]] with $V_2=B$.
- For $v\in W$ write $v=a+b$, then split $b=c+b'$ orthogonally inside $B$. For $c''\in C$, $\langle c''|b'\rangle=0$, so $v\perp C$ gives $P_C(a+c)=0$, that is, $c=-P_Ca$. Then $\|c\|\le\|P_Ua\|$ because $C\subseteq U$.
- $\|a+b'\|^2$ lies between $(1\mp\kappa')(x^2+y^2)$, by Step 3 ($b'\in B$) and $2xy\le x^2+y^2$.
- $\mu_B$ is a lower bound on $\mu(U_r,B)$, exactly as [[S47420]] states: its conclusion is $\mu(U_r,V_2)\ge\varphi-\eta-2\kappa-2\epsilon_0$. With the definition of [[S46461]], $B'=B\ominus(U\cap B)=B\ominus C$, so every $b'\in B\ominus C$ has $\|P_{U^\perp}b'\|^2\ge\mu_By^2$. Hence $\|P_Ub'\|^2\le(1-\mu_B)y^2$. This uses $\mu_B\le1$, which holds since $\mu_B\le\varphi\le1$.
- The triangle inequality and Cauchy–Schwarz give $\|P_U(a+b')\|^2\le(\epsilon_S+1-\mu_B)(x^2+y^2)$.
- $P_{U^\perp}v=P_{U^\perp}(a+b')$, and Pythagoras gives $\|P_{U^\perp}(a+b')\|^2=\|a+b'\|^2-\|P_U(a+b')\|^2\ge\rho_0(x^2+y^2)$.
- $\|v\|\le(\sqrt{1+\kappa'}+\sqrt{\epsilon_S})\sqrt{x^2+y^2}$, using $x\le\sqrt{x^2+y^2}$. The final inequality follows.

**Step 5.**
- For $v\in U\cap W$, the vector $v-P_Cv$ is in $U$ (since $C\subseteq U$), in $W$ (since $C\subseteq B$) and orthogonal to $C$. Since $\rho>0$, it is $0$. So $U\cap W\subseteq C$, and $C\subseteq U\cap W$ is clear.
- Then $W\ominus(U\cap W)=W\ominus C$. By the definition of $\mu$ in [[S46461]] (with first argument $U_r$ and second $W$), Step 4 gives $\mu(U_r,W)\ge\rho$. If $W\ominus C=0$, then $\mu=1\ge\rho$, because $\rho\le\rho_0\le\mu_B\le1$.
- $\rho_0>0$ forces $\kappa'<\mu_B-\epsilon_S\le1$. So $A\cap B=0$ (Step 3 with $b=a$). With $B=V_X\oplus V_Y\oplus V_Z$ from S47420, this gives $W=A\oplus V_X\oplus V_Y\oplus V_Z$ as a direct, not orthogonal, sum.

**Edge cases.**
- $L_S$ empty: $A=0$ and $a=0$ throughout, so (1) and $\|P_Ua\|^2\le\epsilon_S\|a\|^2$ are trivial. With $w_S=1$, $\kappa'$ and $\epsilon_S$ are positive, so the bound is weaker than S47420 but true.
- Some $L_\sigma$ empty: $w_\sigma=0$ and $S_\sigma=\emptyset$, so $V_\sigma=E_\sigma=0$, and every step goes through.
- $B=0$: $C=0$, $y=0$ and $\kappa_E=\kappa'=0$. The bound reads $(\mu_B-\epsilon_S)/(1+\sqrt{\epsilon_S})^2$, which is weaker than S47340 but true.

**Size section** (not part of the Statement). $H(1/30)\approx0.2108<0.211$, $\epsilon_S=2^{-0.789n+o(n)}$, and $\kappa,\kappa'=2^{-n/2+o(n)}$. The largest loss inside S47420 is $\sqrt\theta=2^{-0.3945n+o(n)}$. All of these are consistent.

### Issues

None required.

### Remarks

Optional wording fixes in the proof file:
1. Step 1, last line: [[S47340]] needs a nonempty list. Add "if $L_S\neq\emptyset$; otherwise $a=0$ and the bound is trivial".
2. Step 1, first bullet: the amplitude carries a global phase $\omega$. Write $\omega\,2^{-(n-c)/2}i^{q(x)}$, or say that the phase is absorbed into the coefficients.
3. Step 1, third bullet: one sentence would close the step. The affine-invariance of $\mathbb Z_4$-quadratic functions holds because affine maps are CNOT/X circuits, which normalise the diagonal Clifford group.
4. Degenerate case $B=0$: the hypotheses of S47420 then involve $\mathcal B(0)$. S2303 does not define it, and S47420's Description sets $\mathcal B(0):=1$. S47540 inherits this convention, which could be mentioned in its Description.
