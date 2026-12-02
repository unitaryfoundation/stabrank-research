# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s42090

## Referee report: S42090

Referee of the `## Statement` of card S42090 against its proof file
`attacks/auto-S42262-rank-bound/README.md#01-rank-bound`.

### Summary

Fresh-context referee, 2026-12-02. Every step was checked by hand, with no computation.

The mathematics is correct. Lemma A, Lemma B, the Theorem (both inequalities), the asymptotic passage to [[S42262]], and the consequences $2a+b\ge0.80264010-3.1528351\,\varepsilon$, cost $\ge0.02247392-0.08827938\,\varepsilon$ and $\varepsilon<0.00055655$ are all proved, and every one of these constants is rounded in the safe direction. I tried several counterexample circuits (below) and none breaks the inequality. The sharpness example is correct.

One clause of the Statement is rounded in the unsafe direction. In "$a<0.41038107-17.857143\,\varepsilon$" for [[S42086]], the exact bound implied by that question is $a<0.02298134/0.056-\varepsilon/0.056=0.41038107142\ldots-17.857142857\ldots\varepsilon$. The stated interval excludes a sliver of width about $1.4\times10^{-9}+1.4\times10^{-7}\varepsilon$. That sliver is reached as soon as the question has any answer, because increasing $a$ keeps an answer an answer. So, as written, that clause is not proved. This is the same kind of defect as the constant-only Gap verdicts on [[S42160]]. Hence the verdict is Gap. A successor card that writes the upper end exactly (or rounds it up, e.g. $0.41038108-17.857142\,\varepsilon$) would be Correct as it stands.

### 1. Circuit model and Lemma B

The model in [[S42086]]: wires are affine in $(x,y)$ and earlier gate outputs, and acceptance is a system of affine conditions on wires. The proof's form "$a_k,b_k$ affine in $(x,y,z_{<k})$, conditions $E_j$ affine in $(x,y,z)$" is the same model. [[S42262]] defines a check: $z_k$ enters exactly one condition, which is literally $z_k=0$, and enters no wire.

Step 1 (induction). The induction carries global affine functions $\zeta_j$ that agree with $z_j$ on $\Pi_{k-1}$. Then $\alpha_k,\beta_k$ are global affine functions.
- For $k\in N$, the cut $\{\alpha_k=\alpha_k(x_0,y_0)\}$ contains $(x_0,y_0)$, and on it $z_k=\mathrm{const}\cdot\beta_k$.
- For $k\in C$, $(x_0,y_0)\in\Pi_{k-1}$, so its actual gate values are the $\zeta$ values. The check condition holds there, so $\alpha_k\beta_k=0$ at $(x_0,y_0)$, and cutting on a vanishing factor keeps $(x_0,y_0)$.

Each cut costs at most one dimension, and later cuts keep earlier agreements. Gate inputs that depend on earlier outputs, including outputs of non-check gates, are handled by the $\zeta$'s. A check's inputs may depend on non-check outputs, which is also covered. Dead gates and gates with condition $z_k=1$ count as non-checks, which is allowed.

Step 2. Because a check's output enters no other condition, the non-check conditions have $z$-part only in $N$. Row reduction is invertible, so solution sets are unchanged. Each $Q_i$ has no $z$-part and is a combination of conditions, so it vanishes at every accepted pair. Hence $W\supseteq$ accepted pairs and $S\subseteq V=\mathrm{proj}_xW$. On $\Pi'$:
- the $R_l$ hold with the $\zeta$'s, which are the actual gate values;
- the $Q_i$ hold;
- the checks hold, from Step 1.

So every point of $\Pi'$ is accepted and $\mathrm{proj}_x\Pi'\subseteq S$. Conditions that mix $x$, $y$ and $z$ are fully covered by this step. $r=\mathrm{rank}(\lambda_{jk})\le|N|=m$ because the matrix has $m$ columns.

Step 3. $\mathrm{proj}_x:W\to V$ is onto, so its kernel has dimension $\dim W-\dim V=(K+g-q)-(K-q_x)=g-q+q_x$. The kernel on $\Pi'$ lies inside it. All the cuts pass through $(x_0,y_0)\in W$, so $\dim(\Pi\cap W)\ge\dim W-(m+c)$, and then $\dim\Pi'\ge K+g-q-m-c-r$. Subtracting gives $K-m-c-r-q_x\ge K-2m-c-q_x$. The guessed-bit count $g$ cancels correctly, and $q$ cancels as well.

Counterexample attempts, all consistent with the bound:
- $S=\{0\}$ with no gates: the bound is tight.
- A coordinate subspace of dimension $t$: tight.
- The pairing transversal $\{x_{2i-1}+x_{2i}=1\ (i\le t),\ x_j=0\ (j>2t)\}$: the right-hand side is $-t\log(1/(2\lambda))/\log(1/(1-\lambda))\le0$. This is where $\lambda\le1/2$ is needed.
- $\{x_1x_2=1\}$ plus linear conditions: consistent.
- $B(3,1)$: the theorem requires $2m+c\ge2$. One check cannot do it, because the complement $\{110,101,011,111\}$ is not affine. One non-check gate can.

### 2. Lemma A

Write $1_V(x)=2^{-q}\sum_u(-1)^{u\cdot(Hx+h)}$ and $\mathbb E_\lambda(-1)^{v\cdot x}=(1-2\lambda)^{|v|}$. Then
$$\mu_\lambda(V)=2^{-q}\sum_u(-1)^{u\cdot h}(1-2\lambda)^{|H^Tu|}\le2^{-q}\sum_u(1-2\lambda)^{|H^Tu|},$$
because $1-2\lambda\ge0$.

On an information set $I$, $u\mapsto H_I^Tu$ is a bijection. The map $w\mapsto(1-2\lambda)^w$ is non-increasing, including at $\lambda=1/2$ with $0^0=1$. So the sum is at most $\sum_{w\in\mathbb F_2^q}(1-2\lambda)^{|w|}=(2-2\lambda)^q$, which gives $\mu_\lambda(V)\le(1-\lambda)^q$.

Sanity check: for $q=1$ and $V=\{x_1+x_2=1\}$, $2\lambda(1-\lambda)\le1-\lambda$. Equality holds for coordinate subspaces. Correct.

### 3. Theorem, top-layer clause

$\mathrm{proj}_x\Pi'$ is affine, contains $x_0$ and lies in $B(K,t)$, so its dimension is at most $t$ ([[S42088]] (1), refereed). That gives $2m+c\ge K-t-q_x$. Then $\mu_\lambda(S)\le\mu_\lambda(V)\le(1-\lambda)^{q_x}$ bounds $q_x$. If $S=\emptyset$, the bound is vacuous.

Top layer: take $\lambda=t/K\in(0,1/2]$, using $1\le t\le K/2$. Then $K\lambda=t$ is an integer and the mode of $\mathrm{Bin}(K,t/K)$ is $t$, because $\lfloor(K+1)t/K\rfloor=t$. The largest of $K+1$ probabilities that sum to 1 is at least $1/(K+1)$. Also $\mu_\lambda(S)\ge|S\cap L_t|\lambda^t(1-\lambda)^{K-t}\ge2^{-\varepsilon K}\mu_\lambda(L_t)$, and $\log_2(1/(1-t/K))=\log_2(K/(K-t))$. Correct.

Sharpness of the $\lambda$ form: for $S=B(K,1)$, $\log(1/\mu_\lambda(S))=\tfrac{K(K-1)}2\lambda^2+O(\lambda^3)$, so the subtracted term tends to $0$ as $\lambda\to0$ and the bound tends to $K-1$, which the $K-1$ checks attain. (The top-layer clause alone is vacuous at $t=1$, since its subtracted term is about $K\ln(K+1)$.)

### 4. Numbers

All of these were recomputed by hand.

| Quantity | Hand computation | Stated | Direction |
|---|---|---|---|
| $\rho$ | $0.42895\cdot0.46=0.197317$, plus $0.42895\cdot0.0001=0.000042895$, total $0.197359895$ (exact) | $0.197359895$ | exact |
| $1-\rho$ | $0.802640105$ | $0.80264010$ | rounded down, safe |
| $L=\log_2(1/(1-\rho))$ | $\ln0.8=-0.2231435513$; $x=0.00330013125$ and $\ln(1+x)=0.0032946978$, so $\ln(1-\rho)=-0.2198488535$ and $L=0.31717485074$ | $0.31717485$ | fine |
| $1/L$ | $3.1528350943$ | $3.1528351$ | rounded up, safe |
| $0.028(1-\rho)$ | $0.0224739229$ | $0.02247392$ | rounded down, safe |
| $0.028/L$ | $0.0882793826$ | $0.08827938$ | see below |
| $\varepsilon_{\max}$ | $0.00050741706/0.91172061736=0.000556549$ | $0.00055655$ | rounded up, safe |
| $(1-\rho)/2$ | $0.4013200525$ | $0.40132005$ | rounded down, safe |
| $1/(2L)$ | $1.5764175472$ | $1.5764176$ | rounded up, safe |
| $0.02298134/0.056$ | $0.41038107142857$ | $0.41038107$ | **rounded down, unsafe** |
| $1/0.056$ | $17.857142857$ | $17.857143$ | **rounded up, unsafe** |

Notes on the table:
- The coefficient $0.08827938$ is slightly smaller than $0.0882793826$. The stated cost lower bound still sits below the derived one for every $\varepsilon<1$, and for $\varepsilon\ge1$ the question has no answers at all.
- At $\varepsilon=0.00055655$ the derived lower bound is $0.02247392294-0.0882793826\varepsilon$, which already exceeds $0.02298134-\varepsilon$. The $b=0$ endpoint condition gives the same threshold.

Asymptotic passage. The proof uses only the top layer $w=t_K$, while [[S42262]] requires density in every layer up to $t_K$. A necessary condition for the top layer is a necessary condition for the question, so this is legitimate. Apply the clause with $\varepsilon K+o(K)$, $m\le aK+o(K)$, $c\le bK+o(K)$ and $t_K/K\to\rho$. For large $K$, $1\le t_K\le K/2$, and the denominator $\log_2(K/(K-t_K))$ tends to $L>0$. Dividing by $K$ and letting $K\to\infty$ along even $K$ gives $2a+b\ge1-\rho-\varepsilon/L$.

For [[S42086]], all of its gates count, so $2m+c\le2(m+c)\le2aK+o(K)$ and the case $b=0$ follows.

Combining with the required $0.056a+0.028b<0.02298134-\varepsilon$ forces $\varepsilon<0.0005565488$, which is below the stated $0.00055655$. Correct.

### 5. Sharpness example

If $|x|\ge2$ and $i$ is the second-to-last one, then $x_i=1$ and exactly one later coordinate is 1, so check $i$ fails. If $|x|\le1$, every product is 0. So the circuit accepts exactly $B(K,1)$, each gate is a check, and $2m+c=K-1$. This attains the $\lambda\to0$ form of the Statement (see section 3).

The side remark that check-only deterministic circuits cannot accept exactly $B(K,t)$ for $t\ge2$ was also checked; the case analysis is correct. It is not part of the Statement.

### Issues

- **Major (for the Statement as written; trivial to repair).** "$a<0.41038107-17.857143\,\varepsilon$" is rounded in the unsafe direction. The exact upper end implied by [[S42086]] is $0.02298134/0.056-\varepsilon/0.056$. Because any answer can be moved up into the excluded sliver, that clause is not implied by anything proved. Fix: a successor card with the exact expression, or with constants rounded up (e.g. $0.41038108-17.857142\,\varepsilon$). No other clause needs to change.
- **Minor.** The proof file's Sharpness says "with full density"; the precise statement is that $q_x=0$ and the $\lambda$-bound tends to $K-1$ as $\lambda\to0$. The Description's claim "stronger for every $(a,b)$" is loose, since it holds within the relevant range $\varepsilon<0.00056$ and not literally for all $\varepsilon$. Neither is in the Statement.

Everything else in the Statement, including the main inequality, the top-layer clause, and the [[S42262]] consequences and threshold, is Correct.

Verdict: Gap

# 03-referee-s42091

## Referee report: S42091 (rank bound for XOR-AND circuits accepting ball subsets, corrected)

Referee: independent fresh-context agent (round auto-S42262-rank-bound). Read: the card's Statement,
`attacks/auto-S42262-rank-bound/README.md#01-rank-bound`, and the Statements of [[S42086]], [[S42262]],
[[S42088]] (part (1)) and [[S42163]] (only $\rho=\alpha\theta$). No other referee file was read.

### Statement under review

Three claims. (i) For every $0<\lambda\le\frac12$: $2m+c\ge K-t-\log_2(1/\mu_\lambda(S))/\log_2(1/(1-\lambda))$.
(ii) Top layer: $|S\cap L_t|\ge2^{-\varepsilon K}\binom Kt$ gives $2m+c\ge K-t-(\varepsilon K+\log_2(K+1))/\log_2(K/(K-t))$.
(iii) Asymptotic constants: $2a+b\ge1-\rho-\varepsilon/\log_2(1/(1-\rho))\ge0.80264010-3.1528351\varepsilon$,
cost $\ge0.02247392-0.08827938\varepsilon$, hence $\varepsilon<0.00055655$; for [[S42086]]
$0.40132005-1.5764176\varepsilon\le a<(0.02298134-\varepsilon)/0.056$, again only for $\varepsilon<0.00055655$.

### Check 1: Lemma B (restriction argument)

Step 1 (gate by gate). Induction hypothesis: on $\Pi_{k-1}\ni(x_0,y_0)$ every actual gate value $z_j$, $j<k$,
equals an affine $\zeta_j$. Gate inputs may depend on any earlier outputs, checks included; substituting
$\zeta_j$ makes $a_k,b_k$ affine ($\alpha_k,\beta_k$) on $\Pi_{k-1}$, and their values at $(x_0,y_0)$ are the
actual ones because $(x_0,y_0)\in\Pi_{k-1}$. Non-check: fixing $\alpha_k$ to its value at $(x_0,y_0)$ makes
$z_k=\alpha_k(x_0,y_0)\beta_k$ affine; codim $\le1$ (0 if $\alpha_k$ is already constant). Check: the accepted
point satisfies the condition $z_k=0$, so $\alpha_k(x_0,y_0)\beta_k(x_0,y_0)=0$; imposing the vanishing literal
keeps $(x_0,y_0)$ and gives $z_k\equiv0$ on $\Pi_k$, so the check condition holds on all of $\Pi$.
(The checks need not be made affine for later gates, since their outputs feed no wire; making them $0$
is harmless.) Codim $\Pi\le m+c$. Verified.

Step 2 (conditions). Because a check output enters no wire and no other condition, every remaining
condition has $z$-part supported on $N$; conditions may mix $x$, guessed bits $y$, and outputs freely,
which the form $P_j(x,y)+\sum_{k\in N}\lambda_{jk}z_k+e_j$ allows. Row reduction with an invertible matrix
gives $p'-r$ conditions $Q_i(x,y)=0$ with no $z$-part and $r=\operatorname{rank}(\lambda_{jk})\le|N|=m$ others.
Each $Q_i$ is a fixed combination of conditions, so it vanishes at every accepted pair with its own gate
values; it involves no $z$, so $W=\{Q_i=0\}$ is a fixed affine set (independent of $(x_0,y_0)$) containing
every accepted pair, and $S\subseteq V=\operatorname{proj}_xW$. On $\Pi$ the actual gate values are the
$\zeta$'s, so on $\Pi'=\Pi\cap W\cap\{R_l=0\}$ the reduced system, hence the original system, holds with
actual values: every point of $\Pi'$ is accepted, so $\operatorname{proj}_x\Pi'\subseteq S$. $(x_0,y_0)\in\Pi'$. Verified.

Step 3 (dimension, cancellation of $g$). $\Pi\cap W\ni(x_0,y_0)$ is nonempty, so
$\dim(\Pi\cap W)\ge(K+g-q)-(m+c)$, and the $r$ affine equations $R_l=0$ cost at most $r$ more. The kernel of
$\operatorname{proj}_x$ on the direction space of $\Pi'$ lies in that of $W$, of dimension
$\dim W-\dim V=(K+g-q)-(K-q_x)=g-q+q_x$. Subtracting: $\dim\operatorname{proj}_x\Pi'\ge K-m-c-r-q_x\ge K-2m-c-q_x$.
$g$ and $q$ cancel exactly. Verified. Degenerate cases: if $S=\emptyset$ the bound (i) is vacuous
($\mu_\lambda(S)=0$); constant or repeated literals only lower the codimensions, which helps.

### Check 2: Lemma A

$\mu_\lambda(V)=2^{-q}\sum_u(-1)^{u\cdot h}(1-2\lambda)^{|u^TH|}\le2^{-q}\sum_u(1-2\lambda)^{|u^TH|}$ since
$1-2\lambda\ge0$. On an information set $I$ of $H$ (rank $q$), $u\mapsto(u^TH)_I$ is a bijection of $\mathbb F_2^q$,
and $|u^TH|\ge|(u^TH)_I|$ with base in $[0,1]$ gives termwise domination; the sum is $\le(2-2\lambda)^q$, so
$\mu_\lambda(V)\le(1-\lambda)^q$. At $\lambda=\frac12$ (convention $0^0=1$) it gives $2^{-q}$, exact. Sharp on
coordinate subspaces. Verified. Then $\mu_\lambda(S)\le\mu_\lambda(V)\le(1-\lambda)^{q_x}$ gives
$q_x\le\log_2(1/\mu_\lambda(S))/\log_2(1/(1-\lambda))$ for $0<\lambda\le\frac12$, and with $\dim\le t$ for an affine
subspace inside $B(K,t)$ ([[S42088]] (1), refereed) claim (i) follows.

### Check 3: top layer and asymptotic constants

Top layer. $\lambda=t/K\in(0,\frac12]$ since $1\le t\le K/2$. The mean of $\mathrm{Bin}(K,t/K)$ is the integer $t$, so
$t$ is a mode and $\mu_\lambda(L_t)\ge1/(K+1)$ ($K+1$ outcomes). Every point of $L_t$ has the same mass, so
$\mu_\lambda(S)\ge\mu_\lambda(S\cap L_t)\ge2^{-\varepsilon K}\mu_\lambda(L_t)\ge2^{-\varepsilon K}/(K+1)$, and
$\log_2(1/(1-t/K))=\log_2(K/(K-t))$. Claim (ii) verified.

Passage to [[S42262]]/[[S42086]]. The questions ask, for each large even $K$ and each $w\le t_K$, for some
(possibly $w$-dependent) accepted $S\subseteq B(K,t_K)$; a necessary condition may use only $w=t_K$, which the
corollary does. Apply (ii) with $t=t_K$ and $\varepsilon K$ replaced by $\varepsilon K+o(K)$:
$(2a+b)K+o(K)\ge2m+c\ge K-t_K-(\varepsilon K+o(K)+\log_2(K+1))/\log_2(K/(K-t_K))$. Since $t_K/K\to\alpha\theta=\rho$
([[S42163]]: $t_K=\lfloor\alpha\lfloor\theta K\rfloor\rfloor$) and $\log_2(1/(1-\rho))>0$, dividing by $K$ and letting
$K\to\infty$ gives $2a+b\ge1-\rho-\varepsilon/\log_2(1/(1-\rho))$. For [[S42086]], all $M\le aK+o(K)$ products may be
put in $N$ (or split), and $2m+c\le2M$, so $2a\ge$ the same right side. Verified; the layer-density
requirement in every $w\le t_K$ is stronger than what is used, so nothing is lost in the necessity direction.

### Check 4: numbers (by hand)

- $\rho=0.46010\cdot0.42895=0.1973598950$ exactly ($46010\cdot42895=1\,973\,598\,950$); $1-\rho=0.802640105$.
- $\ln(1-\rho)=\ln0.8+\ln(1+x)$, $x=0.00330013125$: $\ln0.8=-0.2231435513142$, $\ln(1+x)=0.0032946977677$,
  so $\ln(1-\rho)=-0.2198488535465$ and $L:=\log_2(1/(1-\rho))=0.3171748507566$ (card/proof: $0.31717485$).
- $1/L$: $3.1528351\cdot L=1.0000000023>1$, so $1/L=3.1528350927\ldots<3.1528351$. Rounded up: safe.
- $2a+b\ge0.802640105-3.1528350927\varepsilon\ge0.80264010-3.1528351\varepsilon$ for $\varepsilon\ge0$. Safe.
- Cost $=0.028(2a+b)\ge0.0224739229-0.0882793826\varepsilon$ (exact: $0.028\cdot0.802640105=0.02247392294$,
  $0.028/L=0.08827938260$). Card: $0.02247392-0.08827938\varepsilon$. The coefficient $0.08827938$ is rounded
  DOWN (unsafe in isolation), but the constant carries slack $2.94\cdot10^{-9}$, so the card's line is implied
  whenever $2.94\cdot10^{-9}\ge2.6\cdot10^{-9}\varepsilon$, i.e. $\varepsilon\le1.13$; for $\varepsilon>0.2546$ its right side is
  negative and the line is trivial. So the stated inequality is true for every $\varepsilon\ge0$. Minor (M1).
- Threshold. Exact: $\varepsilon(1-0.028/L)<0.02298134-0.028(1-\rho)$, i.e.
  $\varepsilon<0.00050741706/0.9117206174=0.00055654885\ldots<0.00055655$. So "forces $\varepsilon<0.00055655$" is
  true, rounded up (safe). The proof's "Numbers" line uses the rounded $0.02247392$ and gets
  $0.000556552$, which it then prints as $0.00055655$; the printed value is right but for a reason the
  line does not show. Minor (M2).
- [[S42086]]: $a\ge0.4013200525-1.5764175464\varepsilon\ge0.40132005-1.5764176\varepsilon$ (both safe); upper end
  $(0.02298134-\varepsilon)/0.056$ stated exactly; nonempty interval iff $0.056a$ meets the same cost
  condition, so the same exact threshold $0.0005565488\ldots<0.00055655$ applies. Verified.
- Not in the Statement: the title's and Description's window "0.022474 to 0.022981" rounds the lower end
  up (exact $0.0224739229$) and the upper end down ($0.02298134$). Labels only. Minor (M3).

### Check 5: sharpness example (not part of the Statement; checked anyway)

Checks $z_i=x_i(x_{i+1}+\dots+x_K)$, $i<K$, each entering only $z_i=0$: valid checks ($a_i,b_i$ affine in $x$).
If $|x|\ge2$ and $i$ is the second-to-last one, $x_i=1$ and the later parity is $1$: rejected. If $|x|\le1$,
every $x_i=1$ has only zeros after it: accepted. So exactly $B(K,1)$, $m=0$, $c=K-1=K-t$. All conditions are
checks, so $W=\mathbb F_2^{K+g}$, $q_x=0$, and the Lemma B form $2m+c\ge K-t-q_x$ is attained. For claim (i):
$\mu_\lambda(B(K,1))=(1-\lambda)^{K-1}(1+(K-1)\lambda)$, so the
subtracted term is $K-1-\ln(1+(K-1)\lambda)/(-\ln(1-\lambda))\to0$ as $\lambda\to0$; the bound tends to $K-1$, as the
proof says. The $t\ge2$ remark (every nonempty $\{\ell=1,\ell'=1\}$ meets $B(K,2)$) I checked case by case
($\alpha=\beta=1$: the point $0$; $\alpha=\beta=0$: $e_i$ or $e_i+e_j$; mixed: $e_i$, $i\in A\setminus B$, else $e_i+e_j$,
$j\in B\setminus A$, empty iff $A=B$ or $A=\emptyset$). Correct.

### Counterexample attempts

1. Guess-only circuits ($m=c=0$): $S$ is a projection of an affine set, so affine; $q_x=K-\dim S$ and the bound
   reads $\dim S\le t$, which is [[S42088]] (1). No violation.
2. A product feeding two conditions ($z=x_1x_2$; $z=0$ and $z+x_3=0$): not a check, so it is in $N$ and pays
   1 in Step 1 and 1 in $r$; the two conditions reduce to $Q=x_3$ and $R=z$. The count is consistent.
3. Checks whose inputs use non-check outputs and guessed bits, and non-checks whose inputs use check
   outputs: the latter is excluded by the definition (a check output enters no wire); the former is
   handled by substituting $\zeta_j$. A gate whose output enters nothing is a non-check costing at most 1.
4. Trying to beat $B(K,1)$ with fewer than about $K/2$ non-checks plus guessing: Lemma B through $x_0=0$
   gives an affine subspace of dimension $\ge K-2m-c-q_x$ inside $B(K,1)$, and $q_x=0$ is forced when
   $\mu_{\lambda}$ is large; I found no construction escaping this, and the proof has no hole that one
   could exploit (every accepted pair lies in $W$; every point of $\Pi'$ is accepted with actual values).
5. Making $W$ depend on $(x_0,y_0)$ to shrink $V$ below $S$: impossible, $W$ is defined from the fixed
   system before any restriction.

### Issues

- M1 (Minor). Cost coefficient $0.08827938$ is rounded down (exact $0.0882793826$); the stated cost bound
  stays true for all $\varepsilon\ge0$ thanks to the constant's slack ($0.02247392<0.0224739229$). Better to
  print $0.08827939$.
- M2 (Minor). Proof "Numbers" line computes $\varepsilon_{\max}$ from the rounded constant and obtains
  $0.00055655207$; the exact threshold is $0.00055654885$, so the printed $0.00055655$ is a valid
  (rounded-up) bound, but the line should show the exact computation.
- M3 (Minor). Title/Description window "0.022474 to 0.022981" rounds the wrong way at both ends
  (exact $[0.0224739229\ldots,0.02298134)$ at $\varepsilon=0$). Not in the Statement.
- M4 (Minor). Proof file, Corollary: "an earlier version rounded it down, see [[S42091]]" should cite
  [[S42090]] (the superseded card); S42091 is this card.
- No Major issue. Lemma A, Lemma B (all features of the model), the top-layer clause, the limit,
  and every number in the Statement were verified; every Statement number is on the safe side
  except the coefficient in M1, whose line is nonetheless true.

Verdict: Correct
