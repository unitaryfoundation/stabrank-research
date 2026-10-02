# Route 08: the $k=1$ calibration ($W_n$)

**Status:** DONE (2026-09-27). Main result: $\chi_\delta(W_n)\ge\frac{3(1-\delta^2)}{8}\cdot\frac{n}{\log_2n+3}$ for every $\delta<1$, and in capture form $\mathrm{cap}_M(W_n)\le\frac83(\log_2n+3)\frac Mn$ (**Proved**, §3). The same mechanism gives a robust *linear* bound $\chi_\delta(D^n_k)\ge c_{k,\delta}\,n$ for $k\ge2$ (**Proved**, §4). It also gives a strictly larger restricted class with a super-quadratic bound at $k=3,5$: at most $c\,n$ terms of dimension $\ge n^{1-2/k-\epsilon}$, arbitrarily many below that (**Proved**, §4). The engine refutes the "factor 2 per step is intrinsic" claim of the W paper and the constant-$\delta$ impossibility reading of the Dicke paper's Theorem `thm:nu1` (§5). Pure reasoning; Read/Write/Edit only.

Labels: **Proved** (full proof here), **Sketch**, **Conjecture**, **Refuted**.

Notation: $E=E_n=\{e_1,\dots,e_n\}=\Lambda_1$ and $W_n=n^{-1/2}\mathbf 1_E$. $F(W_n)=9/(4n)$ for $n\ge3$. A term $s$ has support flat $A$, direction space $\vec A$, $d=\dim A$. $G_s$ is its *signed* stabilizer group: $2^n$ Hermitian Paulis $g$ with $gs=s$. For $g=\pm i^{a\cdot b}X^aZ^b$, $a$ is the $X$-part. $\Pi_g=\tfrac12(I-g)$.

## 0. Summary

1. **Literature (§1).** The W paper (`writeup/wstate/main.tex`, Prop `prop:approx`, Problem `prob:approx`) proves linearity only at $\delta\le2^{-cn}$ and says "at constant $\delta$ ... we know of no lower bound that grows with $n$". That was slightly too pessimistic: the Dicke paper's unconditional $\mathrm{cap}_M\le F\,\Xi(M)$ plus Kalra–Sinha's $\ell_1$ bound already gives $\Omega(\log n/\log\log n)$ at every $\delta<1$. Round 23 route 02 §8.5 listed the question as open.
2. **Isotropic kill lemma (§2, Proved).** Average $\Pi_g$ over the signed stabilizer group of the term being killed: $\mathbb E_{g\in G_s}\Pi_g=\tfrac12(I-\lvert s\rangle\langle s\rvert)$. So the *error* halves on average, like the target. After the projection, the first coordinate restriction halves the error *exactly*, because $\Pi_gv$ is $g$-antisymmetric. Together these remove the per-step error doubling that confined the projection–separation induction to $\delta=2^{-\Omega(n)}$. Excluding the $X$-parts of weight $\le w$ costs a factor $1/(1-\binom d{\le w}2^{-d})$, which is negligible for high-dimensional terms.
3. **$W_n$ (§3, Proved).** Kill high-dimensional terms at cost $1+O(2^{-d})$ each, then finish with coverage ($\lvert A\cap E\rvert\le d+1$) once all remaining terms are low-dimensional. Result: $\chi_\delta(W_n)=\Omega((1-\delta^2)n/\log n)$ at every $\delta<1$, and $\mathrm{cap}_M(W_n)=O(M\log n/n)=O(\log n)\cdot MF$. **This is the $k=1$ case of 04's Conj 7.3, with $\log n$ in place of $\log^kM$.** No $k=1$ amplifier with more than logarithmic gain exists.
4. **$D^n_k$, $k\ge2$ (§4, Proved).** Same engine, with $X$-parts of weight $\ge2k+1$ and $k+1$ restrictions per step. Result: $\chi_\delta(D^n_k)\ge c_{k,\delta}n$ at every $\delta<1$, the first robust linear bound for $k\ge2$; the coverage end-game never binds. **Mixed-dimension class:** if at most $c_{k,\delta}n$ terms have dimension $\ge D$, with $D\ge(2k+2)\log_2n$, then $M\ge c'\binom nk/\binom D{\le k}$. At $k=3$ with $D=n^{1/3-\epsilon}$ this is $n^{2+3\epsilon}$; at $k=5$ with $D=n^{3/5-\epsilon}$ it is $n^{2+5\epsilon}$. This strictly contains 04 Cor 2.3.
5. **Corrections (§5).** Refuted: the W paper's "the loss of a factor 2 per step is intrinsic to every one-term-per-projection induction" (line 362). Also refuted: the Dicke paper's conclusion from Theorem `thm:nu1` that "no mechanism of this class proves a bound at constant $\delta$ that grows with $n$", its claim that the projection–separation induction is rescued by no polynomially small $\delta$, and brief fact 6 as a constraint on robust mechanisms. The $\nu$ computation there is correct. The error is using $\lVert\Pi\rVert_{\rm op}$ for a map that may be chosen *after* seeing the error. The linear cap (Theorem `thm:etastar`) is untouched.
6. **What does not transfer (§6–§7).** The engine is inductive, one term per $O(k)$ qubits, so it is capped at linear by `thm:etastar`. For $k=3,5$ it can contribute only (a) robustness for free to any future kill mechanism that uses isotropic families, and (b) the mixed-dimension class. The capture program's residual (drifting covers) is *not* what limits $k=1$, and at $k=1$ it is harmless up to $\log n$.

## 1. Literature position (task 1)

What is known about robust or approximate rank of $W_n$ in the repo and the cited literature, before this route:
- **Exact:** $\chi(W_n)=\lceil n/2\rceil$ (W paper, Thm `thm:main`).
- **Exponentially small error:** $\chi_\delta(W_n)\ge\min(\lfloor(n-1)/2\rfloor,\lfloor1+\log_2(1/\delta)-\tfrac12\log_2n\rfloor)$ (W paper, Prop `prop:approx`). It is linear only for $\delta\le2^{-cn}$, and $O(1)$ at constant $\delta$. The paper attributes this to "a factor 2 per step [that] is intrinsic".
- **Restricted classes at constant $\delta$ (Dicke paper):**
  - disjoint supports: $\chi_\delta(W_n)\ge\tfrac49n(1-\delta^2)$ (Cor `cor:disjointdicke`);
  - overlap components of size $\le2$: $\Omega(n)$ (Cor `cor:cluster`);
  - bounded dimension: dimension–coverage.
  - Round 23 route 04 adds single-flat clusters, polylog loss.
- **Unconditional at constant $\delta$ (Proved, from cited results):** Dicke paper Prop `prop:gersh` gives $\mathrm{cap}_M\le F\,\Xi(M)$, with $\Xi(M)=\sup\{\xi(\eta):\lVert\eta\rVert=1,\chi(\eta)\le M\}$. Kalra–Sinha's Minkowski argument (`LITERATURE.md` §2) gives $\lVert c\rVert_1\le\sqrt e(2M)^{(2M+1)/2}$, so $\Xi(M)\le e(2M)^{2M+1}$. Hence $1-\delta^2\le\frac9{4n}e(2M)^{2M+1}$ and $\chi_\delta(W_n)=\Omega(\log n/\log\log n)$.
  - So the W paper's sentence "we know of no lower bound on $\chi_\delta(W_n)$ that grows with $n$" (Discussion, and §`sec:approx` last paragraph) was already inaccurate. It considered only the fidelity route ($F(u)$ of the approximant), not the extent route.
- **Problem `prob:approx` of the W paper** ("Is $\chi_\delta(W_n)=\Omega(n)$ at constant $\delta$?") was open. §3 answers it up to a $\log n$ factor.
- No paper in the 2025–26 sweep (`LITERATURE.md` §8) bears on $\chi_\delta(W_n)$.

## 2. The engine: isotropic kill families

**Lemma 2.1 (isotropic kill; Proved).** Let $s$ be a unit stabilizer state on $n$ qubits with support $A$ ($\dim A=d$) and signed stabilizer group $G=G_s$. Then:
- (i) $\Pi_g$ is an orthogonal projection with $\Pi_gs=0$, and it maps every stabilizer state to a stabilizer state or $0$;
- (ii) the $X$-part map $G\to\vec A$ is onto, with fibres of size $2^{n-d}$;
- (iii) for every $v$ and every $B\subseteq\vec A$ with $\lvert B\rvert<2^d$ there is $g\in G$ with $X$-part $a_g\notin B$ and
$$\lVert\Pi_gv\rVert^2\ \le\ \frac{\lVert v\rVert^2}{2\,(1-\lvert B\rvert2^{-d})} ;$$
- (iv) (refined, $B=\{0\}$) there is $g\in G$ with $a_g\ne0$ and
$$\lVert\Pi_gv\rVert^2\ \le\ \frac{\lVert v\rVert^2}2+\frac{2^{-d}\lVert v\mathbf 1_A\rVert^2-\lvert\langle s,v\rangle\rvert^2}{2(1-2^{-d})} .$$

*Proof.*
- (i) $g$ is a Hermitian Pauli with $g^2=I$, so $\Pi_g$ is an orthogonal projection, and $\Pi_gs=\tfrac12(s-s)=0$. The second claim is (P1) of the W paper.
- (ii) Standard: $X^aZ^b$ stabilizes $s$ up to sign only if $a\in\vec A$ (it translates the support by $a$). For each $a\in\vec A$ the admissible $b$ form a coset of $\vec A^\perp$, of size $2^{n-d}$. Together this is $2^d\cdot2^{n-d}=2^n=\lvert G\rvert$.
- (iii) $\frac1{\lvert G\rvert}\sum_{g\in G}g$ is the projector onto the common $+1$ eigenspace of $G$, which is $\mathbb C s$. Hence
$$\sum_{g\in G}\lVert\Pi_gv\rVert^2=\sum_g\langle v,\Pi_gv\rangle=\frac{\lvert G\rvert}2\big(\lVert v\rVert^2-\lvert\langle s,v\rangle\rvert^2\big)\le\frac{\lvert G\rvert}2\lVert v\rVert^2 .$$
The terms with $a_g\in B$ are nonnegative and there are $\lvert B\rvert2^{n-d}$ of them, so the average over the remaining $\lvert G\rvert(1-\lvert B\rvert2^{-d})$ elements is at most $\lVert v\rVert^2/(2(1-\lvert B\rvert2^{-d}))$. Some element is at most the average.
- (iv) $G^Z=\{g:a_g=0\}$ is a subgroup of size $2^{n-d}$, consisting of signed $Z^b$ with $b\in\vec A^\perp$ and signs fixed by $s$. Its common $+1$ eigenspace is $L^2(A)$. So $\sum_{g\in G^Z}\lVert\Pi_gv\rVert^2=\frac{\lvert G^Z\rvert}2(\lVert v\rVert^2-\lVert v\mathbf 1_A\rVert^2)$. Subtract this from the identity in (iii) and divide by $\lvert G\setminus G^Z\rvert=2^n(1-2^{-d})$. $\square$

**Lemma 2.2 (antisymmetric halving; Proved).** Let $g$ have $X$-part $a\ne0$ and let $a_p=1$. For every $v$, the restriction of $w=\Pi_gv$ to $\{x_p=0\}$ has exactly half the squared norm: $\lVert w\mathbf 1_{x_p=0}\rVert^2=\tfrac12\lVert w\rVert^2$.
*Proof.* $gw=g\Pi_gv=-\Pi_gv=-w$, and $\lvert(gw)(x)\rvert=\lvert w(x+a)\rvert$, so $\lvert w(x)\rvert=\lvert w(x+a)\rvert$. Translation by $a$ swaps $\{x_p=0\}$ and $\{x_p=1\}$. $\square$

**Lemma 2.3 (dimensions never grow; Proved).** Let $g$ have $X$-part $a$ with $a_p=1$. For every stabilizer state $t$ with support $A'$, the state $R_p\Pi_gt$ is $0$ or a stabilizer state with support of dimension $\le\dim A'$. Here $R_p$ is restriction to $x_p=0$ followed by deleting coordinate $p$.
*Proof.* $\Pi_gt=\tfrac12(t-gt)$ is supported in $A'\cup(A'+a)\subseteq A'':=A'+\langle a\rangle$, with $\dim A''\le\dim A'+1$. The coordinate $x_p$ is not constant on $A''$, since $x$ and $x+a$ differ there. So $A''\cap\{x_p=0\}$ has dimension $\dim A''-1\le\dim A'$. Further coordinate restrictions only lower dimensions. $\square$

**Remark 2.4 (why this beats the worst-case analysis).** The Dicke paper's robust efficiency principle (Thm `thm:robusteff`) bounds the propagated error by $\lVert\Pi\rVert_{\rm op}\lVert e\rVert$ for one fixed $\Pi$. Here the map is chosen *after* seeing the error, from a family whose second moment is nearly scalar:
$$\mathbb E_{g\in G\setminus\{a_g\in B\}}\ (R_p\Pi_g)^\ast(R_p\Pi_g)\ \preceq\ \frac{1}{4(1-\lvert B\rvert2^{-d})}\,I$$
in the sense of Lemmas 2.1–2.2: the first restriction halves exactly, and the average projection halves up to $1+O(\lvert B\rvert2^{-d})$. The target loses the same factor $\tfrac14$ up to $1+O(1/n)$. The relative error is therefore preserved, not doubled. **General principle (Proved by the same two lines):** if for every decomposition there is a probability measure $\mu$ on stabilizer-preserving maps, each losing $\ge\ell$ terms, with $\mathbb E_\mu\lVert\Pi e\rVert^2\le\bar\nu^2\lVert e\rVert^2$ and $\lVert\Pi\psi\rVert\ge\nu_0\lVert\psi\rVert$ on $\mathrm{supp}\,\mu$, then some $\Pi$ in the support has $\chi_{\delta\bar\nu/\nu_0}(\Pi\psi)\le r-\ell$. The error amplification is $\bar\nu/\nu_0$, not $\lVert\Pi\rVert_{\rm op}/\nu_0=1/\nu$.

## 3. $W_n$: robust linear up to $\log n$

Work with the unnormalised target $\psi=\mathbf 1_{E}$, with $E$ a set of unit vectors, and an approximant $u=\sum_{l\le r}c_ls_l$. Put $v=\psi-u$. The *relative error* is $\epsilon^2=\lVert v\rVert^2/\lvert E\rvert$. For normalised $W_n$, $\lVert W_n-u'\rVert\le\delta$ is relative error $\delta$.

**Lemma 3.1 (one step; Proved).** Let the current problem be $(\psi=\mathbf 1_{E_m},u)$ on $m$ qubits with relative error $\epsilon$. Suppose some term $s_j$ has $d_j\ge1$. Then there is a composite $\Phi$ with the following properties:
- $\Phi$ is a Pauli projection followed by at most two coordinate restrictions, or one restriction and a restriction to the odd-weight hyperplane;
- $\Phi$ maps the problem to one of the same form, $(\mathbf 1_{E'},u')$ on $m'\in\{m-1,m-2\}$ qubits, up to the scalar $\tfrac12$;
- $\lvert E'\rvert\ge\lvert E_m\rvert-2$, and $u'$ has at most $r-1$ terms, none of dimension larger than before;
- the relative error satisfies
$$\epsilon'^2\ \le\ \epsilon^2\cdot\frac{\lvert E_m\rvert}{\lvert E'\rvert}\cdot\Big(1+\frac{\theta_j}{1-2^{-d_j}}\Big),\qquad \theta_j:=\frac{2^{-d_j}\lVert v\mathbf 1_{A_j}\rVert^2}{\lVert v\rVert^2}\le2^{-d_j}.$$

In particular $\epsilon'^2\le\epsilon^2\frac{\lvert E_m\rvert}{\lvert E'\rvert}(1-2^{-d_j})^{-1}$.

*Proof.* Apply Lemma 2.1(iv) to $s_j$ and drop the term $-\lvert\langle s_j,v\rangle\rvert^2$. This gives $g\in G_{s_j}$ with $X$-part $a\ne0$ and $\lVert\Pi_gv\rVert^2\le\frac12\lVert v\rVert^2(1+\theta_j/(1-2^{-d_j}))$. Pick $p$ with $a_p=1$.
- *Target.* $\Pi_g\psi=\tfrac12(\mathbf 1_E-g\mathbf 1_E)$, and $g\mathbf 1_E$ is supported on $E+a$ with unimodular values. On $\{x_p=0\}$ the first part is $\mathbf 1_{E\setminus e_p}$. The second part has the single point $x=e_p+a$, since $(e_i+a)_p=[i=p]+1$. Delete coordinate $p$ and write $\bar a$ for $a$ with coordinate $p$ deleted. The target becomes $\tfrac12(\mathbf 1_{E\setminus e_p}-c\,\delta_{\bar a})$ with $\lvert c\rvert=1$.
- *Second map.* Three cases:
  - $\bar a=e_k$: restrict $x_k=0$.
  - $\lvert\bar a\rvert\ge2$: restrict $x_q=0$ for some $q\in\mathrm{supp}\,\bar a$.
  - $\bar a=0$: restrict to the odd-weight hyperplane of the remaining $m-1$ coordinates. This is an affine restriction, and it keeps $E\setminus e_p$ and removes $0$.

  In every case the result is $\tfrac12\mathbf 1_{E'}$ with $E'\subseteq E$ and $\lvert E'\rvert\ge\lvert E\rvert-2$. The problem stays in W form: in the third case it lives on $m-1$ qubits with approximant supported in the odd hyperplane, which is a combination of stabilizer states on $m-1$ qubits.
- *Rank and dimensions.* By Lemma 2.1(i), $\Pi_g$ kills $s_j$ and maps the other terms to stabilizer states or $0$; restrictions preserve this. Dimensions do not grow by Lemma 2.3.
- *Error.* By Lemma 2.2, the first restriction gives $\lVert\cdot\rVert^2=\tfrac12\lVert\Pi_gv\rVert^2$, and the second map is a contraction. Rescale by $2$ so the target is $\mathbf 1_{E'}$. The new error is
$$\lVert v'\rVert^2\le4\cdot\tfrac12\lVert\Pi_gv\rVert^2\le\lVert v\rVert^2\Big(1+\frac{\theta_j}{1-2^{-d_j}}\Big),$$
so $\epsilon'^2=\lVert v'\rVert^2/\lvert E'\rvert$ is as stated. With $\theta_j\le x:=2^{-d_j}$ the factor is $1+x/(1-x)=(1-x)^{-1}$. $\square$

**Lemma 3.2 (coverage end-game; Proved, the paper's `lem:coverage` with 04 Lemma 2.1 at $k=1$).** If every term has $d_l<D$ and the relative error is $\epsilon<1$, then $r\ge(1-\epsilon^2)\lvert E\rvert/D$. The reason: each term covers at most $d_l+1\le D$ points of $E$, and an uncovered point of $E$ costs $1$ in $\lVert v\rVert^2$.

**Theorem 3.3 ($k=1$ capture bound; Proved).** For all $n\ge2$ and $M\ge1$,
$$\mathrm{cap}_M(W_n)\ \le\ \frac{8(\log_2n+3)}{3}\cdot\frac Mn\ =\ \frac{32(\log_2n+3)}{27}\,M\,F(W_n)\quad(n\ge3).$$
Equivalently, for every $\delta<1$,
$$\chi_\delta(W_n)\ \ge\ \frac{3(1-\delta^2)}8\cdot\frac n{\log_2n+3} .$$

*Proof.* Let $V$ be spanned by $M$ stabilizer states with $\mathrm{cap}(V)=\kappa>0$, and let $u=\sqrt n\,P_VW_n$. Then $\psi=\mathbf 1_E$ has relative error $\epsilon_0^2=1-\kappa$. Put $K=\lfloor\kappa n/8\rfloor$ and $D=\lceil\log_2(32K/\kappa)\rceil\le\log_2n+3$ (if $K=0$ the claim is $M\ge\kappa n/(8(\log_2 n+3))$, which is $<1\le M$).

Iterate Lemma 3.1, always killing a term of current dimension $\ge D$. Stop after $K$ steps, or earlier if no such term remains. After $i\le K$ steps:
- $\lvert E_i\rvert\ge n-2i\ge\tfrac34n$ (since $K\le n/8$);
- the product of the factors $\lvert E_{t}\rvert/\lvert E_{t+1}\rvert$ telescopes to $n/\lvert E_i\rvert\le(1-2K/n)^{-1}\le(1-\kappa/4)^{-1}$;
- the kill factors give at most $(1-2^{-D})^{-K}\le e^{2K2^{-D}}\le e^{\kappa/16}$.

So
$$\epsilon_i^2\ \le\ (1-\kappa)\,\frac{e^{\kappa/16}}{1-\kappa/4}\ \le\ 1-\frac\kappa2 .$$
The last inequality: $\phi(\kappa)=\ln(1-\kappa/2)-\ln(1-\kappa)+\ln(1-\kappa/4)-\kappa/16$ has $\phi(0)=0$, $\phi'(0)=\tfrac3{16}>0$ and $\phi''>0$ on $[0,1)$.

Two cases.
- $K$ steps were made: each killed a term, so $M\ge K=\lfloor\kappa n/8\rfloor\ge\kappa n/16$ (as $K\ge1$).
- The process stopped early with all terms of dimension $<D$: Lemma 3.2 gives $M\ge\frac{(\kappa/2)(3n/4)}{D}\ge\frac{3\kappa n}{8(\log_2n+3)}$.

For $n\ge8$ we have $\log_2n+3\ge6$, so $\kappa n/16\ge3\kappa n/(8(\log_2n+3))$, and both cases give $M\ge\frac{3\kappa n}{8(\log_2n+3)}$. For $n<8$ the claimed bound exceeds $8/n>1$ and is trivial. $\square$

**Remarks.**
- **No junk pricing is used.** The high-dimensional terms, whose off-layer mass is the whole difficulty in the capture program, are removed by the induction at relative cost $2^{-d}$ each. Coverage handles the rest.
- **Where the $\log n$ comes from.** The static accounting is: kill all terms of dimension $\ge D$ while $\sum2^{-d_j}=O(1)$, then coverage. It is tight against $\Theta(n/\log n)$ terms of dimension $\log_2n-\log_2\log_2n$, since there $2^{d}\approx n/\log n\approx r$. §6.3 records what the refined cost $\theta_j$ says about such a configuration.
- **Sanity checks.** The bound is consistent with every known $k=1$ family: the exact decomposition has $M=n/2$; parity-subcube packings have $R=1$; the sieve pair on $O_{[4]}$ is the exact $W_4$. Nothing in 02's zoo at $k=1$ has $R$ growing with $M$.

## 4. Higher layers: robust linear bound and the mixed-dimension class

Target $\psi=\mathbf 1_{\Lambda_k}$ on $m$ qubits; relative error $\epsilon^2=\lVert v\rVert^2/\binom mk$. Put $\beta_k(d):=\binom d{\le2k}2^{-d}$.

**Lemma 4.1 (one step at layer $k$; Proved).** Suppose some term $s_j$ has $\beta_k(d_j)<1$. Then there is a composite $\Phi$ (one Pauli projection and $k+1$ coordinate restrictions) with the following properties:
- it maps the problem to $(\mathbf 1_{\Lambda_k},u')$ on $m-k-1$ qubits, up to the scalar $\tfrac12$;
- $u'$ has at most $r-1$ terms, none of dimension larger than before;
- $\epsilon'^2\le\epsilon^2\cdot\binom mk\binom{m-k-1}k^{-1}\cdot(1-\beta_k(d_j))^{-1}$.

*Proof.*
- *Choice of $g$.* Let $B=\{a\in\vec A_j:\lvert a\rvert\le2k\}$. By the projection argument of 04 Lemma 2.1, applied to the linear space $\vec A_j$, $\lvert B\rvert\le\binom{d_j}{\le2k}$. Lemma 2.1(iii) gives $g$ with $\lvert a\rvert\ge2k+1$ and $\lVert\Pi_gv\rVert^2\le\lVert v\rVert^2/(2(1-\beta_k(d_j)))$. Pick distinct $p_1,\dots,p_{k+1}\in\mathrm{supp}\,a$.
- *Target.* $g\mathbf 1_{\Lambda_k}$ lives on $\Lambda_k+a$, whose weights are $\ge\lvert a\rvert-k\ge k+1$. Restrict $x_{p_1}=\dots=x_{p_{k+1}}=0$. A point $y+a$ with $y\in\Lambda_k$ survives iff $y_{p_i}=1$ for all $i$, which is impossible for $\lvert y\rvert=k$. So the target becomes exactly $\tfrac12\mathbf 1_{\Lambda_k}$ on the remaining $m-k-1$ coordinates.
- *Error.* The first restriction halves $\lVert\Pi_gv\rVert^2$ exactly (Lemma 2.2); the others contract. After rescaling by $2$, the error is $\le2\lVert\Pi_gv\rVert^2\le\lVert v\rVert^2/(1-\beta_k(d_j))$.
- *Rank and dimensions:* Lemmas 2.1(i) and 2.3. $\square$

**Theorem 4.2 (robust linear bound for every layer; Proved).** For every fixed $k\ge2$ and $\delta<1$ there are $c=c(k,\delta)>0$ and $n_0(k,\delta)$ such that $\chi_\delta(D^n_k)\ge c\,n$ for $n\ge n_0$. In capture form: for $n\ge n_0(k)$ and all $M$,
$$\mathrm{cap}_M(D^n_k)\ \le\ C\,k^2\,\frac Mn .$$
*Proof (capture form).* Let $\mathrm{cap}(V)=\kappa$ with $\dim V\le M$. We may assume $\kappa\ge Ck^2/n$, since otherwise there is nothing to prove.
- *Parameters.* $\epsilon_0^2=1-\kappa$. Put $K=\lfloor\kappa n/(8k(k+1))\rfloor$, and let $D$ be least with $K\beta_k(D)\le\kappa/32$; then $D=\log_2n+O(k\log\log n)$.
- *Kill phase.* Kill terms of dimension $\ge D$ by Lemma 4.1, for at most $K$ steps. The number of qubits stays $\ge n-(k+1)K\ge n(1-\kappa/(8k))$. Hence $\binom nk/\binom{n-(k+1)K}k\le(1-\kappa/(8k))^{-k}(1+o(1))\le e^{\kappa/7}$, and the kill factors contribute $\le e^{2K\beta_k(D)}\le e^{\kappa/16}$.
- *Error.* So $\epsilon^2\le(1-\kappa)e^{\kappa/7+\kappa/16}\le1-\kappa/2$ (as in Thm 3.3).
- *End-game.* If the phase stops early, every term has dimension $<D$, so it covers $\le\binom D{\le k}$ points of $\Lambda_k$ (04 Lemma 2.1). Coverage then gives
$$M\ \ge\ \frac{(\kappa/2)\binom{n/2}k}{\binom D{\le k}}\ =\ \Omega_k\Big(\frac{\kappa\,n^k}{\log^kn}\Big)\ \ge\ K$$
for $n\ge n_0(k)$, because $k\ge2$.
- *Conclusion.* So $M\ge K\ge\kappa n/(16k(k+1))$. $\square$

At $k=1$ the end-game is only $n/D$, which is where the $\log n$ of Theorem 3.3 comes from. For $k\ge2$ the end-game is never the binding case.

**Theorem 4.3 (mixed-dimension class; Proved).** Fix $k$ and $\delta<1$. Let $D\ge(2k+2)\log_2n$ and $\eta\in(0,1/2)$ with $\delta^2(1-\eta)^{-k}e^{2\eta}<1$. Let $\sum_{l\le M}c_ls_l$ be a $\delta$-approximant of $D^n_k$ in which **at most $\eta n/(k+1)$ terms have dimension $\ge D$**, with arbitrarily many terms below $D$. Then
$$M\ \ge\ \big(1-\delta^2(1-\eta)^{-k}e^{2\eta}\big)(1-o(1))\,\binom{(1-\eta)n}k\Big/\binom D{\le k} .$$
In particular:
- $k=3$, $D=n^{1/3-\epsilon}$: $M=\Omega(n^{2+3\epsilon})$;
- $k=5$, $D=n^{3/5-\epsilon}$: $M=\Omega(n^{2+5\epsilon})$.

This holds at constant $\delta$, with no hypothesis on how the terms interact.

*Proof.*
- *Kill phase.* Kill the high terms one by one with Lemma 4.1. Dimensions never grow (Lemma 2.3), so the number of terms of dimension $\ge D$ drops by at least one per step, and at most $\eta n/(k+1)$ steps occur.
- *Error.* The kill factors multiply to $\le e^{2\eta n\beta_k(D)}=1+o(1)$, since $\beta_k(D)\le D^{2k}2^{-D}=o(1/n)$. The target shrink factor is $\le(1-\eta)^{-k}(1+o(1))$.
- *End-game.* Then apply coverage with $\lvert A\cap\Lambda_k\rvert\le\binom D{\le k}$ on the remaining $\ge(1-\eta)n$ qubits. $\square$

This strictly contains 04 Cor 2.3 (the case of zero high terms). It also contains every family that adds $O(n)$ arbitrary high-dimensional terms to a low-dimensional approximant, for example $O(n)$ junk cancellers of any dimension. **Consequence for the round:** a sub-$n^{2+\epsilon}$ approximant of $D^n_3$ must contain $\Omega(n)$ terms of dimension $\ge n^{1/3-o(1)}$, not just one. More precisely, the terms of dimension $\ge n^{1/3-\epsilon}$ must be too many to kill: more than $\eta n/(k+1)$ at every fixed $\eta$ allowed by $\delta$.

## 5. Corrections to the write-ups and the brief

1. **W paper, §`sec:approx`, final paragraph (line 362): "The loss of a factor $2$ per step is intrinsic to every one-term-per-projection induction, whatever replaces the restrictions ... the absolute error is only known not to grow." Refuted.**
   - Lemma 2.2: the first restriction halves the projected error exactly.
   - Lemma 2.1: choosing $g$ in the killed term's stabilizer group after seeing the error halves it on average.
   - The loss per step is $(1-2^{-d_j})^{-1}$, and it is $1+O(1/n)$ for terms of dimension $\ge\log_2n$.
   - The paper's Prop `prop:approx` stays correct but is superseded by Thm 3.3.
   - Its Problem `prob:approx` should be restated as: remove the $\log n$.
2. **W paper, Discussion and §`sec:approx`: "we know of no lower bound on $\chi_\delta(W_n)$ that grows with $n$".** This was already inaccurate via $\mathrm{cap}_M\le F\,\Xi(M)$ and Kalra–Sinha (§1), which give $\Omega(\log n/\log\log n)$. It is now $\Omega(n/\log n)$.
3. **Dicke paper, Theorem `thm:nu1`, italic conclusion: "no mechanism of this class proves a bound at constant $\delta$ that grows with $n$". Refuted as a conclusion about mechanisms.**
   - Thm 3.3 and Thm 4.2 are Efficiency-Principle mechanisms: a Pauli projection with one $X$-type generator, plus coordinate restrictions. They prove bounds growing linearly (up to $\log$) at every constant $\delta<1$.
   - The computation of $\nu$ in `thm:nu1` is correct. The gap is in `thm:robusteff`, which propagates the error by $\lVert\Pi\rVert_{\rm op}$ for a fixed $\Pi$.
   - A mechanism may choose $\Pi$ *after* seeing the error, from an isotropic family (Remark 2.4). Its effective amplification is $\bar\nu/\nu_0$, which can be $1+o(1)$.
4. **Dicke paper, paragraph after Cor `cor:restrictonly` (line 1697): the projection–separation induction "delivers its full strength only at $\delta=2^{-\Omega(n)}$ ... polynomially small $\delta$ does not rescue it either". Refuted.** Constant $\delta$ suffices, up to $\log n$ at $k=1$ and fully at $k\ge2$.
5. **Dicke paper, Problem `prob:approx`, "Constant $\delta$ is not needed and, by Theorem `thm:nu1`, is not available", and §`sec:transfer` "a bound at constant $\delta$ is unattainable by any Efficiency-Principle mechanism": Refuted in that generality.** Constant-$\delta$ *linear* bounds exist for every layer.
   - What remains true is `thm:etastar`: coefficient-blind projection families are capped at linear.
   - So the correct statement is "no Efficiency-Principle mechanism proves a super-linear bound", at any $\delta$, including $\delta=0$.
   - Also "Every unconditional lower bound proved here ... is a bound on the exact rank" is now outdated.
6. **Brief, fact 6 ("a robust mechanism must be an affine restriction up to $O(1)$ generators").** This holds only for worst-case (non-adaptive) error propagation. Pauli projections with $X$-parts are robust when averaged over a stabilizer group. The *linear* cap from `thm:etastar` is what actually binds.

**None of this moves the magic-state record.** The transfer needs exponent $>2$, and the engine is linear.

## 6. The capture tools at $k=1$, and what is left

**6.1 Weight-window vacuity (Proved; small extension of 04 §1.4 and 02 §4).** Pricing junk only near the layer proves nothing.

Let $P=\{x:\lvert x\rvert\equiv k\ (2)\}$. The two stabilizer states $\mathbf 1_P$ and $i^{\lvert x\rvert-k}\mathbf 1_P$ have span containing $\mathbf 1[\lvert x\rvert\equiv k\ (4)]$: on $P$, $i^{\lvert x\rvert-k}=\pm1$ according to $\lvert x\rvert-k\bmod4$, and $i^{\lvert x\rvert}$ is a $\Z_4$-linear phase. Projected onto $L^2(\{k-4<\lvert x\rvert<k+4\})$, this is exactly $\mathbf 1_{\Lambda_k}$. So with $M=2$ the projected capture is $1$.

Any argument that sees the approximant only on weights within distance $3$ of the layer is vacuous. At $k=1$ that includes the natural weight-$\{1,3\}$ problem: forced junk $e_T$, $T\in\binom{S}3$, with values $\pm\omega_i\omega_j\omega_k$ (a two-graph times a character). There the sieve pair is the pair $B,\bar B$ of complementary two-graphs. Junk pricing must reach weight $k+4$.

**6.2 A one-shot pointwise bound (Proved modulo Smolensky's theorem and Razborov–Smolensky; superseded).** In the Hadamard frame $\widehat{W_n}(\xi)\propto n-2\lvert\xi\rvert$, whose sign is Majority. Let $f=\mathrm{sign}\,\mathrm{Re}\,\hat u$ for an approximant $\hat u=\sum_{j\le r}c_j\hat s_j$.
- If $\delta^2\le1/250$, then $f$ agrees with Majority on $\ge0.7$ of the cube. It disagrees only where $\lvert n-2\lvert\xi\rvert\rvert<0.2\sqrt n$ (probability $\le0.16+O(n^{-1/2})$) or where $\lvert\hat u-\hat W\rvert\ge0.2/\sqrt{2^n}$ (probability $\le25\delta^2$).
- $f$ is a Boolean function of $3r$ bits: $r$ flat indicators, and $2r$ phase bits of degree $\le2$ (04 Lemma 3.1, step 3).
- Replacing each indicator by a Razborov–Smolensky probabilistic polynomial of degree $t=\log_2(20r)$ gives an $\F_2$-polynomial of degree $r(t+3)$ that agrees with $f$ on $\ge0.95$ of the cube.
- Smolensky's bound (agreement with Majority $\le\tfrac12+O(D/\sqrt n)$) then gives $r\log r=\Omega(\sqrt n)$.

So $\chi_\delta(W_n)=\Omega(\sqrt n/\log n)$ for small constant $\delta$. This is PSV's Thm 1.2 argument, with $W_n$ in place of $H^{\otimes n}$ and no random restriction needed.
- It is one-shot but pointwise, so it is capped at $\sqrt n$, the degree at which $\F_2$-polynomials correlate with Majority.
- Extending it to every $\delta<1$ needs a level-one Smolensky bound $\mathbb E[f\cdot\tfrac{n-2\lvert\xi\rvert}{\sqrt n}]=O(D/\sqrt n)$ for degree-$D$ Boolean $f$. That follows from Smolensky on $n+n^2$ bits by averaging out the extra bits (**Sketch**).
- It is recorded only because it is independent of §3 and applies verbatim to the sign pattern of the Krawtchouk $K_k$, i.e. to every layer (**Sketch**).

**6.3 Removing the $\log n$ (Conjecture, with the precise residual).** **Conjecture 6.3:** $\chi_\delta(W_n)\ge c(\delta)n$, i.e. $\mathrm{cap}_M(W_n)\le CMF$.

With the refined cost of Lemma 3.1, killing $s_j$ inflates the relative error by $1+2\theta_j$, where $\theta_j=2^{-d_j}\lVert v\mathbf 1_{A_j}\rVert^2/\lVert v\rVert^2$. We may kill the $j$ with least $\theta_j$, and
$$\min_j\theta_j\ \le\ \frac1{r'}\sum_x\frac{\lvert v(x)\rvert^2}{\lVert v\rVert^2}\,\hat m(x),\qquad \hat m(x)=\sum_{j:\,d_j\ge1}\lvert s_j(x)\rvert^2 .$$
So Thm 3.3 improves to linear unless, at the stopping time, the error $v$ is concentrated where the weighted multiplicity $\hat m$ is large.
- For the static adversary ($\Theta(n/\log n)$ terms of dimension $\approx\log_2n-\log_2\log_2n$), linear fails only if each flat carries a $\gtrsim1/\log n$ fraction of the error.
- Then the $|v|^2$-average multiplicity is $\gtrsim n/\log^2n$: the error sits in the common core of polynomially many flats.
- Such a core is exactly what a Z-type projection or an extra restriction could remove cheaply. I did not complete this (**Sketch**).

**6.4 The round's capture tools at $k=1$.**
- Polynomial rigidity is $\lvert A\cap E\rvert\le d+1$, since $E$ is affinely independent.
- Coverage, private mass (02 Lemma 6.1), 04 Thm 4.2 and 05's angle pricing all specialise directly.
- None of them alone closes drifting covers even at $k=1$; each needs an overlap hypothesis.

The proof of §3 bypasses them entirely: it never inspects overlaps, only the stabilizer group of one term at a time. **Calibration verdict:** at $k=1$ the drifting-cover residual is *not* an obstruction (Thm 3.3 covers every configuration, up to $\log n$). So any adversary for Conj 6.8 / 04 Conj 7.3 must exploit $k\ge2$: the fact that coverage per flat is $\binom d{\le k}$ rather than $d+1$, and that the kill budget of $O(n)$ steps is far below $\binom nk$.

## 7. The template, and exactly where it fails at $k=3,5$ (task 3)

**Template (Proved at every $k$, §2–§4).** Three steps:
- (T1) Isotropic kill: $g$ from the killed term's stabilizer group, avoiding $X$-parts of weight $\le2k$, at relative cost $(1-\binom d{\le2k}2^{-d})^{-1}$.
- (T2) Exact separation by $k+1$ restrictions inside $\mathrm{supp}\,a$. The first restriction halves the error exactly; the target returns to $\tfrac12D^{n-k-1}_k$.
- (T3) Coverage end-game with polynomial rigidity once all terms are below dimension $D$.

**What it gives.** $\min\big(K,\ \binom{n'}k/\binom D{\le k}\big)$ with $K\le n/(k+1)$ kill steps. That is $n/\log n$ at $k=1$, and linear at $k\ge2$. On the mixed-dimension class (Thm 4.3) the second term is the answer: super-quadratic at $k=3,5$.

**Which step fails for $n^{2+\epsilon}$.**
- **(T2) is the binding step, and it cannot be repaired within the template.** Each step removes one term and costs $k+1$ qubits, i.e. loss fraction $\eta=1/r$ at cost fraction $\epsilon=(k+1)/n$. By the Efficiency Principle (`thm:alpha`) this gives exponent $1$.
- To reach $\chi\ge n^{2+\epsilon}$ one step must remove about $n^{1+\epsilon}$ terms at $O(1)$ qubits. Dicke `thm:etastar` / `thm:desc` forbids this for every coefficient-blind family: the loss fraction is $\Theta(\epsilon n/r)$.
- Isotropy does not help here. It controls error, not loss. Lemma 2.1 averages over one term's group, and terms of dimension $\ge D\gg\log n$ typically have direction spaces meeting trivially when $d_j+d_l<n$. So in general no single Pauli lies in many of their groups (heuristic; the rigorous obstruction is `thm:etastar`).
- **(T1) needs no strengthening.** Robustness is solved for any kill mechanism that can be written as an average over a group of Paulis fixing the killed terms (Remark 2.4). If a future mechanism kills many terms per step, for example using the coefficients (the `thm:etastar` escape (a)), it should be built so that its family of projections is isotropic. Then it is robust at constant $\delta$ for free.
- **(T3) is where $k$ enters favourably.** Coverage per flat is $\binom D{\le k}$, polynomial in $D$. So the end-game alone gives $n^{2+\epsilon}$ once every term has dimension $\le n^{1-2/k-\epsilon}$. The template reduces the round's problem to this:

> **Reduced problem (for $k=3$).** Show that a $\delta$-approximant of $D^n_3$ with $M\le n^{2+\epsilon}$ terms cannot contain $\omega(n)$ terms of dimension $\ge n^{1/3-\epsilon}$. Equivalently, since up to $cn$ of them are free: price the *excess* high-dimensional terms. This is strictly smaller than the brief's "terms of dimension $\gtrsim\log n$" (fact 2) and 04's "any term of dimension $\ge n^{1/3}$".

At $k=5$ the same holds with $n^{3/5-\epsilon}$.

**Relation to the capture program.** Thm 3.3 is 04's Conj 7.3 at $k=1$, with $\log n$ for $\log^kM$. Thm 4.2 gives $\mathrm{cap}_M(D^n_k)\le Ck^2M/n$, which is $n^{k-1}/\rho_k$ away from $MF$: amplification up to $n^{k-1}$ is not excluded by it. So the $k=1$ success does not calibrate the capture bound at $k\ge2$. What $k=1$ does show:
- (i) drifting covers are not a genuine obstruction at $k=1$;
- (ii) inductive arguments can be made robust at constant $\delta$;
- (iii) at $k\ge2$ the difficulty is purely the *count* of high-dimensional terms beyond $O(n)$, not their overlap geometry — as far as any argument of this template can see.

## Hand-back

**Main results.**
1. **Proved:** isotropic kill lemma (Lemma 2.1), antisymmetric halving (Lemma 2.2), dimension monotonicity (Lemma 2.3). Principle: error amplification $\bar\nu/\nu_0$ for maps chosen after seeing the error (Remark 2.4).
2. **Proved (Thm 3.3):** $\mathrm{cap}_M(W_n)\le\frac83(\log_2n+3)\frac Mn$, i.e. $\le\frac{32}{27}(\log_2n+3)MF(W_n)$. Hence $\chi_\delta(W_n)\ge\frac{3(1-\delta^2)n}{8(\log_2n+3)}$ at every $\delta<1$. This answers the W paper's Problem `prob:approx` up to $\log n$, and gives the $k=1$ case of 04 Conj 7.3.
3. **Proved (Thm 4.2):** $\chi_\delta(D^n_k)\ge c_{k,\delta}n$ and $\mathrm{cap}_M(D^n_k)\le Ck^2M/n$ for $k\ge2$, $n\ge n_0(k)$. These are the first unconditional robust linear bounds at constant $\delta$ for Dicke layers.
4. **Proved (Thm 4.3):** the mixed-dimension class: at most $\eta n/(k+1)$ terms of dimension $\ge D$ forces $M\ge c\binom nk/\binom D{\le k}$. So $n^{2+3\epsilon}$ at $k=3$ and $n^{2+5\epsilon}$ at $k=5$, at constant $\delta$. This strictly contains 04 Cor 2.3.
5. **Proved (§6.1):** junk pricing restricted to weights within $3$ of the layer is vacuous ($M=2$ sieve pair).
6. **Proved modulo Smolensky / Razborov–Smolensky (§6.2):** one-shot $\Omega(\sqrt n/\log n)$ for $W_n$ via Majority. Superseded, and capped at $\sqrt n$.
7. **Refuted (§5):**
   - W paper line 362 ("factor 2 intrinsic");
   - the Dicke paper's conclusions from `thm:nu1` / `thm:robusteff` that no Efficiency-Principle mechanism works at constant $\delta$;
   - the line-1697 claim about projection–separation;
   - brief fact 6, as a constraint.
   `thm:etastar` (the linear cap) stands.
8. **Conjecture 6.3:** $\chi_\delta(W_n)\ge c(\delta)n$. The residual for the argument is error concentrated on the common core of $\Theta(n/\log n)$ flats of dimension $\approx\log n$.

**Best exponent.**
- $k=1$: $a=1$ up to $\log n$ (Proved).
- $k\ge2$: only linear unconditionally.
- On the mixed-dimension class: $\beta=2+k\epsilon$ at $k=3,5$.

No adversary with amplification exists at $k=1$ beyond $O(\log n)$, so there is no $k=1$ obstruction to export to higher $k$.

**Next steps.**
- (a) Coordinator: re-derive Lemma 2.1 and Lemma 3.1. They are short, and they overturn two statements in the write-ups (§5). If confirmed, the W paper's §`sec:approx` and Problem `prob:approx`, and the Dicke paper's `thm:nu1` discussion, §`sec:transfer` and Problem `prob:approx`, need rewriting.
- (b) The round's problem reduces to Thm 4.3's complement: price $\omega(n)$ terms of dimension $\ge n^{1-2/k-\epsilon}$. This is where 02's private-mass lemma, 04's hull reduction and 05's angle pricing should be aimed, since $O(n)$ such terms are free.
- (c) Look for a coefficient-aware kill mechanism (`thm:etastar` escape (a)) whose projection family is isotropic. It would inherit constant-$\delta$ robustness from Remark 2.4.

**Needs from other routes.**
- A referee for §3–§4 (especially Lemma 2.1(iii) and the case analysis of Lemma 3.1).
- From 04/05: whether their tools bound approximants with $\omega(n)$ terms of dimension $\ge n^{1/3}$ when the rest are low-dimensional. That is exactly the gap left by Thm 4.3.
