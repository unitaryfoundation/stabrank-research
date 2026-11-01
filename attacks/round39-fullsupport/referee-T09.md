# Referee T09: round 39, line L05, cards S4490-S4494

Independent referee of `attacks/round39-fullsupport/L05-note.md`, Sections 0, 2, 3, 4, 5, 8. I did not write these proofs. All checks by hand, with Read only.

## Verdict table

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4490 | Correct | yes | (0.1), Gauss-sum modulus and $\pi$-valuation, covering of $\widehat Z$ and ultrametric selection all rederived; $d=0$, $c_j=0$, $n=1,2,3$ recomputed; clause 1 agrees with sealed S4487. |
| S4491 | Correct | yes | Both iso bounds rederived, including $n\ge(m+1)d$; on isotropic $Z$ the forms $B_j+B_0$ and $B_j+C_j$ coincide, so S4490(1) gives $s2^\rho\ge2^{\mathrm{iso}(U)}$. Tower, $m=0$, $n=3$ tests hold. |
| S4492 | Correct | yes | Polar form, trace orthogonality, nondegeneracy, surjective norm and averaging rederived; $g=-2^{-c}$ confirmed directly at $c=1,2$; Gram eigenvalues $2^{-c}$, $1+2^{-c}$ recomputed. |
| S4493 | Correct | yes | Gershgorin with $\sum_jc_j=1$ is right; S2384 "In particular" applies, even at $q=s$, since it needs no $r\le K$; cluster size and exponent $4r-6$ rederived; clause 4 follows from injective $X$-part and (0.1). |
| S4494 | Correct | yes | Lemma 8.4 cases, terminal and stop cases, $1+4c_{t-r}=c_t$, $\tau$ bookkeeping and the code of clause 2 rederived; the choice of $r$ gives the closed form exactly. One `uses` addition: S4490. |

## Clauses that stand

All clauses of all five cards stand.

## `uses` corrections

- S4494: add S4490. The proof of clause 2 invokes the class and (0.1), which is the identity sealed in S4490. The note proves it in Section 0, so this is bookkeeping and not a hole.
- No other corrections. S2300(2), S2300(3) and the "In particular" clause of S2384 say what is claimed, and both cards are `refereed`.

## Notes

**S4490.** (0.1) rederived from $x\oplus y=x+y-2xy$ mod 4, on the diagonal and off it. Restriction to $Z$ is a phase in a basis of $Z$, by induction on the basis using (0.1). Lemma 0.1: $|\mathbb E\theta|^2=2^{-d}\sum_{w\in R}\theta(w)$, and $\theta|_R$ is a real character since $r^TCr=0$ on the radical. Clause 3: non-archimedean at $\pi$ on $1=\sum_jc_jS_j(\xi)$; a term with $c_j=0$ has $D_j=-\infty$ and is never selected. At $d=0$: clause 1 is $s\ge1$, clause 3 is $\sum_jc_j=1$. My extra test: $n=3$, $\delta_0=\frac14\sum_\omega\omega^{|x|}$, $\rho=0,0,3,3$, $D_j=4$; clause 1 reads $18\ge8$, clause 3 selects the two $\rho=3$ terms, $16\ge8$. S4487 check: $\bar A_j=B_j$ and $|\mathrm{supp}\,\hat\delta_0|=2^n$.

**S4491.** Lemma 3.1: radical vectors are isotropic, so preimages of isotropic subspaces stay isotropic; $v^\perp/\langle v\rangle$ is nondegenerate by $(v^\perp)^\perp=\langle v\rangle$; $I_3$ gives dimension 1. Lemma 3.2(1): each step needs $n-m-mt>t$, worst at $t=d-1$, which is $n+1>(m+1)d$. $U=0$ allows the empty spanning set, giving $n$. Main bound: $\mathrm{iso}$ includes $x=y$, so $(C_j+B_0)|_Z=0$ as a form. My extra test: $n=3$, classes $\{0,I\}$, $\mathrm{iso}=1$, both bounds on iso equal 1, $s=4\ge2$. The conditional depth comparison in the Description holds: S4490(3) with all $\rho_j=0$ gives $D\ge2\,\mathrm{iso}(U)$. One Description phrase, not sealed: "Not sharp for fixed $m$" is unproved, since S4498 only leaves a window between two bounds. "Sharpness open for fixed $m$" is what is known.

**S4492.** The class has zero diagonal, matching $b_\lambda(x,x)=\mathrm{Tr}_{F/\mathbb F_2}(\lambda N(x))=\mathrm{Tr}(2\lambda N(x))=0$. $c=2$: $N=x^5$ has five preimages over each element of $\mathbb F_4^*$, so $\mathbb E\psi_1=(1+5-10)/16=-\frac14$. Also $\mathbf 1^TG^{-1}\mathbf 1=2^n$. Description claims checked: $\Sigma=1-s2^{-n}$; $\theta E$ isotropic, as $\lambda N(\theta)aa'\in E$ has zero $F/E$ trace; least rank distance $2\min c_i$ on tensors.

**S4493.** Clause 1: $c^*Gc=\mathbb E|\delta_0|^2$ with $G_{jk}=\mathbb E\bar\phi_j\phi_k$. The hypothesis $s\le2^{n-1}$ forces $n\ge1$, and then $s\ge2$ as stated; at $n=1$ it is vacuous. Tight at $n=2$, $s=2$: rank $2\le2\log_22$. Clause 2: the uncapped run coincides with the capped run at $r=q+1$. The proof of S2384 (route 05, Theorem 3.1) uses only $h\le s$ and $\eta=(2s)^{-1}$, so $r=s+1$ is allowed although S2300(3) has $r\le K$. At $q=1$ it reads $s\ge2^{n-1}$, which clause 1 also gives. Clause 3: $r=2$ gives $|I|=2$, dimension at most $(2s)^2$. Clause 4: a diagonal element of $H$ other than $I$ is $\pm Z^w$, $w\ne0$, and cannot fix a full-support vector; $B_jv=w$ and $\phi_j(v)=\gamma'$ follow by comparing with (0.1) at all $x$. The card's title omits the hypothesis $s\le2^{n-1}$ on the close pair; the Statement has it.

**S4494.** Lemma 8.4(a): elements of $H$ are Hermitian, so diagonal ones are $\pm Z^w$. Lemma 8.4(b): the four cases are exhaustive, as Paulis commute or anticommute; $-I\notin H'$ and the orders hold. Theorem 8.5: merged cluster dimension $d^q(2K)^{2(q-1)}\le E$ at $q\le2r-2$; terminal factor $2K\cdot d^{r-1}(2K)^{2r-4}\le E$; induction runs at fixed $K$ on $u\le t-q<t$, for all $\tau$. Averaging gives $\sqrt{2^\tau4Ec_{t-r}}\,\|w\|$. Corollary 8.6: closure of $\{h_v\}$ is left implicit; the line is: $h_vh_{v'}$ has $X$-part $v\oplus v'$ and fixes $\phi$, so it equals $h_{v\oplus v'}$, since by (0.1) a Pauli with given $X$-part fixing $\phi$ is unique. Arithmetic of $r=\max(2,\lceil\sqrt{2K/\Theta}\rceil)$ checked term by term. My extra test: $K=2$. On the common kernel of the linear forms, of dimension at least $n-2\ell$, $\delta_0$ is a combination of two phases, so $n-2\ell\le2$. This agrees with the card's $n<2\ell+7$ at $r=2$.

## Flags

Outside the batch:

- Note Section 4 reads S4492 as fitting Fact 5 of the brief. In fact all overlaps of S4492 have modulus $\eta=2^{-c}$ with $\lambda_{\min}=2^{-c}$, which contradicts Fact 5's $\lambda_{\min}\ge1-\eta$ if overlap is read in modulus. No sealed text depends on this.
- S4491's Description and the note's Section 3 Remark read S2107 through Fact 6 ("as that conjecture suggests"), and Fact 6 is known to be wrong. S2107 is about $a_{\max}(V)$. The comparison is conditional and no proof uses it.

New card taken as given: S4490, cited by S4491, S4492 and S4493. It was checked in this batch and is Correct.
