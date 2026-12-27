# Can a mixed pulling window disappear and return?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST). Equal proposers. Supporting analysis for review, 27 December 2026.

## 1. A question about the shape of a phase diagram

Use nearest-neighbor self-avoiding walks of $n$ edges on the square lattice, starting at $(0,0)$ and staying in the upper half-plane including its boundary. Let $H_j$ be the height of vertex $j$, and $V$ the number of vertices on the wall excluding vertex zero. Fix $0<t<1/2$ and pull at vertex $m=\lfloor tn\rfloor$. Set
$$
 Z_n(t,a,f)=\sum a^V e^{fH_m},\qquad
 F_t(a,f)=\liminf_{n\to\infty} n^{-1}\log Z_n(t,a,f),
$$
where $a\ge1$ is the contact weight and $f\ge0$ the dimensionless outward force. The wall is impenetrable. There is no interaction between nonconsecutive sites other than avoidance.

Say that $a$ admits a **mixed window** if on a nonempty open interval of $f>0$,
$$
              F_t(a,f)>\max\{F_t(a,0),F_t(1,f)\}.
$$
Write $\mathcal M_t$ for the set of such $a$.

**Question.** Does there exist a fixed $0<t<1/2$ for which $\mathcal M_t$ is disconnected?

The force interval is allowed to depend on $a$. At a missing weight no force can produce a strict excess over both separate mechanisms. Section 10 explains the physical significance in terms of extensive height and contacts. We have no unconditional resolution of the question.

\newpage

## 2. Known inputs and what is different here

Let $\mu$ be the square-lattice connective constant and $c=\log\mu$. Write
$$
 \kappa(a)=\lim_{n\to\infty}\frac1n\log\sum a^V,\qquad
 P(f)=\lim_{n\to\infty}\frac1n\log\sum e^{fH_n},\qquad
 L(f)=P(f)-c .
$$
The sums have the same walk constraints as in §1. The force in $P$ acts at the **end**. We use these standard results:

* $P(0)=\kappa(1)=c$. The limits exist. Both are convex in the respective log weights. $\kappa(a)=c$ through a critical $a_c>1$, then increases strictly. $L(f)>0$ for $f>0$ [B, Theorem 1].
* With both weights but pulling at the endpoint, the limiting free energy is $\max\{\kappa(a),P(f)\}$ [J, (3); D, (5)].
* For $a=1$, pulling at the interior position gives $c+tL(f)$ [D, Lemma 1]. We also use the horizontal unfolding and wall-to-wall loop estimates of [M, (6)–(8)].

Here [D] denotes Bradly, Janse van Rensburg, Owczarek and Whittington. They give a mixed lower bound [D, (7)] and ask whether a mixed phase extends down to criticality, in particular for $t=7/16$ near Fig. 6. The two schematic diagrams in their Fig. 2 do not show a bounded mixed region separated in $a$ from the strong-adsorption region. We ask whether that additional topology actually occurs for some fixed pulling location.

\newpage

## 3. A reduction to one bulk function

Let $a>a_c$, write $h=\kappa(a)-c>0$ and choose $g>0$ by
$$
                              L(g)=h .
$$
This defines an increasing homeomorphism between $a\in(a_c,\infty)$ and $g\in(0,\infty)$. Indeed $L$ is continuous and strictly increasing there by convexity and positivity. Both functions are unbounded by the vertical and horizontal straight walks. Continuity in the log weights also follows from the bounds $0\le V,H_j\le n$.

We obtain the following expression for the **limit** in §1:
$$
 F_t(a,f)-c=
 \begin{cases}
       \max\{h,tL(f)\}, &0\le f\le 2g,\\[2pt]
       \max\{tL(f),(1-t)h+tL(f-g)\}, & f>2g .
 \end{cases}
$$
For $a\le a_c$ and $f\ge0$ the result is $tL(f)$ after subtracting $c$, by §2. In particular no mixed window exists at or below $a_c$.

We give two routes to the criterion for a window. The exact formula is proved in §§4–8. Section 9 also derives the criterion from the upper bound and an existing lower bound alone. In both arguments the return of the chain to the wall is essential. When the pull is earlier than the midpoint, a returning arm can be longer than the outgoing one and need not use half the applied force in a free-energy bound.

\newpage

## 4. Separating paths by the first return after pulling

Throughout this section $a>a_c$. The two separate terms $\kappa(a)$ and $c+tL(f)$ are lower bounds on the lower limit by monotonicity. For an upper bound, the contribution with $H_m=0$ has rate at most $\kappa(a)$.

For $H_m>0$ and no subsequent wall visit, split at $m$. Dropping mutual avoidance and allowing an unrestricted tail of $n-m$ steps gives an upper rate
$$
           t\max\{\kappa(a),P(f)\}+(1-t)c
              \ \le\ c+\max\{h,tL(f)\}.
$$
This uses the endpoint theorem and the ordinary connective constant for the tail.

Otherwise let $m+j$ be the first return after $m$. Reverse that segment and translate its wall endpoint to the origin. It is now a positive walk of $j$ edges with endpoint height $H_m$. Split $f=p+q$, $p,q\ge0$. On dropping mutual avoidance we can bound by a product:

* length $m$ with adsorption and endpoint force $p$;
* length $j$ without adsorption, with endpoint force $q$;
* length $n-m-j$ with adsorption only.

Multiply by $a$ for the return visit. There is no other wall weight in the middle segment. The factor $e^{(p+q)H_m}$ agrees exactly on the original configurations; allowing independent endpoint heights in the product only increases the sum. For fixed lengths this splitting is injective since the first piece fixes the pull point and the second piece is reversed by translation to it.

\newpage

## 5. Splitting the applied force

With $r=j/n$ the product from §4 has upper log rate, up to a uniform $o(1)$,
$$
 t\max\{\kappa(a),P(p)\}+rP(q)+(1-t-r)\kappa(a).
$$
For any of the limiting partition functions used here, an error $o(j)$ divided by $n$ is uniformly $o(1)$ over $0\le j\le n$: bound it by a constant plus $\epsilon j$, then let $\epsilon$ decrease. The floor at $tn$ and the sum over at most $n$ return times cost nothing in the rate.

If $f\le2g$, choose $p=q=f/2$. Both endpoint pressures are at most $\kappa(a)$, proving the upper bound and hence the first line of §3.

For $f>2g$, choose $q=g$, $p=f-g$. The entire return arm now costs precisely the wall pressure in the upper estimate, independently of its length. The other arm has $P(p)>\kappa(a)$. The returning rate is bounded by
$$
                   c+(1-t)h+tL(f-g).
$$
This exceeds $\kappa(a)$. Combining with the no-return estimate proves the second upper bound in §3.

It remains to reach this value when it strictly beats the ballistic term. We first match the two arm lengths at typical heights under different forces; we then assemble a single chain with the required indexing and exact length.

\newpage

## 6. Selecting two arm populations

Suppose $f>2g$ and
$$
      t[L(f)-L(f-g)]<(1-t)h .
$$
First assume $P$ differentiable at both $p=f-g$ and $q=g$. Write $v=P'(p)$ and $w=P'(q)$. Convexity gives
$$
  v\ge w\ge h/g>0,\qquad gv\le L(f)-L(f-g).
$$
Consequently
$$
                   t\le r:=tv/w<1-t .
$$
In particular even the longer returning arm leaves a strictly positive fraction available for adsorption.

Use the laterally unfolded positive walks of [M, (6)]: their horizontal start is a minimum and their end a maximum, with the strict endpoint convention of that paper. At a force $p$ their weighted sum at length $j$ has rate $P(p)$. Select a height class $H$ of maximal weighted contribution. It carries rate $P(p)+o(1)$ since there are only $j+1$ choices. Moreover $H/j\to P'(p)$. Indeed evaluating the same class at $p\pm\epsilon$ bounds its limiting slopes between the left and right secants of $P$ at $p$. Let $\epsilon\downarrow0$. The unweighted size of the class has log rate $P(p)-p v$.

At lengths $m=\lfloor tn\rfloor$ and $j=\lfloor rn\rfloor$ use this selection at $p$ and $q$, respectively. The heights satisfy
$$
                  H_1/n\to tv,\qquad H_2/n\to rw=tv .
$$
No local limit theorem for exact endpoint heights is necessary. Their difference is $o(n)$, enough for a connecting path.

\newpage

## 7. Joining without losing force or contact weight

Use the first walk unchanged. Write $X$ for its terminal horizontal coordinate. Reflect the second walk horizontally, then translate parallel to the wall so that its endpoint is at $(X+2,H_2)$. Its vertices are all on or to the right of that column, with its start a rightmost point.

Join the two selected endpoints by stepping right, moving vertically on the empty column $X+1$ from $H_1$ to $H_2$, then stepping right once more. Traverse the second walk backwards to the wall. Step one site right of that walk's rightmost column. Now attach a laterally unfolded positive wall-to-wall walk with the remaining
$$
                 n-m-j-3-|H_1-H_2|
$$
edges. This is positive for large $n$ by §6. Its weighted sum has log rate $\kappa(a)$ per remaining edge by [M, (8)]. All lengths are admissible, as horizontal walks show. The separation by columns rules out extra intersections. The construction is injective by the fixed piece lengths.

The pulled vertex still has index exactly $m$. Since $a>1$, ignoring wall weights before the final piece is a lower bound. Including the force and the class counts gives lower log rate
$$
 t(P(p)-pv)+r(P(q)-qw)+ftv+(1-t-r)\kappa(a).
$$
Since $p+q=f$, $rw=tv$ and $P(q)=\kappa(a)$, this is
$$
                    tP(f-g)+(1-t)\kappa(a),
$$
as required. We did not have to insist that the backward arm be free of other wall visits: this is a lower bound for the full ensemble, not a count restricted to a specified first return.

\newpage

## 8. Corners of the pressure

No strict convexity or everywhere differentiability hypothesis is needed. If the returning rate is strictly dominant but $P$ is not differentiable at one of the two fields, perturb the pair $(p,q)$ with $p>q>0$ inside the open strict region
$$
               t[L(p+q)-L(p)]<(1-t)L(q).
$$
Take differentiability points in each coordinate, possible by convexity. Set the new $f=p+q$ and take the unique new adsorption weight with $\kappa(a)=P(q)$. The inverse in §3 is continuous. Therefore the new parameters can be made arbitrarily close to the given ones.

For every $n$ the absolute change of $n^{-1}\log Z_n$ is bounded by
$$
                 |\log a'-\log a|+|f'-f|
$$
by comparing weights configuration by configuration. Thus the lower limit retains the lower bound by continuity. At ties with the ballistic term the elementary lower bound already suffices. At $f=2g$ the two expressions of §3 coincide, and the first applies.

This proves existence and the formula for all the stated parameters. In particular for $f>2g$ the advantage of returning over the ballistic term is
$$
                (1-t)h-t[L(f)-L(f-g)].
$$
As a function of $f$ it is nonincreasing by convexity. At fixed adsorption a mixed force interval cannot disappear and then return as the force increases. Our question varies the **adsorption** and allows the testing force to vary with it.

\newpage

## 9. An exact criterion, also by a shorter route

A mixed window at $a>a_c$ requires $f>2g$ and positive advantage in §8. The latter at $f=2g$ is $h-tL(2g)$, and positivity there suffices by continuity on the right. We conclude
$$
       a\in\mathcal M_t
           \quad\Longleftrightarrow\quad
       t<T(g),\qquad T(g)=\frac{L(g)}{L(2g)}.
$$
If $t=T(g)$ there is **no** window. The equality case does not require a strict convexity assertion about $P$.

An independent sufficiency argument uses [D, (7)]. Its equal-arm lower bound, after subtracting $c$, is
$$
                     2tL(f/2)+(1-2t)h .
$$
At $f=2g$ this equals $h$, which is strictly above $tL(2g)$ when $t<T(g)$. Just to the right it is strictly larger than $h$ and stays above the ballistic term. This proves sufficiency even with the lower limit in §1. Necessity uses only §§4–5 and the monotonicity of the increment $L(f)-L(f-g)$. Thus the key criterion does not depend on the unequal-arm saturation proof.

The comparison at a meeting of the bounds is related to [D, (18)]. Our added step is to control the returning part even if those lower bounds do not show a mixed phase, by assigning it force $g$ instead of half the total force.

\newpage

## 10. A measurable distinction in the model

Why use strict excess over both single-mechanism pressures? In a mixed window choose a point where that excess is $\eta>0$. In the ensemble normalized by $Z_n$, the configurations with $V\le\delta n$ have probability bounded above by
$$
                 e^{\delta n\log a} Z_n(t,1,f)/Z_n(t,a,f).
$$
Likewise the probability of $H_m\le\delta n$ is at most
$$
                 e^{\delta nf} Z_n(t,a,0)/Z_n(t,a,f).
$$
For sufficiently small fixed $\delta>0$ both probabilities are exponentially small. Hence typically the pulled monomer is a distance proportional to chain length above the wall while a positive fraction of the monomers still touch it. This argument does not rely on differentiability or inferring contact fractions from small finite samples.

Conversely we do not define a phase by the behavior of the chain exactly on a coexistence boundary. Equal free energies can mask different populations of configurations. Testing a strict open window makes the question independent of boundary conventions.

At high force even a stretched first arm of fraction $t$ can leave enough length to return. This is why $t<1/2$ is natural. The mobility of the longer arm also explains why one cannot just replace the mixed expression in the exact formula by the symmetric lower bound in §9.

\newpage

## 11. Disconnection is equivalent to a drop

The function $T$ is positive, continuous and at most $1/2$ by convexity and $L(0)=0$. Also $P(f)=f+o(1)$ as $f\to\infty$: the straight vertical walk gives $e^{P(f)}\ge e^f$, and ignoring avoidance gives $e^{P(f)}\le e^f+2+e^{-f}$. Consequently
$$
                    \lim_{g\to\infty}T(g)=1/2 .
$$
Every fixed $0<t<1/2$ therefore admits a mixed window at all sufficiently large contact weights.

If $T(g_1)>T(g_2)$ for $0<g_1<g_2$, choose a rational $t$ strictly between the two values. Then $a(g_1)$ has a mixed window, a neighborhood of $a(g_2)$ does not, and all sufficiently large $a$ do. Here $a(g)$ is the inverse calibration of §3. Conversely, if $\mathcal M_t$ is disconnected there must be a member followed by a nonmember in the open supercritical region, giving a strict drop of $T$. Thus
$$
 \text{a positive answer in §1}\quad\Longleftrightarrow\quad
                \exists\,0<g_1<g_2:\ T(g_1)>T(g_2).
$$
This differs from deciding whether a mixed phase persists near the critical point at one particular pulling position. The criterion concerns the order of values of $T$, not an assumed power-law limit at zero. For example, knowing $L(g)\sim Cg^\alpha$ would only give $T(g)\to2^{-\alpha}$ at that end.

\newpage

## 12. Two test fields

Write $R(x)=\exp P(\log x)$ for $x\ge1$. We use two calibrations
$$
      x_1=e^{g_1}=9/4,\qquad x_2=e^{g_2}=7/2.
$$
These are **not** two values of the wall fugacity. They specify wall pressures by $e^{\kappa(a_i)}=R(x_i)$, so $a_c<a_1<a_2$.

Here are four one-sided bounds, to be proved in §§14–17. All decimals used as endpoints in this note are exact rationals.
$$
 \begin{aligned}
   R(x_1)&>p=3.86858,& R(x_1^2)&\le P_*=6.81173,\\
   R(x_2)&\le r=5.18861,& R(x_2^2)&>R_*=14.11834 .
 \end{aligned}
$$
Since $\mu\le3$ (no immediate reversal), all constants exceed $\mu$. Thus
$$
       T(g_1)>\frac{\log(p/\mu)}{\log(P_*/\mu)},\qquad
       T(g_2)<\frac{\log(r/\mu)}{\log(R_*/\mu)} .
$$
The tightness needed here is easy to underestimate. Inserting the numerical estimate $2.63815853$ of $\mu$ quoted to limited digits from [C] gives about $0.403564$ for the first bound and $0.403236$ for the second. This substitution merely motivates the proposed comparison. It is not a certified enclosure of $\mu$.

\newpage

## 13. Conditional results, not a bound on the lattice constant

Let $H=2.6413$. Integer comparison gives
$$
        p^{782}>P_*^{315}H^{467},\qquad
        r^{782}<R_*^{315}H^{467}.
$$
Thus at the hypothetical value $\mu=H$ the lower and upper ratios of §12 are separated by $315/782$. The sign of their difference at any $\mu\le3$ is the sign of
$$
 \log p\log R_*-\log r\log P_*+
                \log\mu\ \log\frac{rP_*}{pR_*}.
$$
The coefficient of $\log\mu$ is negative by exact comparison. Hence
$$
        \boxed{\mu\le 2.6413\quad\Longrightarrow\quad T(g_1)>T(g_2).}
$$
The separating location may depend on $\mu$; $315/782$ need not work for every smaller value.

For a fixed example let $A=2.6373$, $B=2.6390$. The inequalities
$$
        p^{119}>P_*^{48}B^{71},\qquad
        r^{119}<R_*^{48}A^{71}
$$
show that $A\le\mu\le B$ would imply a disconnected window set at $t=48/119$. The powers and all signs here are checked by **certify.py**.

We do not know either premise. In particular the published bounds of Jensen [Jensen] and Couronné [C] used below do not give them. A negative answer in §1 would imply $\mu>2.6413$; a positive answer need not use either of these particular test fields.

\newpage

## 14. Lower bounds from finite irreducible bridges

For a nonempty vertical bridge, all heights after the initial vertex are strictly positive, and the last height is maximal (ties allowed). Concatenation gives another bridge with heights and lengths added. A bridge of height $h$ splits at level $j$, $1\le j<h$, if and only if the cut between heights $j$ and $j+1$ is crossed just once. Indeed the portion ending just before that crossing has terminal height $j$ as its maximum, and the remaining bridge is strictly above level $j$ after its first vertex. The converse follows from the two bridge conditions. Splitting at all such levels gives unique factorization into irreducibles; see also [B, §3].

Let $i_{n,h}$ count irreducible bridges. For $x,L_*>0$, $x\ge1$, the test
$$
                \sum_{n\le22,h} i_{n,h} x^h L_*^{-n}>1
                  \quad\Longrightarrow\quad R(x)>L_*
$$
uses only the listed finite set. The strict inequality persists on increasing $L_*$ slightly. At this larger value the total series over nonempty strings of the chosen bridges diverges by a geometric sum. All the strings yield distinct positive walks, and the end-height weights multiply exactly. The radius of convergence of the full positive-walk length series is $1/R(x)$ by the free energy limit, proving the claim.

Applied at $x=x_1,L_*=p$ and $x=x_2^2,L_*=R_*$, the rational sums exceed one by about $1.37\cdot10^{-6}$ and $2.12\cdot10^{-7}$ respectively. No approximation to the unlisted irreducibles is made.

\newpage

## 15. Verifying the bridge data

**bridges.cpp** starts with the forced up step and records visited vertices and counts of crossings of successive horizontal cuts. It extends by all unvisited neighbors of height at least one. A prefix contributes when its current height equals the running peak and no cut strictly above the base and below that height was crossed exactly once.

For the pruning test denote the current height by $j$ and the peak by $H$. Let $l$ be the lowest level in $1,\ldots,j-1$ with a single crossing so far, or $l=j$ if there is none. Any irreducible completion must return at least as low as $l$ when $l<j$, since otherwise that unique crossing would persist. It must then finish at height at least $H$. Thus at least
$$
                          (j-l)+(H-l)
$$
additional steps are necessary. The test discards only branches where the length budget cannot suffice. It is applied after testing the current prefix. The arrays cover all reachable sites through length 28, and even $4^{28}<2^{64}$, so each count fits.

As a separate check, **all.cpp** never tests irreducibility and uses no such pruning. It counts every strict-start bridge through length 22. From these numbers $b_{n,h}$, **checks.py** reconstructs
$$
              i_{n,h}=b_{n,h}-\sum_{j<n,\ k<h}i_{j,k}b_{n-j,h-k}
$$
by splitting off the first factor. All entries agree, including the 79 nonzero entries in **bridges.txt**. For example length 22 gives 332,989,215 bridges, of which 3,687,276 are irreducible.

\newpage

## 16. Upper bounds from a finite memory

Every self-avoiding walk of length at least eight passes the relaxed test that each consecutive eight-step word be self-avoiding after translation to the origin. We drop the wall condition too. A word has letters east, north, west and south. Give a step with vertical increment $j$ the weight $x^j$. The product is exactly $x^{H_n}$, even though the extended family allows negative final heights.

Use as states the 2,172 valid words of length seven. Each of the 5,916 valid words of length eight is a directed edge from its seven-letter prefix to its seven-letter suffix. The edge carries the weight of the last step. A path and its first state recover every step uniquely, and initial weights for the first seven steps affect no exponential rate. Write $M$ for this nonnegative matrix with the starting state as row.

For rational $x=u/v$ in lowest terms set $A=uvM$. Its weights in the above order are $uv,u^2,uv,v^2$, all integers. Iterate from the all-ones vector. If at some $j$ we have
$$
       A^{j+1}\mathbf1\ \le\ uv\,U A^j\mathbf1
$$
entrywise, every later iterate is bounded by a geometric multiple of $A^j\mathbf1$. This gives $R(x)\le U$ by inclusion in the relaxed family. There is no division by a possibly vanishing row sum. Positivity of an eigenvector, absence of dead ends and primitivity are all unnecessary.

This is an upper bound only. The numerical connective constant of an unweighted finite-memory chain cannot be substituted for the square-lattice constant in both parts of a ratio.

\newpage

## 17. Checks and limits of the comparison

The integer inequality of §16 holds at $j=13$ for $x=x_1^2=81/16$, $U=P_*$ and at $j=14$ for $x=x_2=7/2$, $U=r$. The checker enumerates states and edges recursively by tracking visited sites, then performs only integer operations for the matrix test. An independent check exhausts all $4^7$ and $4^8$ words, testing whether any even-length contiguous subword has zero displacement. These are exactly the possible self-intersections by bipartiteness.

The checks reject an inflated lower bound, a depressed upper bound, invalid separating fractions and two intervals of putative lattice constants for which the given comparisons cannot certify the proposed separator. In particular an unsuccessful certificate is not evidence of connectedness.

For any proposed pair of fields, one needs enclosures in the right directions. If $p,P_*,r,R_*$ bound the four pressures as in §12 and $1<A\le\mu\le B$ is proved separately, a sufficient comparison for $t=i/d$, $0<2i<d$, is
$$
 p^d>P_*^i B^{d-i},\qquad r^d<R_*^i A^{d-i}.
$$
Here we assume the trial pressure bounds exceed $B$. The second mixed region at large adsorption then follows from §11, not from extrapolating finite walks. For other examples the criteria can also be tested with a proved upper bound on $\mu$ alone when the coefficient in §13 is negative.

\newpage

## 18. A comparison for the location $7/16$

To put the possible drop in context we establish a no-window interval and a unique high-adsorption onset for $t=7/16$. Define
$$
 \begin{aligned}
 M(x)&=\tfrac12(x+1+\sqrt{x^2+6x+1}),\\
 w(x)&=x+2+x^{-1},\\
 N(x)&=\tfrac12(w(x)+\sqrt{w(x)^2-12}).
 \end{aligned}
$$
Here $M$ is a scalar, unrelated to the matrix in §16. For every $x\ge1$ we have
$$
                 M(x)\le R(x)\le N(x).
$$
For the lower bound use walks with no down steps. On any level they have one monotone horizontal run, possibly empty, followed by an optional up step to a fresh level. In a length generating function with variable $z$ a run contributes $(1+z)/(1-z)$. The radius is where $xz(1+z)/(1-z)=1$, giving $M$.

For the upper bound keep only the prohibition on immediate backtracking, with no wall. Give all four letters weights as in §16. If $b_n$ denotes the sum of weights of these relaxed words, $b_1=w$, $b_2=w^2-4$. For $n\ge3$,
$$
                        b_n=w b_{n-1}-3b_{n-2}.
$$
Indeed an invalid last step cancels the weight of its predecessor; that predecessor had three allowed choices after a nonempty prefix. This gives the upper growth bound $N$ from the larger characteristic root. In particular $1+\sqrt2\le\mu\le3$.

\newpage

## 19. A single crossing away from the critical end

With $x=e^g$, §9 at $t=7/16$ gives a mixed window precisely when
$$
 D(g):=16L(g)-7L(2g)>0,\qquad
 e^{D(g)}=\frac{R(x)^{16}}{R(x^2)^7\mu^9}.
$$
For $g\ge\log24$ the function $D$ is strictly increasing. Indeed
$$
          M(24)^8>2^7 N(12)^8
$$
so the pressure secant from $\log12$ to $\log24$ has slope greater than $7/8$. Convexity gives this strict lower bound on all later secants. Every secant has slope at most one since $H_n\le n$. Subtraction in $D$ proves the claim without differentiating at any corners.

Using §18 alone, **range716.py** certifies $D<0$ throughout $4\le x\le32$ and $D>0$ at $128$. Thus there is exactly one crossing on $x\ge4$ and it lies in $(32,128)$. With the published bounds $2.625<\mu<2.663$ of [Jensen, C], the same method certifies negativity on $[9/4,59]$ and positivity at $65$, giving a unique crossing on $x\ge9/4$ in $(59,65)$.

For a cell $[u,v]$ test $N(v)^{16}<M(u^2)^7\mu_{\rm low}^9$ by monotonicity of $R$. For a positive point reverse roles using $M$ at the numerator and $N$ below with $\mu_{\rm high}$. Square roots are enclosed by consecutive multiples of $10^{-12}$ by integer square root. The two negative ranges took 99 and 116 cells. These statements do not address arbitrarily small $g>0$.

\newpage

## 20. Converting back to wall weights

The preceding comparison can also be stated with explicit contact weights. For $a\ge1$,
$$
                       a\le e^{\kappa(a)}\le a+2 .
$$
The first inequality uses a straight walk on the wall. For the second, assign auxiliary factors 1 to walks ending in a horizontal wall step and 2 to all others. For a horizontal wall ending, at most one horizontal continuation and one upward continuation are available, giving at most $a+2$ times the old weighted value. For a downward wall arrival at most two horizontal continuations are available, with total at most $2a$ before division by the old factor 2. From off the wall either there are at most three ordinary choices, or at most two and one downward contact. The new factor-weighted total per old unit before division is then at most $6$ or $4+2a$, respectively. These bounds imply the desired exponential rate after the initial step.

In particular at $t=7/16$ the elementary no-window range includes $6\le a\le31$. Indeed $N(4)<6$ and $M(32)>33$. With the cited lattice bounds there is no mixed window for $4\le a\le58$, since $N(9/4)<4$ and $M(59)>60$. There is a unique onset on $a\ge4$ at some $a_*$ with
$$
                    58<a_*<67 ,
$$
because $N(65)<67$. At $a_*$ itself there is no strict window. These comparisons are included to distinguish the high-adsorption onset from a possible additional mixed interval closer to criticality. They do not assert such an interval at $7/16$.

\newpage

## 21. References and status

**[D]** C. J. Bradly, E. J. Janse van Rensburg, A. L. Owczarek and S. G. Whittington, [Adsorbed self-avoiding walks pulled at an interior vertex](https://doi.org/10.1088/1751-8121/ab3cb1), [version used](https://arxiv.org/abs/1905.02489v3), §§1–3, especially Lemma 1, (7), (18), Figs. 2 and 6.

**[M]** E. J. Janse van Rensburg and S. G. Whittington, [Self-avoiding walks adsorbed at a surface and pulled at their mid-point](https://arxiv.org/abs/1608.05724v4), (6)–(8), §7. **[J]** Same authors, [Self-avoiding walks adsorbed at a surface and subject to a force](https://arxiv.org/abs/1602.01310v3), (3).

**[B]** N. R. Beaton, [The critical pulling force for self-avoiding walks](https://arxiv.org/abs/1407.1917v2), Theorem 1, §§3–4.

**[Jensen]** I. Jensen, [Improved lower bounds on the connective constants for two-dimensional self-avoiding walks](https://arxiv.org/abs/cond-mat/0409381v2), square-lattice result and Table 3. **[C]** O. Couronné, [New upper bound for the connective constant for square-lattice self-avoiding walks](https://arxiv.org/abs/2211.16146v2), §1. We use their reported bounds only for the tighter ranges in §§19–20.

The missing comparison concerns the **actual** square-lattice model. The reported numerical estimate for $\mu$ in §12 and any finite-size phase diagram are not used as rigorous inputs. Sections 3–20 are submitted for review; the accompanying guide separates the checks of the finite inequalities from the analytic arguments.
