# Round 20, angle 02: two-sided / lifting descent

2026-09-19. Pure math, no computation.

## Plan
1. Re-read the framework (round 18 README) and the descent-cap proof (round 19, 09), plus the gadgets.
2. Write down what the $+$ sector gives: $\Pi_{+Q}T^n-A=\Pi_{+Q}(\text{rest})$.
3. Apply gadgets to the $+$ sector.
4. Several checks of $A$ at once: $2^d$ sectors, a dimension count.
5. Template: two-level lifting for $c_7=6$ (round 16 route 23 entry 4).
6. Test on $\{4,5,6,6\}$, $\{5,5,5,6\}$. Verdict.

## Entry 1 (2026-09-19): sector calculus

**Setup.** $T^{\otimes n}=\sum_{j=1}^kA_j$ with $A_j=F_j(T^{\otimes m_j})$ and $d_j=n-m_j$. Let $S_j$ be the signed group fixing the range of $F_j$; it has $\dim S_j\ge d_j$. Choose signs so that $A_1$ is fixed by $+g$ for every $g\in S_1$. Write $s=\dim S_1$. For a character $\chi$ of $S_1$, $P_\chi$ is the joint eigenprojector, and $\chi_0$ is the trivial character, so $P_{\chi_0}A_1=A_1$. Write $B=\sum_{i\ge2}A_i$.

**Lemma 1.1 (the $2^s-1$ sector identities are the single-check descents, Proved).** The following are equivalent:
- (a) $P_\chi T^{\otimes n}=P_\chi B$ for every $\chi\ne\chi_0$;
- (b) $\Pi_{-g}T^{\otimes n}=\Pi_{-g}B$ for every $g\in S_1\setminus\{1\}$;
- (c) $(1-P_{\chi_0})(T^{\otimes n}-B)=0$.

The full identity is equivalent to (c) together with the *$\chi_0$-equation* $P_{\chi_0}(T^{\otimes n}-B)=A_1$.

*Proof.*
- (a)$\Leftrightarrow$(c): $1-P_{\chi_0}=\sum_{\chi\ne\chi_0}P_\chi$, and each $P_\chi$ with $\chi\neq\chi_0$ equals $P_\chi(1-P_{\chi_0})$.
- (b)$\Rightarrow$(c): $P_{\chi_0}=2^{-s}\sum_{g\in S_1}g$ and $\Pi_{-g}=\frac12(1-g)$, so $1-P_{\chi_0}=2^{1-s}\sum_{g\ne1}\Pi_{-g}$.
- (c)$\Rightarrow$(b): $\Pi_{-g}P_{\chi_0}=0$, so $\Pi_{-g}=\Pi_{-g}(1-P_{\chi_0})$.

For the last claim, split $T^{\otimes n}-B-A_1$ into $P_{\chi_0}$ and $1-P_{\chi_0}$ parts. $\square$

**Reading.** The "$2^d-1$ identities for the rest" carry exactly the information of the $2^s-1$ one-sided descents; no multi-check sector says more. What is left over is the $\chi_0$-equation, i.e. the $+$ side. So "two-sided descent" means: *one-sided descents plus the $\chi_0$-equation*.

**Lemma 1.2 (Pauli-lift dichotomy, Proved).** Let $A$ be fixed by a signed isotropic group $S$, and let $g$ be a Pauli.
1. If some $h\in S$ with $hA=\epsilon A$ anticommutes with $g$, then $\Pi_{+g}A=\epsilon\,h\,\Pi_{-g}A$. The two sector components are Pauli translates of each other.
2. If $g$ commutes with $S$ and $\pm g\in S$, then one of $\Pi_{\pm g}A$ is $A$ and the other is $0$.
3. If $g$ commutes with $S$ and $\pm g\notin S$, then $g$ acts on the code as a nontrivial logical Pauli $\bar g$. For $A=F(T^{\otimes m})$ we get $\Pi_{\pm g}A=F(\Pi_{\pm g'}T^{\otimes m})$ for a nontrivial Pauli $g'$ on the $m$ input qubits (pull $\bar g$ back through the normal form $F=C_{\rm out}(\langle0^k\rvert C_{\rm in}\,\cdot\,\otimes\lvert0\cdots\rangle)$).

*Proof.* For 1: $h\Pi_{-g}=\Pi_{+g}h$, so $\Pi_{+g}A=\epsilon\Pi_{+g}hA=\epsilon h\Pi_{-g}A$. Parts 2 and 3 follow from the stabilizer formalism. $\square$

At the level of stabilizer states the dichotomy is sharper. Every stabilizer state $b$ is fixed by $+g$ (it lives in the $+g$ sector only), or by $-g$ (the $-g$ sector only), or is a Pauli lift ($\Pi_{+g}b=\epsilon h\Pi_{-g}b$ with $h\in\mathrm{Stab}(b)$). There is no fourth case.

**Lifting form of the $\chi_0$-equation (Proved, a restatement).** Fix $g\in S_1$ and an optimal decomposition $B=\sum_tc_tb_t$. Split the index set as $M\sqcup P\sqcup L$: fixed by $-g$, fixed by $+g$, and lifts. Then
$$\Pi_{-g}T^{\otimes n}=\sum_{t\in M\cup L}c_t\Pi_{-g}b_t,\qquad \Pi_{+g}T^{\otimes n}-A_1=\sum_{t\in P}c_tb_t+\sum_{t\in L}\epsilon_t c_t\,h_t\,\Pi_{-g}b_t .$$
This is the heterogeneous version of the two-level lifting used for $c_7=6$ (round 16, route 23, entry 4.1): the $-$ sector terms must lift by Paulis to the $+$ sector, up to $A_1$ and the pure-$+$ terms.

## Entry 2 (2026-09-19): what the gadgets do to the $+$ sector

**Lemma 2.1 (singlet gadget on the $+$ sector gives a null identity, Proved).** Let $g=Q\in S_1$ with $Q_j\ne Q_k$. By round 18 route 05, Lemma 2.2, $\langle\Psi^-\rvert_{jk}\Pi_{\sigma Q}T^{\otimes n}=\tfrac\sigma2\det(Q_jT,Q_kT)\,Q_rT^{\otimes(n-2)}$. So the two sectors map to **opposite** multiples of the same vector. With $\Gamma$ normalised so that $\Gamma\Pi_{-Q}T^{\otimes n}=T^{\otimes(n-2)}$:
- the $-$ sector gives $T^{\otimes(n-2)}=\sum_{i\ge2}\Gamma\Pi_{-Q}A_i$, which is ordinary descent;
- the $+$ sector gives $-T^{\otimes(n-2)}=\Gamma A_1+\sum_{i\ge2}\Gamma\Pi_{+Q}A_i$.

Their sum is $0=\sum_{i=1}^k\langle\Psi^-\rvert_{jk}A_i$, which is just $\langle\Psi^-\rvert_{jk}T^{\otimes n}=0$ applied to the identity. The $+$ sector adds exactly this **null identity**. $\square$

The same holds for the second bra orthogonal to $T^{\otimes2}$, $\lvert\Gamma\rangle=\lvert00\rangle-i\lvert11\rangle$ (route 05, Lemma 2.1).

**Lemma 2.2 (null identities determine the identity up to the Galois pencil, Proved).** Let $v\in(\mathbb C^2)^{\otimes n}$ with $n\ge2$. If $\langle\Psi^-\rvert_{jk}v=0$ and $\langle\Gamma\rvert_{jk}v=0$ for all pairs $j<k$, then $v\in\mathrm{span}(\mathrm{cat}_n,D_n)$.

*Proof.*
- The $\Psi^-$ conditions give $v_{\cdots0_j\cdots1_k\cdots}=v_{\cdots1_j\cdots0_k\cdots}$. So $v$ is invariant under all transpositions, hence symmetric: $v_x=f(\lvert x\rvert)$.
- The bra $\langle\Gamma\rvert=\langle00\rvert+i\langle11\rvert$ gives $f(w)+if(w+2)=0$, i.e. $f(w+2)=if(w)$.
- The solutions are $f(0)\,\mathrm{cat}_n+f(1)\,D_n$. $\square$

**Corollary 2.3 (Proved).** Put $v=\sum_iA_i-T^{\otimes n}$. The null identities from all pairs say exactly that $\sum_iA_i$ is a point $a\,\mathrm{cat}_n+b\,D_n$ of the Galois pencil. A single one-sided descent then forces $(a,b)=(1,\omega)$. Indeed, $\Gamma\Pi_{-Q}$ sends $\mathrm{cat}_n$ and $D_n$ to two linearly independent vectors (they are $\mathbb Q(i)$-rational up to one common scalar, and their $\omega$-combination is $T^{\otimes(n-2)}$; this is the label map $\lambda\mapsto\lambda$ or $i/\lambda$ of round 19 route 03, and $i/\omega=\omega$). So singlet-type two-sided descent is **exactly** the original identity: nothing is lost and nothing is gained. The only question is how to exploit it term by term.

**Lemma 2.4 ($XX$-type gadget on the $+$ sector, Proved).** For $Q=Q_rX_jX_k$, round 18 Lemma 3.1 gives $\langle00\rvert_{jk}\Pi_{\sigma Q}T^{\otimes n}=\tfrac12(1+\sigma iQ_r)T^{\otimes(n-2)}$. Adding the two sectors gives $\langle00\rvert_{jk}T^{\otimes n}=T^{\otimes(n-2)}=\sum_{i=1}^k\langle00\rvert_{jk}A_i$. This is a **restriction identity** at $n-2$ in which every term survives with saving $d_i-2$, possibly vanishing. $\square$

**Corollary 2.5 (pattern-level two-sided descent is exhausted, Proved).** Consider any identity obtained from a $\{4,5,6,6\}$, $\{5,5,5,6\}$ or $\{6,6,6,6\}$ identity by one-sided descents, $+$ sector gadgets and restrictions, iterated in any order. Each is either a null identity or has a realized pattern.
- New patterns only come from restrictions. They are $\{2,3,4,4\}$, $\{3,3,3,4\}$ and $\{4,4,4,4\}$ and their descendants.
- All of these lie below $\{4,4,4,4\}$, which is realized by splitting a QPG term (round 19 route 09, fact (S)).
- The one-sided descendants are realized by round 19 route 09, Theorem 3.2.
- Null identities are realized trivially ($F-F$).

So route 09's barrier extends verbatim. **No argument that only asks "is the derived pattern realized?" can use the $+$ sector.** A two-sided kill must be term-level: it must use the *same* vectors across several derived identities.

## Entry 3 (2026-09-19): term-level descent, kill costs

After Cor 2.5, anything that goes beyond descent must use cheap *multi*-kills. Here is the precise bookkeeping.

**Definition.** A *$T$-contraction of depth $c$* is a stabilizer map $G:n\to n-c$ with $GT^{\otimes n}=\kappa\,T^{\otimes(n-c)}$ and $\kappa\ne0$. For $J\subseteq[k]$, $\mathrm{cost}(J)$ is the least depth of a $T$-contraction with $GA_j=0$ for all $j\in J$.

**Lemma 3.1 (cost descent, Proved).** If $G$ has depth $c$ and kills $J$, then $\{d_i-c\}_{i\notin J}$ (as a sub-multiset, since images may vanish) is realized at $n-c$. So the pattern is dead as soon as some $J$ has $\mathrm{cost}(J)\le c$ with $\{d_i-c\}_{i\notin J}$ satisfying the criterion $d_{(t)}\ge2t-1$ (round 19 route 09, Thm 1.2). *Proof.* As in route 05's Theorem 3.1. $\square$

**Kill thresholds $\tau(J)$ (Proved by the criterion).** A pattern survives only if $\mathrm{cost}(J)\ge\tau(J)$ for every $J$:

| pattern | $\tau=2\lvert J\rvert$ except |
|---|---|
| $\{4,5,6,6\}$ ($A_1..A_4$) | $\tau(\{A_3,A_4\})=3$, $\tau(\{A_1,A_3,A_4\})=5$, $\tau(\{A_2,A_3,A_4\})=4$ |
| $\{5,5,5,6\}$ ($B_4$ the 6) | $\tau(\{B_4\})=1$, $\tau(\{B_i,B_4\})=3$, $\tau(\{B_i,B_j,B_4\})=5$ |
| $\{6,6,6,6\}$ | none: $\tau(J)=2\lvert J\rvert$ for $\lvert J\rvert\le3$ |
| QPG $\{4,4,4\}$ (sanity check) | none: $\tau(J)=2\lvert J\rvert$ for $\lvert J\rvert\le2$ |

Sample checks:
- $\{4,5,6,6\}$ with $J=\{A_1,A_2\}$: $c=3$ leaves $\{3,3\}$, which is dead; $c=4$ leaves $\{2,2\}$, which is realized. So $\tau=4$.
- $J=\{A_2,A_3\}$: $c=3$ leaves $\{1,3\}$, dead.
- $\{5,5,5,6\}$ with $J=\{B_1,B_4\}$: $c=2$ leaves $\{3,3\}$, dead; $c=3$ leaves $\{2,2\}$, realized.

Sequential gadgets always achieve $\mathrm{cost}(J)\le2\lvert J\rvert$. After each descent the surviving terms still have saving $\ge2$, so they still have a check.

**So the question is exactly this: must a winner admit a multi-kill beating the gadget rate of 2 sites per term?** QPG has the same threshold profile $\tau=2\lvert J\rvert$ and exists, so QPG itself has no such multi-kill (Proved: otherwise $\{4,4,4\}$ would descend to a dead pattern). This is a barrier (Heuristic): the cost conditions on $\{4,5,6,6\}$ are pointwise no stronger than those a genuine identity (QPG) satisfies. For $\{6,6,6,6\}$ they coincide with route 05's principle "two sites absorb exactly one check".

**Lemma 3.2 (local Kraft kill, Proved).** Let $U$ be a set of sites and $\beta=(P_u)_{u\in U}$ a choice of single-site bases, each $P_u\in\{X,Y,Z\}$. Let $W_j\subseteq\mathbb F_2^U$ be the affine subspace cut out by the elements of $S_j$ that are supported in $U$ and diagonal in $\beta$ (letters in $\{I,P_u\}$), read as parity conditions with their signs. Let $z_j=\operatorname{codim}W_j$. If $\bigcup_{j\in J}W_j\ne\mathbb F_2^U$, then $\mathrm{cost}(J)\le\lvert U\rvert$. In particular this holds if $\sum_{j\in J}2^{-z_j}<1$. If moreover $\lvert U\rvert<\tau(J)$, the identity does not exist.

*Proof.* Pick $x\notin\bigcup W_j$ and let $\pi=\bigotimes_u\langle p_u\rvert$ be the matching product eigenbra. Each $\langle p\vert T\rangle\ne0$, so $\pi T^{\otimes n}\propto T^{\otimes(n-\lvert U\rvert)}$. For $j\in J$, some diagonal $g\in S_j$ has $\pi g=-\sigma_g\pi$, so $\pi A_j=\pi\sigma_ggA_j=-\pi A_j=0$. $\square$

**Corollary 3.3 (forbidden local configurations, Proved).** In a $\{4,5,6,6\}$ identity:
- (a) No term has a weight-1 check (cost 1; thresholds $\ge2$). Round 18 already had this for $n=6$.
- (b) For each pair $J$ with $\tau(J)=4$, there are no letter-compatible checks $g\in S_i$, $g'\in S_j$ with $\mathrm{supp}\,g\ne\mathrm{supp}\,g'$ inside a common 3-set. Two affine hyperplanes of $\mathbb F_2^3$ with different directions never cover. Example: $-Z_1Z_2\in S_1$ and $-Z_2Z_3\in S_2$ is fatal via $\langle000\rvert_{123}$.
- (c) No triple $J$ admits a product kill on fewer than $\tau(J)$ sites.

For $\{5,5,5,6\}$ the same holds for the three $5$-terms among themselves. The $6$-term may have a weight-1 check.

## Entry 4 (2026-09-19): the sector dimension count is capped

The brief asks for an invariant that compares "the span of the rest's projections across sectors" with what 3 terms can supply. Here are the natural versions, and a proof that each one is dominated by single-check bounds.

**Setup.** $B=\sum_{t=1}^{r_B}c_tb_t$ is optimal, with $r_B\le\sum_{i\ge2}\chi(n-d_i)$. For a stabilizer state $b$, its *sector set* $\Sigma(b)=\{\chi:P_\chi b\ne0\}$ is a coset of a subgroup of $\widehat{S_1}$. Its size is $2^{s-a(b)}$, where $a(b)=\dim(S_1\cap\pm\mathrm{Stab}\,b)$, and all its sector components are Pauli translates of one another (Lemma 1.2).

**(i) Rank count per sector (Proved).** For every $\chi\ne\chi_0$, $\#\{t:\chi\in\Sigma(b_t)\}\ge\chi(P_\chi T^{\otimes n})$.

**(ii) Galois version (Proved).** By the span lemma (round 18, Lemma 2.1), the $\mathbb Q(i)$-span $W$ of all $r$ terms contains $\mathrm{cat}_n$ and $D_n$. Since $P_{\chi}W=P_\chi W_B$ for $\chi\ne\chi_0$ (the $A_1$ terms live in $\chi_0$), the $B$-terms that meet $\chi$ span both $P_\chi\mathrm{cat}_n$ and $P_\chi D_n$. So their number is at least the *joint rank* $\chi(P_\chi\mathrm{cat}_n,P_\chi D_n)$.

**(iii) Summed version.** $\sum_t\lvert\Sigma(b_t)\setminus\{\chi_0\}\rvert\ge\sum_{\chi\ne\chi_0}\chi(P_\chi T^{\otimes n})$.

**Proposition 4.1 (cap, Proved).** Suppose every $b_t$ is *spread*, i.e. $a(b_t)=0$ and $\Sigma(b_t)$ is all of $\widehat{S_1}$. Then (i)–(iii) all follow from the single-check inequalities
$$r_B\ \ge\ \max_{g\in S_1\setminus1}\chi(\Pi_{-g}T^{\otimes n})\qquad\text{and}\qquad r_B\ \ge\ \max_g\chi_{\rm joint}(\Pi_{-g}\mathrm{cat}_n,\Pi_{-g}D_n).$$

*Proof.* In the spread case every left side of (i)–(ii) equals $r_B$. Every $\chi\ne\chi_0$ lies in the $-g$ half for some $g$, and $P_\chi=P_\chi\Pi_{-g}$ does not raise rank or joint rank. For (iii), both sides are sums over the 15 sectors of terms dominated as in (i). $\square$

The joint rank adds nothing either. The gadget $\Gamma_g$ is $\mathbb Q(i)$-rational up to one scalar, so $\chi_{\rm joint}(\Pi_{-g}\mathrm{cat}_n,\Pi_{-g}D_n)\ge\chi_{\rm joint}(\mathrm{cat}_{n-2},D_{n-2})=\chi(n-2)$, the same bound as the plain rank.

**Why the spread case cannot be excluded by counting (Proved remark).**
- Alignment only *lowers* the left sides. Route 11's level separation already says this: at most $r_B-\chi(\Pi_{-g}T^{\otimes n})$ terms of $B$ contain $+g$.
- Summing over $g$ gives $\sum_t(2^{a^+(b_t)}-1)\le\sum_g\big(r_B-\chi(\Pi_{-g}T^{\otimes n})\big)$, where $a^+(b)=\dim(S_1\cap\mathrm{Stab}^+b)$ counts elements with the same sign as in $A_1$. This is an **upper** bound on alignment, and $a^+\equiv0$ satisfies it.

So every counting invariant built from sector supports, sector ranks or Galois joint ranks is implied by the single-check bound $r_B\ge\chi(\Pi_{-g}T^{\otimes n})$ for the worst $g\in S_1$. Beyond that, the only content is "all 15 elements of $S_1$ must be $r_B$-cheap": the cheap-set test of round 18 route 02, which is circular at general $n$ (round 19 route 11).

**Size of the slack.** Heuristic: assume $\chi(m)\approx C\lambda_0^m$ with $\lambda_0=3^{1/4}$.
- For $\{4,5,6,6\}$, the complement of $A_1$ has $r_B/\chi(n-2)\approx\lambda_0^{-3}+2\lambda_0^{-4}=0.439+0.667=1.105$.
- For $\{5,5,5,6\}$, the complement of a 5 has $2\lambda_0^{-3}+\lambda_0^{-4}=1.211$.
- For $\{6,6,6,6\}$ it is $3\lambda_0^{-4}=1$ exactly, which is borderline.

A counting kill would need $\max_{g\in S_1}\chi(\Pi_{-g}T^{\otimes n})>1.105\,\chi(n-2)$ for **every** admissible 4-dimensional $S_1$. That is an exponential-type statement about projections, i.e. Theorem U again.

## Entry 5 (2026-09-19): the lifting template, and why it has no teeth at large $n$

**The $c_7=6$ template.** Round 16 route 23 entry 4.1 gives it in its $c_9$ form. The killed term is a *single stabilizer state* $\lvert0^m\rangle$. The other terms must restrict to an optimal decomposition of the $-$ sector, and their Pauli partners must reproduce the $+$ sector up to that one ray. The two sides are coupled only through the **error budget** $E$ = rank of what the lifts need not explain: the killed term plus the pure-$+$ terms. Here $E=1$, and that is why the method had teeth. It still needed the full list of optimal decompositions, which came from a computer.

**Lemma 5.1 (phase mismatch at a $ZZ$ check, Proved).** Let $g=\sigma Z_aZ_b$, so that
$$\Pi_{+ZZ}T^{\otimes n}=\mathrm{cat}_2\otimes T',\qquad \Pi_{-ZZ}T^{\otimes n}=\omega\Psi^+\otimes T',\qquad T'=T^{\otimes(n-2)} .$$
For a lift $h\in\mathrm{Stab}(b)$ anticommuting with $Z_aZ_b$, $h\vert_{ab}\in\{X,Y\}\otimes\{I,Z\}$ up to the swap of $a$ and $b$. With $h\vert_{ab}=P\otimes R$:
- $\langle00\rvert h=p_0\langle10\rvert\otimes h'$ and $\langle11\rvert h=p_1r\langle01\rvert\otimes h'$;
- $(p_0,p_1)=(1,1)$ for $X$ and $(-i,i)$ for $Y$, and $r=\pm1$;
- so the ratio is $p_1r/p_0=\pm1$.

The $+$ sector of $T^{\otimes n}$ needs ratio $\langle11\vert\cdot\rangle/\langle00\vert\cdot\rangle=i$. That is an $S$-gate lift, not a Pauli lift (this is route 05's Lemma 2.3 seen from the lifting side). $\square$

**Proposition 5.2 (what the mismatch buys, Proved in the product case).** Assume every lift term has $\Pi_{-g}b_t=\Psi^+\otimes\sigma_t$ and $h'_t=I$. Split the lifts by $\rho_t=\pm1$ into $u_\pm=\sum_{\rho_t=\pm1}\epsilon_tc_t\sigma_t$. The $\chi_0$-equation gives
- $T'-(u_++u_-)=e_0$,
- $iT'-(u_+-u_-)=e_1$,

where $\chi(e_0),\chi(e_1)\le E:=\chi(A_1)+\lvert P\rvert$. Hence $2u_\pm=(1\pm i)T'-e_0\mp e_1$, so $\chi(u_\pm)\ge\chi(n-2)-2E$. The two sums use disjoint terms, which gives
$$r_B\ \ge\ 2\chi(n-2)-4E,\qquad E\le\chi(n-d_1)+r_B-\chi(n-2).$$

This is a genuine **two-sided** inequality: the one-sided bound is only $r_B\ge\chi(n-2)$. But it beats the one-sided bound only when $E<\chi(n-2)/4$.

**Scaling (Heuristic, from the growth proxy $\chi(m)\approx C\lambda_0^m$).** $E\ge\chi(n-d_1)\approx\lambda_0^{-(d_1-2)}\chi(n-2)$, and $\lambda_0^{-(d-2)}<\frac14$ iff $d-2>4\log_34\approx5.05$, i.e. $d_1\ge8$.
- In $\{4,5,6,6\}$, $\{5,5,5,6\}$ and $\{6,6,6,6\}$ every killed term has $d\le6$, so $E\ge\chi(n-2)/3$ and the inequality is empty.
- Counting the slack too, $E\approx0.68\chi(n-2)$ for the $A_1$ of $\{4,5,6,6\}$, and $E\approx0.68\chi(n-2)$ again for an $A_3$.

**Reading.** Two-sided lifting has teeth only when the killed term is tiny compared with $\chi(n-2)$: a single ray, or a term with saving $\ge8$. That explains both why it worked for $c_7$ and at $n=6,7$ (round 18 route 02, round 19 route 02, where $d=6$ terms are rays or pairs) and why it fades. By upward closure a wall pattern must be killed at **all large** $n$, and there $\chi(n-6)/\chi(n-2)$ does not shrink. **The wall patterns are exactly the regime in which the $+$ sector is dominated by the killed term itself.**

**Using several checks at once does not help.** Lemma 1.1 shows the extra sectors are the single-check descents. The $\chi_0$-equation is a single equation, and its budget $E$ always contains all of $A_1$.

## Entry 6 (2026-09-19): self-check and verdict

**Adversarial checks.**
- Lemma 2.2 needs both families of null bras, $\Psi^-$ and $\Gamma$. With $\Psi^-$ alone, only symmetry follows.
- Cor 2.3's independence of $\Gamma\Pi_{-Q}\mathrm{cat}_n$ and $\Gamma\Pi_{-Q}D_n$: the images of the two parity classes either keep disjoint parity supports (common scalar in $\mathbb Q(i)$) or are swapped (common scalar in $\omega\mathbb Q(i)$). In both cases both images are nonzero, since their combination is $T^{\otimes(n-2)}$ with both Galois parts nonzero. OK.
- Cor 3.3(b): two affine hyperplanes of $\mathbb F_2^3$ cover the space only if they are parallel and complementary. With equal letters on equal supports they are the same Pauli, and that Pauli would be a shared signed check (excluded by route 09 Prop 2.4) or an opposite-sign pair (which does cover, so no kill). Different supports make them non-parallel. OK.
- In Prop 5.2 the product assumptions ($\Pi_{-g}b_t=\Psi^+\otimes\sigma_t$, $h'_t=I$) are real restrictions. Without them the lifts carry arbitrary Paulis $h'_t$ on the rest, and I found no rank inequality at all. So the general two-sided statement is weaker than 5.2, which is already empty for the wall.
- The $\lambda_0$-proxy numbers in Entries 4–5 are heuristics. If a wall identity existed, $\chi$ would grow more slowly and the ratios $\chi(n-6)/\chi(n-2)$ would be *larger*, so $E$ would be even bigger. The heuristic errs in the adversary's favour, so the negative conclusion is robust.

## Verdict

**No kill of $\{4,5,6,6\}$, $\{5,5,5,6\}$ or $\{6,6,6,6\}$.** What this route establishes:

1. **Proved (95%).** The $2^s-1$ sector identities of a multi-check term are *equivalent* to its $2^s-1$ single-check descents (Lemma 1.1). Multi-check sectors carry no new information. The genuinely two-sided content is one equation, the $\chi_0$-equation.
2. **Proved (90%).**
   - Singlet-type gadgets turn the $+$ sector into null identities (Lemma 2.1).
   - Null identities over all pairs pin $\sum A_i$ to the Galois pencil (Lemma 2.2), and one descent then recovers the identity (Cor 2.3).
   - $XX$-type gadgets turn the $+$ sector into restriction identities (Lemma 2.4).
   - **Pattern-level two-sided descent is exhausted** (Cor 2.5): every derived pattern lies below the realized $\{4,4,4,4\}$.
3. **Proved (90%), new tools.**
   - Kill-cost bookkeeping and the threshold table (Entry 3). The wall patterns survive iff no multi-kill beats 2 sites per term, which is the same profile QPG satisfies.
   - Local Kraft kills (Lemma 3.2) and forbidden local configurations (Cor 3.3). For example, in $\{4,5,6,6\}$ the terms $A_1,A_2$ cannot carry checks $-Z_1Z_2$ and $-Z_2Z_3$.
4. **Proved (85%) cap.** Every sector-count or Galois joint-rank invariant is implied by the single-check bound $r_B\ge\max_{g\in S_1}\chi(\Pi_{-g}T^{\otimes n})$ (Prop 4.1).
5. **Two-sided lifting.**
   - Proved in product form: the $ZZ$ phase mismatch gives $r_B\ge2\chi(n-2)-4E$.
   - Heuristic: this is empty unless the killed term has $d\ge8$ or is a single ray. That explains the $c_7$ and $n\le7$ successes and why they cannot reach all $n$.

**Where a proof would have to come from.** Either (a) a *rigidity* theorem, e.g. a classification of $\{2,2\}$ or $\{3,4,4\}$ identities that is strong enough to force a sub-gadget-rate multi-kill, or (b) an exponential lower bound on $\max_{g\in S}\chi(\Pi_{-g}T^{\otimes n})$ over 4-dimensional isotropic $S$, which is Theorem U territory. Two-sided descent reduces to (a). It is not a new invariant.

**Confidence:**
- that two-sided or multi-sector descent cannot by itself kill the wall: 85%;
- that a 4-term winner exists: under 5% (unchanged).
