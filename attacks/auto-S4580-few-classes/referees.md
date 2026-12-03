# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s44940

## Referee report on S44940

### Summary

Card S44940 says that a span $V$ of $s$ phases whose classes take at most $L$ values lies in a superspace $W$ with a phase basis, $\dim W\le(2L)^{3^{L-1}-1}s^{3^{L-1}}$ and $\lambda^*(W)>3/4$, so $\tau(V)\le\frac43(2L)^{3^{L-1}-1}s^{3^{L-1}}$. It also gives a corollary in the regime of $O(\log s)$ classes. The proof (`attacks/auto-S4580-few-classes/README.md#01-few-classes`) has three steps. First, a phase of class $B$ maps under $J$ to a stabilizer state with Lagrangian $\Lambda_B=\{(y,By)\}$. Second, every state with Lagrangian $\Lambda_B$ is the image of a phase of class $B$. Third, the frame of S44860, as its proof builds it, uses only basis states of the input Lagrangians, so it pulls back to a phase basis. I re-derived every step independently and checked small cases by hand. Every step is correct. The one dependency worth recording is that S44940 rests on the *construction* in the proof of S44860, not only on its Statement. I checked that construction and it gives what is claimed.

### Step-by-step check

**Conventions.** In S4540 and S4547, a phase is $c\,i^{Q}$ with $|c|=1$ and $Q=\sum a_jx_j+2\sum_{j<l}b_{jl}x_jx_l$ mod 4 (`attacks/round40-conditioning/M01-note.md`, Section 0). This is exactly a unimodular multiple of a normalised phase of S4490, so the card's notion of phase agrees with the one in the definitions of $\lambda^*$ and $\tau$. The class is well defined: $p$ determines $\phi=p/p(0)$, and $\phi$ determines $c_k$ through $\phi(e_k)=i^{c_k}$ and $d_{kl}$ through $\phi(e_k+e_l)$.

**$J$ is an isometry.** $\langle Jf|Jg\rangle=2^{-n}\sum_x\bar f(x)g(x)=\mathbb E\bar fg$, and $J$ is a linear bijection onto $(\mathbb C^2)^{\otimes n}$. A phase has $\|p\|=1$, so $Jp$ is a unit vector. $J\phi$ equals $\prod_kS_k^{c_k}\prod_{k<l}CZ_{kl}^{d_{kl}}|{+}\rangle^{\otimes n}$, with $S^2=Z$. So it is a stabilizer state, and it has full support. Correct.

**Cocycle identity (S4490).** Re-derived. With $x\oplus y=x+y-2xy$ coordinatewise as integers, $i^{c(x\oplus y)}=i^{cx}i^{cy}(-1)^{(c\bmod2)xy}$. For $k<l$ the quadratic part picks up $d_{kl}(x_ky_l+x_ly_k)$. Together these give $(-1)^{x^TBy}$.

**Lemma 1.** Write $p=c\phi$. Then $p(x\oplus y)=\phi(y)(-1)^{y^TBx}p(x)$, using $B=B^T$.
- $X^yJp=2^{-n/2}\sum_xp(x\oplus y)|x\rangle=\phi(y)\,Z^{By}Jp$, since $Z^v|x\rangle=(-1)^{v\cdot x}|x\rangle$. So $Z^{By}X^yJp=\phi(y)Jp$ and $\overline{\phi(y)}Z^{By}X^y$ fixes $Jp$. Its image modulo phases is $(y,By)$ in ($X$-part, $Z$-part) coordinates. This holds for every $y$, so $\Lambda_B\subseteq L_{Jp}$.
- $\Lambda_B$ is isotropic: $y\cdot By'+By\cdot y'=2y^TBy'=0$. It has dimension $n$ because $y\mapsto(y,By)$ is injective. $L_{Jp}$ also has dimension $n$, so the two are equal.
- $\Lambda_B\cap\Lambda_{B'}=\{(y,By):(B+B')y=0\}$ has dimension $n-\mathrm{rank}(B+B')$. So $D=\mathrm{rank}(B+B')$, which is at least $1$ when $B\ne B'$.
- Hand check, $n=2$, $\phi=i^{x_1}(-1)^{x_1x_2}$, $B=\begin{pmatrix}1&1\\1&0\end{pmatrix}$, $y=e_1$. Here $J\phi\propto(1,i,1,-i)$ in the order $00,10,01,11$ (written $x_1x_2$). $X_1J\phi\propto(i,1,-i,1)$, and $iZ_1Z_2J\phi\propto i(1,-i,-1,-i)=(i,1,-i,1)$. They agree.
- $n=1$: $\Lambda_0=\langle X\rangle$ with states $|\pm\rangle$, and $\Lambda_1=\langle Y\rangle$ with states $|{\pm i}\rangle$, at $D=1$. The overlap is $|\langle+|{+i}\rangle|^2=\frac12$, as S44620(1) predicts. Correct.

**Lemma 2.** $(-1)^{u_kx_k}=i^{2u_kx_k}$ changes $c_k$ to $c_k+2u_k$ mod 4. This keeps $c_k$ mod 2, so the class is unchanged and $\phi(0)=1$ still holds. The functions $\phi(-1)^{u\cdot x}$ are orthonormal, since $\mathbb E(-1)^{(u+u')\cdot x}=\delta_{uu'}$. Their images $Z^uJ\phi$ are $2^n$ orthonormal vectors, hence $2^n$ distinct rays. By Lemma 1 each has Lagrangian $\Lambda_B$, so each lies in $\mathcal B(\Lambda_B)$. By the Notation of S44860's proof, $\mathcal B(\Lambda_B)$ has exactly $2^n$ rays, and every unit state $\psi$ with $L_\psi=\Lambda_B$ is one of them. So $\psi=\zeta J(\phi(-1)^{u\cdot x})=J(\zeta\phi(-1)^{u\cdot x})$ with $|\zeta|=1$, which is a phase of class $B$. Correct.


**The construction in S44860.** I read `attacks/auto-S43742-few-lagrangians/README.md#01-few-lagrangians`.
- At the start, $A_j$ is the set of rays of the $s_i$ with $L_{s_i}=\Lambda_j$, so $A_j\subseteq\mathcal B(\Lambda_j)$, where $\Lambda_1,\dots,\Lambda_m$ are the input Lagrangians.
- A merge replaces $A_i$ by $A_i^+$, the set of elements of $\mathcal B(\Lambda_i)$ that lie in the sectors met. So $A_i^+\subseteq\mathcal B(\Lambda_i)$ with the same $\Lambda_i$. It then deletes the index $j$. No step ever introduces a new Lagrangian.
- At the end, $U=\bigcup_{j\in J}A_j$, with one unit representative per ray and $J\subseteq\{1,\dots,m\}$.

So every $u\in U$ has $L_u\in\{\Lambda_{B_1},\dots,\Lambda_{B_m}\}$, as S44940 claims. This is stronger than item 4 of the S44860 Statement, which says only that there are at most $L$ Lagrangians. Here the strengthening is essential: a Lagrangian not of the form $\Lambda_B$ would give a state without full support. The README states the dependency on the proof explicitly, which is legitimate, but see Optional fix 1.

**The Theorem.**
- Each $Jp_i$ is a unit stabilizer state with $L_{Jp_i}=\Lambda_{B_i}$ (Lemma 1). Since $B\mapsto\Lambda_B$ is injective, they have exactly $m\le L$ distinct Lagrangians, and S44860 applies with $k=s$.
- Every $u\in U$ has Lagrangian $\Lambda_{B_j}$ for some $j$. By Lemma 2, whichever unit representative is chosen, $u=Jq$ for a phase $q$ of class $B_j$.
- $P=J^{-1}U$ has the same Gram matrix as $U$. Both use the inner product that is conjugate-linear in the first slot, so $\langle J^{-1}u,J^{-1}u'\rangle=\langle u|u'\rangle$. The eigenvalues lie in $(3/4,5/4)$, so the Gram matrix is positive definite and $P$ is linearly independent, with $|P|=|U|$.
- $\mathrm{span}\{Jp_i\}\subseteq\mathrm{span}\,U$, and $J^{-1}$ is linear, so $V\subseteq\mathrm{span}\,P=W$ and $\dim W=|U|$, which is at most the bound of S44860(2).
- $\lambda^*(W)$ is by S4540 the *largest* least Gram eigenvalue over phase bases of $W$. $P$ is one such basis, so $\lambda^*(W)\ge\lambda_{\min}(G(P))>3/4$. Rescaling a basis by unimodular scalars conjugates $G$ by a diagonal unitary, so the convention on scalars does not matter.
- By S4547, $\tau(V)\le\dim W/\lambda^*(W)<\frac43|U|$. The bound does not depend on $n$. Correct.

**Corollary.**
- Take $L=m$, the number of distinct classes. Then $L\le s$, and the hypothesis gives $3^{L-1}\le s^c/\log_2(2s)$.
- $\log_2\tau\le\log_2\frac43+(3^{L-1}-1)\log_2(2L)+3^{L-1}\log_2s$.
- This is at most $1+3^{L-1}\big(\log_2(2s)+\log_2(2s)\big)$, by $\log_2\frac43<1$, $L\le s$ and $\log_2s<\log_2(2s)$.
- The last expression is at most $1+2s^c$.
- Also $1+\log_3(s^c/\log_2(2s))=c\log_3s-\log_3\log_2(2s)+1=(c-o(1))\log_3s$.
- If the hypothesis forces $m<1$, it is vacuous for $s\ge1$. Correct.

**Remarks.**
- Product phases. In S4545 (Theorem 5.2 of `M01-note.md`) these are $\prod_k\omega_k^{x_k}$ with $\omega_k\in\mu_4$. Their normalised phase is $i^{\sum c_kx_k}$ with no $d_{kl}$, so the class is diagonal, with $B_{kk}=1$ exactly when $\omega_k=\pm i$. There are at most $2^n$ diagonal classes and at most $s$ of them occur. Correct.
- Capture exponent. For $L\ge2$ the exponent of $s$ is $3^{L-1}\ge3>\frac52$, the Dicke threshold quoted in S4580's Description. So the theorem gives no capture exponent below $\frac52$. Correct, and the card does not claim more.

**Small cases.**
- $n=1$, $L=2$, $p_1=1$, $p_2=i^{x}$. $D=1$ and $2<4L^2K^2=64$, so the two classes merge. The only sector is the whole space, so $W$ is all functions on $\mathbb F_2$, with basis $\{1,(-1)^x\}$, $\lambda^*=1$ and $\tau\le2$. This is consistent with S4540(1).
- $n=2$, $p_1=1$, $p_2=i^{x_1}$, so $B=E_{11}$ and $D=1$. $\Lambda_0\cap\Lambda_{E_{11}}=\langle X_2\rangle$, and both states lie in the $X_2=+1$ sector. $A^+=\{1,(-1)^{x_1}\}$, so $W$ is the functions of $x_1$, $\lambda^*=1$, and $W\ni i^{x_1}$. Correct.
- $n=2$, $p_1=1$, $p_2=(-1)^{x_1x_2}$. $D=\mathrm{rank}\begin{pmatrix}0&1\\1&0\end{pmatrix}=2$, the classes merge, and $W$ is spanned by all four characters. $\lambda^*(W)=1$ and $\tau(V)\le4$, while $\lambda^*(V)=\frac12$ by S4540(1).
- $L=1$: $U$ is the $s$ distinct rays, which are orthonormal, and $\tau(V)\le s$.

### Issues

#### Required fixes

None.

#### Optional fixes

1. *Dependency on a proof, not a Statement.* S44940 needs every frame element to have one of the input Lagrangians. Item 4 of S44860 states only "at most $L$". The S44860 construction does give the stronger property (checked above), and the README says it relies on the construction. To make the dependency robust to a later rewrite of that proof, add one sentence to the S44860 History or Description recording that $U\subseteq\bigcup_j\mathcal B(\Lambda_j)$ for the input Lagrangians $\Lambda_j$. Alternatively, card that strengthening separately. This does not affect the truth of S44940.
2. *Degenerate case.* Assume $s\ge1$ and $L\ge1$ explicitly in the Statement. For $s=0$ the bound reads $\tau(\{0\})\le0$, and $\lambda^*$ of the zero space is undefined.
3. *Distance notation.* $D$ is defined in S44620 for states, and Lemma 1 applies it to Lagrangians, as in the Notation of S44860's proof. A pointer to that Notation would help the reader.
4. *Strict inequality.* The proof gives $\tau(V)<\frac43|U|$. The non-strict form in the Statement is of course still true.

### Verdict

Every step was re-derived and holds. These steps are:
- the isometry $J$;
- the operator identity and $L_{Jp}=\Lambda_B$ in Lemma 1, and $D(\Lambda_B,\Lambda_{B'})=\mathrm{rank}(B+B')$;
- the fact that the $2^n$ functions $\phi(-1)^{u\cdot x}$ fill $\mathcal B(\Lambda_B)$ in Lemma 2;
- the property, relied on from S44860's construction, that every frame element has an input Lagrangian;
- the Gram transfer, linear independence, the bound $\lambda^*(W)>3/4$ through the max-over-bases definition, and the bound on $\tau$;
- the arithmetic of the Corollary;
- the Remarks.

The small cases $n=1,2$ with $L=1,2$ agree.

Verdict: Correct
