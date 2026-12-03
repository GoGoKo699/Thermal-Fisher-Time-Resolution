# Bridge from Liu et al. to thermal Fisher time resolution

## Educational anchor

Jing Liu, Haidong Yuan, Xiao-Ming Lu, and Xiaoguang Wang, *Quantum Fisher information matrix and multiparameter estimation*, **Journal of Physics A: Mathematical and Theoretical 53**, 023001 (2020). The section and equation numbers below refer to the open author manuscript, arXiv:1907.08037v3, dated 10 December 2019. [Author manuscript](https://arxiv.org/pdf/1907.08037v3) · [Published review](https://doi.org/10.1088/1751-8121/ab5d4d)

| Read in the anchor | Bring into this project |
|---|---|
| §2.1, Eqs. (1)–(6) | Define the symmetric logarithmic derivative (SLD) and distinguish quantum Fisher information from information in the outcomes of a chosen measurement. |
| §2.3.1, Theorem 2.1 and Appendix A | Solve the SLD equation in the eigenbasis of a full-rank state. This is the starting point for the Gibbs spectral filter. |
| §2.4.2, Eqs. (75)–(77) | Interpret the metric as a local second-order change in Bures distance and track the factor of four. |
| §§3.1.1 and 3.1.3, especially Eqs. (112)–(113) | Understand the usual estimation task in which a measurement is designed to estimate a state parameter. The experiment here instead estimates the numerical value of the information metric from equilibrium data. |

## From the anchor's notation to the experiment

The anchor's scalar parameter $`x_a`$ becomes the perturbation strength $`g`$ in $`H+gA`$. Its density matrix $`\rho(x_a)`$ becomes $`\rho_g=e^{-\beta(H+gA)}/\mathrm{Tr}(e^{-\beta(H+gA)})`$. We differentiate at $`g=0`$ and write $`\rho=\rho_0`$ and $`\dot\rho=\partial_g\rho_g|_{g=0}`$. The anchor's $`\lambda_i`$ is the Gibbs probability $`p_i`$ of an eigenstate of $`H`$.

The full-rank SLD equation and its scalar Fisher information read

```math
\dot\rho=\tfrac12(\rho L+L\rho),\qquad
L_{ij}=\frac{2\dot\rho_{ij}}{p_i+p_j},\qquad
J=\mathrm{Tr}(\rho L^2).
```

Here $`J`$ is the review's $`F_{aa}`$. The target $`J/\beta^2`$ is dimensionless because $`A`$ is a reflection and $`g`$ has units of energy. The factor of four in Eq. (77) relates $`J`$ to the coefficient of squared Bures distance. No such factor enters the SLD formula above.

The anchor's optimization of the measurement for estimating a parameter addresses a separate resource. Here the system supplies Gibbs copies only at $`g=0`$. On each copy, measure $`A`$, evolve under $`H`$ for the chosen duration, measure $`A`$ again, and retain the product of the signs. The SLD describes the response to a hypothetical change in the Gibbs Hamiltonian. The parity measurement supplies data from which that response metric can be inferred. [Model and spectral derivation](../science/model.md)

## One transition worked out

Take $`H=\omega Z/2`$ and $`A=X`$ for a single qubit with $`\omega\ge 0`$. Set $`E_g=\sqrt{\omega^2/4+g^2}`$. From $`(H+gX)^2=E_g^2 I`$, the normalized Gibbs state is $`\rho_g=[I-(H+gX)\tanh(\beta E_g)/E_g]/2`$, with the zero-energy expression defined by continuity. Since $`E_g`$ has zero first derivative at $`g=0`$ for $`\omega\gt0`$ and $`\rho X+X\rho=X`$, one gets

```math
\dot\rho=-\frac{\tanh(\beta\omega/2)}{\omega}X,\qquad
\frac{J}{\beta^2}=\left[\frac{\tanh(\beta\omega/2)}{\beta\omega/2}\right]^2.
```

For zero gap these formulas have continuous limits $`-\beta X/2`$ and $`1`$. The first $`X`$ measurement prepares the corresponding $`X`$ eigenstate. Its subsequent rotation about $`Z`$ gives parity mean $`\cos(\omega t)`$ and probability $`[1-\cos(\omega t)]/2`$ of opposite outcomes. Each repeat consumes a new Gibbs copy. The same transition therefore contributes a cosine to the time record and a thermally suppressed weight to the target. [General model and finite-system realization](../science/model.md)

## From one transition to the time bounds

In a general energy basis the cosine frequencies are energy differences, in units with $`\hbar=1`$. The transition weights are Gibbs probabilities times squared matrix elements of $`A`$. They form a probability measure because $`A^2=I`$. The SLD calculation assigns the single-transition filter above to every frequency. Averaging the filter against this measure evaluates the target, while averaging the cosines gives the mean seen by the experiment. The real-time filter identity used to connect these averages is credited to Patel and Wilde in the scientific account. [Model and spectral derivation](../science/model.md)

For a hard upper limit on each evolution, the project needs two ingredients beyond the anchor's Fisher geometry. First, it needs an estimate of how much target weight lies outside the measured time window. A pair of physical spectra whose correlators agree or nearly agree throughout the window turns that uncertainty into a lower bound for any estimator. Second, a known frequency band lets short-time observations determine an entire function in the noiseless limit. Polynomial approximation gives an estimator and moment matching gives a statistical converse. Those proofs reveal the shot cost hidden by exact analytic continuation. [Unrestricted spectrum](../science/unrestricted-spectrum.md) · [Known finite bandwidth](../science/finite-bandwidth.md)

The [30-milestone map](MILESTONES.md) develops these links in order. Start with the single-transition example for a physical picture, then use the proof pages for the minimax guarantees.
