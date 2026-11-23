# Line 10 (round 52, wave 2): the W-stability reduction, and the pure case S32940

Status: Part 1 done. PROVED: the coordinator SKETCH is correct (S32869 implies R1 with $\lambda(3)\ge\frac12+\min(\epsilon,\beta/(11.2+56\cdot2^w))$, and $56$ can be lowered to $20$); S32865 implies $\gamma(3,b)-\frac b2\to\infty$; a weaker, basis-free W-stability (WS) already implies R1. Part 2: S32940 not settled. PROVED: Theorem C (the junk space charges every nontrivial logical: no Pauli on $R$ is a logical of more than $18e$ Schmidt-rank-4 codes), with Prop B improved to $\sum_{T_4}2^{-\tilde d_s}\le6e$ in every stabilizer basis; Theorem D (contraction near low-weight logicals); slope above $\frac12$ for pure decompositions with a common frame ($\frac23$), a common junk basis ($\frac47$), or at least $19$ weight-one $Z$-logicals per term. OPEN: WS (O1).

## 0 Inputs read

`00-brief-wave2.md`, `00-brief.md`, `README.md`; `01-lambda3-entangled.md` (all); `cards-01/S32800`–`S32807`; `06-referee-01.md` (all); `cards-06/S32940`; `cards-03/S32865`, `S32869`, `S32870`; `attacks/dicke-program/proofs/separability_3b/REPORT.md` Sections 1–3; ledger cards S0326, S0373, S0030, S0031, `ledger/TEMPLATE.md`.

Conventions are line 01's: $L=\{1,2,3\}$, $R$ the $b$ qubits of $W_b$, $P=\{e_1,e_2,e_3,111\}$, $\mathcal O$ the odd space of $L$, $B=\lceil b/2\rceil$, $e=|T|-B$, $T_4$ the terms of Schmidt rank 4 across $L\mid R$, $t_4=|T_4|$, $d_s$ the slice dimension and $\tilde d_s$ the $R$-support dimension of a term ([[S32801]]).

## 1 Part 1: the SKETCH

Verdict: the SKETCH is correct as written, including its constant. Every step checks; one step can be done better, which improves $56\cdot2^w$ to $20\cdot2^w$. The only implicit hypothesis is that $T$ consists of $Z_L$-odd terms, which holds for optimal $T$ ([[S0326]]) and is all a reduction to R1 needs.

### 1.1 The steps, one by one

(a) *The slice count.* $(\langle e_1|\otimes\mathbb 1)\psi_{3,b}=W_3(e_1)\,W_b=W_b$, and $(\langle e_1|\otimes\mathbb 1)s=s_{e_1}$ is zero or a stabilizer state ([[S0373]] (1), applied to the three qubits of $L$). So the set $S$ of nonzero slices $s_{e_1}$ (taken up to scalars) spans $W_b$ and $|S|\le|T|$. If $|T|\le(\frac12+\epsilon)b$ and $b\ge m_0$, [[S32869]] gives at least $\beta b$ elements of $S$ of support dimension at most $w$; choosing one preimage of each gives at least $\beta b$ distinct terms $s$ with $\dim A_{e_1}(s)\le w$. Repeated slices only lower $|S|$, so they do no harm. Correct.

(b) *$R$-support versus slice support.* Let $\Gamma_s\subseteq\mathbb F_2^3\times\mathbb F_2^b$ be the support of $s$ (an affine flat) with direction $\Delta$, and $\tilde A_s$ its projection to $\mathbb F_2^b$. Since $Z_Ls=-s$, the $L$-projection of $\Gamma_s$ lies in the affine plane $P$, so $\dim\operatorname{pr}_L\Delta\le2$. The kernel of $\operatorname{pr}_L$ on $\Delta$ is $0\oplus\Delta_0$, $\Delta_0$ the direction of every nonempty slice support. Hence $\tilde d_s=\dim\operatorname{pr}_R\Delta\le\dim\Delta=\dim\operatorname{pr}_L\Delta+\dim\Delta_0\le2+\dim A_{e_1}$. (This is Lemma 3 (d) of line 01, $\tilde d_s=d_s+\operatorname{rank}\bar a$, with $\operatorname{rank}\bar a\le\dim D=2$; for a one-point $L$-support $\tilde A_s=A_{e_1}$.) Correct.

(c) *Theorem A.* [[S32800]] gives $5(|T|-t_4)\le56e$, i.e. at most $\frac{56}5e=11.2e$ terms of Schmidt rank at most $2$, whatever their dimension. Correct.

(d) *Prop B.* [[S32802]] (iii) gives $\sum_{s\in T_4}2^{-\tilde d_s}\le14e$, so at most $14\cdot2^{w+2}e=56\cdot2^we$ terms of $T_4$ have $\tilde d_s\le w+2$. Correct.

(e) *Constants.* With $n_{\le2}$, $n_4$ the low-dimensional terms of Schmidt rank $\le2$, resp. $4$: $\beta b\le n_{\le2}+n_4\le(11.2+56\cdot2^w)e$, and $|T|=B+e\ge\frac b2+\frac{\beta b}{11.2+56\cdot2^w}$. Splitting the count is better than charging every low term $2^{-w-2}$ in the combined inequality $(|T|-t_4)+\sum_{T_4}2^{-\tilde d_s}\le25.2e$ (which would give $100.8\cdot2^w$). Correct.

### 1.2 The improvement: charge by slice dimension, not $R$-dimension

Proposition B is proved in two parts ([[S32802]], route file of line 01, Section 1.6), and part (i) charges a $k$-aligned term by its *slice* dimension $d_s$, not by $\tilde d_s$. For a term of $T_4$ all four slice supports are translates of $\Delta_0$ ([[S32801]]), so $d_s=\dim A_{e_1}\le w$ for the terms produced in (a). By [[S32801]] a term of $T_4$ is of class (Z) or (M), hence $k$-aligned for some $k$, or of class (X), hence $L$-classical with $\tilde d_s=d_s+2$.

- Classes (Z), (M): (i) for each $k$ gives $\#\{s\ k\text{-aligned}:d_s\le w\}\le2^w\cdot4e$; over the three $k$, at most $12\cdot2^we$.
- Class (X): (ii) gives $\#\{s\ L\text{-classical}:\tilde d_s\le w+2\}\le2^{w+2}\cdot2e=8\cdot2^we$.

So $n_4\le20\cdot2^we$ and $\beta b\le(11.2+20\cdot2^w)e$.

### 1.3 The reductions

Theorem R-lin (PROVED; card S33030). If [[S32869]] holds with constants $\epsilon,\beta,w,m_0$, then for every $b\ge m_0$
$$\gamma(3,b)\ \ge\ \Bigl(\tfrac12+\min\bigl(\epsilon,\ \tfrac{\beta}{11.2+20\cdot2^w}\bigr)\Bigr)\,b,$$
so $\lambda(3)\ge\frac12+\min(\epsilon,\beta/(11.2+20\cdot2^w))>\frac12$ ([[S32804]]).

Proof. Let $T$ be an optimal decomposition of $\psi_{3,b}$; $T\subseteq\mathcal D(3,b)$ by [[S0326]], so [[S32800]] and [[S32802]] apply with $\phi=W_b$, $\chi(\phi)=B$ ([[S0030]]). If $|T|>(\frac12+\epsilon)b$ we are done. Otherwise 1.1 (a) gives at least $\beta b$ terms with $\dim A_{e_1}\le w$; by 1.1 (c) at most $11.2e$ of them have Schmidt rank $\le2$, and by 1.2 at most $20\cdot2^we$ have Schmidt rank $4$. So $e\ge\beta b/(11.2+20\cdot2^w)$ and $\gamma(3,b)=B+e\ge\frac b2+e$. The limit $\lambda(3)$ exists ([[S0350]]). $\square$

The calibration $w\ge3$ ([[S32869]]) gives at best $\beta/171.2$. Since R1 implies R2 through [[S0320]], R-lin reproves the conclusion of [[S32870]] with a smaller constant and adds R1, which [[S32870]] does not give.

Theorem R-bdd (PROVED; card S33031). If [[S32865]] holds, then $\gamma(3,b)-\frac b2\to\infty$ (card S33032), and hence $\chi(D^n_2)-\frac n2\to\infty$ ([[S32866]]). Quantitatively, if $(\beta_K,w_K,m_K)$ are the constants of [[S32865]] at excess $K$, then for $b\ge m_K$: $\gamma(3,b)-\frac b2\ \ge\ \min\bigl(K,\ \beta_Kb/(11.2+20\cdot2^{w_K})\bigr)$.

Proof. Let $T$ be optimal. If $|T|>\frac b2+K$ the bound holds. Otherwise the slice set $S$ has $|S|\le\frac b2+K$, and the proof of R-lin with $(\beta_K,w_K)$ gives $e\ge\beta_Kb/(11.2+20\cdot2^{w_K})$. For fixed $K$ the right side exceeds $K$ once $b$ is large, so $\liminf_b(\gamma(3,b)-\frac b2)\ge K$ for every $K$. For $D^n_2$: $\chi(D^n_2)\ge\gamma(3,n-3)$ ([[S0320]]), so $\chi(D^n_2)-\frac n2\ge\gamma(3,n-3)-\frac{n-3}2-\frac32\to\infty$. $\square$

Remarks. (1) Neither reduction uses optimality beyond $T\subseteq\mathcal D(3,b)$: both hold for every $Z_L$-odd decomposition, with $|T|$ in place of $\gamma(3,b)$. (2) Only the row $e_1$ is used; the other rows give nothing more, since a term of $T_4$ has the same slice dimension in all rows. (3) Both reductions need W-stability only for decompositions of $W_b$ that are slices of $Z_R$-odd decompositions, i.e. for sets $S$ in the odd sector of $Z_R$ (every slice of a $\mathcal D(3,b)$-term is $Z_R$-odd). The statements of [[S32865]], [[S32869]] can be weakened accordingly.

## 2 Part 2: the pure case

### 2.0 Setup: codes, logicals, junk states

Let $s$ be a $Z_L$-odd stabilizer state of Schmidt rank $4$ across $L\mid R$ ($R$ any number $b$ of qubits; $Z_R$-oddness is not needed). By line 01, Lemma 4 (refereed in `06-referee-01.md`, 1.7), $s=(\mathbb 1\otimes J_s)\Omega$ with $\Omega=\frac12\sum_{x\in P}|x\rangle|x\rangle$ and $J_s$ an isometry of $\mathcal O$ onto a $4$-dimensional stabilizer code $V_s\subseteq(\mathbb C^2)^{\otimes b}$ that conjugates Paulis to Paulis. Write

- $S_s\subseteq\mathbb F_2^{2b}$ for the stabilizer group of $V_s$ (modulo phases), of dimension $b-2$;
- $C_s=S_s^{\perp}$ for its symplectic complement (the Paulis commuting with $S_s$), of dimension $b+2$;
- $\sigma_s:C_s/S_s\to\mathcal P(\mathcal O)/\langle Z_L,\text{phases}\rangle$ for the logical map: $QJ_s=\eta J_s\tau$ with $\eta$ a phase and $\tau$ a Pauli on $\mathcal O$, and $\sigma_s(Q)$ is the class of $\tau$. It is a group isomorphism between two groups of order $16$ (Lemma 4, step 6). $Q$ is a *nontrivial logical* of $s$ if $Q\in C_s\setminus S_s$, i.e. $\sigma_s(Q)\ne1$.

A Pauli $Q\notin C_s$ anticommutes with some element of $S_s$, so it maps $V_s$ into $V_s^\perp$.

The *junk space* is $K=\mathcal O\cap W_3^\perp$ (dimension $3$). Its stabilizer states are exactly four (line 01, Lemma 2 (a)): $|111\rangle$ and $\zeta_{ij}=(|e_i\rangle-|e_j\rangle)/\sqrt2$. Every other stabilizer state $\xi$ of $\mathcal O$ has $\langle W_3|\xi\rangle\ne0$. The junk row $\sum_\nu c_\nu s^\nu_{111}=0$ of the brief is the contraction of the decomposition with $\langle111|$; the contractions with $\langle\zeta_{ij}|$ give three more junk identities $\sum_\nu c_\nu(s^\nu_{e_i}-s^\nu_{e_j})=0$.

Lemma J (PROVED). Modulo $Z_L$ and phases, the stabilizer group of $\zeta_{ij}$ in $\mathcal O$ has the nontrivial classes $X^{e_i+e_j}$, $Z^{e_k}$, $X^{e_i+e_j}Z^{e_k}$ ($\{i,j,k\}=L$); that of $|111\rangle$ has $Z^{e_1},Z^{e_2},Z^{e_3}$. The nine classes for the three $\zeta_{ij}$ are pairwise distinct. Hence every nontrivial class $\tau$ lies outside $\operatorname{Stab}(\zeta_{ij})$ for at least two of the three pairs $ij$, and then $\tau\zeta_{ij}$ is a stabilizer state of $\mathcal O$ outside $K$.

Proof. $X^{e_i+e_j}$ swaps $e_i,e_j$ and fixes $\zeta_{ij}$ up to sign; $Z^v$ fixes it up to sign iff $v_i=v_j$, i.e. $v\in\{0,e_k\}$ modulo $111$. The stabilizer group of a stabilizer state of the two-qubit space $\mathcal O$ has $4$ classes, so these are all. Distinctness: the $X$-parts $e_i+e_j$ differ, and the $Z$-parts $e_k$ differ. A Pauli image of a stabilizer state is a stabilizer state, and $\tau\zeta_{ij}\perp\zeta_{ij}$ for $\tau\notin\operatorname{Stab}(\zeta_{ij})$. The Pauli orbit of $\zeta_{ij}$ consists, up to phases, of $|e_i\rangle\pm|e_j\rangle$ (from $X^0$, $X^{e_i+e_j}$) and $|e_k\rangle\pm|111\rangle$ (from $X^{e_i+e_k}$, $X^{e_j+e_k}$); of these only $|e_i\rangle-|e_j\rangle$ is orthogonal to $W_3$. $\square$

### 2.1 Theorem C: no Pauli is a logical of many terms

Families. For each junk state $\zeta\in\{\zeta_{12},\zeta_{13},\zeta_{23}\}$ and each of the three nontrivial cosets $f=\tau\operatorname{Stab}(\zeta)$, fix a Hermitian Pauli $Q_L$ on $L$ in the class $f$ and the stabilizer state $\xi=Q_L\zeta\notin K$. For a Hermitian Pauli $Q_R$ on $R$ and $\epsilon=\pm1$ put
$$G(s)=(\langle\xi|\otimes\mathbb 1)\,(\mathbb 1+\epsilon\,Q_L\otimes Q_R)\,s .$$
Using also $Q_L'=iQ_Lg$, with $g\in\operatorname{Stab}(\zeta)$ anticommuting with $Q_L$ (it exists, since a two-qubit stabilizer group is a maximal commuting set and $Q_L\notin\operatorname{Stab}(\zeta)$; $Q_L'$ is Hermitian and $Q_L'\zeta\propto i\xi$), the four choices $(Q_L\text{ or }Q_L',\ \epsilon)$ give four functionals per family, $9\cdot4=36$ for each $Q_R$.

Theorem C (PROVED; card S33033). Let $\phi\ne0$ be a vector on $R$ and $T$ a decomposition of $W_3\otimes\phi$ into $Z_L$-odd stabilizer states, $e=|T|-\chi(\phi)$. For every Pauli $Q$ on $R$,
$$n_Q:=\#\{s\in T_4:\ Q\in C_s\setminus S_s\}\ \le\ 18\,e,$$
and for every family $f$ (coset of $\operatorname{Stab}(\zeta)$ for one of the four junk states $\zeta$, including $|111\rangle$), $\#\{s\in T_4:\sigma_s(Q)\in f\}\le4e$. Consequently, for every probability measure $\pi$ on the Paulis of $R$ (modulo phases), $\sum_{s\in T_4}\pi(C_s\setminus S_s)\le18e$.

Proof. (1) Each functional sends the target to a nonzero multiple of $\phi$: $\langle\xi|W_3\rangle\ne0$, and $\langle\xi|Q_L|W_3\rangle=\langle Q_L\xi|W_3\rangle=\langle\zeta|W_3\rangle=0$ (also for $Q_L'$), so $G(W_3\otimes\phi)=\langle\xi|W_3\rangle\phi$. (2) On every $Z_L$-odd stabilizer state it is a Pauli projection followed by contraction with a stabilizer bra on $L$, hence gives zero or a stabilizer state (line 01, proof of Theorem A). So at least $\chi(\phi)$ images are nonzero and each functional kills at most $e$ terms of $T$. (3) Kills of a term $s\in T_4$. The junk states are real, $\xi=Q_L\zeta$, $Q_L\xi=\zeta$, and $\bar\xi=\pm\xi$ (a Hermitian Pauli is real or imaginary). Since $(\langle\gamma|\otimes\mathbb 1)s=\frac12J_s\bar\gamma$, we get $G(s)=\frac12\bigl(J_s\bar\xi+\epsilon\,Q_RJ_s\zeta\bigr)$, and $\zeta\perp\xi$ because $Q_L\notin\operatorname{Stab}(\zeta)$. If $Q_R\notin C_s$, then $Q_RJ_s\zeta\in V_s^\perp$ while $J_s\bar\xi\in V_s\setminus0$: no kill. If $Q_R\in S_s$, then $Q_RJ_s\zeta\propto J_s\zeta\perp J_s\bar\xi$: no kill. Let $Q_R\in C_s\setminus S_s$, $Q_RJ_s=\eta J_s\tau$ with $\tau$ a Pauli of phase in $\{\pm1,\pm i\}$. Then $(1\otimes Q_R)s=\eta(\tau^T\otimes\mathbb 1)s$, so $s$ is an eigenvector of the Pauli operator $(\tau^T)^{-1}\otimes Q_R$ with eigenvalue $\eta$, and $\eta\in\{\pm1,\pm i\}$. If $\tau\notin f$, then $\tau\zeta\perp\xi$ and $G(s)\ne0$. If $\tau\in f=Q_L\operatorname{Stab}(\zeta)$, then $\tau\zeta=\kappa\xi$ with $\kappa\in\{\pm1,\pm i\}$, so $Q_RJ_s\zeta=\lambda J_s\bar\xi$ with $\lambda\in\{\pm1,\pm i\}$ and $G(s)=\frac12(1+\epsilon\lambda)J_s\bar\xi$. For $Q_L'$ one has $\xi'=\rho\xi$ with $\rho=\pm i$, and $G'(s)=\frac12(\bar\rho+\epsilon\lambda)J_s\bar\xi$. So exactly one of the four functionals of $f$ kills $s$ (the one with $\epsilon\lambda=-1$, resp. $\epsilon\lambda=-\bar\rho$), and none of the other two families of $\zeta$ does. (4) By Lemma J, a term with $\sigma_s(Q)\ne1$ is served by at least two of the three junk states $\zeta_{ij}$, so it is killed by at least $2$ of the $36$ functionals with $Q_R=Q$. Double counting: $2n_Q\le36e$. The bound per family is (3) with pigeonhole over its four phases; for $\zeta=|111\rangle$ the families are line 01's (F1) with arbitrary $Q_R$. Averaging over $Q\sim\pi$ gives the last claim. $\square$

Remarks. (1) This is where the junk row enters: a functional of this kind needs a pair (non-junk bra $\xi$, junk bra $Q_L\xi$), and the junk space is what makes every nontrivial logical class chargeable. Without it (four rows all proportional to $W_b$) no such pair exists. (2) Line 01's (F1) is the family $\zeta=|111\rangle$ with $Q_R$ of $Z$-type, and (F2) is the family $(\zeta_{ij},\ Z^{e_j}\text{-coset})$ with $Q_R$ of $Z$-type. Theorem C allows every $Q_R$, and it is invariant under Cliffords on $R$. (3) Optimality, coefficients and $Z_R$-oddness are not used.

### 2.2 Corollaries: subclasses with slope above $\frac12$, and a basis-free Prop B

Corollary C1 (PROVED; card S33034, part (a)). *Common frame.* Let $T'\subseteq T_4$, and suppose one Pauli $Q$ on $R$ maps $s_{111}$ onto the line of $s_{e_1}$ for every $s\in T'$. Then $|T'|\le4e$. In particular a pure decomposition with this property has $|T|\ge\frac43\chi(\phi)$, and for $\phi=W_b$ slope at least $\frac23$.

Proof. $QJ_s|111\rangle\propto J_s|e_1\rangle\in V_s\setminus0$, so $Q\in C_s$ (otherwise $Q$ maps $V_s$ into $V_s^\perp$), and $\sigma_s(Q)$ maps $|111\rangle$ onto the line of $|e_1\rangle$: $\sigma_s(Q)\in X^{e_2+e_3}\operatorname{Stab}(|111\rangle)$, one family of the junk state $|111\rangle$. Apply the per-family bound of Theorem C. For pure $T$: $|T|\le4(|T|-\chi(\phi))$. $\square$

This is the subclass "all $u_\nu$ with a common Pauli structure" in its frame form. When all three row Paulis are common ($s_{e_k}\propto Q_ks_{111}$ for every $s$, with $Q_1,Q_2,Q_3$ fixed), the decomposition is the image, under the controlled-Pauli Clifford $\sum_{x\in P}|x\rangle\langle x|\otimes Q_x$ ($Q_{111}=\mathbb 1$), of a decomposition of the rotated target $\sum_k|e_k\rangle\otimes Q_k^{-1}W_b$ into product terms $\Theta\otimes v$ with $\Theta$ of full support on $P$, and Corollary C1 is the count of the twelve two-point bras through $111$ for that product decomposition (each $\Theta$ is orthogonal to exactly three of them). One common Pauli is enough.

Corollary C1 (b) (PROVED; card S33034, part (b)). *Common junk basis.* Suppose the junk slices $s_{111}$, $s\in T'\subseteq T_4$, all have the same Lagrangian $\mathcal L_0$ (they are vectors of one stabilizer basis). Then $|T'|\le8e$; for pure $T$, $|T|\ge\frac87\chi(\phi)$.

Proof. $\mathcal L_0=\mathcal L(s_{111})$ is the stabilizer group of $J_s|111\rangle$; it lies in $C_s$, contains $S_s$ with index $4$, and $\sigma_s$ maps it onto the $Z$-type classes $\{1,Z^{e_1},Z^{e_2},Z^{e_3}\}$. The family $f_{ij}=Z^{e_i}\operatorname{Stab}(\zeta_{ij})$ contains $Z^{e_i}$ and $Z^{e_j}$ (since $Z^{e_i}Z^{e_k}\equiv Z^{e_j}$ modulo $Z^{111}$), so each nontrivial $Z$-class lies in two of $f_{12},f_{13},f_{23}$. For $Q\in\mathcal L_0$ the per-family bounds give $2n_Q\le3\cdot4e$, so $n_Q\le6e$. For $Q$ uniform on $\mathcal L_0$, $\Pr[Q\notin S_s]=\frac34$ for each $s\in T'$, so $\frac34|T'|\le6e$. $\square$

Corollary C2 (PROVED; card S33034, part (c)). *Basis-free charging.* For every Lagrangian $\mathcal M$ on $R$ put $\tilde d_s(\mathcal M)=b-\dim(S_s\cap\mathcal M)$; it is the dimension of the $R$-support of $(\mathbb 1\otimes U)s$ for any Clifford $U$ on $R$ with $U\mathcal MU^\dagger$ the $Z$-type Paulis, and for $\mathcal M=\langle Z_1,\dots,Z_b\rangle$ it is $\tilde d_s$. Then
$$\sum_{s\in T_4}2^{-\tilde d_s(\mathcal M)}\ \le\ 6\,e .$$
For $\mathcal M=\langle Z\rangle$ this improves [[S32802]] (iii) from $14e$ to $6e$; with [[S32800]], $(|T|-t_4)+\sum_{T_4}2^{-\tilde d_s(\mathcal M)}\le17.2\,e$ for every $\mathcal M$ (was $25.2e$, for $\mathcal M=\langle Z\rangle$ only).

Proof. $C_s\cap\mathcal M=(S_s+\mathcal M)^\perp$ because $\mathcal M^\perp=\mathcal M$, so $\dim(C_s\cap\mathcal M)=2b-(b-2)-b+\dim(S_s\cap\mathcal M)=2+\dim(S_s\cap\mathcal M)$, and $S_s\cap\mathcal M\subseteq C_s\cap\mathcal M$. For $\pi$ uniform on $\mathcal M$ (of size $2^b$), $\pi(C_s\setminus S_s)=3\cdot2^{\dim(S_s\cap\mathcal M)-b}=3\cdot2^{-\tilde d_s(\mathcal M)}$; Theorem C gives $3\sum_{T_4}2^{-\tilde d_s(\mathcal M)}\le18e$. Identification: for $\mathcal M=\langle Z\rangle$, $S_s\cap\mathcal M$ consists of the $Z^c$ acting as $\pm1$ on $V_s$, i.e. with $c\cdot y$ constant on the union of the supports of the slices, which is the $R$-support $\tilde A_s$; so its dimension is $b-\tilde d_s$. Conjugating by $U$ gives the general case. $\square$

So in the pure case a term is charged $2^{-\dim}$ in *every* stabilizer basis of $R$, not only the computational one, and any mixture of bases may be used. If $\lambda(3)=\frac12$, then for every $d$ and every choice of Lagrangians $\mathcal M_b$ (allowed to depend on the decomposition), all but $6\cdot2^de=o(b)$ terms of $T_4$ have $\tilde d_s(\mathcal M_b)>d$: the codes of a counterexample are high-dimensional in every stabilizer basis of $R$ at once.

### 2.3 Theorem D: contracting $R$ near low-weight logicals

Theorem C charges a term only when the chosen Pauli is exactly a logical of it, which for high-dimensional codes is rare under any spread-out $\pi$. Contraction of a few coordinates of $R$ is cheaper: it costs half a term per coordinate, and Theorem A then charges every term whose Schmidt rank drops.

Theorem D (PROVED; card S33035). Let $T$ be a decomposition of $\psi_{3,b}$ into $Z_L$-odd stabilizer states, $\Sigma\subsetneq R$ with $|\Sigma|=m$, $r$ a stabilizer state on $\Sigma$ with $\langle r|0^\Sigma\rangle\ne0$, and $\Lambda=\Pi^-\circ(\mathbb 1\otimes\langle r|_\Sigma)$ with $\Pi^-=\frac12(\mathbb 1-Z_{R\setminus\Sigma})$. Let $z$ be the number of $s\in T$ with $\Lambda s=0$ and $n$ the number with $\Lambda s\ne0$ of Schmidt rank at most $2$. Then
$$|T|\ \ge\ \bigl\lceil\tfrac{b-m}2\bigr\rceil+z+\tfrac5{56}\,n,\qquad\text{so}\qquad e\ \ge\ z+\tfrac5{56}n-\bigl\lceil\tfrac m2\bigr\rceil .$$

Proof. $\langle r|_\Sigma W_b=\alpha W_{R\setminus\Sigma}+\gamma|0^{R\setminus\Sigma}\rangle$ with $\alpha=\langle r|0^\Sigma\rangle\ne0$, and $\Pi^-$ removes the second part, so $\Lambda\psi_{3,b}=\alpha W_3\otimes W_{b-m}$. Each $\Lambda s$ is zero or a $Z_L$-odd stabilizer state (contraction with a stabilizer bra, then a Pauli projection), and $\operatorname{sr}(\Lambda s)\le\operatorname{sr}(s)$ since $\Lambda$ acts on $R$ only. The $|T|-z$ nonzero images (counted with multiplicity; the proof of [[S32800]] uses only that the target lies in their span) decompose $W_3\otimes W_{b-m}$, and $t_4$ of this family is $|T|-z-n$. [[S32800]] with $\chi(W_{b-m})=\lceil\frac{b-m}2\rceil$ ([[S0030]]) gives $51(|T|-z)\ge56\lceil\frac{b-m}2\rceil-5(|T|-z-n)$, i.e. the claim. Finally $\lceil\frac b2\rceil-\lceil\frac{b-m}2\rceil\le\lceil\frac m2\rceil$. $\square$

Lemma D1 (PROVED). If $s\in T_4$ has a nontrivial logical $Q$ supported in $\Sigma$ and $r$ is an eigenvector of $Q|_\Sigma$, then $\Lambda s=0$ or $\operatorname{sr}(\Lambda s)\le2$.

Proof. $(\mathbb 1\otimes Q)s=\eta(\tau^T\otimes\mathbb 1)s$ with $\tau$ nontrivial on $\mathcal O$ (proof of Theorem C, step 3). Put $s'=(\mathbb 1\otimes\langle r|_\Sigma)s$ and $\langle r|Q|_\Sigma=\mu\langle r|$. Then $\eta(\tau^T\otimes\mathbb 1)s'=(\mathbb 1\otimes\langle r|_\Sigma Q)s=\mu s'$, so the $L$-range of $s'$ lies in an eigenspace of the Pauli $\tau^T$ on $\mathcal O$, which is a proper subspace (dimension $2$) because $\tau^T$ is not a scalar on $\mathcal O$. $\Pi^-$ does not raise the Schmidt rank. $\square$

Corollary D2 (PROVED; card S33035). (a) If a set $\Sigma$ of $m<b$ coordinates contains the supports of nontrivial $Z$-type logicals of $n$ terms of $T_4$, then $e\ge\frac5{56}n-\lceil\frac m2\rceil$ (take $r=|0^\Sigma\rangle$). (b) *Many weight-one logicals.* Let $T'\subseteq T_4$ be the terms with at least $\ell$ coordinates $p$ such that $Z_p$ is a nontrivial logical. Then for every $q\in(0,1)$,
$$e\ \ge\ \tfrac5{56}\bigl(1-(1-q)^{\ell-1}\bigr)|T'|-\tfrac{q(b-1)+1}2 .$$
If every term of a decomposition of $\psi_{3,b}$ lies in $T'$ with $\ell\ge19$, then $|T|\ge(\frac12+c_\ell)b-\frac12$ with $c_\ell=\frac{5(1-e^{-1})}{112}-\frac1{2(\ell-1)}>0$ ($c_{19}\approx4\cdot10^{-4}$, $c_\infty\approx0.0282$). With single-qubit logicals of any type in place of $Z_p$, the same holds with $q/3$ in place of $q$ (so $\ell\ge55$).

Proof. (b) Fix $p_0\in R$ and choose $\Sigma\subseteq R\setminus\{p_0\}$ with each coordinate independently with probability $q$; take $r=|0^\Sigma\rangle$ (for general types, $r$ a product of independent uniform choices from $|0\rangle,|+\rangle,|{+i}\rangle$, all with nonzero overlap with $|0\rangle$, each an eigenvector of a given single-qubit Pauli with probability $\frac13$). A term of $T'$ has at least $\ell-1$ such coordinates in $R\setminus\{p_0\}$, so by Lemma D1 it is killed or dropped with probability at least $1-(1-q)^{\ell-1}$. Theorem D gives $e\ge\frac5{56}(z+n)-\frac{m+1}2$ for every outcome; take expectations, $\mathbb E\,m=q(b-1)$. For the last claim, $|T'|=|T|\ge\frac b2$, $q=\frac1{\ell-1}$, $(1-q)^{\ell-1}\le e^{-1}$. $\square$

Theorem D is the only tool here that uses a cost-benefit trade on $R$: $m$ contracted coordinates cost $\frac m2$ and buy $\frac5{56}$ per dropped term. It wins only when logical supports overlap heavily (more than $5.6$ dropped terms per contracted coordinate), which is the "heavy overlap" condition of line 01, Section 2, made precise by Lemma D1.

### 2.4 W-stability in any stabilizer basis suffices

Corollary C2 and the Clifford covariance of Proposition B let the hypothesis of Part 1 be weakened. For a stabilizer state $v$ on $m$ qubits and a Lagrangian $\mathcal M$, let $\dim_{\mathcal M}v=m-\dim(\mathcal L(v)\cap\mathcal M)$, the support dimension of $v$ in the $\mathcal M$-eigenbasis.

Conjecture WS (card S33037, stated). There are $\epsilon,\beta>0$ and $m_0$ such that for every $m\ge m_0$ and every set $S$ of stabilizer states with $W_m\in\operatorname{span}S$ and $|S|\le(\frac12+\epsilon)m$ there is a Lagrangian $\mathcal M$ on $m$ qubits with $\sum_{v\in S}2^{-\dim_{\mathcal M}v}\ge\beta m$.

[[S32869]] implies WS (take $\mathcal M=\langle Z\rangle$; $\beta m$ terms of dimension $\le w$ give charge $\beta2^{-w}m$). WS is weaker in two ways: the basis may depend on $S$, and a charge replaces a count, so many terms of slowly growing dimension also count.

Theorem R-WS (PROVED; card S33036). WS implies $\gamma(3,b)\ge(\frac12+\min(\epsilon,\frac\beta{31.2}))b$ for $b\ge m_0$, hence $\lambda(3)>\frac12$.

Proof. Let $T$ be optimal, $|T|\le(\frac12+\epsilon)b$, $S$ its set of nonzero slices at $e_1$, $\mathcal M$ as in WS, and $U$ a Clifford on $R$ with $U\mathcal MU^\dagger=\langle Z\rangle$. Then $T^U=(\mathbb 1\otimes U)T$ decomposes $W_3\otimes UW_b$ into $Z_L$-odd stabilizer states, $\chi(UW_b)=B$, and the slice at $e_1$ of the term $(\mathbb 1\otimes U)s_v$ ($s_v$ a chosen preimage of $v$) is $Uv$, of support dimension $d_v=\dim_{\mathcal M}v$. Terms of Schmidt rank $\le2$ contribute at most $1$ each and number at most $11.2e$ ([[S32800]] for $T^U$). A term of Schmidt rank $4$ has all four slices of dimension $d_v$ ([[S32801]]); if it is $k$-aligned in $T^U$, [[S32802]] (i) bounds the sum of $2^{-d_v}$ over such terms by $4e$ for each $k$; if it is $L$-classical, its $R$-dimension is $d_v+2$ and [[S32802]] (ii) bounds the sum of $2^{-d_v}$ by $4\cdot2e$. So $\beta b\le(11.2+12+8)e$. $\square$

The same proof with the bounded-excess analogue of WS (constants $\beta_K$ at excess $K$) gives $\gamma(3,b)-\frac b2\to\infty$, as in R-bdd. For pure decompositions the slice row $e_1$ may be replaced by any of the $56$ contracted rows $\{(\langle\xi|\otimes\mathbb 1)s\}$, $\xi\notin K$, each of which decomposes a multiple of $W_b$, at the price of the constant $24$ in place of $31.2$: every stabilizer state $\psi\in V_s$ is $J_s$ of a stabilizer state of $\mathcal O$ (its stabilizer group contains $S_s$, the rest are logicals), so $V_s$ is spanned by four Pauli images of $\psi$ and $\dim_{\mathcal M}\psi\ge\tilde d_s(\mathcal M)-2$; then Corollary C2 bounds the charge by $4\cdot6e$.

### 2.5 What the pure case still allows

Collecting Theorems A, C, D for a decomposition $T$ of $\psi_{3,b}$ by $Z_L$-odd terms with excess $e$: a counterexample to R1 (or to S32940) has, up to $O(e)$ terms, only Schmidt-rank-4 terms, and

1. (C) no Pauli $Q$ on $R$ is a nontrivial logical of more than $18e$ of the codes $V_s$, and no logical class $\tau$ is realised by one $Q$ on more than $4e$ of them;
2. (C2) for every stabilizer basis of $R$ and every $d$, at most $6\cdot2^de$ codes have support dimension $\le d$ in that basis;
3. (D) no set $\Sigma$ of $m$ coordinates contains supports of nontrivial $Z$-type logicals of more than $\frac{56}5(e+\lceil\frac m2\rceil)$ codes; and if $e=o(b)$, then for every $\ell=\ell(b)\to\infty$ all but $o(b)$ codes have fewer than $\ell$ coordinates $p$ with $Z_p$ a nontrivial logical (D2 (b) with $q\to0$, $q\ell\to\infty$), while at least $(0.0078-o(1))b$ codes have fewer than $19$.

With $e=o(b)$ the codes are thus *logically spread*: their logical groups $C_s$, subspaces of dimension $b+2$ in $\mathbb F_2^{2b}$, are almost pairwise transverse to any fixed Pauli and to any fixed Lagrangian. Nothing above shows that a decomposition of $W_3\otimes W_b$ cannot be built from such codes. The constraint that has not been used is linearity across terms beyond one functional at a time: each functional kills at most $e$ terms, and none of the families above can be steered to kill more than about $2^{-\dim}$ of the terms of a logically spread decomposition.

## 3 Obstruction

Part 1 is complete: [[S32869]] implies R1 (R-lin), [[S32865]] implies $\gamma(3,b)-\frac b2\to\infty$ (R-bdd), and the weaker, basis-free WS implies R1 (R-WS). Part 2 is not: S32940 stays open. What was proved there is a family of invariants that use the junk space (Theorem C), a contraction trade-off (Theorem D), and three subclasses with slope above $\frac12$: a common frame ($\frac23$), a common junk basis ($\frac47$), many weight-one $Z$-logicals per term ($\frac12+c_\ell$, $\ell\ge19$). The bounded-weight subclass of the brief in its weakest form (one logical of weight $\le w$ per term, supports spread over $R$) is not settled: Theorem C charges such a term with probability about $(3b)^{-w}$ under any measure that does not know the supports, and Theorem D pays $\frac w2$ per term it drops.

Smallest open statements.

- **(O1) WS, card S33037.** A statement about $W_m$ alone: some stabilizer basis sees a linear charge $\sum_v2^{-\dim v}\ge\beta m$ in every decomposition with $(\frac12+\epsilon)m$ terms. It implies R1 (S33036) and hence S32940, and it is implied by [[S32869]]. It is the target I would give line 09 in place of [[S32869]]: the basis may be chosen after seeing the decomposition, and slowly growing dimensions are allowed as long as the charge is linear. The bounded-excess analogue (charge $\to\infty$ at excess $K$) gives $\gamma(3,b)-\frac b2\to\infty$. Restricting WS to $Z$-odd sets $S$ suffices.
- **(O2) logical concentration (not carded).** There is $\kappa>0$ such that every pure decomposition of $\psi_{3,b}$ with at most $(\frac12+\kappa)b$ terms admits a probability measure $\pi$ on the Paulis of $R$ with $\sum_s\pi(C_s\setminus S_s)\ge\kappa b$. By Theorem C it implies S32940 with $\varepsilon=\kappa/18$; but S32940 implies it vacuously (for $\kappa<\varepsilon$ and $b$ large the hypothesis is empty), so (O2) is an equivalent form, a localisation like [[S32805]]. It names the mechanism: a common logical, or a measure concentrated on logicals.

For the adversary (line 11): a counterexample to S32940 must be built from codes that are logically spread in the sense of 2.5, in particular high-dimensional in every stabilizer basis of $R$ simultaneously. Its rows are decompositions of $W_b$ with $(\frac12+o(1))b$ terms whose charge $\sum_v2^{-\dim_{\mathcal M}v}$ is $o(b)$ in every stabilizer basis (Corollary C2 and the last paragraph of 2.4), so they are counterexamples to WS. Sieve-type decompositions of $W_m$ that are high-dimensional only in the computational basis do not suffice.

Why stuck. Every functional available (contractions with $L$-bras, Pauli projections on $L\cup R$ paired with a junk bra, contractions of coordinates of $R$) kills at most $e$ terms, and on a logically spread decomposition each kills a term only when its parameters hit that term's logical group $C_s$ (density $2^{2-b}$) or a low-weight logical. A proof must make $\Theta(b)$ high-dimensional terms share a killing parameter, as in a common frame, or it must use more than one functional at a time: for example, an induction that peels $R$ two coordinates at a time while tracking how the codes $V_s$ and their logical groups move, with Theorem C applied at every level.

## Hand-back

**Part 1 (SKETCH check): correct as written, constant included.** Slice count: the nonzero slices $s_{e_1}$ span $W_b$ and number at most $|T|$ ([[S0373]] (1)). $R$-support dimension $\le$ slice dimension $+2$: the $L$-projection of the support lies in the plane $P$. Theorem A: at most $11.2e$ terms of Schmidt rank $\le2$. Prop B: at most $56\cdot2^we$ low terms of rank 4. Constants check. Only implicit hypothesis: $Z_L$-odd terms, which holds for optimal $T$ ([[S0326]]). Improvement: Prop B (i) charges aligned terms by *slice* dimension, which gives $20\cdot2^w$ in place of $56\cdot2^w$.
- PROVED, S33030 (reduction, assumes S32869, concludes S32804): $\lambda(3)\ge\frac12+\min(\epsilon,\beta/(11.2+20\cdot2^w))$.
- PROVED, S33031 (reduction, assumes S32865, concludes S33032 and S32866): $\gamma(3,b)-\frac b2\ge\min(K,\beta_Kb/(11.2+20\cdot2^{w_K}))$. S33032 is a new conjecture card: $\gamma(3,b)-\frac b2\to\infty$, i.e. infinitely many differences equal 2 ([[S0366]]).
- PROVED, S33036 (reduction, assumes S33037, concludes S32804): a weaker, basis-free W-stability WS (S33037, conjecture: some stabilizer basis, chosen after seeing the decomposition, gives charge $\sum_v2^{-\dim v}\ge\beta m$) already gives $\lambda(3)\ge\frac12+\min(\epsilon,\beta/31.2)$. S32869 implies WS. I suggest line 09 aim at WS.

**Part 2 (pure case S32940): not settled.**
- PROVED, Theorem C (S33033). This is the invariant that uses the junk space. For each of the four junk stabilizer states $\zeta\in\mathcal O\cap W_3^\perp$ ($|111\rangle$ and $e_i-e_j$), pair the bra $\langle Q_L\zeta|$ with $\zeta$ through an $L$-Pauli; this gives functionals $(\langle\xi|\otimes\mathbb 1)(\mathbb 1\pm Q_L\otimes Q_R)$ with *arbitrary* $Q_R$. A rank-4 term is killed exactly when $Q_R$ is a nontrivial logical of its code $V_s$ in the matching class. Result: no Pauli on $R$ is a nontrivial logical of more than $18e$ codes, and no single logical class is realised by one Pauli on more than $4e$. Line 01's (F1)/(F2) are the $Z$-type special case.
- PROVED, S33034, three corollaries:
  - common frame (one Pauli maps $s_{111}$ to $s_{e_1}$ for all terms): $|T|\ge\frac43\chi$, slope $\frac23$;
  - common junk basis (all $s_{111}$ in one stabilizer basis): $\frac87\chi$, slope $\frac47$;
  - basis-free Prop B: $\sum_{T_4}2^{-\tilde d_s(\mathcal M)}\le6e$ for every Lagrangian $\mathcal M$. This improves S32802 from $14e$ to $6e$ and S32806's constant from $25.2$ to $17.2$.
- PROVED, Theorem D (S33035). Contracting $m$ coordinates of $R$ costs $\lceil m/2\rceil$ and charges $\frac5{56}$ for every term whose Schmidt rank drops. A logical supported in the contracted set forces such a drop. Consequence: slope $\frac12+c_\ell$ if every term has at least $\ell\ge19$ weight-one $Z$-logicals ($c_{19}\approx4\cdot10^{-4}$); with single-qubit logicals of any type, $\ell\ge55$.
- Not settled: bounded weight with one spread-out logical per term.
- OPEN, smallest statement: WS (S33037), a statement about $W_m$ alone. It implies R1 and hence S32940. The rows of any pure counterexample are counterexamples to WS. "Logical concentration" (O2) is an equivalent localisation of S32940, so I did not card it.
- What a counterexample must look like: its codes are logically spread, high-dimensional in every stabilizer basis of $R$ at once (Section 2.5).

Cards in `cards-10/`: S33030–S33037. Ids S33038–S33059 unused. No ledger edits.
