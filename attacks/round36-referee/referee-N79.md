# Referee N79 (round 36): S2380-S2385

Proof file: `attacks/round31-argon/05-qup2-warning-sigma-clustering.md`. Also read in full: `writeup/qup2.tex`; `literature/2610.06819v1.pdf` Sections 2-5, Appendices A and C.1; Statements of S2300-S2303. Card Histories and other referee files were not opened.

## 1. Verdicts

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2380 | Wrong | no | Sealed $\zeta$ has a spurious factor $(-1)^{u\cdot v}$. $n=1$, $\phi_1=\lvert+\rangle$, $\phi_\ell=\lvert{+i}\rangle$, $u=1$: $X\lvert{+i}\rangle=iZ\lvert{+i}\rangle$, sealed gives $-i$. Fix: $\zeta=i^{R(u)-R(0)}$. |
| S2381 | Correct | yes | All three clauses checked directly. Only Regime I of S2380 is invoked, where its formula is right. |
| S2382 | Wrong | no | Main bounds verified, but the chain "for every $r$" has a false second link: $s=r=4$ gives $5\cdot2^{48}>2^{12\sqrt{12}}\approx2^{41.6}$. Endpoint holds only through a good $r$. |
| S2383 | Minor | yes | First clause proved. "Consequently" has no written induction and loose symbols (function $g$, $D$, tree-wide hypothesis); a three-line induction closes it under the tree-wide reading. |
| S2384 | Minor | yes | Near-orthogonality, Cauchy-Schwarz and terminal case verified. Two citation slips: sealed $q_m/(1-\Sigma_m)$ is proved in route 3.2, not 3.1; the $\dim\mathcal C_m$ bound needs any code, not S2381's merged code. |
| S2385 | Gap | yes | Route's "$s\ge n$ trivially" is false for large $n$ ($n=2000$); $12\sqrt{\cdot}$ reaches only the 288 constant of S2303. Sealed 144 needs the sharper estimate repaired in Notes. All $L^*$ clauses correct. |

## 2. Clauses that stand

- **S2380:** everything except the displayed definition of $\zeta_{\ell,u}$. True: $g\lvert\phi_\ell\rangle=\zeta Z^v\lvert\phi_\ell\rangle$ with $\zeta=i^{R_\ell(u)-R_\ell(0)}\in\mu_4$; $\zeta^2=(-1)^{u^T(B_\ell-B_1)u}$. Regimes I and III stand verbatim (the bad term vanishes there). Regime II stands with signs keyed to the true $\zeta$: single full-support phase, modulus $2^{-1/2}$, $\tilde a=a\pm(v\cdot x)$, $\tilde B=B+vv^T$. The regime trichotomy is exhaustive.
- **S2382:** first link for every $2\le r\le s$; endpoint $\Lambda_{\mathrm{fs}}^2\le2^{t_0}2^{12\sqrt{s\log_2(2s)}}\lVert v\rVert^2$ for all $s\ge2$; the $(4^s-1)/3$ bound for all $s\ge1$; the whole "In particular" display. Only the $r$-uniform link $(2s)^{4r}\frac{4^{\lfloor s/r\rfloor+1}-1}{3}\le2^{12\sqrt{s\log_2(2s)}}$ fails.
- **S2385:** every clause, once the repair in Notes is accepted. Without it, the $L^*$ clauses, $n/3+1$, $n/2+1$, the upper bound $2^{\lceil n/2\rceil}$, and $n^2/144\log_2(2n)$ for $n\le144\log_2(2n)$ stand on the route as written.

## 3. `uses` corrections

- **S2380:** none.
- **S2381:** S2380 is invoked for one fact about $v=0$. It follows directly from $a(x\oplus u)=a(x)+a(u)-a(0)+2x^TBu$. Repoint to the S2380 successor or drop, so the Wrong verdict does not taint this card.
- **S2382:** S2380 and S2381 are not needed (S2381(3) is a parenthetical remark); drop both. Add S2300: the induction uses code merging. Add `literature/2610.06819v1.pdf` to `proofs`.
- **S2383:** add S2300 (clustering, for "Consequently"). S2380 is used only for regime structure, up to scalar.
- **S2384:** add S2300 (the "In particular" clause). Add `writeup/qup2.tex` to `proofs`: Theorem 2.1(ii) and Lemmas 1.2, 2.2 have no card of their own. S2382 is used only through its $(4^q-1)/3$ clause.
- **S2385:** S2384 is listed but never invoked by the sealed text (the route's item 3 is not in the sealed $L^*$); drop it. Add `writeup/qup2.tex` to `proofs`. S2382 is used only through clauses that stand.

## 4. Notes

**S2380.** Route line 77: $X^uZ^{B_\ell u}\lvert\phi_\ell\rangle=i^{a_\ell(u)-a_\ell(0)-2u^TB_\ell u}\lvert\phi_\ell\rangle$, so the exponent is $R(u)-R(0)+2u^TB_1u+2u^T(B_\ell-B_1)u-2u^TB_\ell u\equiv R(u)-R(0)$. The route misses this cancellation.
Check 1: $n=1$, $a_1=0$, $B_1=0$, $a_\ell=x$, $B_\ell=(1)$, $u=1$; $g=X$, $v=1$. $X(\lvert0\rangle+i\lvert1\rangle)/\sqrt2=(i\lvert0\rangle+\lvert1\rangle)/\sqrt2=iZ(\lvert0\rangle+i\lvert1\rangle)/\sqrt2$, so $\zeta=i$. Sealed: $i^{1+2}=-i$.
Check 2: $n=1$, $a_1=x$, $B_1=(1)$, $a_\ell=0$, $B_\ell=0$, $u=1$; $g=i^{-1+2}XZ=Y$. $Y\lvert+\rangle=-iZ\lvert+\rangle$. Sealed: $i^{-1+2}=i$.
The error reaches Regime II under the sealed $\zeta$: in Check 1 it selects the lower sign, $\tilde a=0$, the state $\lvert+\rangle$; the truth is $\frac{I-X}{2}\lvert{+i}\rangle=\frac{e^{-i\pi/4}}{\sqrt2}\lvert-\rangle$, $\tilde a=2x$.
Attack on the counterexample: $B_1=0$ removes every operator-order convention; $X\in H_{\lvert+\rangle}$; all hypotheses hold. S3785 independently states the action with $\rho(y)$ and no extra sign.
Also verified: $g_j(u)$ and Hermiticity; $\tilde B=B+vv^T$ with $v\cdot x$ read in $\mathbb F_2$ and lifted to $\{0,1\}$, the only reading for which $\tilde B$ is right. Not sealed: route's Regime III hyperplane $v\cdot x=(1\mp\zeta)/2$ should be $(1+\zeta)/2$.

**S2381.** Graph intersection gives (1). $R(u\oplus w)-R(0)=(R(u)-R(0))+(R(w)-R(0))+2u^T(B_m-B_1)w$ gives linearity on $K$, parity gives evenness, and $g_{j_1}(u)\lvert\phi_m\rangle=(-1)^{\lambda_m(u)}\lvert\phi_m\rangle$ gives (2). (3) follows from $Z^wg_{j_1}(u)Z^w=(-1)^{w\cdot u}g_{j_1}(u)$, $\langle\phi\vert Z^w\vert\phi\rangle=0$ for $w\ne0$, and the count.

**S2382.** I transcribed S-L Lemmas 4.4-4.6 and Theorem 4.7 with $a$ replaced by support codimension. Property 3 (index-2 subgroup), Property 4 (Pauli translates keep $G_s$; "the $\ell$ generators of $H_{\mathcal C}$" should read $n-\ell$) and Property 2 (S-L A.2) hold. The induction over all codimensions gives $b_t=D+4b_{t-r}$; $r=1$, $D=1$ gives $(4^s-1)/3$. The route's proof is one line of citation, but the transcription is faithful.
Counterexample to the link: any nonzero $4$-term $\lvert v\rangle$, $r=4$: $(2s)^{4r}=8^{16}=2^{48}$, $\frac{4^2-1}{3}=5$, against $2^{12\sqrt{4\cdot3}}=2^{41.57}$. Fails at $r=s$ for all $s\ge4$; holds at $(3,3)$ by $33.34<33.42$.
Endpoint: S-L C.1 uses the single-state bound for $s\le8L$ and $r=\lceil\sqrt{s/(2L)}\rceil$ otherwise, $L=\log_2(2s)$. A "for the optimal $r$" in the successor repairs it.

**S2383.** Under $g\in H_{\mathcal C}$ with Regimes I/II, $Q_g\lvert v\rangle$ has at most $t-r$ fs summands, and $\lvert v\rangle=P\lvert v\rangle+2\mathbb E_gQ_g\lvert v\rangle$ gives $D+2b$. $g_1$ presumes $\phi_1\in\mathcal C$. The first clause's hypothesis is universal over vectors, so "Consequently" follows from its proof, not its statement.
Repair: fix $2\le r\le s$, $D=(2s)^{4r}$, and read "proceeds through" as: every $g\in H_{\mathcal C}$ at every node of the recursion tree. At a node with $t$ fs summands, S2300(3) with Property 4 at codimension $0$ gives $D$ or a code; in the second case the children are the $Q_g\lvert v\rangle$, so $b_t=D+2b_{t-r}$, hence $D(2^{\lfloor t/r\rfloor+1}-1)$. Under a first-step-only reading the bound is unproved. In the last display $g$ is the amplitude function, not the Pauli.

**S2384.** $\lvert\langle g_m,g_{m'}\rangle\rvert\le\eta\lVert g_m\rVert\lVert g_{m'}\rVert$ gives $\lVert g\rVert^2\ge(1-(h-1)\eta)\sum\lVert g_m\rVert^2$. Each entry of $M$: fibre bound (I re-derived Lemma 2.2 and Warning); S2382's single-state clause; $\dim\mathcal C_m$ by $H_{\mathcal C_m}\le H_{\phi_i}$, so $H_{\mathcal C_m}=\{g_i(u):u\in U\}$ with basis $\{Z^w\phi_i:w\in U^\perp\}$; $q_m/(1-\Sigma_m)$ by $\nu\ge(1-\Sigma)\nu_0$ on $C$ plus Step 2 of qup2 Theorem 2.1. Route Theorem 3.1 has only $2q_m$ at $\Sigma_m\le\frac12$. Terminal case: $h\le s$, $(h-1)\eta<\frac12$, $2d_m+\ell'_m\le3(q_m-1)$, and $\le2(q_m-1)$ for real phases ($\ell_m=0$).

**S2385.** $L^*$ verified: Gershgorin for $\Sigma_{\mathrm{pair}}$, the $\Sigma$ argument as for S2384, Theorem 2.1(ii), S2382. $\Pr\ge1/L^*$ from $\mathbb E\lvert g\rvert^2\le\Pr[g\ne0]\lVert g\rVert_\infty^2$. Warning and pairs bounds verified, odd $n$ included.
False step: $n=s=2000$: $n^2/(144\log_24000)\approx2321>s$. From $n\le12\sqrt{s\log_2(2s)}$, $\log_2(2s)\approx2\log_2n$ gives only 288, as qup2 Theorem 3.2 and S2303 say.
Repair: $n\le48\log_2(2n)$ gives $n^2/(144\log_2(2n))\le n/3$. Otherwise $n>470$; suppose $s<n^2/(144\log_2(2n))$. Then $L=\log_2(2s)<2\log_2n$ and $sL<n^2/72$. Warning gives $s>157$, so $r=\lceil\sqrt{s/(2L)}\rceil\in[2,s]$ and $\psi(s)\le4\sqrt{2sL}+4L+1<\frac23n+8\log_2n+1<n$, contradicting $n\le\psi(s)$.
Description (not sealed): "$s\le830$" is false. $3(s-1)\le12\sqrt{s\log_2(2s)}$ fails from $s=131$ (at $830$: $2487>1131$); real case from about $s=342$. Route Section 4's "$n\le2490$" falls with it.

## 5. Flags outside the batch

- S3440, S3441, S3443 use S2380; S3440 cites its "Weyl-operator conjugation identity". Check none needs the sign of $\zeta$ or of $\tilde a$ in Regime II.
- S3441, S3442 use S2382 and may lean on the chain at a fixed $r$; check they take the optimal $r$.
- S3427 records finite-$n$ crossover thresholds; check it does not repeat $s\le830$ or $n\le2490$.
