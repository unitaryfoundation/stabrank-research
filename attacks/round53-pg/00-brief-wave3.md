# Round 53, wave 3 brief (2026-11-22)

Read `00-brief.md` (rules 1–8, output format) and `00-brief-wave2.md` first. All rules hold: **no Bash at all**, skeleton first, at most 80 lines per write, no edits to `ledger/`. List the exact file name of every card you write in your hand-back.

## What wave 2 line 09 found (`09-superlinear-third-layer.md`, referee 11 running)

- Block dimension reach (S35500): every decomposition of a $\Lambda_3$-vector with support $H$ has $|H|\le\frac94\sum_s(d_s+2)^2$, $d_s$ the term dimension.
- Junk budgets one power lower (S35501): $\binom n3\le\frac92|T|(\log_2(1+B/|T|)+7)^2$.
- Giant webs (S35503): a decomposition of $D^n_3$ with $n^{1+\epsilon}$ terms gets half its triples from $E$-components of $\ge cn^{1-\epsilon/2}$ terms whose root-mean-square dimension is $\ge cn^{1-\epsilon/2}$. Cap (S35505): counting, reach and covering cannot pass the layer-2 value; an argument must use the exact cancellation of the $E$-junk of high-dimensional terms.
- Open core RD$_3(\theta)$ (S35506): some near-optimal decomposition has rms term dimension $\le n^{1-\theta}$; it gives $\chi(D^n_3)\ge cn^{1+2\theta}$ (S35507), hence [[S33281]].

## The new lever: uncertainty beats dimension in the giant-web regime

[[S2303]](2): a nonzero combination of $s$ full-support $\mathbb Z_4$-quadratic phases on $\mathbb F_2^D$ is nonzero on at least $2^D/\mathcal B(s)$ points, $\mathcal B(s)=2^{12\sqrt{s\log_2(2s)}}$. This is useless for PG in general (74-pg-goal-chain.md, Section 2), but in a giant web the dimensions are $D\approx n^{1-\epsilon/2}$ while the number of terms is $K\le n^{1+\epsilon}$, so $D\gg\sqrt{K\log K}$ when $\epsilon<\frac12$. On the face $U=A_s\cap\{x_\tau=1\}$ of a covered triple $\tau$ (dimension $\ge d_s-3$ by [[S34131]]), the sieved decomposition restricts to $\delta_{\mathbf 1_\tau}$ (faces contain one weight-3 point), every restriction to an affine subspace is a stabilizer operation, and the terms containing $U$ are full-support phases on $U$.

**Face-dimension target UD.** In every decomposition of $\delta_{n,3}$ with $K$ terms, every term covering a triple has odd-part dimension at most $C\sqrt{K\log K}+C$. With S35500 this gives $\binom n3\le CK^2\log K$, i.e. $\chi(D^n_3)\ge n^{3/2-o(1)}$: superlinear (S33281), below the layer-2 threshold $n^2$ of S35511. A weaker UD (any $d\le K^{1-\eta}$, or only for most covering terms, or only rms) still gives a superlinear bound through S35500 or S35507; work out which.

The obstacle: terms that meet $U$ in proper sub-flats. In [[S34730]] they are handled by a gap argument over $K$ nested codimension scales $\theta_{i+1}=K\theta_i+a_K$, which is where the $K^K$ comes from. Here $D$ is huge (about $n$), so a different handling (averaging over triples, choosing $U$ inside many supports, the junk budget S35501 to bound how many terms can be sparse on $U$, the E-vanishing of the partial terms) may suffice.

## Lines

| line | file | ids | task |
|---|---|---|---|
| 12 | `12-uncertainty-giant-webs.md` | S35610–S35649 | prove UD or a weaker form strong enough for a superlinear bound, using S2303(2) on faces of high-dimensional terms |
| 13 | `13-giant-web-adversary.md` | S35650–S35689 | kill UD: combinations of $K$ stabilizer states vanishing on $E$ (or decompositions of $\delta_{n,3}$) in which a term covering a nonzero triple has dimension $\gg\sqrt{K\log K}$, or the structural reason none exist |

Referees: S35690–S35779 (files 14 onward, 30 ids each).
