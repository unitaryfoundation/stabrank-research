# Referee report S42165, unit U7a (protocol model and adaptive probing)

## Source and unit

OpenAI, "Euclidean geometry in the asymptotic spectrum of tensors" (November 24, 2026),
github.com/openai/math at commit 3344da59991ed94f9ba711217b29c1d760badfa6, files
`build/protocol.tex` (from its start through the subsection "Adaptive probing with several
catalysts per column") and `build/probing-appendix.tex` (proof of Proposition
`prop:adaptive-probing`, label `app:probing-proof`). Read verbatim from the raw LaTeX in the
browser pane. Statement of Lemma `lem:spectral-comparison` read in `build/prices.tex` (assumed).
Ledger card served: S42165 (preprint Theorem 1.2 `thm:flats`).

Out of scope (not refereed): the proof of Theorem `thm:protocol` from the proposition (layout,
Lemma `lem:protocol-local`, signed motion, probe purchase), and everything in prices.tex.

## Statements checked

1. Definition `def:protocol`: sites $O(n)$ with layers $0,\pm Me_j$; $N_c=O(nw)$ catalyst bits;
   control = advised RAM with $O(h)$-bit words and $O(n\,\mathrm{polylog}\,h)$ steps, selector
   $O(nh\,\mathrm{polylog}\,h)$ bits; slots of capacity $O(w)$, one link per slot per term,
   scale $t\in\{0,T_0\}$, $\lambda=1$ at positive scale; local tensors of trivalent size
   $O(w\,\mathrm{polylog}\,h)$ configured by $O(h\,\mathrm{polylog}\,h)$ inputs; and the budget
   $\sum_{\rm links}(\lambda y+t^p)\le 10n+2MN_c/w$ (`eq:protocol-budget`).
2. Theorem `thm:protocol` (statement only): for $F$ with largest spectral flat dimension $k$,
   every $A>1$, rational $p>1$, large $W$ with $pW\in\mathbb Z$, a protocol exists.
3. Proposition `prop:adaptive-probing`: with the column/commodity model of the subsection, a
   score $f$ on the box $[0,a]$ ($f(0)=0$, uniformly strongly convex for the normalized inner
   product $\langle u,v\rangle=n^{-1}\sum_i u_iv_i$, Lipschitz gradient, bounded gradient
   coordinates, $\nabla_if(x)=0$ when $x_i=0$), the potential
   $F_s(z)=\max_{0\le x\le a}\{\langle z,x\rangle-sf(x)\}$ with maximizer $x_s(z)$, a weight $j$
   with $\int_0^1j\le1$, excess $f(x)-j(s)$ (maxed with $n^{-1}\sum_{\rm payload}x_i-1$ at
   $s=1$), and the activation hypothesis `eq:protocol-activation`
   $\liminf_h\bigl(\tfrac s2\mathcal D_f(x',x)-P\bigr)>0$, the layout admits the protocol, with
   $O(w)$ catalyst wires per pair of opposite ends, $N_c=O(nw)$, fixed locations.

## Step-by-step check

### S0. Normalizations and the accounting quantity $S$
Installing $b=yw$ bits on a link costs $b\lambda_e/(nw)=\lambda_ey/n$, and capacity fees are
$n^{-1}\sum t_e^p$; so the normalized budget is exactly `eq:protocol-budget` divided by $n$.
$S$ = fees and linear costs so far minus $2M/(nw)$ per consumed external catalyst bit. Unused
catalyst bits are routed over the two scale-zero center links of length $M$, cost exactly
$2M/(nw)$ each, so final cost $=S+2MN_c/(nw)$ (an equality). Correct.

### S1. Marginal cost of a demand (box optimality, strong convexity, stock cap)
Gradients are taken for the normalized inner product, i.e. $\nabla_if=n\,\partial f/\partial x_i$.
Box optimality at $x=x_s(z)$: $z_i-s\nabla_if(x)$ is $=0$ in the interior, $\ge0$ at $x_i=a_i$,
$\le0$ at $x_i=0$; at $x_i=0$ the hypothesis $\nabla_if=0$ and $z_i\ge0$ give $z_i\ge s\nabla_if$.
So $z_i\ge s\nabla_if(x)$ always. Second inequality: let $y$ be $x$ with $x_i$ set to $0$;
strong monotonicity $\langle\nabla f(x)-\nabla f(y),x-y\rangle\ge\mu\|x-y\|^2$ reads
$n^{-1}(\nabla_if(x)-0)x_i\ge\mu n^{-1}x_i^2$ (using $\nabla_if(y)=0$), so $\nabla_if(x)\ge\mu x_i$.
Checked. Hence $x_i>0\Rightarrow z_i>0$.
Stock cap: if $B>\sup|\nabla_if|$ and $s\le1$, then $x_i<a_i$ would force $z_i\le s\nabla_if<B$;
so $z_i\ge B\Rightarrow x_i=a_i$. On $\{z_i\ge B\}$ the partial derivative of $F_s$ in raw
coordinates is $a_i/n$, so routing one unit ($w$ bits) on a route of length $\le a_i$ costs
$\le a_i/n$ and lowers $F_s$ by exactly $a_i/n$: $S+F_s$ is non-increasing. Checked.
Lipschitz estimate: adding the variational inequalities at $(s,z)$ and $(s',z')$ gives
$s\mu\|x'-x\|^2\le(\|z-z'\|+|s-s'|\,\|\nabla f(x')\|)\|x'-x\|$, and $\|\nabla f\|$ is bounded in
normalized norm because coordinates are bounded and there are $O(n)$ of them. This gives the
displayed bound (even with $\max(s,s')$). Danskin gives $\nabla_zF_s=x_s$,
$\partial_sF_s=-f(x_s)$; with the Lipschitz bound and $f$ Lipschitz the remainder is
uniformly quadratic on $s$ in a compact subinterval of $(0,1]$ and bounded $z$. Checked.
Also $F_s\ge0$ (take $x=0$) and $f\ge0$ ($\nabla f(0)=0$, convexity); both used later.

### S2. A failed test gives a cheaper exact identity
(a) $L>0$: the zero metric satisfies all inequalities, so it fails only through an equality,
i.e. a positive-priced commodity or a catalyst pair (price $2M$) in the ball. Checked.
(b) Strict inequality $\sum_{\rm dem}d_e<L\max_{\rm av}d_e/l_e$. Every demanded item is also
available (positive-priced commodity at $x_i$, catalyst at $2M$), which is what makes
"each demand must attain its own bound" correct: in the limit $d_e\le$ price$_e$ on all
available $e$ and $\sum_{\rm dem}d_e\ge L=\sum_{\rm dem}$price$_e$ forces equality termwise;
zero-priced commodities get $d=0$, core links and tested probes obey their caps, so the limit
passes the test, contradiction. The limit cannot be collapsed (sum $\ge L>0$). Scales are
bounded by a spanning tree of the (connected) core ball, compactness of the spectrum applies.
For a spectral point on a ball $J$ with $|J|\ge2$, $d\not\equiv0$ (else $\delta(J)\le$ tree sum
$=0$, contradicting $F(\Delta_J(2))=2$), so the right side is positive. Checked.
(c) $L_-$: the ratio $\rho(F)=\sum_{\rm dem}d_e/\max_{\rm av}(d_e/l_e)$ is continuous on the
compact spectrum on $J$, so $\rho_{\max}<L$. I filled in the margin: pick
$\rho_{\max}<L_-<L$ (this is how "holds with some $L_-$" in the strict form is to be read), and
let $e^*$ attain $m=\max d_e/l_e$. Then
$\log_2F(Y)\ge d_{e^*}\lfloor b_0L_-/l_{e^*}\rfloor\ge b_0L_-m-ml_{e^*}>b_0\rho_{\max}m\ge\log_2F(X)$
once $b_0>\max_el_e/(L_--\rho_{\max})$. Homogeneous in $d$, so valid at every spectral point.
(d) Lemma `lem:spectral-comparison` with $X$ = demand product, $Y$ = supply direct sum gives
$K=C(b_0)$ with $KY^r\ge X^r$ for all $r$. A restriction from a direct sum
$\bigoplus_\ell Z_\ell$ equals $\sum_\ell(\bigotimes_jA_j\iota_\ell)(Z_\ell)$, an ordinary sum of
restrictions of the blocks; the blocks of $KY^r$ are $K m^r$ products of $r$ supply wires.
Each such product costs at assigned prices $\sum$ width$\times$price
$\le r\,b_0L_-\,\mathrm{price}_e/l_e<bL_-$ (since $l_e>$ price$_e$), while the replaced demand is
worth $bL$. Specification rate $(\log_2C(b_0)+r\log_2m)/(b_0r)$: $b_0$ first, then $r$. Checked.
The identity is exact (multilinearity of contraction), independent of the prices; prices enter
only the accounting. Zero-priced commodities can be supplied with large width
$\lfloor b_0L_-/l_e\rfloor$, $l_e\ge\varepsilon$ fixed, so inventory changes stay $O(\alpha)$
per commodity with menu-dependent constants (see S3).
(e) Histogram trick. Alphabet size $A=C(b_0)m^r$ fixed, so a histogram of $J$ choices is
$A\log_2(J+1)=O(\log w)$ bits. Inside the term, a root tensor $\sum_{\omega\in{\rm hist}}e_\omega$
broadcast by equality links on a core spanning tree, and word-controlled local maps, realize
$\sum_{\omega\in\rm hist}(\text{term}_\omega)$ as one network; summing over histograms recovers
the full expansion with coefficients unchanged. The histogram fixes the per-option widths, so
the installed links depend only on the outer selector. Transmission cost
$J\lceil\log_2A\rceil\cdot(\text{tree length})/(nw)$ versus saving $Jb(L-L_-)/(nw)$: fine after
$b_0,r$ are fixed (tree length is fixed by the format). Deterministic sub-circuits as 0/1 gate
tensors with unique valid history contribute exactly the function graph. Checked.

### S3. Simultaneous rounds
Mean discrepancy $\ge\tau$ with discrepancies bounded by $\max(\max a_i,2M)$ and $O(n)$ roots
gives $\Omega(n)$ roots failing by a fixed amount; bounded overlap gives $\Omega(n)$ disjoint
balls (disjoint balls share no commodity or catalyst pair, as both endpoints must be inside).
Compactness of $\{$discrepancy $\ge\tau'\}$ in each finite format, plus persistence of a fixed
identity's strict saving on a neighborhood (finitely many terms, continuous costs), gives a finite
menu with uniform margins and uniform lower bounds on demanded prices. Normalized error
$\epsilon_h\to0$ makes at most $n\epsilon_h^2/\tau^2=o(n)$ coordinates off by $>\tau$. Checked.
Stock: on accurate balls demanded prices are $\ge c>0$, so $z_i\ge s\mu c\ge(s_0/2)\mu c$, and
$Jb\le\alpha w$ bits $=\alpha$ units suffices for $\alpha\le s_0\mu c/2$. First-order change per
good ball $\le-\alpha(L-L_-)/(2n)+o(1/n)$; $\Omega(n)$ good balls give $-c\alpha$; inaccurate
balls cost $O(\alpha)/n$ each, total $o(1)$. Inventory change has normalized norm $O(\alpha)$
(bounded incidence), quadratic remainder $\le\|\Delta z\|^2/(2\mu s)=O(\alpha^2)$. Order of
choices (menu, then $b_0,r$, then $\alpha$) is consistent. Checked.

### S4. Paying for probes when the core test passes
(a) Uniform constants $(\zeta,\tau)$ from `eq:protocol-activation` by contradiction with
$\zeta_k,\tau_k\to0$: this produces counterexamples only along a subsequence of $h$ (and with
arbitrary $w$, permutation). The hypothesis must therefore be read for sequences along
subsequences, as the text does for the convergence hypotheses ("along every subsequence of
$h$"). See Issue 1 (minor). Transfer from grid array $\tilde x$ to actual $x$:
$|\mathcal D_f(x',x)-\mathcal D_f(x',\tilde x)|=O(\|x-\tilde x\|)=o(1)$ by bounded coordinates,
Lipschitz $f$ and $\nabla f$; excess and mean discrepancy are uniformly continuous. Checked.
(b) Split: $F_{s/2}(z/2)=F_s(z)/2$ with the same maximizer, and along $z_\sigma=\sigma z/s$ the
maximizer stays $x$ and the potential grows by
$\int_{s/2}^s(\langle z/s,x\rangle-f(x))d\sigma=F_s(z)/2$. Checked.
(c) Rate bound. With replacements, the feed rate at state $(\sigma,z_\sigma)$ with maximizer $x'$
is $\langle z/s,x'\rangle-f(x')$. Identity:
$F_s(z)/s-(\langle z/s,x'\rangle-f(x'))=\mathcal D_f(x',x)-\langle z/s-\nabla f(x),x'-x\rangle$,
and the variational inequality at $x$ makes the last inner product $\le0$. So the rate is
$\le F_s(z)/s-\mathcal D_f(x',x)\le F_s(z)/s-2(P+\zeta)/s$ when $x'$ has small discrepancy with
the probes (ensured by replacement rounds before each increment, S3 applying to the probe test).
Integrated over length $s/2$: $\le F_s(z)/2-P-\zeta$. Net:
$S_{\rm new}+F_s(z_{\rm new})\le S+P+F_s(z)/2+F_s(z)/2-P-\zeta=S+F_s(z)-\zeta$. Checked.
Mesh error $O(\Delta\sigma)$ (quadratic per step times $s/(2\Delta\sigma)$ steps), rounding of
the split/increments to bits $O(1/w)=o(1)$. Saving $\ge\zeta/2$. Checked.
(d) Uniform round bound: the stopping rule (stop testing once accumulated replacement savings
exceed the crude bound on $P$ + feed increases + required saving) bounds the number of rounds
without any lower bound on $S$, and still yields the net saving, using $F\ge0$ at the split.
This also bounds consumed catalyst bits per pair by (rounds)$\cdot\alpha w=O(w)$, so the
reserve fixed in advance is not circular. Checked.

### S5. Finishing the payloads (the constant 10)
Start: $S=P_{\rm core}\le1$, $F_1(0)=0$. Loop "before each increment": if excess $>1/2$ then
either the core mean discrepancy exceeds the replacement tolerance (S3) or it is below the
purchase tolerance (S4), each lowering $S+F$ by a fixed amount; the two tolerances must be chosen
to overlap (replacement tolerance $\le$ purchase tolerance), implicit in the text (Issue 3).
Injection at $s=1$: rate $n^{-1}\sum_{\rm payload}x_i\le3/2$ when excess $\le1/2$; total
$\le3/2+o(1)\le2$. Time decrease $1\to s_0$: rate $f(x_s(z))\le j(s)+1/2$; total
$\le\int_0^1j+1/2\le3/2+$mesh $\le2$. Final routing: $\langle z,a\rangle\le F_{s_0}(z)+s_0f(a)$,
$s_0f(a)<1$. So final $S\le1+2+2+1=6<10$; purchases and replacement rounds only decrease
$S+F$; cap routing is neutral. If the outer stopping rule fires, the final $S+F$ is at most
$1+(\text{crude bound on all increases})-(\text{accumulated decreases})<1$, so again below $10$. Total normalized cost
$\le10+2MN_c/(nw)$, i.e. `eq:protocol-budget` after multiplying by $n$. Checked (with slack).

### S6. Bookkeeping against Definition `def:protocol`
- Item 1: catalyst reserve $O(w)$ per pair (consumption $\le$ rounds$\cdot\alpha w$, rounds
  uniformly bounded), so $N_c=O(nw)$, $O(w)$ external bits per site, fixed independently of
  tags and selector. Exactness: each replacement is an exact identity on ordered bit positions,
  final routing and catalyst return are equality-link paths; expansion gives exactly payload
  matching times catalyst identities as an ordinary sum. Checked.
- Item 2: selector = per round, per selected ball, an $O(\log w)=O(\log h)$-bit histogram
  (unique encoding, unused fields zero, invalid ones rejected), uniformly boundedly many rounds:
  $O(n\log h)$ bits. Activations, ball packings, menus and stock checks are deterministic in the
  control. Word operations $O(n\,\mathrm{polylog}\,h)$ per round given the hypothesized layout,
  value and activation routines. Uniform bounds on rounds allow a transcript-independent step
  schedule (pad to the bound). Accepted as routine.
- Item 3: one installed link per available edge per term (aggregation), one capacity fee;
  widths $O(w)$ since each round adds $O(\alpha w)$ per link (bounded incidence, bounded routes),
  cap routing adds $O(Bw)$, rounds bounded; separate slots per purchase, boundedly many
  purchases. Local tensors: bounded number of pieces per site, sorting/prefix-sum networks of
  $O(w\log^2w)=O(w\,\mathrm{polylog}\,h)$ gates since $w\le h^A$, configured by
  $\mathrm{polylog}(h)$ bits per piece plus $O(h)$ for site identifiers. Sketched in the text,
  fillable by an expert. Accepted.
- Item 4: S5. Checked.

## Inputs used
- Lemma `lem:spectral-comparison` (prices.tex; assumed per brief): $F(X)<F(Y)$ at every
  spectral point on $J$ implies $KY^m\ge X^m$ for all $m$. This is Strassen's theorem
  (Strassen 1988), classical.
- Compactness of the spectrum on a finite party set and the scale bound `eq:span-price`
  (prices.tex; assumed).
- Standard convex analysis: variational inequality on a box, strong monotonicity of the
  gradient of a strongly convex function, Danskin's envelope theorem.
- Not used in this unit: `eq:protocol-score`, `eq:protocol-activation` beyond their statement
  as hypotheses.

## Issues

1. (minor/expository) Uniform constants in "Paying for probes". The contradiction argument
   against `eq:protocol-activation` produces a counterexample sequence only along a
   subsequence of $h$, with $w$ and the permutation chosen adversarially. The proposition's
   hypothesis is phrased for "sequences with $h\to\infty$". It must be read as applying along
   every subsequence and uniformly in $w$ and the permutation (as the text states for the
   control's convergence hypotheses). With that reading the step is correct. Whether the
   verification of `eq:protocol-activation` in the theorem (protocol.tex, "Purchasing the
   probes") is subsequence-robust belongs to the other unit; it is phrased through "eventually"
   and liminf statements, which are.
2. (minor/expository) "By compactness the displayed inequality holds with some $L_-<L$" and
   "by the uniform margin": the supply must beat the demand strictly despite the floors. I
   filled this in by taking $L_-$ strictly above $\max\rho$ and $b_0$ large (S2(c)).
3. (minor/expository) The replacement-round tolerance and the purchase tolerance must be chosen
   so that every state with excess $>1/2$ falls under one of the two cases (replacement
   tolerance at most the purchase tolerance, with fixed-precision slack). The text says only
   "the overlap of these excess thresholds", which covers the excess side, not the
   discrepancy side. Routine.
4. (minor/expository) "normalized spectral wire metric" is not defined; read as
   $d_F=\log_2F(E(2))$ for spectral points $F$ on the ball's sites (any scaling, since the
   inequality is homogeneous).
5. (minor/expository) The budget argument actually gives final normalized $S\le6+o(1)$; the
   constant $10$ has slack.
6. (minor/expository) The gate-level and RAM-level bookkeeping (local trivalent tensors,
   transcript-independent step circuits) is sketched, not written out; the uniform bound on the
   number of rounds, purchases and pieces per site makes it routine.

No Gap and no error found. The potential argument (marginal costs, strong convexity, stock cap,
failed-test identity through Strassen's strict comparison with $C(b_0)$ copies and the histogram
selector, simultaneous rounds with $O(\alpha^2)$ remainder, the half-reserve feed with rate bound
$F_s(z)/s-\mathcal D_f(x',x)$, the finishing schedule and the final routing bound
$\langle z,a\rangle\le F_{s_0}(z)+s_0f(a)$) checks line by line.

## Verdict

Verdict U7a: Correct
