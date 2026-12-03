# Gibbs response from a binary autocorrelation

[Scientific map](README.md) · [Unrestricted spectrum](unrestricted-spectrum.md) · [Finite bandwidth](finite-bandwidth.md)

## Task and access

Work in units with $`\hbar=k_{\mathrm B}=1`$. A finite-dimensional Hamiltonian $`H`$ and a known inverse temperature $`\beta\gt 0`$ give $`\rho=e^{-\beta H}/\mathrm{Tr}(e^{-\beta H})`$. The probe $`A`$ is a measurable Hermitian reflection with $`A^2=I`$ and $`\mathrm{Tr}(\rho A)=0`$. Consider the rethermalized family $`\rho_g=e^{-\beta(H+gA)}/\mathrm{Tr}(e^{-\beta(H+gA)})`$. Its symmetric logarithmic derivative $`L`$ and Fisher information $`J`$ at $`g=0`$ satisfy

```math
\left.\frac{d\rho_g}{dg}\right|_{g=0}=\frac{\rho L+L\rho}{2},
\qquad J=\mathrm{Tr}(\rho L^2).
```

An experiment can request independent copies of $`\rho`$ and free evolution under $`H`$. One shot measures $`A`$, evolves for a chosen time $`t\in[0,T]`$, then measures $`A`$ again. The supplied record is the product $`Y\in\{-1,1\}`$ of the two outcomes. Times and the final estimator can depend on previous records and external classical randomness. Each shot costs one copy. The experiment can use at most $`N`$ shots. The task is to estimate $`F=J/\beta^2`$ at confidence three quarters uniformly over the allowed finite systems. When bandwidth $`B`$ is given, an allowed probe has $`A_{ij}=0`$ for $`|E_i-E_j|\gt B`$ in an energy basis.

Write $`R_N(T,B)`$ for the infimum over estimators of the radius $`r`$ such that $`\Pr(|\widehat F-F|\le r)\ge 3/4`$ for every allowed system. Use $`R_N(T)`$ when the probe transition frequencies are unrestricted. The Hamiltonian and its spectrum enter through the measurement interface. There is no common dimension bound across instances. The analysis counts time spent evolving a single copy and the number of copies used. State preparation, probe implementation and timing calibration are supplied capabilities.

## What each shot measures

For $`A(t)=e^{iHt}Ae^{-iHt}`$ and $`P_a=(I+aA)/2`$, the joint probability of signs $`a,b`$ is $`\mathrm{Tr}[P_b(t)P_a\rho P_a]`$. The identity $`\sum_a aP_a\rho P_a=(A\rho+\rho A)/2`$ gives

```math
C(t)=\mathbb E(Y\mid t)=\tfrac12\mathrm{Tr}[\rho\{A,A(t)\}]
=\sum_{i,j}p_i|A_{ij}|^2\cos((E_i-E_j)t),
```

where $`p_i=e^{-\beta E_i}/\sum_j e^{-\beta E_j}`$. Thus $`C(t)=\int\cos(\omega t)\,d\mu(\omega)`$ for a probability measure on nonnegative frequencies, obtained by assigning weight $`p_i|A_{ij}|^2`$ to $`|E_i-E_j|`$. The total mass is $`\mathrm{Tr}(\rho A^2)=1`$. The binary law is determined by $`C(t)`$.

## The Fisher filter

The derivative of the unnormalized Gibbs operator follows by differentiating the exponential under its integral formula. For distinct energies this gives $`(d\rho_g/dg)_{ij}=-(p_i-p_j)A_{ij}/(E_j-E_i)`$. At equal energies the continuous value is $`-\beta p_i A_{ij}`$. In the energy basis the SLD multiplies these entries by $`2/(p_i+p_j)`$. Consequently

```math
F=\int_0^\infty k_\beta(\omega)\,d\mu(\omega),
\qquad k_\beta(\omega)=\left[\frac{\tanh(\beta\omega/2)}{\beta\omega/2}\right]^2,
\qquad k_\beta(0)=1.
```

Equivalently define the even density and its self-convolution by

```math
p(u)=\frac2\pi\log\coth\frac{\pi |u|}{2},
\qquad q=p*p,
\qquad F=\int_{\mathbb R}q(u)C(\beta u)\,du.
```

Indeed, $`p(u)=(4/\pi)\sum_{j\ge0}e^{-(2j+1)\pi|u|}/(2j+1)`$. Termwise Fourier integration and the partial fraction expansion of the hyperbolic tangent give $`\widehat p(x)=\tanh(x/2)/(x/2)`$ for the transform convention $`\widehat p(x)=\int e^{ixu}p(u)\,du`$. Its value at zero normalizes $`p`$. Squaring the transform yields $`k_\beta`$ at $`x=\beta\omega`$. This is the single-parameter specialization of the thermal Fisher–Bures filter of [Patel and Wilde](https://arxiv.org/html/2410.24058v2). Two independent kernel draws reduce to one signed time difference, and $`C`$ is even.

## Positive spectra are physical

Every finite probability measure $`\sum_j w_j\delta_{\omega_j}`$ with positive weights is a probe spectrum of a finite Gibbs system. Use hidden blocks of dimension two with

```math
H_j=c_j I+\frac{\omega_j}{2}Z,
\qquad A=\bigoplus_j X,
\qquad c_j=\beta^{-1}\log\frac{2\cosh(\beta\omega_j/2)}{w_j}.
```

The block partition weights are $`w_j`$ and the probe connects just the two energy levels within each block. Both probe signs are uniform in each block, so for these systems access to the two signs carries the same information as access to their product. A weight may be split among repeated frequencies to make any two such realizations share the same dimension.

A bound on the complete energy range of $`H`$ is also compatible with lower bounds obtained from probe frequencies in $`[0,B]`$. Put all block centers at zero and repeat frequency $`\omega_j`$ in $`M_j`$ identical blocks. Desired block proportions are proportional to $`w_j/[2\cosh(\beta\omega_j/2)]`$. Approximate them by integer counts with a common total across the instances. The induced Gibbs weights converge to the desired weights, so both the correlation and the target converge uniformly with the weight error. The entire energy range stays in $`[-B/2,B/2]`$. This approximation uses finite dimensions that can grow with the demanded accuracy.
