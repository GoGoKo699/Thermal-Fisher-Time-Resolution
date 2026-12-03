# A sharp shot law at fixed bandwidth

[Model](model.md) · [Unrestricted spectra](unrestricted-spectrum.md)

A known frequency bound lets short-time data determine the Fisher information to arbitrarily small error. The cost is a slow improvement with the number of shots. The constant in that rate comes from the nearest pole of the thermal filter.

## Result

Use the [binary correlation model](model.md). Fix positive inverse temperature $`\beta`$, bandwidth $`B`$, and evolution cap $`T`$. Each of the $`N`$ shots uses a fresh Gibbs copy. The estimator may choose its time in $`[0,T]`$ using all previous outcomes. Let $`R_N`$ be the minimax additive error radius at success probability $`3/4`$ for the normalized SLD Fisher information. The promise is that the probe couples only transitions with absolute frequency in $`[0,B]`$.

```math
\begin{aligned}
\rho
  &=1+2\left(\frac{\pi}{\beta B}\right)^2
    +\sqrt{\left[1+2\left(\frac{\pi}{\beta B}\right)^2\right]^2-1},\\
\lim_{N\to\infty}\frac{\log(1/R_N)}{\log N/\log\log N}
  &=\frac{\log\rho}{4}
   =\frac12\mathrm{asinh}\left(\frac{\pi}{\beta B}\right).
\end{aligned}
```

All logarithms are natural. The limit holds with $`T`$ fixed, and the constants and onset of the asymptotic law can depend on $`T`$. The same limit holds under the stronger promise that the full Hamiltonian has spectral width at most $`B`$, with dimension finite and unrestricted across instances.

Write $`\mu`$ for the probability distribution of absolute probe transition frequencies. The binary shot at time $`t`$ has mean $`C(t)=\int\cos(t\omega)\,d\mu(\omega)`$. Define

```math
\phi(x)=\left[\frac{\tanh(\beta\sqrt{x}/2)}{\beta\sqrt{x}/2}\right]^2,
\qquad \phi(0)=1,
\qquad \mathcal J(\mu)=\int\phi(\omega^2)\,d\mu(\omega).
```

Here $`\mathcal J=J/\beta^2`$. The analytic continuation of $`\phi`$ is meromorphic in $`x`$ because the corresponding function of $`\sqrt{x}`$ is even. Its poles are double, at $`x=-((2j+1)\pi/\beta)^2`$ for $`j=0,1,\ldots`$.

## Estimator using only times in the window

Choose an integer $`m`$, set $`h=T/m`$, and take $`m`$ large enough that $`hB\lt\pi`$. Use the cosine coordinate

```math
\delta_h=1-\cos(hB),\qquad
y_h(\omega)=\frac{2(1-\cos(h\omega))}{\delta_h}-1,\qquad
V_h(y)=\frac{1}{h^2}\arccos^2\left(1-\frac{\delta_h(1+y)}{2}\right).
```

On the frequency interval, $`y_h`$ maps onto $`[-1,1]`$ and $`V_h(y_h(\omega))=\omega^2`$. Let $`\mathcal E_r`$ be the closed Bernstein ellipse with foci $`-1,1`$ and boundary parametrized by $`y=(z+z^{-1})/2`$ with $`|z|=r`$. For fixed $`1\lt r\lt\rho`$, the map $`V_h`$ is analytic on a neighborhood of $`\mathcal E_r`$ for small $`h`$. Indeed, $`\arccos^2(1-u)=2u+O(u^2)`$ is analytic near $`u=0`$. This follows by analytic inversion of the power series of $`1-\cos\sqrt{v}`$ in $`v`$, whose derivative at zero is $`1/2`$. Consequently $`V_h`$ tends uniformly on $`\mathcal E_r`$ to $`B^2(1+y)/2`$. The first pole of $`\phi(B^2(1+y)/2)`$ has $`y=-1-2(\pi/(\beta B))^2`$ and sits on $`\mathcal E_\rho`$. The other poles are further to the left. Thus $`\phi(V_h(y))`$ is analytic and uniformly bounded on $`\mathcal E_r`$ for sufficiently small $`h`$.

Let $`Q_m`$ be its degree-$`m`$ Chebyshev truncation. The coefficient bound follows by applying the Cauchy integral formula on $`|z|=r`$ to $`\phi(V_h((z+z^{-1})/2))`$. Each coefficient is $`O(r^{-j})`$ at degree $`j`$, uniformly in $`h`$, so

```math
\sup_{\omega\in[0,B]}
|\phi(\omega^2)-Q_m(y_h(\omega))|
\le K_r r^{-m}.
```

For each $`m`$, the coefficients depend on known parameters. Expand the polynomial in cosines,

```math
Q_m(y_h(\omega))=\sum_{j=0}^m a_j\cos(jh\omega),
\qquad L_m=\sum_{j=0}^m |a_j|\le (K m^2)^m.
```

To see the norm bound, view $`y_h(\omega)`$ as a Laurent polynomial in $`e^{ih\omega}`$. Its coefficient $`\ell_1`$ norm is $`O(1/\delta_h)=O(m^2)`$. This norm is submultiplicative. The Chebyshev recurrence $`T_{j+1}=2yT_j-T_{j-1}`$ bounds the norm of $`T_j(y_h)`$ by $`(2\|y_h\|_1+1)^j`$. Combining this with the Chebyshev coefficient bound and folding symmetric Laurent coefficients into cosines gives the stated estimate.

On each shot choose $`j`$ with probability $`|a_j|/L_m`$, use time $`jh\le T`$, and return $`L_m\mathrm{sgn}(a_j)Y`$, where $`Y`$ is the binary outcome. Average the outputs. The estimator has expectation $`\int Q_m(y_h(\omega))\,d\mu(\omega)`$ and variance at most $`L_m^2/N`$. The zero-time term may also be evaluated exactly since $`C(0)=1`$. Chebyshev's inequality gives a radius of at most $`K_r r^{-m}+2L_m/\sqrt N`$ at success probability $`3/4`$. Using numerical coefficients with total absolute error $`O(r^{-m})`$ changes only the constants in this bound, since $`|C(t)|\le1`$.

For any fixed $`0\lt\eta\lt1`$, choose

```math
m=\left\lfloor \frac{(1-\eta)\log N}{4\log\log N}\right\rfloor.
```

The statistical term is $`N^{-\eta/2+o(1)}`$ and the polynomial bias is at most $`K_r r^{-m}`$. Hence the limit inferior of $`\log(1/R_N)/(\log N/\log\log N)`$ is at least $`(1-\eta)\log r/4`$. Let $`r`$ increase to $`\rho`$ and $`\eta`$ decrease to zero.

## Converse for adaptive time choices

### A pair of positive spectra

For $`k=m+1`$, push the signed measure $`\cos(k\theta)\,d\theta/\pi`$ on $`[0,\pi]`$ forward by $`\omega=B\cos(\theta/2)`$. Each signed part has mass $`1/\pi`$. Normalize them to probability measures $`\mu_+,\mu_-`$. They agree on $`\omega^{2j}`$ for $`0\le j\le m`$. In the angle variable each such moment is a polynomial of degree $`j`$ in $`\cos\theta`$, orthogonal to $`\cos(k\theta)`$.

The difference of Fisher targets is proportional to the $`k`$th cosine coefficient of $`\phi(B^2(1+\cos\theta)/2)`$. To obtain its size, define

```math
F(z)=\phi\left(\frac{B^2}{2}\left(1+\frac{z+z^{-1}}{2}\right)\right).
```

By symmetry in $`z`$ and $`z^{-1}`$, the cosine integral with normalization $`d\theta/\pi`$ equals the Laurent coefficient

```math
b_k=\frac{1}{2\pi i}\oint_{|z|=1} F(z)z^{-k-1}\,dz.
```

On moving the contour to a fixed radius $`s\gt\rho`$ below the next outer pole, the only crossed pole is the double pole $`z=-\rho`$. The inner reciprocal poles are outside the deformation annulus. If $`c_{-2}`$ and $`c_{-1}`$ are the two principal Laurent coefficients of $`F`$ at $`-\rho`$, then

```math
b_k
=(k+1)c_{-2}(-\rho)^{-k-2}
 -c_{-1}(-\rho)^{-k-1}
 +O(s^{-k}).
```

The derivative of the inner map at $`-\rho`$ is nonzero, so $`c_{-2}\ne0`$. It follows that $`|b_k|=\Theta(k\rho^{-k})`$ for all sufficiently large $`k`$. Each of the two probability measures can be replaced by a finite positive spectrum preserving all its even moments through $`2m`$ and its Fisher target. Indeed, the vector of these integrals excluding the constant moment is in the convex hull of the compact curve $`(\omega^2,\ldots,\omega^{2m},\phi(\omega^2))`$. Carathéodory's theorem gives a representation with at most $`m+2`$ atoms.

### The binary records stay close

Set $`\omega_*=\min\{B,\pi/(2T)\}`$ and mix a weight $`1/2`$ at this common frequency into each finite spectrum. The Fisher gap is still of order $`m\rho^{-m}`$. Denote their probabilities of the output $`Y=-1`$ at time $`t`$ by $`p_t,q_t`$. For some constant $`c\gt0`$ and every $`0\lt t\le T`$, the common atom gives $`q_t\ge c t^2`$ and $`1-q_t\ge1/4`$. Moment cancellation in the degree-$`2m+1`$ Taylor expansion of $`\cos(t\omega)`$, with a uniform Lagrange remainder, gives

```math
|p_t-q_t|\le\frac{(Bt)^{2m+2}}{(2m+2)!}.
```

Bernoulli relative entropy is bounded by the chi-square divergence $`(p_t-q_t)^2/(q_t(1-q_t))`$. This also gives a uniform bound near zero because the numerator vanishes faster than $`t^2`$. The two outcomes are identical at zero. Thus for a constant $`K`$ depending only on fixed parameters,

```math
\sup_{0\le t\le T}D_{\rm KL}(\mathrm{Ber}(p_t)\,\|\,\mathrm{Ber}(q_t))
\le
K\frac{ B^{4m+4}T^{4m+2}}{[(2m+2)!]^2}
=\exp[-4m\log m+O(m)]
```

where the equality describes the asymptotic size of the displayed upper bound. Conditional on a given history, an adaptive policy uses the same time-selection rule in both models. The KL chain rule therefore bounds the divergence of whole transcripts by $`N`$ times this supremum, including for randomized policies. Take

```math
m=\left\lceil \frac{(1+\eta)\log N}{4\log\log N}\right\rceil
```

for fixed $`\eta\gt0`$. The transcript divergence tends to zero. Pinsker's inequality implies that the two transcripts have total variation tending to zero. An estimator with radius strictly below half the Fisher gap on both models would yield a pointwise test with success probability at least $`3/4`$ by choosing the closer target. The two-point testing bound precludes this for sufficiently large $`N`$. This gives a radius lower bound of order $`m\rho^{-m}`$. Letting $`\eta`$ decrease to zero yields the matching limit superior.

## Realizing the lower bound with finite Gibbs systems

A finite frequency law with weights $`w_j\gt0`$ and frequencies $`\omega_j`$ is realized by a direct sum of qubit blocks with $`H_j=c_j I+\omega_j Z/2`$ and probe $`A=\bigoplus_j X`$. Taking $`c_j=\beta^{-1}\log[2\cosh(\beta\omega_j/2)/w_j]`$ makes the Gibbs occupation of block $`j`$ exactly $`w_j`$. Splitting a weight across blocks of the same frequency makes the two model dimensions equal if needed. The first projective outcome in each block is uniform. Conditional on that outcome, the binary product is distributed according to the cosine response at the block frequency, independently of the first sign. Thus even saving both measurement outcomes gives no extra distinguishing information on these instances.

For the full Hamiltonian bandwidth promise, take $`c_j=0`$ and use multiplicities to approximate the desired weights. If $`Z_j=2\cosh(\beta\omega_j/2)`$, choose block fractions proportional to $`w_j/Z_j`$ and round them to integer multiplicities whose sum is a common total $`M`$ for the two models. The resulting Gibbs weights converge in $`\ell_1`$ as $`M`$ grows, and all energies lie in $`[-B/2,B/2]`$. Choose the weight error to be $`o(1/N)`$ and also $`o(m\rho^{-m})`$. The first error changes the transcript by $`o(1)`$ in total variation by sequential coupling, uniformly over time choices. The second changes the target gap only by a relative $`o(1)`$. The stronger bandwidth promise therefore preserves the lower bound.

For small target error $`\epsilon`$, inversion of the sharp radius law gives

```math
\log N_{\min}(\epsilon)
\sim\frac{4}{\log\rho}\log(1/\epsilon)\log\log(1/\epsilon).
```

At fixed positive $`T`$, any finite known bandwidth therefore permits eventual recovery, while the shot requirement grows faster than any power of $`1/\epsilon`$. This bound uses the fresh-copy, binary-correlation interface defined in the [model](model.md).


## Transfer to free Ramsey data

In a thermal dephasing experiment, the free binary Ramsey mean is its visibility. A finite difference of its log visibility gives a weighted cosine mean that supports the same polynomial construction. The [one-contact phase bridge](ramsey-phase-bridge.md) gives the transfer identity and the corresponding shot law.
