---
id: S40130
aliases: [S40130]
kind: proposition
title: absolute trace bound - on any read set U, fs_U(W_m) <= sum_j c(S_j) Q(m+1-|S_j|) <= 2 kappa(U) Q(m-1); clean read sets certify nothing beyond Q(m-1); fs(W_5) <= 4 + Q(5)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round61-gain
uses: [S39941, S39942, S4483, S4485, S4523, S4532]
assumes: []
concludes: []
related: [S39943, S39944, S39601, S39600, S4484]
proofs: [attacks/round61-gain/06-referee-02.md]
referees: [attacks/round61-gain/09-referee-referee-cards.md]
superseded_by:
tags: [full-support, W-state, direct-sum, barrier, gain, construction, round61]
lean:
statement_sha: e1f66e09df86336b
---

## Statement

Notation of [[S39941]], with $U\subseteq\mathbb F_2^m$ arbitrary in place of $U_{\mathcal F}$. Put $S(U)=\{i:e_i\in U\}$. For nonempty $S'\subseteq S(U)$, the trace $U\cap\mathrm{aff}(S')$ and the window index $R(S')$ are as in S39941. Let $c(S')=1$ if $U\cap\mathrm{aff}(S')=\{e_i:i\in S'\}$, and $c(S')=2\binom{|S'|}{\le R(S')}$ otherwise. Let $\kappa(U)=\min\sum_j\binom{|S_j|}{\le R(S_j)}$ over partitions of $S(U)$, and $Q(n)=\mathrm{fs}(|0^n\rangle)$.
(a) For every partition $S(U)=S_1\sqcup\dots\sqcup S_k$, $\mathrm{fs}_U(W_m)\le\sum_jc(S_j)\,Q(m+1-|S_j|)$. If $U$ is a union of $N$ affine flats of dimension $\le D$, then also $\mathrm{fs}_U(W_m)\le\sum_jc(S_j)\,Q\big(\min(m+1-|S_j|,\ D+2+\lfloor\log_2N\rfloor)\big)$.
(b) $\mathrm{fs}_U(W_m)\le2\kappa(U)\,Q(m-1)$ and $\mathrm{fs}_U(W_m)\le(\lfloor s/2\rfloor+2(s\bmod2))\,Q(m-1)$, where $s=|S(U)|$. If $s\ge2$ and $U\cap\mathrm{aff}(S(U))=\{e_i:i\in S(U)\}$, then $\mathrm{fs}_U(W_m)\le Q(m+1-s)\le Q(m-1)$.
(c) For every isolating family $\mathcal F$ with $t$ units, $\Gamma(\mathcal F)\le2\kappa(\mathcal F)\,Q(\lfloor\log_2t\rfloor+2)\le20\,\kappa(\mathcal F)\,t^{0.468}$.
(d) $\mathrm{fs}(W_m)\le2\lfloor m/4\rfloor Q(m-3)+r_m$, where $r_m=0,\ Q(m),\ Q(m-1),\ 2Q(m-2)$ for $m\equiv0,1,2,3\pmod4$. In particular $\mathrm{fs}(W_5)\le4+Q(5)\le11$ and $\mathrm{fs}(W_6)\le8+Q(5)$, so $G(5)\le\frac{11}4$ and $G(6)\le\frac{13}5$.

## Description

Proof.
- Let $f_2=\frac12(1+i^{|x|+3})$, which is 2 phases. On odd $x$ it equals $\mathbf 1[|x|\equiv1\ (4)]$.
- For a group $S'$ take $A=\mathrm{aff}(S')$, of codimension $m+1-|S'|$. In the flat case of (a), take instead the shadow of [[S39942]] Step 1, built with one subspace $M_F=L+\langle b_F\rangle+\vec F$ for each of the $N$ flats ($b_F\in F$). Step 1 never uses isolation. Its codimension is at most both bounds.
- Put $g_{S'}=\mathbf 1_A$ if $c(S')=1$, and $g_{S'}=\mathbf 1_Af_2\,p_R(|x_{S'}|)$ otherwise, with $p_R$ as in S39942. Then $g_{S'}=W_m$ on $U\cap A=U\cap\mathrm{aff}(S')$: in the first case the trace is the set of units; in the second, the trace lies in $O$ and Step 2 of S39942 applies with $f_2$ in place of $f_4$.
- Sum over the groups. The hulls are disjoint, and every unit in $U$ lies in its own hull, so $\sum_jg_{S_j}=W_m$ on $U$. Price $\mathbf 1_A$ by [[S4483]]. This gives (a).
- (b): a group with $|S_j|\ge2$ costs $\le2\binom{|S_j|}{\le R}Q(m-1)$, and a singleton (always clean) costs $Q(m)\le2Q(m-1)$. Pairs are always clean; if $s$ is odd, one singleton is left. In the clean case use one group.
- (c): (a) with $Q(D+\ell)\le Q(D)Q(\ell)$, and [[S4532]] as in [[S39943]](a): $2\cdot9.7\le20$.
- (d): (a) with $U=\mathbb F_2^m$ and groups of four ($R=0$, $c=2$, codimension $m-3$), plus a last group of size $m\bmod4$: a singleton, a pair (both clean), or a triple ($c=2$). Then use $Q(2)=2$, $Q(3)=4$, $5\le Q(5)\le7$ ([[S4485]], [[S4523]], S4532).

Meaning.
- A lower-bound argument that uses $W_m$ only on $U$ certifies at most $G(m)\ge2\kappa(U)$. GAIN$_\eta$ through such an argument therefore needs $\kappa(U)\ge m^\eta/2$, hence a heavy hypergraph of chromatic number $\ge m^\eta/2$. At this normalisation there is no AND alternative; the alternative in S39943(b) comes from normalising by $Q(D)$.
- A clean read set with $\ge2$ units certifies nothing beyond the trivial bound $\mathrm{fs}(W_m)\ge Q(m-1)$, whatever $Q$ is.
- (c) sharpens S39942 by a factor 2. (d) is at least as good as the pairing bound of [[S39601]](a) for every $m$. For $m\ge4$ it is strictly better whenever $Q(m-1)>Q(m-3)$, and at $m=3$ it gives $4$ against $6$. It still goes through stabilizer terms, of codimension $m-3$.
- For $U=O$ or $U=\mathbb F_2^m$ the bound is vacuous ($\kappa=\lceil m/4\rceil$), as it must be.

Tests.
- $m=4$, $U=\mathbb F_2^4$: one group, $2Q(1)=4=\mathrm{fs}(D^4_1)$.
- $m=5$: $g=\mathbf 1_{\{x_5=0,\ x_1+\dots+x_4=1\}}f_2+\delta_{e_5}$ is 1 at $e_1,\dots,e_5$ and 0 at the weight-3 points of the hull.
- $U$ = window $\{|x|\le4R+4\}$ with one group $[m]$: $A=\mathrm{aff}([m])=O$ has codimension 1, so the cost is $2\binom m{\le R}Q(1)=4\binom m{\le R}$. This is exactly [[S39944]](b).

## Evidence

`attacks/round61-gain/06-referee-02.md` §1.3, §1.4, §1.6, §2.

## History

- 2026-11-23 created in round 61 by referee 06 (of line 02).
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`); refereed by attacks/round61-gain/09-referee-referee-cards.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
