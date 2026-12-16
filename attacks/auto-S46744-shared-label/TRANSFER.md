# Moving a qubit across a cut

For five input qubits and output dimensions 2 and 16, **the 32 mixed ranks of any isomorphism sum to at least 243**. The ordinary placement of wires attains 243. We also give a stronger rank inequality valid for every number of inputs and arbitrary output dimensions.

The application is to changes of basis in [MIXED.md](MIXED.md). With five qubit factors, if the first map keeps all $m$ columns in product form, at most $32m/243$ independent full pieces with output dimensions 2 and 16 can occur. Each piece may use its own complex isomorphism. This extends [the four-input result](FIBERS.md) to this split of five inputs. The [split into 4 and 8](FIVE-INPUTS.md) completes the five-input case. The unrestricted lower exponent is unchanged.

## 1. What a partial evaluation preserves

Use the notation of [FIBERS.md](FIBERS.md). For an isomorphism
~~~math
 U:\bigotimes_{i=1}^n A_i\longrightarrow B\otimes C,\qquad
 \dim A_i=2,\quad bc=2^n,\quad b=\dim B,\quad c=\dim C ,
~~~
write $W_S$ for the support of its tensor on $B$ and the dual inputs from $S$. Thus $W_S$ is the space of all contractions on the other side of that cut and $r_S=\dim W_S$. For disjoint $S,J$, contracting $W_{S\cup J}$ on the inputs of $J$ spans $W_S$.

Take a site $i$ outside $R=S\cup J$ and put $d=2^{|J|}$. Write $Si$ for $S$ with $i$ added, and similarly for $Ri$. Let $a_S$ be the generic rank of evaluation at $i$ from $W_{Si}$ to $W_S$. We may choose the same evaluation for all sets, since each maximum holds on a dense open set.

**Lemma.** For all such sets,
~~~math
   r_{Ri}-a_R\le d(r_{Si}-a_S),\qquad
   r_R-a_R\ge\left\lceil\frac{r_S-a_S}{d}\right\rceil .              \tag{1}
~~~
For the first inequality use the inclusion of $W_{Ri}$ in $`W_{Si}\otimes A_J^*`$. The kernel of evaluation on the larger space has dimension $d(r_{Si}-a_S)$.

For the second, let $H\subset W_S$ be the image of the selected evaluation. Project $W_R$ to $`(W_S/H)\otimes A_J^*`$. The image of evaluation from $W_{Ri}$ vanishes under this projection. But contractions of the projected space on $J$ must still span $W_S/H$. Each projected vector supplies at most $d$ independent contractions. This proves the second inequality.

Subtracting gives the useful bound
~~~math
 r_R\ge r_{Ri}-d(r_{Si}-a_S)+
                     \left\lceil\frac{r_S-a_S}{d}\right\rceil .        \tag{2}
~~~
The final term is important even when it contributes only one. We also use $3a_S\ge r_S+r_{Si}$ from [the evaluation lemma](FIBERS.md#12-evaluation-at-one-input).

## 2. Reductions for five inputs

Take $b=2$, $c=16$ and $n=5$. A full cut of rank 32 settles the bound by [Section 1 of FIBERS.md](FIBERS.md#1-rank-facts-valid-at-all-lengths). Assume there is none. Each singleton then has rank 4, since a smaller value forces its complementary rank to be 32 by the two-by-two transpose argument there.

For any nonempty proper $S$ put $D_S=2^{|S|}$. We can assume
~~~math
                              r_S>D_S/2 .                            \tag{3}
~~~
Indeed, write the tensor at this cut as a sum of $r_S$ simple tensors. The map factors through a map from $A_S$ to $B\otimes\mathbb C^{r_S}$ followed by one from $\mathbb C^{r_S}\otimes A_{\bar S}$ to $C$, with identity wires on the untouched spaces. The first map is injective. Equality in the dimension count makes both maps isomorphisms. Undo the second by a change of basis at $C$. We obtain the first isomorphism times the ordinary wires from the remaining inputs to $C$. Those wires multiply the sum of ranks by $3^{5-|S|}$. The result through four inputs applies to the first isomorphism.

Thus the ranks at pairs, triples and four-site sets start at 3, 5 and 9. When a pair and its complementary triple both have less than their maximum possible ranks 8 and 16, their respective ranks are at least 6 and 12 by [the disjoint relations lemma](FIBERS.md#11-disjoint-relations).

## 3. The one tight evaluation

Fix a pair $S$, another site $i$, the triple $T=Si$ and the other two sites $J$. Put $R=\bar i$. Write
~~~math
          q=r_S,\quad w=r_{\bar S},\quad z=r_T,\quad v=r_R,\quad a=a_S .
~~~
In (2) we have $r_{Ri}=16$ and $d=4$. In particular
~~~math
          v\ge 16-4(z-a)+\left\lceil\frac{q-a}{4}\right\rceil .        \tag{4}
~~~
For $q=8,z=7,a=5$, (4) gives only $v\ge9$. We prove that in this case **either $v\ge11$ or $w\ge15$**.

Take independent generic evaluations $F,G:W_T\to W_S$. Each image has dimension 5, and together they span dimension 8. Call their two-dimensional intersection $H$. As in the proof of the evaluation lemma, $G(\ker F)$ is contained in $H$ by the first-order minors of $F+tG$. Since the joint kernel is zero, $G(\ker F)=H$ and likewise $F(\ker G)=H$. In the two coordinates of site $i$, this means
~~~math
                         H\otimes A_i^*\subseteq W_T .
~~~
Modulo $H$ on the output, each of $F,G$ maps the three-dimensional quotient of $W_T$ by this subspace isomorphically onto its own three-dimensional image. These two images are disjoint.

Now $L=W_{[5]}$ has dimension 16. It lies in $`W_T\otimes A_J^*`$. Let $\ell$ be its dimension after the same quotient on $W_T$. It is positive because contracting $L$ on $J$ spans $W_T$. After evaluation at $i$ the two images in the quotient supply $2\ell$ dimensions in $W_R$ by disjointness. Its part in $`H\otimes A_J^*`$ has dimension at least $\lceil(16-\ell)/2\rceil$, from the kernel of the quotient on $L$. Therefore
~~~math
                        v\ge 2\ell+\lceil(16-\ell)/2\rceil .
~~~
If $v\le10$ then $\ell=1$. In particular $L$ contains a space $L_0$ of dimension 15 in $`H\otimes A_{\bar S}^*`$.

Contraction from $`B^*\otimes L`$ to all dual inputs is an isomorphism, since it is the transpose of $U$ after the identification of $`C^*`$ with $L$. Hence contractions of $`B^*\otimes L_0`$ span 30 dimensions. They lie in the image of $`B^*\otimes H`$ on $S$, tensored with the eight-dimensional $`A_{\bar S}^*`$. The first image must have dimension at least $\lceil30/8\rceil=4$. Thus the map from $`B^*\otimes H`$ to $`A_S^*`$ is an isomorphism. By duality, evaluation at a suitable vector of $A_S$ induces an isomorphism $H\to B$. It is injective on $L_0$ with the other sites left alone. Its image lies in $W_{\bar S}$, giving $w\ge15$ as claimed.

## 4. Counting the pairs and triples

Give each pair $S$ the surplus $`P_S=(r_S+r_{\bar S}-16)_+`$ and the deficit $`N_S=(16-r_S-r_{\bar S})_+`$. For every incidence $S\subset T=Si$ of a pair and a triple we claim
~~~math
                        2N_{\bar T}\le 2P_S+(v-9).                   \tag{5}
~~~
Here $v=r_{\bar i}$. We need only check a positive deficit. The disjoint relations bound implies $r_{\bar T}=8$ and $z$ is 5, 6 or 7. Thus $N_{\bar T}=8-z$.

* If $q<8$, then $P_S\ge2$. Indeed $w=16$ gives $P_S=q\ge3$, while $w<16$ forces $q\ge6$ and $w\ge12$. The only case still needing a contribution is $q=6,z=5$. Then $a\ge4$ and (4) gives $v\ge13$.
* If $q=8$, then $a\ge\lceil(8+z)/3\rceil$. For $z=5,6$ this gives $v\ge17,13$ respectively by (4). For $z=7$ and $a\ge6$ it gives $v\ge13$. In the remaining case Section 3 gives $v\ge11$ or $P_S\ge7$. This proves (5).

Sum (5) over the 30 incidences. Each pair appears three times on each side, and each site is added six times. Thus the total deficit is at most the total surplus plus the excess of the five four-site ranks over 9. Adding the two ends and the singletons gives
~~~math
                     \sum_S r_S\ge 2+16+5(4+9)+10\cdot16=243 .
~~~

This is an inequality on all complex isomorphisms. For the application use [the mixed flattening test](MIXED.md#1-mixed-flattenings). Each product column contributes at most 32 to the sum, and the ranks of independent blocks add. The result also holds with the outputs interchanged, and multiplies over disjoint factors. In particular any mixture of full pieces built from groups of at most four inputs and groups of five with this split satisfies the $m(2/3)^n$ bound, even when the groupings differ.

## Checks

The verifier checks all 15,488 integer tuples in the incidence argument, including 254 with the tight pencil. It also checks both inequalities in (1) on 17,784 extensions of cuts of 96 small integer maps. These examples include the other five-input split as a check of (1) only. Generic ranks are computed by evaluating pencils at more points than the maximum possible degree of a minor, stopping earlier only at full rank.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S46744-shared-label/verify_transfer.py
~~~
