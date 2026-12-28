# Does the current come back?

## One reversal loop in an elliptic superconducting film

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST)  
Research question and supporting results for review.

In a homogeneous thin type-II superconductor, start from zero field and raise a uniform perpendicular field to a positive peak. Reduce it partway toward zero, then raise it to the same peak. Must the entire sheet current return to its old distribution?

We ask this for ellipses in the ideal, rate-independent Bean model. The comparison is of states, not just of one magnetic moment. Only one down-and-up loop is requested; the field never has to change sign.

**Results here.** We reduce the universal loop assertion to a pointwise test using the distance to the edge and two static obstacle solutions. We prove return for the disk, give a sufficient geometric test, and localize possible violations in the weak-field regime of a fixed ellipse.

Beyond ellipses, the assertion fails even for smooth, strictly convex, doubly symmetric films with everywhere positive curvature. We give explicit algebraic examples. They explain the importance of the prescribed shape.

The accompanying checker tests a proposed *negative* answer using only static barriers. A strict counterexample admits such finite data in principle. The supplied example tests bounds and is **not** a counterexample. Exploratory grids found no decisive violation on the tested ellipses.

\newpage

# The exact question

Let $\Omega=\{(x,y):x^2/a^2+y^2<1\}$, $a>1$. Functions vanish off the film. Take the Hilbert space $\mathcal H$ of $H^{1/2}(\mathbb R^2)$ functions zero almost everywhere off $\Omega$ with inner product
$$
 \langle u,v\rangle_A=\frac1{4\pi}\iint_{\mathbb R^2\times\mathbb R^2}
      \frac{(u(x)-u(y))(v(x)-v(y))}{|x-y|^3}\,dx\,dy.
$$
Use $x,y$ also for planar points as appropriate. Let $K$ consist of globally 1-Lipschitz members, with their continuous representatives. Take $u(0)=0$ and require $u$ absolutely continuous in $\mathcal H$, $u(t)\in K$ and almost everywhere
$$
       \langle\dot u,v-u\rangle_A
                       \ge\dot h\int_\Omega(v-u),\qquad v\in K .
$$
Here $h$ is the imposed field in the units on page 3. Sheet current is a fixed right-angle rotation of the gradient, up to sign.

**Prove or disprove:** for every $a>1$, $H>0$ and $0<q\le H$, use the piecewise linear field with values
$$
        h(0)=0,\quad h(1)=H,\quad
        h(2)=H-q,\quad h(3)=H .
$$
Must $u(3)=u(1)$ in $\mathcal H$? Equivalently, must the sheet currents agree almost everywhere? The exterior condition fixes the additive constant.

All ramps are quasistatic. There is no transport current, pretrapped flux, spatial variation of the critical current, flux creep or field dependence in the threshold.

\newpage

# Model and conventions

We use $A=(-\Delta)^{1/2}$ with Fourier multiplier $|\xi|$ in radian frequency. Thus $\langle\cdot,\cdot\rangle_A$ is its energy pairing. Its norm controls $L^2$ on a bounded film by integrating the interaction with a fixed distant annulus.

For context see Barrett, Prigozhin and Sokolovsky, equations (6)–(7) in the paper on transport current and magnetization cited on page 26. In the plane their current form is
$$
              \frac1{4\pi}\iint
            \frac{\nabla u(x)\cdot\nabla v(y)}{|x-y|}\,dx\,dy
                 =\tfrac12\langle u,v\rangle_A .
$$
Use zero extension, the Fourier transform of $1/|x|$ in two dimensions, and density. We reverse their stream sign for a positive incident ramp and take the critical sheet current as unit. Thus $h$ is twice the usual applied field in sheet-current units. The Bean constraint bounds the magnitude of the gradient. On the convex domains used here, zero trace and this bound give the global Lipschitz representatives.

## What matters for return

A response law for increasing fields does not specify recovery unless the proposed reversed paths both satisfy the local current bound. Even an excellent approximation to an elliptic penetration front need not detect a small strict violation. The question uses the continuum variational inequality itself.

We develop the reduction also for other bounded smooth convex films. Write
$$
                d(x)=\operatorname{dist}(x,\mathbb R^2\setminus\Omega)
$$
using zero outside. This belongs to $K$, and all its members satisfy $-d\le v\le d$.

\newpage

# Constant drives and their normals

Let $f\in\mathcal H$ represent the load $\int_\Omega v$ in the energy inner product. The convex set $K$ is closed: use the common Lipschitz bound, fixed compact support and convergence in $L^2$. Write
$$
           N_K(u)=\{n:\langle n,v-u\rangle_A\le0
                                  \text{ for all }v\in K\}.
$$
Then the dynamics are $\dot h f-\dot u\in N_K(u)$. By the standard maximal-monotone evolution theorem for the subdifferential of a closed convex indicator, a constant drive $\pm f$ from any $u_0\in K$ admits a unique Lipschitz solution. Concatenation and rescaling time give the ramps of page 2.

Two solutions for one drive contract in distance: differentiate their squared difference and use the two normal inequalities. A normal at a differentiable path point is orthogonal to its velocity, by testing with points just before and after. Thus the speed for either unit field ramp is at most $\|f\|_A$.

**Equality case.** If the distance for identical drives is the same at both ends of a time interval, the two velocities agree almost everywhere there. Indeed the two nonnegative terms from normal monotonicity then both vanish. Each of the two normals consequently supports $K$ at **both** path points. Both are perpendicular to both velocities at almost every time. The difference of the velocities is the negative difference of the normals, hence zero.

We use this equality statement to recover intermediate paths from an endpoint identity. Merely noting that the evolution is contractive would not specify either path.

\newpage

# Recovering both legs from return

Let $U_s$ be the state reached by raising the field from zero to $s\ge0$. Fix the peak $H$, and write $D(t)$ for the down path from $U_H$ under drive $-f$, parametrized by field decrease. Let $B_q(s)$ be the up path under $+f$ from $D(q)$.

**Lemma.** If every excursion of size $0<q\le H$ returns at this peak, then
$$
     D(t)=U_H-2U_{t/2},\qquad
     B_q(s)=U_H-2U_{q/2}+2U_{s/2}\quad(0\le s\le q).
$$

Compare $-D(s)$ to $B_q(s)$, which have the same drive by central symmetry. Their initial and final distances both equal $\|U_H+D(q)\|_A$ by the return assumption. Page 4 shows their velocities agree. Moreover
$$
                    n(s)=f+D'(s)
$$
supports $K$ at $-D(s)$ and at $B_q(s)$ almost everywhere for $s<q$.

Apply the support assertion to a countable dense set of $q$. For almost every $s<H$, let these $q$ decrease to $s$. Then $B_q(s)\to U_H$ by return at $q$ and the uniform speed bound. Consequently $n(s)$ supports $K$ at $U_H$ too.

A common normal supports at the midpoint. Therefore $W(t)=(U_H-D(2t))/2$ satisfies $f-W'(t)\in N_K(W(t))$ with zero initial state. Uniqueness gives $W(t)=U_t$ up to $H/2$. This proves the first formula; the equal velocities for **each** returning loop give the second by integration.

\newpage

# The missing admissibility test

Conversely suppose all the right sides in the lemma belong to $K$. For the proposed down path note
$$
                     U_{t/2}=\tfrac12(U_H-D(t)).
$$
The increasing-field normal at $U_{t/2}$ then supports at $U_H$ and $-D(t)$ because it supports at their midpoint. Reversing the normal gives the down equation. For the up path,
$$
                    U_{s/2}=\tfrac12(B_q(s)-D(q)).
$$
The same argument gives the up equation. Both verifications hold almost everywhere in ramp time, with continuous endpoint values. Uniqueness gives true paths and the formulas show return.

Thus the full assertion for all peaks is equivalent to
$$
                 U_H-2U_b+2U_c\in K
       \qquad(0\le c\le b,\ 2b\le H).
$$
It is not enough in this argument to test only $c=0$. That test checks the proposed descending path; it omits the rising path back to the peak.

## Next reduction

We prove the following static criterion:
$$
 \boxed{\quad d-2(U_b-U_c)\in K
                      \quad\text{for every }0\le c\le b<\infty.\quad}
$$
The $U_s$ can each be computed by **one** obstacle minimization, specified on page 7. This criterion is necessary and sufficient for all the loops in the proposed problem. It even suffices for the displayed finite-peak test with $b\le H$, allowing a larger reversal.

Both the obstacle representation and the passage from the saturated to finite-peak test need proof: the constraint on gradient magnitude does not amount to an order interval for arbitrary states.

\newpage

# A scalar upper obstacle

For $s\ge0$ minimize
$$
          \tfrac12\|v\|_A^2-s\int_\Omega v ,
              \qquad v\in\mathcal H,\quad v\le d .
$$
Call the unique projection $w_s$. This set is closed and convex. Projection gives Lipschitz dependence in energy. Taking the positive part cannot increase the energy or worsen the linear term, so $w_s\ge0$.

We use the elementary truncation inequality
$$
           \langle z,(z-l)_+\rangle_A\ge\|(z-l)_+\|_A^2
                             \qquad(l\ge0).
$$
It follows from the pointwise product inequality in the double integral, and applies to translates in the whole-plane form as well.

For $b\ge c$, test the problem for $w_c$ downwards and that for $w_b$ upwards with $p=(w_c-w_b)_+$. Both competitors obey the obstacle. Thus
$$
   \|p\|_A^2\le\langle w_c-w_b,p\rangle_A\le(c-b)\int p\le0 .
$$
Hence $w_c\le w_b$.

Define the residual $n_s=sf-w_s$. It pairs nonnegatively with every nonnegative test in $\mathcal H$, by downward variation. It pairs to zero with $d-w_s$ by testing both upwards to the obstacle and downwards. In particular its distribution in $\Omega$ is a nonnegative measure. In the open set where $w_s<d$, once continuity is shown, $Aw_s=s$ in distributions by compactly supported two-sided variations.

No regularity of a free boundary is used.

\newpage

# A translation argument

Fix a vector $e$ and set $l=|e|$. Write $w=w_s$ and use the test
$$
                      p(x)=(w(x+e)-w(x)-l)_+ .
$$
It belongs to $H^{1/2}$ by Lipschitz truncation and vanishes off the intersection of the two film domains. Indeed if $x\notin\Omega$ then $w(x+e)\le d(x+e)\le l$, and if $x+e\notin\Omega$ use nonnegativity of $w$.

The original solution can be increased by $p$ within its obstacle, since $w(x+e)-l\le d(x)$. The translated solution can be decreased by $p$. The constant sources cancel in the two variational inequalities. It follows that
$$
               \|p\|_A^2\le\langle w(\cdot+e)-w,p\rangle_A\le0 .
$$
Thus $w_s$ has a globally 1-Lipschitz representative. For example mollify the translation inequalities, use both signs of $e$, and pass to the continuous representative. Hence $w_s\in K$.

## Saturation

Testing the energy minimum against $d$ gives for $s>0$
$$
                0\le\int_\Omega(d-w_s)\le\frac{\|d\|_A^2}{2s}.
$$
The uniform Lipschitz bound and bounded support imply $w_s\to d$ uniformly as $s\to\infty$. This does not imply exact equality at a finite applied field.

We next need the residual **increment** $n_b-n_c$ to be a normal at $w_b$. Membership of the static solution in the gradient constraint, proved above, would alone not imply this incremental fact.

\newpage

# Order of the residuals

Let $z=w_b-w_c\ge0$ and $\phi\in\mathcal H$ be nonnegative. For $t>0$ write
$$
            p_t=\min(\phi,z/t),\qquad r_t=\phi-p_t .
$$
Test at $w_c$ with the increase $t p_t\le z$ and at $w_b$ with the decrease $t p_t$. Subtraction gives
$$
          \langle z,p_t\rangle_A\le(b-c)\int p_t .
$$
We claim $\limsup_{t\downarrow0}\langle z,r_t\rangle_A\le0$. Indeed $r_t=(\phi-z/t)_+$, so the positive part of the double-integral numerator is bounded by
$$
                   |z(x)-z(y)|\,|\phi(x)-\phi(y)|.
$$
To see this order the two values of $z$; the larger one produces the larger subtraction before taking a positive part. The bound is integrable against the energy kernel by Cauchy–Schwarz. The pointwise limit of $r_t$ is $\phi{\bf1}_{z=0}$, for which the product of differences with $z$ is nonpositive. Dominated convergence on the positive part proves the claim.

Consequently $\langle z,\phi\rangle_A\le(b-c)\int\phi$, precisely the positivity of $n_b-n_c$. Also
$$
            0\le\langle n_c,d-w_b\rangle_A
                       \le\langle n_c,d-w_c\rangle_A=0 .
$$
Both residuals thus vanish on the gap at $b$. Since every $v\in K$ lies below $d$, the increment $n_b-n_c$ belongs to $N_K(w_b)$.

\newpage

# Static solutions really trace the ramp

Divide the normal inclusion on page 9 by $b-c$ and let $c$ increase to $b$ at differentiability points. Lipschitz paths in the Hilbert space are differentiable almost everywhere and the normal cone at fixed $w_b$ is closed. This gives
$$
                   f-w_b'\in N_K(w_b).
$$
Since $w_0=0$, uniqueness proves $U_s=w_s$. In particular we have the necessary half of the saturated criterion: first apply page 6 with $H\ge2b$ and then send $H$ to infinity using page 8 and uniform closedness of the Lipschitz constraint.

We record how to test an equation on contact sets. A nonnegative energy test $p$ supported where $U_s<d$ in the sense that $p=0$ wherever $U_s=d$ can be used in both directions if it is Lipschitz, vanishes outside and is bounded by a fixed multiple of $d-U_s$. Indeed a small multiple then respects the upper obstacle.

More generally, for a nonnegative Lipschitz test on the closed film vanishing outside, zero on the contact set suffices. Use $(p-\epsilon)_+$, whose support is compact in the open noncontact set. Pass to the limit in energy: the discarded part $\min(p,\epsilon)$ has energy tending to zero by dominated convergence in the double integral.

Thus the residual pairs to zero with these tests. The same argument works for translated domains and their residuals. This avoids any need to assign a pointwise field to a singular part of a multiplier.

\newpage

# From saturation back to finite peaks

Suppose the boxed condition on page 6 holds. Take $H\ge b\ge c\ge0$ and write
$$
      g=U_H-2U_b+2U_c,\qquad k=d-2U_b+2U_c.
$$
Both $k$ and $-d+2U_c$ are in $K$, the latter by the pair $(c,0)$ and symmetry. By monotone loading,
$$
                        -d+2U_c\le g\le k .
$$
In particular $|g|\le d$. Consider
$$
                    p(y)=(g(y+e)-g(y)-|e|)_+ .
$$
It vanishes off the overlap of the film and its translate. Where $p>0$ we have:

* At $y$, $U_H(y)<d(y)$, for otherwise $g(y)=k(y)$ and $g(y+e)\le k(y+e)$ excludes the violation. Both smaller loads are then also off contact there.
* At $x=y+e$, $U_b(x)<d(x)$. Otherwise $U_H(x)=U_b(x)=d(x)$ and $g(x)=-d(x)+2U_c(x)$, excluding the violation by the lower bound at $y$. Hence $U_c(x)<d(x)$ too.

At the base point all residuals therefore pair to zero with the test. At its translate only $n_H$ can contribute, with a minus sign in $Ag$. The constant load terms cancel. Page 10 justifies these pairings and gives
$$
           \|p\|_A^2\le \langle g(\cdot+e)-g,p\rangle_A\le0 .
$$
This proves $g\in K$. Page 6 now proves sufficiency of the saturated criterion for exact return.

\newpage

# Two equivalent ways to violate the test

At a differentiability point of $d$ inside the film, $|\nabla d|=1$. The saturated criterion is equivalent to
$$
           |\nabla z|^2\le\nabla d\cdot\nabla z,\qquad
                         z=U_b-U_c ,
$$
almost everywhere inside, for each pair $b\ge c\ge0$. This follows by squaring the gradient bound for $d-2z$ and using its continuous zero extension. Thus the local gradient increment has to lie in a closed disk with diameter from zero to $\nabla d$. A bound on its magnitude alone does not suffice.

A second, derivative-free disproof would use two interior points $P,Q$ with
$$
         d(P)-2z(P)-d(Q)+2z(Q)>|P-Q| .
$$
It suffices to use interior points since $0\le z\le d$. If this holds for any pair of loads, for all sufficiently large peaks $H$ the same strict test holds with $d$ replaced by $U_H$. For each such peak there must be a failed loop (not necessarily the loop with $q=2b$). The necessity proof on page 5 uses **all** smaller excursions.

## An order property of increments

For later use, $z$ itself is the solution of the upper obstacle problem for load $b-c$ with obstacle $d-U_c$. Indeed it satisfies that bound and the residual is $n_b-n_c$, nonnegative and vanishing on
$$
                        (d-U_c)-z=d-U_b .
$$
These are exactly the variational inequalities for that problem. They also show $Az=b-c$ in the open set $U_b<d$.

\newpage

# A geometric sufficient condition

Suppose a convex film is symmetric about both axes. Call a function decreasing in each absolute coordinate if it has these symmetries and decreases weakly when either absolute coordinate increases with the other fixed.

An upper obstacle with these properties yields a solution with the same properties for constant nonnegative load and zero exterior, provided the obstacle is nonnegative. In our applications the solution is continuous. Reflect in a coordinate line at positive distance from the origin and sort each reflected pair, placing the larger value on the side containing the origin. This is feasible by the order of the obstacle and the cross-sections of the domain. Nonnegativity follows by truncation.

The load integral is unchanged and the energy cannot increase. For two pairs on the same half-plane, the kernel between points on the same side dominates that between reflected sides. Pairing larger with larger minimizes the sum of squared differences with the larger weights; the improvement for oppositely ordered pairs is twice the kernel difference times the product of absolute pair differences, before normalization. Integrate over pairs (or truncate the kernel first). Uniqueness and reflection symmetry prove the assertion.

The distance $d$ has this order by convexity and symmetry of its superlevel sets. Thus $U_c$ does too. Suppose also that **every gap** $d-U_c$ has this order. Page 12 and the same sorting give it for $z$. Moreover
$$
                   d-z=(d-U_b)+U_c
$$
has the order. In the positive quadrant each component of $\nabla z$ therefore lies between the corresponding component of $\nabla d$ and zero, almost everywhere. This implies the disk test on page 12, with the other quadrants by reflection.

This is a sufficient condition only. The difference of two ordered functions need not have the order.

\newpage

# Testing the distance alone

Here is one way to check the hypothesis about all gaps at once. Suppose $Ad$ on $\Omega$ is represented by a locally integrable function $F$ decreasing in each absolute coordinate within the film, with $F\in L^2(\Omega)$. The representation is understood on the zero-exterior energy space. No positivity of $F$ is required.

Changing variables in the minimization on page 7 shows that $d-U_c$ minimizes over $v\ge0$ in $\mathcal H$
$$
                  \tfrac12\|v\|_A^2-\int_\Omega(F-c)v .
$$
The pair sorting on page 13 now improves the source integral as well, by placing the larger nonnegative value where the coefficient is larger. If one of the reflected points is outside the film, the only potentially nonzero value is already on the correct side by symmetry and convexity. Thus the gap is decreasing in each absolute coordinate. Exact return follows.

## What this does not say

This criterion concerns the **restricted whole-space** half-Laplacian acting on the zero-extended distance. Replacing it by a square root of the Dirichlet operator defined through eigenfunctions changes the test. An edge singularity in the normal field is not by itself a disproof of return.

Nor does the order of the stream function imply the order of its gap. Below we prove violations on other convex symmetric domains even though the stream function has the reflection order. On ellipses we have not established the required global order of the distance field or of the gaps.

\newpage

# The disk as an exact control

For the unit disk put $r=|x|$. In our convention the known Bean solution on first loading can be written
$$
                U_h(r)=\frac2\pi\int_0^h
                    \sqrt{(\operatorname{sech}^2t-r^2)_+}\,dt .
$$
The current magnitude for $0<r<1$ is
$$
       -\partial_r U_h=\frac2\pi\arcsin
               \min\!\left(1,\frac{r\sinh h}{\sqrt{1-r^2}}\right).
$$
Indeed differentiate under the integral up to the moving cutoff and use $s=\sinh t$. This agrees with the conventional disk formula with field $h/2$ in the notation of Barrett and Prigozhin. The current vanishes off the disk.

For clarity, the derivative in load is the torsion function on the smaller disk of radius $\operatorname{sech} h$: $A[(2/\pi)\sqrt{(R^2-r^2)_+}]=1$ there. Outside that smaller disk the operator on this nonnegative function is nonpositive. The formula can equivalently be verified by comparing its current to the disk result cited on page 26 and integrating from the outer boundary.

The important property here is that the inward radial derivative is nondecreasing with load, from zero to one. Hence the gradient of any increment is a scalar in $[0,1]$ times the gradient of distance. The criterion on page 12 holds, giving exact return. This is also a check on the factor two in the reversal law.

A direction that varies with applied field would not permit this scalar argument. The next pages give information for a fixed ellipse without assuming the penetration front is elliptic.

\newpage

# Small fields in an ellipse

Denote by $W_D$ the torsion function, solving $AW_D=1$ in a domain $D$ with zero exterior. The comparison $U_b\le b W_\Omega$ follows from the nonnegative residual, testing the positive part of the difference. For an ellipse,
$$
        W_\Omega(x,y)=k_a\sqrt{(1-x^2/a^2-y^2)_+}
$$
with $k_a>0$, by Abatangelo, Jarohs and Saldaña, Theorem 1.1. In particular $U_b<d$ on any prescribed compact interior set for small enough $b$.

Take $0\le c<b$ and put $V_{bc}=(U_b-U_c)/(b-c)$. Fix $0<\lambda<1$. The same comparison using page 12 and the equation on the inactive set gives
$$
              W_{\lambda\Omega}\le V_{bc}\le W_\Omega
$$
for all sufficiently small $b$, uniformly in $c$. For the lower comparison the closed smaller ellipse is then entirely off contact. Inside it the right sides agree, and outside $V_{bc}\ge0$. Test the positive part of the smaller torsion minus $V_{bc}$. Equivalently use the maximum principle.

As $\lambda\uparrow1$, $W_{\lambda\Omega}=\lambda W_\Omega(\cdot/\lambda)$ tends uniformly to $W_\Omega$. We therefore have
$$
        V_{bc}\longrightarrow W_\Omega
$$
uniformly on the plane as $b\downarrow0$, independently of how close the two loads are. The convergence is also in $C^2$ on compact interior sets: the difference solves the homogeneous half-Laplace equation on any slightly larger fixed interior set for sufficiently small $b$. Use overlapping interior balls and the Poisson formula on page 18.

\newpage

# Where weak-field failure could occur

**Interior result.** For each compact subset of a fixed ellipse, the disk inequality of page 12 holds almost everywhere there for every pair $0\le c\le b$ with $b$ sufficiently small.

Enlarge the compact set into a smaller concentric similar ellipse. Work in the first quadrant. By axis symmetry and the $C^2$ bound, there is a common finite $M$ such that
$$
      |\partial_x V_{bc}|\le Mx,\qquad
      |\partial_y V_{bc}|\le My .
$$
The two derivatives are nonpositive for small enough $b$: the corresponding pure second derivatives of $W_\Omega$ are bounded above by strictly negative constants there. Integrate from the relevant symmetry axis. This reasoning includes points arbitrarily near either axis.

At a differentiability point of $d$ let the closest boundary point be $(X,Y)$. It can be taken in the same quadrant by reflection, and the vector to it is parallel to the outward normal, so $X\ge x$, $Y\ge y$. Since $X^2/a^4+Y^2\le1$,
$$
           -d_x\ge x/a^2,\qquad -d_y\ge y .
$$
Here subscripts are partial derivatives. For $bM\le1/a^2$ each component of the increment gradient lies between the corresponding component of $\nabla d$ and zero. This proves the assertion, also by reflection.

Thus if witnesses with $b\to0$ exist for a fixed ellipse, points of strict gradient excess must escape every compact interior subset. This does not give uniform control in a vanishing strip along the boundary, or at general loads. In particular the small-field test does not prove exact closure of even a short loop.

\newpage

# An interior formula

For bounded continuous data and a half-harmonic function $g$ in the ball $B_l(0)$ use
$$
 g(x)=\frac{\sqrt{l^2-|x|^2}}{\pi^2}
     \int_{|z|>l}
       \frac{g(z)}{\sqrt{|z|^2-l^2}\,|x-z|^2}\,dz .
$$
See Bucur, Definition 1.8 and Theorem 2.10, at dimension two and order one half. For continuous bounded distributional solutions as used here one may first convolve with a smooth mollifier, apply the formula on strictly interior balls, and take the uniform limit. We only need balls with closures in the equation region.

The integrable singularity at the sphere and integrable decay at infinity permit interior differentiation of any fixed order. In particular the $C^2$ norm on a smaller concentric ball is bounded by a constant times the global uniform norm of the exterior data. This proves the regularity estimate used on page 16.

We also use smoothness where $AU_h=h$. On smaller balls subtract a multiple of the explicit ball torsion to obtain the homogeneous equation. Alternatively use the Poisson formula on bounded difference quotients inside the constant-source region.

For odd data in the first coordinate, evaluating on the positive horizontal axis at $(t,0)$ pairs $z=(X,Y)$ and $(-X,Y)$. The factor replacing the last inverse square in the half-plane $X>0$ is
$$
                 \frac{4Xt}{|z-(t,0)|^2|z+(t,0)|^2}.
$$
Thus data nonnegative on the right give a lower estimate by retaining only a portion of that half-plane. This elementary quantitative observation will distinguish a family of algebraic ovals from the proposed ellipses.

\newpage

# A family that fails return

**Proposition.** With the same dynamics, the universal return assertion fails for
$$
         \Omega_\epsilon=\{(x,y): \tfrac34 x^4+\epsilon x^2+y^2<1\},
                   \qquad 0<\epsilon\le1/20000 .
$$
The boundary is analytic with positive curvature by the gradient and Hessian of its defining polynomial. The film contains the disk of radius $0.9$ and is contained in the disk of radius $1.2$: use $x^2+y^2<1+(1-\epsilon)x^2-3x^4/4$ for the latter.

Fix $h=1/4$ and let $U=U_h$. The larger disk torsion gives $U\le (1/4)(2/\pi)1.2<0.2$ by comparison. Thus the ball of radius $1/2$ is off contact since there $d\ge0.4$.

A lower barrier is
$$
                  U(z)\ge \tfrac18(0.9^2-|z|^2)_+ .
$$
To see this, the unscaled positive part $p$ satisfies $Ap\le2$ inside the small disk. In the integral for $A$ with factor $1/(2\pi)$, for displacements $v$ of size below one bound $p(z)-p(z+v)$ above by $2z\cdot v+|v|^2$, using symmetric exclusion at zero. The linear term cancels and the quadratic costs one. The tail costs at most one by $0\le p\le1$.

The proposed barrier lies below the obstacle since $p/8\le0.9-|z|$ in the disk. Wherever it strictly exceeds $U$, the latter solves $AU=1/4$. The comparison follows by testing a positive excess truncated by an arbitrarily small constant, or at a positive interior maximum of the difference.

\newpage

# A necessary axial slope fails

By reflection order, $g=-\partial_x U$ is nonnegative on the right and odd in $x$. It is bounded by one. Apply page 18 on the radius-$1/4$ ball to
$$
          \frac{U(z-\delta e_1)-U(z+\delta e_1)}{2\delta}
$$
for small positive $\delta$, then pass to the limit by dominated convergence. These functions have the required symmetry and sign and solve the homogeneous equation there. Integrating by parts in $X$ along horizontal lines gives
$$
 \int_{X>0,\ 1/4<Y<1/2} Xg(X,Y)\,dX\,dY
  =\int_{X>0,\ 1/4<Y<1/2} U(X,Y)\,dX\,dY\ge\frac{31}{6400},
$$
by restricting the right integral to $0<X<1/2$ and using page 19. For $0<t<0.01$, the Poisson formula gives
$$
 \frac{g(t,0)}t\ \ge\
 \frac{4(0.24)}{10(1.2)(2.2)}\frac{31}{6400}
                 =\frac{31}{176000}>\frac1{10000}.
$$
Use $\pi^2<10$ and $(1.21)^4<2.2$ for the product bound.

At the origin the only nearest boundary points are the two poles (minimize $1+(1-\epsilon)X^2-3X^4/4$ on the boundary, whose horizontal intercepts have magnitude greater than one). For small $t>0$ the upper foot has abscissa $X$ satisfying $t=(1-\epsilon)X-3X^3/2$ by minimizing squared distance. It varies smoothly from zero, and the opposite foot is its reflection. Thus
$$
      \lim_{t\downarrow0} \frac{-d_x(t,0)}t
                   =\frac{\epsilon}{1-\epsilon}\le\frac1{19999}.
$$
Here the derivative is along the axis, from $(t-X)/d(t,0)$.

\newpage

# Finishing the counterexample

The test $d-2U\in K$ would give $|\nabla U|^2\le\nabla d\cdot\nabla U$ almost everywhere. Although the distance is nonsmooth across the axis, the upper foot near the origin varies smoothly on the upper side: its scalar minimization has strictly positive second derivative at the pole, the other local minimum is excluded by reflection, and all remote candidates have a fixed excess at zero by compactness.

Thus take the limit from above at small $(t,0)$, using continuity on that side and smoothness of $U$. By symmetry $U_y(t,0)=0$. We get
$$
                      g(t,0)^2\le -d_x(t,0)g(t,0),
$$
contrary to page 20. Therefore the single pair $b=1/4,c=0$ already violates the criterion. Some finite peaks and excursions must fail exact return.

## A coefficient that matters

For this positive-curvature family we deliberately take the quartic coefficient $3/4$. With coefficient one and a positive added quadratic term the horizontal intercept would be **less** than one, so the closest-foot argument at the origin would no longer apply. For $3/4$, the radius-squared on the boundary is a concave quadratic in $X^2$ with endpoint values one and strictly more than one. Only the poles minimize it.

For comparison the same axial ratio for a genuine ellipse of semiaxes $a,1$ is $1/(a^2-1)$. One cannot send this to zero by taking very large $a$ while retaining the bounding disks on page 19. The negative result for the ovals gives no negative answer for ellipses.

\newpage

# Certifying a strict violation

The checker **barriers.py** accepts trial data for two rational loads $b>c\ge0$, semiaxis $a>1$ rational, and two rational interior points $P,Q$. It does not integrate a field cycle. The building blocks on the plane are
$$
       p_h(x)=h(h^2+|x|^2)^{-3/2},\qquad
       A p_h(x)=(2h^2-|x|^2)(h^2+|x|^2)^{-5/2}.
$$
Indeed $p_h/(2\pi)$ is the Poisson kernel of the upper half-space, with multiplier $e^{-h|\xi|}$. Differentiate with respect to height with a minus sign. Translated terms have positive rational coefficients and heights and rational centers strictly inside the ellipse.

For each nonzero load $s$ propose two sums of these terms, subtracting a positive constant for the lower function $l$ and adding one for the upper function $u$. The sufficient tests are:

* Wherever $l\ge0$ require strict interior location, $|\nabla l|<1$ and $Al<s$.
* Throughout the closed ellipse require $Au>s$ or $u>d$.

The lower function is negative on the boundary. Checking it in a square containing the ellipse suffices: projection of any exterior point to the closed ellipse decreases the distances to all interior centers. Consequently $l_+\in K$ and $l_+\le d$.

These inequalities give $l_+\le U_s\le u$. In the positive set of $l-U_s$, $U_s<d$ and $A(l-U_s)<0$. A positive maximum there is impossible. For the upper comparison use $(U_s-u)_+$ as an energy test; on its support $u<d$ wherever the test is positive and $AU_s\le s$. Constants drop out of all whole-space energy differences. At zero load use the exact zero solution.

\newpage

# A check involving just two points

For a unit vector $n$ and an interior point $x$ the supporting-line gap
$$
           \sqrt{a^2 n_1^2+n_2^2}-n\cdot x
$$
bounds $d(x)$ above. Its minimum over all directions equals $d(x)$ by inclusion of centered balls in all supporting half-planes. At $Q$ use the smallest certified upper endpoint over a finite set of directions. At $P$ propose a positive radius $r$; verify that the full circle of that radius centered at $P$ is strictly inside. Convexity then gives $d(P)\ge r$.

With verified point bounds $L_s\le U_s\le V_s$, the acceptance test is
$$
 \begin{aligned}
 & r-\overline d(Q)-2[V_b(P)-L_c(P)]\\
 &\quad +2[L_b(Q)-V_c(Q)]>|P-Q|.
 \end{aligned}
$$
Page 12 shows this would disprove the assertion. The direction of each enclosure matters, since both the load difference and the point difference are signed.

The code uses ball arithmetic, recursively subdividing the square $[-a,a]^2$. It may skip boxes strictly outside the ellipse. Every other accepted box must satisfy both barrier tests by strict inequalities. To establish $u>d$ there, a single one of the sampled supporting-line gaps below the lower enclosure for $u$ suffices at interior points. Angular intervals for the circle at $P$ cover a full turn with no sampling gaps.

If subdivision or precision is inadequate the check fails. This is inconclusive. The optional bounds-only mode stops after the barriers and explicitly does not certify a memory violation.

\newpage

# Why strict failures admit finite data

Solutions vary continuously in the load by energy continuity and common Lipschitz bounds. They also vary uniformly with the axes: solutions increase under domain inclusion by the min–max tests of page 7, and on $\lambda\Omega$ the solution is $\lambda U_s(\cdot/\lambda)$ by homogeneity. Nearby ellipses can be sandwiched between close dilates. Distances vary uniformly as well. Thus a strict violation persists for rational parameters and points, with sufficiently accurate distance bounds.

Here is why the barriers can be made arbitrarily tight for a fixed positive load. Take small positive $\eta$, shrink the solution slightly by the dilation just described and convolve with a nonnegative smooth compactly supported mollifier of sufficiently small radius. The resulting smooth $v\ge0$ is supported strictly inside, is 1-Lipschitz and can approximate $U_s$ uniformly within $\eta/8$.

Require also $Av\le s$ on $\{d\ge\eta/2\}$ and $Av=s$ on $\{d-U_s\ge\eta/2\}$. These follow by choosing dilation and mollification small enough: the first compact set stays inside the smaller film and the second stays strictly off contact, also throughout the mollifier neighborhoods. Use the distributional equations and translation invariance.

Now use $(1-\delta)v-\eta$ and $(1+\delta)v+\eta$ with $\delta>0$ small. Where the former is nonnegative we have $d\ge\eta/2$, a strict gradient bound and strict source inequality. Where the latter is at most $d$ we have $d-U_s\ge\eta/2$ and the strict upper source inequality.

Finally approximate $v$ by convolution with $p_h/(2\pi)$ for small $h>0$, then positive quadrature over its compact source support. This approximates function, gradient and $A$-image uniformly on the square: $Av$ is continuous and bounded by smoothness and the symmetric integral formula. Rational perturbations preserve the strict tests. Compactness and strict margins allow finite subdivisions, angular resolution and precision. This is an existence argument, not a cost estimate.

\newpage

# Tests and numerical limits

**Barrier test.** For $a=5/4$, $b=1/10$, $c=1/20$, the supplied trial gives at the origin the bounds $0.029$ and $0.543334$ for $U_b$ (upper end rounded up). The two barrier checks each visited 549 boxes at 128 bits. The proposed point pair did not pass the strict excess test. Replacing the lower amplitude at $b$ by $1/2$ or the upper amplitude by $1/100$ also failed the respective barrier checks.

Direct radial and angular quadrature of the singular integral for 12 source evaluations in **audit.py** agreed with page 22 to within $1.3\cdot10^{-11}$. This floating point check tests the normalization; the analytic kernel formula is used in the interval program.

**Exploration.** The separate **scan.py** works on a periodic square of side eight at 192 and 320 grid points per direction. It applies the Fourier multiplier $|\xi|$ and takes accelerated projected steps for the static energies. The pointwise projection clips to $[0,d]$. We used 300 steps per nonzero load.

The test used aspect ratios $1,1.25,2,3$ and loads $0,0.25,0.5,1,2,3$. Across the tested grid offsets, secant slopes of the static expressions did not exceed one by more than $10^{-11}$. This scale is not significant: the largest discrepancy at the disk center versus page 15 exceeded $10^{-3}$ and was below $0.0011$.

Periodization, finite iteration, mesh error and sampling of directions all prevent a continuum inference. Saturated pieces themselves give unit slopes. A value close to one in a numerical search can therefore be uninformative. The analytic results neither require nor establish the accuracy of this scan.

\newpage

# Related work and remaining question

* Barrett and Prigozhin, [Electric field formulation for thin film magnetization problems](https://arxiv.org/abs/1204.1609v1), especially the disk solution in Section 4, and Barrett, Prigozhin and Sokolovsky, [Transport current and magnetization problems for thin type-II superconducting films](https://arxiv.org/abs/1305.2101v1), Section 2 for the nonlocal stream formulation.
* Mikitik and Brandt, [Analytic solution for the critical state in superconducting elliptic films](https://arxiv.org/abs/cond-mat/9902186v1). The authors describe the general elliptic solution as approximate, distinguishing the disk and long strip limits. We do not assume their front ansatz.
* Rachinskii, [On geometric conditions for reduction of the Moreau sweeping process to the Prandtl–Ishlinskii operator](https://arxiv.org/abs/1611.07099v2), Theorem 1, gives related sufficient conditions in a polyhedral setting. Here the comparison is for a specific single-loop protocol in a nonlocal continuum model.
* Safdari, [Nonlocal equations with gradient constraints](https://arxiv.org/abs/2106.02653v1), for the relation with obstacle problems. Our ramp argument uses the symmetric quadratic form and constant source directly.
* Abatangelo, Jarohs and Saldaña, [Fractional Laplacians on ellipsoids](https://arxiv.org/abs/2005.09514v3), Theorem 1.1. Bucur, [Green function for the ball in the fractional Laplace framework](https://arxiv.org/abs/1502.06468v4), Theorem 2.10.

We found no prior formulation or resolution of the precise all-ellipses question. A proof may use the static test for every load pair or another route. A disproof must use an actual ellipse and the exact law, not a different rounded shape, anisotropic threshold, finite power law or repeated-cycle steady state.
