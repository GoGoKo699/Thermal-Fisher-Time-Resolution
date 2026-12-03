# From Gibbs autocorrelations to Ramsey phase prediction

The binary Gibbs parity in [the finite-bandwidth theorem](finite-bandwidth.md) has cosine mean $`C(t)=\int\cos(t\omega)\,\mu(d\omega)`$. The free Ramsey bit of a longitudinal Gaussian bath has mean $`e^{-\Gamma(t)}`$. Here $`\mu`$ denotes the bath's unit-mass symmetrized covariance spectrum, supported on $`(0,B]`$, and $`\Gamma(t)=4\int(1-\cos(t\omega))\,\omega^{-2}\mu(d\omega)`$. Each shot uses a fresh thermal bath at known inverse temperature $`\beta`$ and a free evolution time in $`[0,T]`$.

## The cosine moments in the Ramsey data

Taking a centered finite difference of the decay exponent gives the exact identity

```math
\frac{\Gamma((j+1)h)-2\Gamma(jh)+\Gamma((j-1)h)}{4h^2}
=\int w_h(\omega)\cos(jh\omega)\,\mu(d\omega),
\qquad
w_h(\omega)=\frac{2(1-\cos(h\omega))}{h^2\omega^2}.
```

Use the even extension at $`j=0`$ and the known value $`\Gamma(0)=0`$. With $`h=T/(m+1)`$, all data for $`j\le m`$ are available within the time cap. Estimate the exponent at each setting by clipping the empirical Ramsey mean to $`[e^{-2T^2},1]`$ before taking its negative logarithm. The lower end of this interval follows from unit spectral mass and $`1-\cos x\le x^2/2`$.

For a contact at $`0<c<\tau`$ the KMS phase is $`\Phi=\int F(\omega^2)\,\mu(d\omega)`$, with

```math
F(\omega^2)=4\tanh(\beta\omega/2)
\frac{\sin(c\omega)+\sin((\tau-c)\omega)-\sin(\tau\omega)}{\omega^2}.
```

Approximate $`F/w_h`$ in the short-step cosine coordinate from the Fisher proof. Re-expanding the resulting degree-$`m`$ polynomial gives a linear combination of the weighted cosine moments, with coefficient norm at most $`(Cm^2)^m`$ for fixed parameters. The finite difference adds a factor of order $`h^{-2}`$. The nearest pole of $`F`$ in squared frequency is simple, at $`-(\pi/\beta)^2`$. It lies on the same Bernstein ellipse as the first double pole of the Fisher filter.

## Fixed-bandwidth shot law

Let $`N_{\min}(\varepsilon)`$ be the least shot count that gives additive phase error at most $`\varepsilon`$ with probability at least $`3/4`$ uniformly over the bath spectra. At fixed positive $`\beta,B,T`$ and a nondegenerate fixed contact schedule, write $`L=\log(1/\varepsilon)`$. Then

```math
\log N_{\min}(\varepsilon)
=\frac{2}{\operatorname{arsinh}(\pi/(\beta B))}\,L\log L+O(L).
```

The converse uses positive spectra sharing a common atom and matching their low even moments. Moment cancellation keeps the free Ramsey probabilities close at every allowable time, so the same per-shot KL bound applies after every adaptive history. The simple pole keeps the phase difference large enough to match the estimator. At $`\beta=1,B=2\pi,T=1,\tau=0.8,c=0.4`$, the controlled coherence has modulus at least $`e^{-0.32}`$ and $`|\Phi|\le0.64`$ radians, so the principal phase is unambiguous. [Full proof and calibration scope](https://github.com/GoGoKo699/Thermal-Markovian-Resolution/blob/main/science/finite_shot_phase.md) · [Finite verifier](https://github.com/GoGoKo699/Thermal-Markovian-Resolution/blob/main/verification/check_finite_shot_phase.py)
