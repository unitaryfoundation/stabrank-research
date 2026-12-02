# Referee report on S42046 (no two-qubit letter joins the four top letters)

Verdict: Correct

Scope: the Statement of S42046, with "certified" as in the Statement of S42045; the proof is
Proposition 3 of `01-block-certificates.md` and `top_plus_one.py` (read, not run). Notation:
$\omega=e^{i\pi/4}$, $F=\cos^2(\pi/8)=(2+\sqrt2)/4$, $\xi=1/F=4-2\sqrt2=1+\kappa$, $\Xi=\xi^2$,
$\kappa=3-2\sqrt2$. Beyond checking the script, I re-derived the whole 54-letter census by hand
(finding 4), so the Statement does not depend on the unrun script.

## Findings

1. **Reduction (exact, checked).** For $u\in U$, $|\langle T^{\otimes2}|u\rangle|^2=F^2$, so $k(u,u)=\Xi$.
   $M=\sum_Pw_PE_P$ with $\sum w_P=\Xi$ has $M(x,x)=\Xi$. So $(k-M)(u,u)=0$, and a PSD Hermitian
   matrix with a zero diagonal entry has a zero row. In $U\cup\{e\}$ every pair $x\ne y$ contains a
   top letter, so $k(x,y)=M(x,y)$ off the diagonal. In particular $k$ must be real there, since $M$
   is real. Writing $M(x,y)=\Xi-\sum_Pw_P[x\not\sim_Py]$ gives $d:=\Xi-k=\sum_Pw_Pd_P$ off the
   diagonal. The one-class partition has $d_P=0$ and absorbs $\Xi-\sum_{P\ne\text{one}}w_P\ge0$,
   so the total weight on nontrivial partitions is $\le\Xi$. Conversely, given such weights,
   $k-M=\mathrm{diag}(0,\dots,0,k(e,e)-\Xi)$. This is PSD because $k(e,e)=1/|\langle T^{\otimes2}|e\rangle|^2\ge\Xi$:
   the largest stabilizer fidelity of $T^{\otimes2}$ is $F^2$, and every letter in the census of
   finding 4 has fidelity $\le F^2$. So the criterion is an iff.
   The triangle inequality is necessary: each $d_P$ is a semimetric (if $x\not\sim z$ then
   $x\not\sim y$ or $y\not\sim z$), and nonnegative combinations of semimetrics are semimetrics.
   With at least 3 points, a negative entry $d(x,z)<0$ also breaks a triangle inequality. Adding
   $d(x,y)\le d(x,z)+d(z,y)$ and $d(z,y)\le d(z,x)+d(x,y)$ gives $0\le2d(x,z)$. So the script's
   triangle test also catches negative $d$. Certification is hereditary (restrict the partitions;
   take a principal submatrix), but the three-element claim does not need this: the same
   reduction applies directly to $\{b,b',\beta\}$, because $b,b'$ are top letters.

2. **Bell case by hand (confirmed).** One qubit: $\langle T|{+}\rangle=(1+\bar\omega)/2$ and
   $\langle T|{+i}\rangle=(1+\omega)/2$. Also $\langle{+}|{+i}\rangle=\omega/\sqrt2$, and
   $\overline{\langle T|+\rangle}\langle T|{+i}\rangle=((1+\omega)/2)^2=\omega F$. So
   $k(+,+i)=2/(1+\sqrt2)=2\sqrt2-2=1-\kappa$, real, and $k(+i,+)=\overline{k(+,+i)}=1-\kappa$.
   Hence $k(b,b')=(1-\kappa)^2$ for $b=|{+i}\rangle|{+}\rangle$, $b'=|{+}\rangle|{+i}\rangle$.
   For $\beta=(|00\rangle+i|11\rangle)/\sqrt2$: $\langle T^{\otimes2}|\beta\rangle=\tfrac1{2\sqrt2}(1+\bar\omega^2i)=1/\sqrt2\ne0$.
   - $\langle b|\beta\rangle=\tfrac1{\sqrt2}(\tfrac12+i\cdot(-\tfrac i2))=1/\sqrt2$ and
     $\overline{\langle T^{\otimes2}|b\rangle}=\tfrac{(1+\bar\omega)(1+\omega)}4=F$, so $k(b,\beta)=\xi$.
   - The same holds for $b'$, since $\langle b'|11\rangle=-i/2$ as well.

   So $d(b,b')=(1+\kappa)^2-(1-\kappa)^2=4\kappa$ and $d(b,\beta)=d(b',\beta)=\xi^2-\xi=\kappa(1+\kappa)$.
   Since $4\kappa-2\kappa(1+\kappa)=2\kappa(1-\kappa)\approx0.284>0$, the triangle inequality fails.
   Second Bell state $\gamma=(|01\rangle+|10\rangle)/\sqrt2$: $\langle T^{\otimes2}|\gamma\rangle=\bar\omega/\sqrt2\ne0$.
   - With $a=|{+}{+}\rangle$: $\langle a|\gamma\rangle=1/\sqrt2$ and $\overline{\langle T^{\otimes2}|a\rangle}=\omega F$, so $k(a,\gamma)=\xi$.
   - With $c=|{+i}{+i}\rangle$: $\langle c|\gamma\rangle=-i/\sqrt2$ and $\overline{\langle T^{\otimes2}|c\rangle}=\bar\omega F$, so $k(c,\gamma)=\xi$.

   With $d(a,c)=4\kappa$, the same violation follows. The pair that fails is $(a,c)$, not $(b,b')$.
   The proof's "likewise" is true, but it should name this pair.

3. **Script (correct for the Statement; one defect in a side output).**
   - *Kernel convention.* `ov = S.conj() @ t` is $\langle a|T\rangle=\overline{\langle T|a\rangle}$, and
     `S.conj() @ S.T` has entries $\langle a|c\rangle$. So `K[i,j]` $=\langle a_i|a_j\rangle/(\overline{\langle T|a_i\rangle}\langle T|a_j\rangle)$,
     exactly the convention of S42045.
   - *Letters.* `stab_states(2)` closes $|00\rangle$ under H, S and CNOT, with a global-phase key,
     giving all 60 states. 58 have nonzero overlap with $T^{\otimes2}$; the 2 orthogonal ones are
     $(|00\rangle-i|11\rangle)/\sqrt2$ and $(|01\rangle-|10\rangle)/\sqrt2$. That leaves $58-4=54$
     letters outside $U$. `top` = fid $>1-10^{-9}$ selects exactly $U$.
   - *Tolerances.* Both tests are one-sided in the safe direction. Rounding can only hide a
     failure, never invent one: the $k$ values are algebraic with $|{\rm Im}|$ of order 1 when
     nonzero, and float noise is about $10^{-14}$. So the "complex" and "triangle" verdicts are sound.
   - *LP.* `linprog` minimises total weight on the nontrivial partitions under
     $\sum w_Pd_P=d$, $w\ge0$. That is the right LP, but a minimum above $\Xi$ is still printed as
     "ok" with negative slack, and the `oks` list then counts it as admissible.
   - *Scope of the defect.* It affects only the "admissible top subsets" side list, and so the
     sentence "the two Bell letters join exactly 11 subsets each" in `01-block-certificates.md`.
     That sentence is not in the Statement and was not verified here. Fix: test `res.fun <= Xi + 1e-9`.
   - *Spot checks.* $k(0,+)=2/(1+\omega)$ (phase $-\pi/8$) and $k(0,+i)=2/(1+\bar\omega)$ (phase
     $+\pi/8$). So $k(|00\rangle,|{+}{+}\rangle)=4/(1+\omega)^2$ has phase $-\pi/4$, about $1.17\,e^{-i\pi/4}$:
     clearly "complex". Likewise $k(|0\rangle|{+}\rangle,|{+}{+}\rangle)=\xi\cdot2/(1+\omega)$ is non-real.

4. **Independent hand census of all 54 letters (confirms the Statement).** One-qubit values used:
   $\overline{\langle T|+\rangle}=(1+\omega)/2$ (phase $\pi/8$) and $\overline{\langle T|{+i}\rangle}=(1+\bar\omega)/2$ (phase $-\pi/8$).
   - *Products with a factor in $\{0,1\}$ (20 letters): non-real $k$.* Say $e_1\in\{0,1\}$. The ratio
     $k_1(+,e_1)/k_1(+i,e_1)$ has phase $-\pi/4$ for $e_1=0$ and $+\pi/4$ for $e_1=1$. Choose $x_2$
     with $\langle x_2|e_2\rangle\ne0$. Then $k((+,x_2),e)$ and $k((+i,x_2),e)$ are nonzero with a
     non-real ratio, so at least one of them is non-real.
   - *Products in $\{\pm,\pm i\}^{2}\setminus U$ (12 letters): negative $d$, hence a triangle failure.*
     The one-qubit $k$ values here are real: $\xi,1-\kappa$, $k(+,-)=k(+i,-i)=0$, $k(+i,-)=k(+,-i)=2$.
     If $e_1=-$: $k((+i,e_2),e)=2\xi>\Xi$ when $e_2\in\{+,+i\}$, and some $x_2$ gives $k=4>\Xi$ when
     $e_2\in\{-,-i\}$. The case $e_1=-i$ is the same with $+$ and $+i$ swapped.
   - *Bell-type (6 letters): all $k$ real, triangle failure.* $\beta$ and $\gamma$ fail as in finding 2.
     $(|00\rangle\pm|11\rangle)/\sqrt2$ and $(|01\rangle\pm i|10\rangle)/\sqrt2$ each have a top letter
     with $k=\sqrt2\,\xi>\Xi$, which makes $d$ negative.
   - *Full-support entangled (16 letters): non-real $k$.* Write
     $e=\tfrac12\sum_x\beta^{x_1}\alpha^{x_2}(-1)^{x_1x_2}|x\rangle$ with $\alpha,\beta\in\{\pm1,\pm i\}$,
     and $u=x_1\otimes x_2$, $x_j=(|0\rangle+p_j|1\rangle)/\sqrt2$.
     - Then $k(u,e)=g(\bar p_1\beta,\bar p_2\alpha)/(c(p_1)c(p_2)\,g_T)$, where
       $g(a,b)=2-(1-a)(1-b)$ and $c(1),c(i)$ have phases $\pm\pi/8$.
     - $g$ takes the values $2,\ 2\pm2i,\ \pm2i,\ -2,\ 0$, so its phase mod $\pi$ lies in $\{0,\pm\pi/4,\pi/2\}$.
     - Realness of all four $k(u,e)$ forces the phases of $g$ at $(\beta,\alpha)$, $(-i\beta,\alpha)$,
       $(\beta,-i\alpha)$, $(-i\beta,-i\alpha)$ to be $\phi+\pi/4,\ \phi,\ \phi,\ \phi-\pi/4$ mod $\pi$, skipping zeros.
     - Checking all 16 $(\alpha,\beta)$, the cases with $\alpha=1$ or $\beta=1$ and the 9 remaining
       ones, each is inconsistent. So some $k$ is non-real.

   Total: $20+16=36$ "complex" and $12+6=18$ "triangle", 54 in all. This matches the script's
   recorded output, which reports only these two failure modes and "triangle" for both Bell letters.

5. **Standard for kind "computation".** The Statement is supported. The reduction is exact, the
   Bell sub-claim is exact arithmetic, and the full census is reproduced above by hand with exact
   values. So it holds independently of floating point. Requested editorial fixes, which do not
   affect the verdict:
   - name the failing pair $(|{+}{+}\rangle,|{+i}{+i}\rangle)$ for $(|01\rangle+|10\rangle)/\sqrt2$;
   - make the LP in `top_plus_one.py` reject a total weight $>\Xi$;
   - treat the "11 subsets" remark as unverified until that fix is made.
