# auto-S42262-rank-bound: an affine-restriction lower bound for check circuits

Agent B, run 14, 2026-12-02. Id block S42090-S42119 (S42090 onward free).

## Why this card

Under the owner rule of 2026-12-02 (referee only goal-relevant cards), no `proved` card on a chain to S41800 or S41810 awaits a referee with in-repository data (the live ones, S0019, S0020, S2728, S3146, S3243, S3427, S3563, S3605, S4146, are computations whose code or data is not in the repository). So this run attacks a live card from the Weights section of `ledger/FRONTIER.md`.

[[S42262]] (Q CHECK) is live and sits on a chain to the goal whose reductions are refereed: S42262 -> [[S42263]] (refereed) -> [[S42084]] -> [[S42085]] (refereed) -> [[S41810]]. It is weaker than [[S42086]] (Q AND), so a bound for check circuits is a bound for Q AND as well. The open window left by the counting bound [[S42264]] is cost $0.014539\le0.056a+0.028b<0.02298134-\varepsilon$.

## Method

Affine restriction, as in multiplicative-complexity lower bounds: at an accepted input, fix one affine form per product gate (and one literal per check) so that every wire becomes affine on a subspace; the acceptance conditions then cut only a few more dimensions, and the projection of that subspace to $x$ is an affine subspace inside the ball, so its dimension is at most $t$. The conditions that do not involve gate outputs are controlled by layer density (a codimension-$q$ affine subspace has product measure at most $(1-\rho)^q$). Aim: a bound of the form $2m+c\ge(1-\rho)K-O(\varepsilon K)$, stronger than counting, with nondeterminism not helping.

## Log

- Claimed; overlap check: open pull requests 67, 69 (S0321) and 70 (S42050), none on S42086, S42262 or S42084. After opening pull request 76 the list also showed 73 (S42205) and 75 (S42216): no overlap.
- `README.md#01-rank-bound`: the rank bound $2m+c\ge K-t-\varepsilon K/\log_2(1/(1-\rho))$, with guessed bits cancelling (card [[S42090]], Gap on one rounded constant by the referee `referees.md#02-referee-s42090`; successor [[S42091]] with the exact constant, Correct by the fresh referee `referees.md#03-referee-s42091`, refereed). It supersedes the counting floors [[S42088]] and [[S42264]] and narrows the window of [[S42262]] at $\varepsilon=0$ from $[0.014539,0.022981)$ to $[0.022474,0.022981)$, open only for $\varepsilon<0.00055655$. Literature: the substitution is the multiplicative-complexity method (Boyar and Peralta; Demenkov and Kulikov); no nondeterministic or ball version was found.
- Not settled: no circuit near the bound, and no layer-loss bound that would close the window. Attempts lines in `ledger/attempts/` for [[S42262]] and [[S42086]].

# 01-rank-bound

## 01: affine-restriction bound for nondeterministic XOR-AND circuits with checks

Model of [[S42086]] and [[S42262]]. Inputs $(x,y)\in\mathbb F_2^K\times\mathbb F_2^g$. Gates $k=1,\dots,M$ in order; gate $k$ outputs $z_k=a_kb_k$, where $a_k,b_k$ are affine in $(x,y,z_1,\dots,z_{k-1})$. Acceptance conditions $E_1=\dots=E_p=0$ are affine in $(x,y,z)$; $S=\{x:\exists y,\ \text{all }E_j=0\text{ at }(x,y,z(x,y))\}$. A gate is a check if $z_k$ occurs in exactly one condition, $z_k=0$, and nowhere else. $N$: the $m$ non-check gates; $C$: the $c$ checks. $\mu_\lambda$: product measure with $\Pr[x_i=1]=\lambda$; $L_w$: the layer of weight $w$.

### Lemma A (density of affine subspaces)

If $V\subseteq\mathbb F_2^K$ is affine of codimension $q$ and $0\le\lambda\le\frac12$, then $\mu_\lambda(V)\le(1-\lambda)^q$.

Proof. Write $V=\{x:Hx=h\}$ with $H$ a $q\times K$ matrix of rank $q$. Then $1_V(x)=2^{-q}\sum_{u\in\mathbb F_2^q}(-1)^{u\cdot(Hx+h)}$ and $\mathbb E_\lambda(-1)^{v\cdot x}=(1-2\lambda)^{|v|}$, so $\mu_\lambda(V)\le2^{-q}\sum_u(1-2\lambda)^{|u^TH|}$. Pick $q$ columns $I$ on which $H$ is invertible; $u\mapsto(u^TH)_I$ is a bijection of $\mathbb F_2^q$ and $|u^TH|\ge|(u^TH)_I|$. As $0\le1-2\lambda\le1$, the sum is at most $\sum_{w\in\mathbb F_2^q}(1-2\lambda)^{|w|}=(2-2\lambda)^q$. $\square$

Equality for $V=\{x_1=\dots=x_q=0\}$, so the lemma is sharp.

### Lemma B (restriction)

Let $(x_0,y_0)$ satisfy all conditions. There is an affine $\Pi'\subseteq\mathbb F_2^{K+g}$ containing $(x_0,y_0)$, all of whose points satisfy all conditions, and an affine $V\supseteq S$ of codimension $q_x$ in $\mathbb F_2^K$, with $\dim\mathrm{proj}_x\Pi'\ge K-2m-c-q_x$.

Proof. Step 1. Put $\Pi_0=\mathbb F_2^{K+g}$. Suppose that on $\Pi_{k-1}$ each actual gate value $z_j(x,y)$, $j<k$, equals an affine function $\zeta_j$. Then $a_k,b_k$ restricted to $\Pi_{k-1}$ are affine functions $\alpha_k,\beta_k$. If $k\in N$, let $\Pi_k=\Pi_{k-1}\cap\{\alpha_k=\alpha_k(x_0,y_0)\}$; on $\Pi_k$, $z_k=\alpha_k(x_0,y_0)\beta_k$ is affine. If $k\in C$, then $\alpha_k\beta_k=0$ at $(x_0,y_0)$ because the check condition holds there; impose the vanishing one, $\Pi_k=\Pi_{k-1}\cap\{\alpha_k=0\}$ or $\cap\{\beta_k=0\}$; on $\Pi_k$, $z_k\equiv0$. Each step has codimension at most one, so $\Pi=\Pi_M\ni(x_0,y_0)$ has codimension at most $m+c$, every gate value is affine on $\Pi$, and every check condition holds on $\Pi$.

Step 2. The $p'$ non-check conditions involve only $z_k$ with $k\in N$: $E_j=P_j(x,y)+\sum_{k\in N}\lambda_{jk}z_k+e_j$. Let $r=\mathrm{rank}(\lambda_{jk})\le m$. An invertible row operation turns the system into $p'-r$ conditions $Q_i(x,y)=0$ with no $z$-part and $r$ conditions $R_l=0$; the two systems have the same solutions. Each $Q_i$ is a combination of conditions, so it holds at every accepted $(x,y)$ (with its own gate values): $W=\{Q_i=0\ \forall i\}$ is affine and contains every accepted pair, so $S\subseteq V:=\mathrm{proj}_xW$. On $\Pi$ each $R_l$ is affine; let $\Pi'=\Pi\cap W\cap\{R_l=0\ \forall l\}$. It contains $(x_0,y_0)$, and on it all conditions hold with the actual gate values.

Step 3. Let $q=\mathrm{codim}\,W$ and $q_x=\mathrm{codim}\,V$. The directions of $W$ with zero $x$-part form a space of dimension $\dim W-\dim V=g-q+q_x$, and those of $\Pi'\subseteq W$ are among them. Since $\dim\Pi'\ge\dim W-(m+c)-r=K+g-q-m-c-r$,
$$\dim\mathrm{proj}_x\Pi'\ \ge\ (K+g-q-m-c-r)-(g-q+q_x)\ =\ K-m-c-r-q_x\ \ge\ K-2m-c-q_x.\qquad\square$$

Remarks. $g$ cancels: guessing does not weaken the bound. A non-check product can cost two dimensions (one in Step 1, one through $r$); a check costs one, because its output enters no other condition. This is the affine-restriction argument of multiplicative complexity (a function of multiplicative complexity $M$ is affine on an affine subspace of codimension $M$, attributed to Boyar and Peralta 2008 in Boyar and Find, arXiv:1407.6169; the same substitution gives the affine-disperser bound of Demenkov and Kulikov, ECCC TR11-026), carried to nondeterministic acceptance with conditions. A literature search (2026-12-02) found no nondeterministic or threshold-function version; the application to the ball windows is new to the ledger.

### Theorem (rank bound)

Let a nondeterministic XOR-AND circuit with $m$ non-check products and $c$ checks accept $S\subseteq\{x:|x|\le t\}$, $1\le t\le K/2$. Then for every $x\in S$ some affine subspace of dimension at least $K-2m-c-q_x$ contains $x$ and lies in $S$, where $q_x\le\log_2(1/\mu_\lambda(S))/\log_2(1/(1-\lambda))$ for every $0<\lambda\le\frac12$; and for every $0<\lambda\le\frac12$
$$2m+c\ \ge\ K-t-\frac{\log_2(1/\mu_\lambda(S))}{\log_2(1/(1-\lambda))}.$$
In particular, if $|S\cap L_t|\ge2^{-\varepsilon K}\binom Kt$, then $2m+c\ge K-t-\dfrac{\varepsilon K+\log_2(K+1)}{\log_2(K/(K-t))}$.

Proof. Take any accepted $(x_0,y_0)$ and Lemma B. $\mathrm{proj}_x\Pi'$ is affine, contains $x_0$, and lies in $S\subseteq B(K,t)$; an affine subspace of dimension $d$ inside $B(K,t)$ has $d\le t$ (on an information set of $d$ coordinates it takes every value, in particular all ones; this is part (1) of [[S42088]]). So $K-2m-c-q_x\le t$. By Lemma A, $\mu_\lambda(S)\le\mu_\lambda(V)\le(1-\lambda)^{q_x}$, so $q_x\le\log_2(1/\mu_\lambda(S))/\log_2(1/(1-\lambda))$. For the last clause take $\lambda=t/K$: the binomial mode gives $\mu_\lambda(L_t)\ge1/(K+1)$, and $\mu_\lambda(S)\ge2^{-\varepsilon K}\mu_\lambda(L_t)$. $\square$

### Corollary (the windows of S42262 and S42086)

With $\rho=\lim t_K/K=\alpha\theta=0.197359895$ ([[S42163]]), $1-\rho=0.802640105$, $\log_2(1/(1-\rho))=0.31717485$. Constants $(a,b,\varepsilon)$ answering [[S42262]] satisfy
$$2a+b\ \ge\ 0.80264010-3.1528351\,\varepsilon,$$
so the cost satisfies $0.056a+0.028b\ge0.02247392-0.08827938\,\varepsilon$. The question asks for cost below $0.02298134-\varepsilon$; both hold only if $\varepsilon<0.00055655$, and then the cost lies in $[0.02247392-0.0883\varepsilon,\ 0.02298134-\varepsilon)$. For [[S42086]] ($b=0$): $a\in[0.40132005-1.5764176\,\varepsilon,\ (0.02298134-\varepsilon)/0.056)$, again only for $\varepsilon<0.00055655$ (the upper end is $0.41038107142\ldots-17.857142857\ldots\,\varepsilon$; the first card, [[S42090]], rounded it down; [[S42091]] states it exactly).

This supersedes the counting bounds: [[S42088]] gives $1.58496a\ge0.51926-\varepsilon$ and [[S42264]] gives cost $\ge0.014539-0.028\varepsilon$; since $2a\ge1.58496a$ and $0.80264>0.51926$, the rank bound is stronger for every $(a,b)$ in the range $\varepsilon<0.00055655$ where the questions can still hold. The open window for [[S42262]] shrinks from width $0.00844$ to $0.00051$ (at $\varepsilon=0$), about $6\%$ of what counting left.

Numbers (hand-checkable): $\rho=0.42895\cdot0.46010$; $0.02298134/0.028=0.82076214$; $0.028(1-\rho)=0.02247392$; $\varepsilon_{\max}=(0.02298134-0.028(1-\rho))/(1-0.028/\log_2(1/(1-\rho)))=0.00055654885\ldots<0.00055655$, with the unrounded $0.028(1-\rho)=0.0224739229\ldots$ and $0.028/\log_2(1/(1-\rho))=0.0882793826\ldots$ (the printed $0.02247392-0.08827938\varepsilon$ is still a valid lower bound for $\varepsilon\ge0$, since its constant is $2.9\times10^{-9}$ below the exact one).

### Sharpness

The bound is attained at $t=1$: the $K-1$ checks $x_i\cdot(x_{i+1}+\dots+x_K)=0$, $i<K$, accept exactly $B(K,1)$. (If $x$ has at least two ones, let $i$ be the second-to-last one: $x_i=1$ and the later ones number exactly one, so check $i$ fails; if $|x|\le1$ every product is $0$.) Here $2m+c=K-1=K-t$ and $q_x=0$ (the bound of the Theorem tends to $K-1$ as $\lambda\to0$). For $t\ge2$ and $K\ge2$ no deterministic check-only circuit ($g=m=0$) accepts exactly $B(K,t)$: a nonempty set $\{\ell=1,\ell'=1\}$ with $\ell=a\cdot x+\alpha$, $\ell'=b\cdot x+\beta$ meets $B(K,2)$ (if $\alpha=\beta=1$ it holds $0$; if $\alpha=\beta=0$ it holds $e_i$ for $i\in A\cap B$, else $e_i+e_j$ for $i\in A$, $j\in B$; if $\alpha=0,\beta=1$ it holds $e_i$ for $i\in A\setminus B$, else $e_i+e_j$ for $i\in A$, $j\in B\setminus A$, and $B=A$ makes it empty; $A,B$ the supports of $a,b$), so every check that removes a point of weight $>t$ also removes points of the ball. The theorem says nothing about how many.

### What is left

A yes to [[S42262]] needs a circuit within $0.0181K$ of the rank bound, $2m+c\le(0.82076-35.714\varepsilon)K$, whose accepted set loses less than $0.00056$ bits per qubit in every layer, and in which the affine piece through each accepted point has dimension at least $t-(0.01812-32.56\varepsilon)K-o(K)$; for top-layer points such a piece is nearly a pairing transversal ($x_0+U$ with every $u\in U$ having at least half its support in $x_0$). Closing the window needs a loss bound for circuits near the rank bound; none was found in this run.
