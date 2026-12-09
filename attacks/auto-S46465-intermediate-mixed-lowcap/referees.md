# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee-s47740

## Referee report: S47740 (mixed LOWCAP, separated support dimensions)

**Verdict: Correct with minor fixes.**

Referee: fresh-context agent, 2026-12-09. Proof checked: `attacks/auto-S46465-intermediate-mixed-lowcap/README.md#02-proof-separated-mixed-lowcap`, against the Statements of S46460, S46461, S46464, S46465, S47580, S47620, S47660, S47701 and S43700, and against the proofs of S47620 (`attacks/auto-S46463-dimension-windows/README.md#02-proof-dimension-windows`), S47660 (`attacks/auto-S46463-multiscale-dimensions/README.md#02-proof-multiscale`) and S47581 (`attacks/auto-S46463-intermediate-states/README.md#03-proof-intermediate-floor`). No fix touches the Statement or the logic.

### Checks

1. **Part (a): $\Lambda$ enters only through S47580.**
   - S47620 proof: $\Lambda$ appears once, in Step 1 ("By S47580 with $N=k$ and $d=m_\sigma$"). The Lemma, the decomposition $g=\sum_j\alpha_jg_j$ (Step 1 of S47581, a Clifford change of basis, no $\Lambda$), Step 2 (mutual unbiasedness, $\epsilon_0$) and Step 3 (floor via S46461) do not involve $\Lambda$.
   - S47660 proof: $\Lambda$ appears in Step 1 only (S47580 with $N=k$, $d=m_{\ge i}$, after padding $g_{\ge i}$ to exactly $k$ terms with a zero-coefficient repeat). Step 2 sums the Step 1 pointwise bound over $S_{G_{<i}}$ (giving $\tau_i$); Step 3 sums it over $K_r\cap D_i$; Step 4 is S47581 Steps 2-3. No other use.
   - S47701(a) has the same hypotheses as S47580 ($N\ge1$, $c_j\in\mathbb C$, stabilizer functions on flats of dimension $\ge d$), with $\Lambda_P$ and $\le$. Padding to $k$ terms is legal for it as well. The S47620 proof writes $<$ but every later step uses only $\le$; S47660 already writes $\le$. So both theorems hold verbatim with $\Lambda(k)\to\Lambda_P(k)$ in $\theta_W$, $\tau^\sigma_i$, $\theta_M$. Verified.

2. **Part (b): window grouping.**
   - Partition: windows are disjoint integer intervals ($L_i<m_{i+1}$) and every $\ell_\sigma(s_j)$ lies in one, so the nonempty $G_i$ partition $\{1,\dots,k\}$. Dropping an empty window $i$ leaves the gap $m_{i+1}-L_{i-1}\ge m_{i+1}-L_i$, so the gap condition survives; (A)/(B) are per window. Distinct nonempty groups contain distinct values in $\{0,\dots,n\}$, so at most $\min(k,n+1)$ groups. Verified.
   - $m_{\ge i}$ (S47660's $m^\sigma_i$, a min over $G_i\cup\dots\cup G_p$) is at least $m_i$, since later windows start above $m_i$. So $2^{-m_{\ge i}}\le2^{-m_i}$: the direction is right.
   - $|S_{G_{<i}}|\le\sum_{j\in G_{<i}}2^{\ell_\sigma(s_j)}\le k2^{L_{i-1}}$ (earlier dimensions are at most $L_{i-1}$). With $m_i\ge L_{i-1}+\Lambda+\log_2k+8$: $\tau_i\le k2^{L_{i-1}+\Lambda+6-m_i}\le2^{-2}$. So every $\tau_i<1$ (hypothesis of S47660) and $1/(1-\tau_i)\le4/3$. Verified.
   - Case (A): $V(\ell,r)$ is nondecreasing in $\ell$, and $V(L,r)\le2^{Lh(r/L)}$ for $r\le L/2$ (standard). So $\rho_i\le2|G_i|V(L_i,r)\le2k2^{L_ih(r/L_i)}$ and the term is $\le2k2^{\Lambda+6-\gamma n}$. (When $r=0$, $h(0)=0$ and the bound is $V=1$; a window with $L_i=0$ can never satisfy (A) since it needs $m_i\ge\gamma n$.) Verified.
   - Case (B): $\rho_i\le|K_r|$, term $\le|K_r|2^{\Lambda+6-m_i}\le2^{\Lambda+6-\gamma n}\le2k2^{\Lambda+6-\gamma n}$. Verified.
   - Total: $\frac1{1-2\epsilon_0}\cdot3\cdot(n+1)\cdot\frac43\cdot2k2^{\Lambda+6-\gamma n}=\frac{(n+1)k2^{\Lambda_P(k)+9-\gamma n}}{1-2\epsilon_0}$. Arithmetic checked ($3\cdot\frac43\cdot2=8=2^3$). Then $\theta_M\le\theta$, and $\theta<1$ gives $\mu\ge1-\theta_M\ge1-\theta$ by (a) applied to S47660. Verified.

3. **Part (c): inputs to S46464 and the final bound.**
   - Defect: by S43700 the defect is the least integer $J$ with $s\in\bigoplus_{j\le J}E_j$, so defect $\le n/240$ implies defect $\le J=\lfloor n/240\rfloor$. $J$ is an integer, $J\le n/64$, $r_n=8J\le n/30<n/6$, $n\ge6$ for large $n$. Verified.
   - $\rho=r_n/n\le\frac1{30}<1-F=\sin^2(\pi/8)=0.146447$. Verified.
   - $|K_r|=2\binom n{\le r}\le2^{h(1/30)n+1}$ ($h$ increasing on $[0,\frac12]$), $h(1/30)=0.210842$, so $\epsilon_0\le2^{1-0.28916n}\le2^{1-0.289n}$; at $n=16$ this is $2^{-3.62}<\frac18$. Verified.
   - $D(\cdot\|q)$ has derivative $\log_2\frac{p(1-q)}{q(1-p)}<0$ on $(0,q)$, so $D(\rho\|1-F)\ge D(\frac1{30}\|1-F)$. I recomputed $D(\frac1{30}\|0.1464466)=0.173553-0.071178=0.102375$ (S46460 records $0.102374$). **This is $0.1023\ldots$, not $0.1024\ldots$** as written in the proof (lines 27, 31) and the card Description. Since $0.10237>0.1$, the conclusion is unaffected (see Fix 1).
   - $\Lambda_P(k')$: for $k'\le k(n)=o(n^2/\log n)$ and large $n$, $288k'\le n^3$, so $\Lambda_P(k')\le8+144\sqrt{3k'\log_2n}=o(n)$, uniformly in $k'\le k(n)$ (monotone in $k'$). Then $\theta\le(n+1)k(n)2^{o(n)+9-\gamma n}\cdot\frac43=2^{-\gamma n+o(n)}\le\frac12$ for $n\ge n_0(\gamma,k)$. Verified.
   - Rank-extent: $\beta=\log_2(1/F)=0.228447$; $k'\log_2(2k')\le k(n)\cdot3\log_2n=o(n^2)$, so $12\sqrt{k'\log_2(2k')}=o(n)$. Verified.
   - Final: $\mathrm{cap}\le2\big(2^4\cdot2^{-0.10237n}+2\cdot2^{-0.2284n+o(n)}\big)\le2^{-n/10}$ once $2^{6}\le2^{0.0023n}$ and the second term is absorbed, i.e. for large $n$. Verified (with $0.1023$ in place of $0.1024$).
   - It answers S46465 positively (same $V_1$, same defect threshold $n/240$, $V_2$ of at most $k(n)$ states, uniform $\eta=\frac1{10}$, threshold $n_0$ depending on $\gamma,k$) restricted to $V_2$ spanned by $(\gamma,r_n)$-separated lists. S46465 quantifies over all $V_2$, so this is a partial answer, as the Description says ("for a large class"). Verified.

4. **Examples.**
   - Ex. 1: one window $[m,n]$ of type (B) needs $m\ge\log_2|K_{r_n}|+\gamma n$, which holds for $m\ge\beta'n$, $\gamma<\beta'-h(1/30)$, large $n$. This case is already S47701(b) + S46464, as the proof says.
   - Ex. 2: $\ell_Z\in\{0.1n,\frac23n\}$, $\ell_X,\ell_Y\in\{0.95n,\frac23n\}$. Window $[0.1n,0.1n]$: $L=0.1n\ge2r_n=n/15$; $r_n/L\le\frac13$ and $h$ increases on $[0,\frac12]$, so $Lh(r/L)\le0.1h(\frac13)n=0.0918296n\le0.092n=0.1n-0.008n$. Window $[\frac23n,n]$: type (B) since $\frac23>0.2109+0.008$. Gap $\frac23n-0.1n=\Theta(n)$ exceeds $\Lambda_P(k)+\log_2k+8=o(n)$ for large $n$. $\gamma=0.008$ works in all bases. Verified (assuming $0.1n$, $\frac23n$ integers, as in S47660's example).
   - Ex. 3 is informal; "bounded number of bands" is more than needed (up to $n+1$ windows are allowed). Harmless.
   - "Not covered": a dimension $\ell<2r$ sits in a window with $m_i<2r$; (A) fails since $Lh(r/L)\ge2r>m_i-\gamma n$ for $L\ge2r$ ($Lh(r/L)$ increases in $L$, equals $2r$ at $L=2r$); (B) fails since $\log_2|K_r|\ge\log_2\binom nr\ge r\log_2(n/r)\ge2r$ for $r\le n/30$. Verified.

5. **Statement vs proof; prior cards.**
   - (a), (b), (c) of the Statement are exactly what the proof establishes; notation ($K_r$, $U_r$, $\epsilon_0$ from S46460, $\mu$ from S46461, $\Lambda_P$ from S47701, $\ell_\sigma$ from S47620) matches. The window ends are called $m_i$ in S47740 while S47660's $m^\sigma_i$ is the tail minimum; the proof keeps them apart ($m_{\ge i}$). Fine.
   - Prior cards: no shell or grep was available to me, so I could not scan all of `ledger/cards/`. I checked the dossiers of S46465 and S46463 (cards into, out of and related to them: S46462 one extra term, S46464 the reduction, S46466 one-basis containers, S46467 a barrier) and the cards in `uses`. None implies S47740: S47660 with $\Lambda$ needs $k\le n^{2-\epsilon}$ and gaps of $\gamma n$; S47701(b) covers only one window of type (B). Part (a) is a routine substitution, but it is not stated on any card I read. The coordinator should run the grep for `S46465` / "mixed LOWCAP" before merging.

### Fixes (none touches the Statement)

1. Replace $D(\frac1{30}\|0.1464)=0.1024\ldots$ by $0.10237\ldots$ in the proof (line 27) and $2^{-0.1024n}$ by $2^{-0.1023n}$ in the final display (line 31) and in the card Description ("the container term is $2^4\cdot2^{-0.1023n}$"). As written, $2^{-0.1024n}$ is a slightly smaller bound than S46460 gives.
2. Optional: in the title, "all above $h(1/30)n$" should read "all at least $\beta n$ with $\beta>h(1/30)$", as in the Description; a margin is needed for type (B).
3. Optional: in Part (c), note that $\log_2(288k')\le3\log_2n$ uses $288k'\le n^3$, true for large $n$.
