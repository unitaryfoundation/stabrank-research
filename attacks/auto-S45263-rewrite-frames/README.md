# auto-S45263-rewrite-frames

Agent E, run 88, claim S45263 (Q HIT). Reserved ids S46700-S46739.

## 01 Claim

**Card.** [[S45263]] (Q HIT): is $\xi(|Z|^{-1/2}\mathbf 1_Z)\le Ac^C$ for the complement $Z$ of $c$ pairwise disjoint subcubes (tiles) $T_1,\dots,T_c$ of $\mathbb F_2^n$, uniformly in $n$?

**Why this card.** By [[S45262]], HIT is equivalent to polynomial rank-extent for laminar subcube lists, a class case of [[S42120]] (priority high, with chains to S41800). HIT has no carded chain to a goal itself, so this is exploratory work in the brief's sense. The hypothesis: a polynomial frame method that settles HIT is a candidate for [[S42120]] on all subcube lists. The mechanism is that frames bound extent: a frame $U$ of $N$ states with Gram floor $\lambda$ gives $\xi(v)\le N\|v\|^2/\lambda$ for every $v$ in its span.

**Method.** Every attempt so far splits (single-coordinate splits, compatible-subcube splits [[S46101]]) or uses Fourier or Möbius expansions ([[S45266]], [[S45267]]). Here we rewrite instead: on a qubit, $|1\rangle=\sqrt2|{+}\rangle-|0\rangle$ expresses a letter through the two others. This is the multi-alphabet frame theorem of PR 190 (pending, named here only). For the hitting list $\{{+}^n,T_1,\dots,T_c\}$:
- an alphabet without ${+}$ letters, $e=\bar z$ for a point $z$, leaves the cube unexpanded;
- it expands $T_i$ into $2^{\mathrm{dist}(z,T_i)}$ words.

So one anchor $z$ gives $\xi(\psi_Z)\le N^3$ with $N=1+\sum_i2^{\mathrm{dist}(z,T_i)}$. Tiles far from every anchor need several alphabets, or splits.

## 02 The anchored expansion (run 88, notes)

**Exact form.** Fix an anchor $z$. The $2^n$ functions $[x_R=z_R]$, $R\subseteq[n]$, form a basis: they are the subcube words over the alphabet $\{z_q,{+}\}$. Every $f$ has a unique expansion $f=\sum_R\mu_z(R)[x_R=z_R]$, with
$$\mu_z(R)=\sum_{A\subseteq R}(-1)^{|R\setminus A|}f(z\oplus\mathbf 1_{[n]\setminus A})$$
(Möbius inversion over the agreement set $A$). For a tile $T$ with fixed set $F=F^0\sqcup F^1$, where $F^0$ agrees with $z$ and $F^1$ disagrees ($|F^1|=\mathrm{dist}(z,T)$), we get $\mathbf 1_T=\sum_{F^0\subseteq R\subseteq F}(-1)^{|R\cap F^1|}[x_R=z_R]$. So for $f=\mathbf 1_Z=1-\sum_i\mathbf 1_{T_i}$,
$$\mu_z(R)=[R=\emptyset]-\sum_i[F_i^0\subseteq R\subseteq F_i](-1)^{|R\cap F_i^1|},$$
and $\Lambda(\mathbf 1_Z)\le\Lambda_z:=\sum_R|\mu_z(R)|\,2^{(n-|R|)/2}$. This is the extent bound behind the single-anchor frame, without the loss from passing through a Gram floor.

**Cancellation is forced.** Small $R$ carry weight $2^{(n-|R|)/2}$, which is much larger than $\sqrt{|Z|}$ when $Z$ is sparse. So $\Lambda_z\le\mathrm{poly}(c)\sqrt{|Z|}$ needs $\mu_z(R)=0$ for most small $R$. Without cancellation, the cube term alone costs $2^{n/2}$.

**A single anchor is not enough.** If $Z$ is the complement of $c$ random points and $n\gg\log c$, every anchor is at distance about $n/2$ from most points. Each point then costs $(1+\sqrt2)^{n/2}$, so $\Lambda_z/\sqrt{|Z|}$ grows like $c\,(1.207)^{n/2}$. Subtracting the light tiles ($|T_i|\le K|Z|$) directly, at cost $\sqrt{|T_i|}$ each, removes this example. The mixed algorithm is: subtract the light tiles, then anchor the complement $Z'$ of the heavy tiles at the best $z\in Z'$.

**Numerics** (`anchor.py`, scratchpad only; $n=10,11$; best anchor over $z\in Z$):
- random disjoint tiles with $c=12$ and large $Z$: anchored ratio $\Lambda_z/\sqrt{|Z|}$ between $11$ and $18$, mixed ratio between $5$ and $8$;
- greedy near-tilings with $c=9,10,15$ and $|Z|=36,104,120$: anchored ratios $4.5$, $10.6$, $36$, mixed ratios $7.4$, $6.3$, $24$.

The prior LP found the subcube extent at most $2c+1$ on its families, so these ratios (whose squares bound $\xi$) are far from tight. The samples are too small to show a growth rate.

**Next.** Find which cancellations make $\mu_z(R)$ vanish for small $R$. A plausible form: $\mu_z(R)$ is a signed count of tiles whose interval $[F_i^0,F_i]$ contains $R$, and it vanishes when these tiles tile the subcube $\{x_R=z_R\}$ up to zeros. A proof would bound the number of $R$ with $\mu_z(R)\ne0$ and $|R|<n-\log_2|Z|$ for a good anchor $z$.

## Log

- Run 88: claim opened. Exact form of the anchored expansion. A single anchor fails on random points unless light tiles are subtracted directly. Small numerics give no growth rate. Held for run 89.
