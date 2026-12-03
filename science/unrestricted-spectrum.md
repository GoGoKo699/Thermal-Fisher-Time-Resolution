# The time limit with unrestricted spectra

[Model](model.md) · [Known finite bandwidth](finite-bandwidth.md)

Use one fresh Gibbs copy per shot, a known inverse temperature $`\beta`$, and an interrogation time $`t\in[0,T]`$. Let $`R_N(T)`$ be the smallest additive error achieved with probability at least $`3/4`$ uniformly over the model, using at most $`N`$ shots. The target is the normalized SLD Fisher information $`J/\beta^2`$. With no bound on the frequencies or on the dimension of the finite Gibbs system, there are absolute constants $`c,C\gt0`$ such that, for $`N\ge1`$ and $`T\ge0`$,

```math
c\max\left\{N^{-1/2},(1+\tau)e^{-\pi\tau}\right\}
\le R_N(T)\le
C\max\left\{N^{-1/2},(1+\tau)e^{-\pi\tau}\right\},
\qquad \tau=T/\beta.
```

The lower bound includes randomized protocols that choose each time from the earlier outcomes. The two terms come from distinct restrictions. Each copy returns a bounded random outcome, and times beyond the cap carry information that short-time outcomes can conceal uniformly over finite systems.

## Estimator and time kernel

Work in dimensionless variables $`u=t/\beta`$ and $`x=\beta\omega`$, and write $`\mu`$ for the spectral probability measure on $`x\ge0`$. Its cosine transform $`C(u)=\int\cos(ux)\,d\mu(x)`$ is the mean of a shot. Set $`k(x)=[\tanh(x/2)/(x/2)]^2`$ with $`k(0)=1`$. The [spectral identity](model.md) gives

```math
\frac{J}{\beta^2}=\int k(x)\,d\mu(x)=\int_{\mathbb R}q(u)C(u)\,du,
\qquad q=p*p,\qquad p(u)=\frac{2}{\pi}\log\coth\!\left(\frac{\pi|u|}{2}\right).
```

Write $`Q(\tau)=\int_{|u|\gt\tau}q(u)\,du`$. Draw independent $`u_j`$ from $`q`$ and run a shot at physical time $`\beta|u_j|`$ whenever $`|u_j|\le\tau`$. Record the outcome $`Y_j\in\{-1,1\}`$ on those draws and put $`Y_j=0`$ on skipped draws. Use

```math
\widehat I=\frac{1}{N}\sum_{j=1}^N Y_j.
```

Evenness of $`C`$ gives expectation $`\int_{|u|\le\tau}q(u)C(u)\,du`$. The omitted part has magnitude at most $`Q(\tau)`$, and Hoeffding’s inequality gives an $`O(N^{-1/2})`$ fluctuation with probability at least $`3/4`$. This estimator uses at most $`N`$ Gibbs copies and bounds mean evolution per proposed draw by $`\beta\int |u|q(u)\,du=O(\beta)`$.

To generate $`u_j`$, sum two independent draws from $`p`$. The identity $`\log((1+z)/(1-z))=2\sum_{\ell\ge0}z^{2\ell+1}/(2\ell+1)`$ for $`0\le z\lt1`$ shows that $`p`$ is a mixture of symmetric Laplace densities. Choose a positive odd $`d`$ with probability $`8/(\pi^2 d^2)`$, then draw from the Laplace distribution of rate $`\pi d`$.

To find the asymptotic tail, set $`a(u)=e^{-\pi|u|}`$ and $`p=(4/\pi)a+r`$. Expanding the logarithm at large $`|u|`$ gives $`r(u)=O(e^{-3\pi|u|})`$. At zero $`r`$ has only a logarithmic singularity. Therefore $`r(u)e^{\pi|u|}`$ belongs to both $`L^1`$ and $`L^2`$. The first norm bounds $`|a*r|(u)`$ by a constant times $`a(u)`$. For $`r*r`$, multiply the integrand by $`e^{\pi|u|}`$, use $`|u|\le|u-v|+|v|`$, and apply Cauchy–Schwarz to bound the result by $`\|r(\cdot)e^{\pi|\cdot|}\|_2^2`$. Direct integration gives $`(a*a)(u)=(|u|+1/\pi)e^{-\pi|u|}`$. Consequently

```math
q(u)=\frac{16}{\pi^2}|u|e^{-\pi|u|}+O(e^{-\pi|u|}),\qquad
Q(\tau)=\frac{32}{\pi^3}\tau e^{-\pi\tau}+O(e^{-\pi\tau}).
```

Because $`Q`$ is positive and continuous, this yields $`Q(\tau)=\Theta((1+\tau)e^{-\pi\tau})`$ on the full half-line.

## Lower bound from missing times

Fix a smooth, nonnegative, even function $`h`$ supported on $`[-1/2,1/2]`$ with positive integral. The even time function

```math
F_\tau(u)=h(u-\tau-1)+h(u+\tau+1)
```

vanishes on the allowed interval $`[-\tau,\tau]`$. With the Fourier convention $`\widehat\nu(u)=\int e^{iux}\,d\nu(x)`$, its inverse is the real, even signed measure

```math
d\nu_\tau(x)=2\cos((\tau+1)x)\check h(x)\,dx,\qquad
\check h(x)=\frac{1}{2\pi}\int e^{-ivx}h(v)\,dv.
```

This measure has zero total mass and total variation at most $`M=2\|\check h\|_1`$, independent of $`\tau`$. Take its positive and negative parts divided by $`M`$, fill each to unit mass by the same atom at zero, and fold to $`x\ge0`$. The resulting probability measures $`\mu_+`$ and $`\mu_-`$ obey $`C_+(u)-C_-(u)=F_\tau(u)/M`$. Their targets differ by

```math
\Delta_\tau=\frac{1}{M}\int_{\mathbb R}q(u)F_\tau(u)\,du
\ge c_0(1+\tau)e^{-\pi\tau}.
```

For the last bound, the positive-time bump lies between $`\tau+1/2`$ and $`\tau+3/2`$. On that interval use $`q\ge (16/\pi^2)(a*a)`$, which follows from $`\log((1+z)/(1-z))\ge2z`$ for $`0\le z\lt1`$.

### Finite-system witnesses

Fix any accuracy $`\eta\gt0`$. For each measure, move the tail above a finite $`L`$ to zero. Moving a tail of mass $`b`$ changes any cosine expectation by at most $`2b`$ and the target by at most $`b`$. Next, divide $`[0,L]`$ into intervals of length at most $`s`$ and move each interval’s mass to a chosen point in it. The cosine expectations then change by at most $`\tau s`$ uniformly over the allowed times. The target change is at most the modulus of continuity of $`k`$ on $`[0,L]`$ at $`s`$. Choose $`L`$ and then $`s`$ so both approximations are accurate to $`\eta`$ for the target and uniformly for the means.

A finite law with atoms $`x_i`$ and positive weights $`w_i`$ is a Gibbs experiment. On block $`i`$, set $`H_i=c_i I+(x_i/2\beta)Z`$, with $`c_i=\beta^{-1}\log(2\cosh(x_i/2)/w_i)`$, and use $`A=\bigoplus_i X`$. The block Gibbs weight is exactly $`w_i`$, its $`A`$ mean is zero, and its binary autocorrelation has mean $`\cos(ux_i)`$. Splitting a positive weight across duplicate blocks leaves the spectral law unchanged and permits equal dimension for the two witnesses.

For any allowed time, the two finite witnesses have single-shot total variation at most $`\eta`$, since each approximates one of two identical ideal means to accuracy $`\eta`$. Couple the protocols with the same internal random seed and maximal couplings of the outcomes as long as the two histories agree. Until a disagreement, they choose the same next time. A union bound gives full transcript total variation at most $`N\eta`$. Choose $`\eta\le\min\{\Delta_\tau/4,1/(4N)\}`$. The finite witnesses then still have a target gap of at least $`\Delta_\tau/2`$ and transcript total variation at most $`1/4`$. A uniform error radius below half the gap at confidence $`3/4`$ would give a binary test with error at most $`1/4`$ under each witness. The minimum average testing error is at least $`(1-1/4)/2=3/8`$. This proves the time-dependent lower bound while allowing only finite systems.

## Lower bound from a finite number of shots

Use the two-point spectral laws $`\mu_\alpha=(1-\alpha)\delta_0+\alpha\delta_2`$ for $`\alpha_\pm=1/2\pm a_0/\sqrt N`$, with a sufficiently small absolute $`a_0\gt0`$. Their targets differ by $`2a_0[1-k(2)]/\sqrt N`$. At dimensionless time $`u`$ the probability of outcome $`-1`$ is $`\alpha d(u)`$, where $`d(u)=(1-\cos(2u))/2\in[0,1]`$. If $`d(u)=0`$ both records are deterministic. Otherwise the relative entropy of the two Bernoulli records is bounded by their chi-squared divergence, which is at most

```math
\frac{(\alpha_+-\alpha_-)^2d(u)^2}{\alpha_-d(u)(1-\alpha_-d(u))}
\le16(\alpha_+-\alpha_-)^2.
```

The adaptive chain rule gives an $`O(a_0^2)`$ relative entropy between transcripts, since the time-selection procedure given a history is shared. Pinsker’s inequality gives total variation at most $`1/4`$ with a suitable fixed $`a_0`$. The same testing reduction gives the $`N^{-1/2}`$ lower bound. Both two-point laws are already finite Gibbs experiments.

## Resource consequence

For small target error $`\varepsilon`$, the minimum cap, optimized over shot count, satisfies

```math
T_{\min}(\varepsilon)=\frac{\beta}{\pi}
\left[\log(1/\varepsilon)+\log\log(1/\varepsilon)+O(1)\right].
```

Indeed, if $`b=\pi T/\beta`$, the time term is of order $`(1+b)e^{-b}`$. Setting $`b=\log(1/\varepsilon)+\log\log(1/\varepsilon)+d`$ makes that term of order $`\varepsilon e^{-d}`$ for bounded $`d`$. Above the required cap by a sufficiently large constant times $`\beta`$, order $`\varepsilon^{-2}`$ shots suffice, and the shot lower bound shows this order is necessary. The finite-bandwidth case has a different relation between time and shot count.
