# Referee R16 (round 37)

Date 2026-10-31. Cards S3628, S3630, S3631. Pointer for all three: `attacks/round35-repair/succ-01-note.md`. Each verdict was reached before reading the card's History or any earlier referee file. Nothing was run.

## 1. Verdicts

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3628 | Minor | yes | S3625 needs $d\ge\max(T_3+2,T_4+3)$, which S3627 does not state and the proof does not check; $\mathcal J$ shrinks as $d$ grows, so raising $d$ repairs it. The counting is right. |
| S3630 | Correct | yes | Double counting on $F_0$, with $\mu(x)\ge2$ forcing $S$ plus two distinct further hubs through $x$. Every step checked. |
| S3631 | Minor | yes | The proof cites S3621, which assumes $\Lambda_k\setminus E\ne\emptyset$; if $\Lambda_k\subseteq U$ then $N=h_{\Lambda_k}(k)\le h_U(k)$ directly. All other hypotheses of S3621 verified. |

## 2. Clauses that stand

Not applicable: no card here is below Minor.

## 3. `uses` corrections

- S3628: none. S0004, S0041, S3625 and S4170 (clause 2) are all invoked. S3627 is correctly in `assumes`, not `uses`.
- S3630: none. S3629 supplies the setting, and S2940(3) gives $G_j\subseteq F_0$.
- S3631: add S0047, invoked for $h_U(k)\le\sum_{l\in L}D_k(d_l)$ and otherwise reached only through S3621. S0620 supplies the setting only; keep it, since the Statement is phrased in that setting.

## 4. Notes

**S3628.** Fix the parameters of S3627, take $n\ge10$ so that $a_\#=7$ and $T_*$ does not depend on $n$, and suppose $\chi(D^n_7)\le n^{2+\epsilon'}$.
- S4170(2) gives coefficients in $\mathbb Q(i)$ on the same pieces, with $M\le n^{2+\epsilon'}\le n^{2+\epsilon}$, so S3627 applies.
- S3625 holds for every choice of $f$, hence for the choice S3627 supplies.
- $|L|,M_{\mathrm{deep}}\le M\le n^{9/4}$ gives $\delta\binom n7\le n^{9/4}D_7(T_*(e_{\mathrm{sh}}+2))+\frac16n^{27/4}D_7(d)$, false for large $n$ because $27/4<7$. Then $\epsilon'>0$ gives S0622 at $k=7$.

Repair. S3625 assumes $d\ge\max(T_3+2,T_4+3)$; S3627 lists $d\ge0$ and imports the constraint only through the phrase "the web of S3625". Put $d^*=\max(d,T_3+2,T_4+3)$, a fixed integer for $n\ge10$. The selection $\mathcal H_m$ does not involve $d$, so $\mathcal J(d^*)\subseteq\mathcal J(d)$ with the same $f$, and $h$ is monotone under inclusion. So S3627 at $d$ implies it at $d^*$.

The Description's "The only input not already in S3625 is the hypothesis itself" omits S4170(2), which `uses` does list.

**S3630.** $G_j\subseteq F_0$ by S2940(3), and $G_j$ is a flat, so $\sum_j2^{-\mathrm{codim}_{F_0}G_j}=2^{-d_0}\sum_{x\in F_0}\mu(x)\le1+2^{-d_0}\sum_{x\in F_0}(\mu(x)-1)_+$. If $\mu(x)\ge2$, then $S\subseteq T_{\mathrm{deep}}(x)$ and two distinct $l^{(j)}$ pass through $x$, so $|T_{\mathrm{deep}}(x)|\ge m+1$. Also $\mu(x)\le|T_{\mathrm{deep}}(x)\setminus S|=|T_{\mathrm{deep}}(x)|-m+1$, because the $l^{(j)}$ are distinct. Each term on the right of the sealed bound is $\ge1$, so enlarging the sum to all of $F_0\cap\mathrm{Ov}_{m+1}$ is safe.

The Description's example checks: $\frac32=1+\frac14\cdot2$, with multiplicity $3$ on the core and $1$ elsewhere. Grep finds no card with S3270 in `uses`, which confirms the Description. The S2944(2) comparison also checks: at $T=S$ and $F=F_0$ that identity, with $G_j\subseteq F_0\cap A_{l^{(j)}}$, gives the same bound.

**S3631.** Take a stabilizer basis attaining $e$; it has $M$ pieces with $e_\alpha\le e$ and coefficients in $\mathbb Q(i)$. Put $T=a-1+\lceil\frac k2(e+3)\rceil$, $E=U_{\le T}$, and $\widetilde G$ the high part.
- A high piece has $\dim\ge a+\lceil\frac k2(e+3)\rceil\ge a+\lceil\frac k2(e_\alpha+3)\rceil$.
- $a\ge\min(k,\lceil\log_2|P|\rceil)$ because $|P|\le N$.
- Off $E$ the low part vanishes, so $\widetilde G=\mathbf 1_{\Lambda_k}$.

So S3621(1) gives $N\le h_U(k)$, and $h_U(k)\le|L|D_k(T)\le MD_k(T)$. I also rechecked S3620 and the isolation step of S3621 on the note's text: valuation $\ge2d'/k-2\ge e_\alpha+1$, and codimension $\le a$ in both cases, including $N=1$ with $a=0$. The degenerate case $P=\emptyset$ includes $T\ge n$ with no high piece, and the repair in the table covers it.

The Description's consequence checks: $(T+1)\ge n/(kM^{1/k})$ and $T+1\le k+\frac k2(e+3)+1$ give $e\ge\frac2k(\frac n{kM^{1/k}}-k-1)-3$ when $a=k$.

## 5. Flags outside the batch

- S3627: the sealed text lists $d\ge0$ without $d\ge\max(T_3+2,T_4+3)$. Harmless, by the monotonicity in the note on S3628.
- S3627: "for some choice of the solutions $f$" leaves the choice of $\tilde c_l$ (roots in S2343) unquantified. Harmless for S3628, since S3625 holds for each choice.
- S3624 (`succ-01-note.md` Theorem 4.1): applies S3621 without treating $\Lambda_k\subseteq E$. The same one-line repair applies.
