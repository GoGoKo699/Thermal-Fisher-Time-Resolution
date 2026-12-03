# Interpreting the time and copy bounds

[Scientific map](README.md) · [Unrestricted spectrum](unrestricted-spectrum.md) · [Finite bandwidth](finite-bandwidth.md)

## Time needed at a target precision

Without a bandwidth promise, the time term in the risk is proportional to a positive kernel tail. A fixed maximum duration leaves an ambiguity even in the limit of unlimited shots, when the dimension is unrestricted. To reach normalized additive error $`\varepsilon\to0`$, the minimax transition occurs at

```math
T_{\min}(\varepsilon)=\frac{\beta}{\pi}\left[\log(1/\varepsilon)+\log\log(1/\varepsilon)+O(1)\right].
```

The necessary and sufficient shot order is $`\varepsilon^{-2}`$ once the cap makes the tail of order $`\varepsilon`$ or smaller. The truncated-kernel estimator can draw short times on average even when its late tail determines the maximum duration. Sampling the kernel conditional on the cap, and multiplying the shot by the retained probability mass, gives expected evolution time at most a constant times $`\beta`$ per shot.

## What a spectral promise buys

At fixed finite bandwidth, the correlation is entire and exact values on a short open interval determine the spectrum. Finite binary samples turn that identity into a precision problem. Closely matched low spectral moments yield almost identical short-time data. Their Fisher values can still be much farther apart than their short-time correlators.

For $`B,T,\beta\gt 0`$ fixed, the bandwidth result implies that the minimum copy count for error $`\varepsilon`$ satisfies

```math
\log N_{\min}(\varepsilon)\sim
\frac{2}{\mathrm{arsinh}(\pi/(\beta B))}
\log(1/\varepsilon)\log\log(1/\varepsilon).
```

A narrower band increases the leading constant in the exponent for the achievable precision at fixed copy count. In the limiting commuting case $`B=0`$, every contributing transition has zero frequency and the normalized information is one under the probe assumptions. The stated asymptotic takes each positive $`B`$ and $`T`$ as fixed. Its finite-sample constants can depend on $`BT`$, and it gives no uniform law when the cap changes with the copy count.

## Measurement protocol

The finite-bandwidth protocol forms a trigonometric polynomial approximating the Fisher filter on the allowed band. If its cosine coefficients are $`b_j`$ and its times are $`jh`$, sample index $`j`$ with probability proportional to $`|b_j|`$. Read one probe product at time $`jh`$, multiply by the sign of $`b_j`$ and by the coefficient one-norm, and average the outputs. The expectation equals the approximating polynomial integrated against the unknown spectral law. The coefficient norm controls shot noise, and the approximation error controls bias. The maximum duration is the largest supported time $`mh=T`$.

The operating boundary is one binary readout per fresh Gibbs copy, with one uninterrupted evolution segment in each shot. Additional disclosure of a Hamiltonian description, access to the block label, coherent sequences combining evolution times, or reusable and collective Gibbs measurements defines a different estimation problem. The lower-bound pairs and the numerical checks can be reproduced from the [finite verification route](../verification/README.md).
