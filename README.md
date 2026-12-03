# Thermal Fisher Time Resolution

How long must a quantum system evolve to measure how sensitively its Gibbs state responds to a change in the Hamiltonian? Take one fresh Gibbs copy, measure a fixed binary probe, evolve the copy for a chosen time, and measure the probe again. Their product is one sample of an equilibrium autocorrelation. A hard limit on the evolution time can leave two systems almost indistinguishable in these samples even when their Fisher information differs.

Let $`\beta`$ be the known inverse temperature, $`N`$ the number of fresh copies, and $`T`$ the maximum evolution time per copy. The target is the symmetric logarithmic derivative (SLD) Fisher information for a Hamiltonian perturbation, normalized by $`\beta^2`$. The table gives the worst-case additive error achievable with probability at least three quarters.

| Probe transition frequencies | Minimax error |
| --- | --- |
| Unrestricted | $`\displaystyle R_N(T)\asymp\max\{N^{-1/2},(1+T/\beta)e^{-\pi T/\beta}\}`$ |
| Known bandwidth $`B\gt 0`$, fixed positive $`T`$ and $`\beta`$ | See the limit below. |

```math
\lim_{N\to\infty}\frac{\log(1/R_N(T,B))}{\log N/\log\log N}
=\frac12\mathrm{arsinh}\!\left(\frac{\pi}{\beta B}\right).
```

With unrestricted frequencies, a target error $`\varepsilon`$ requires an evolution cap of order $`\beta\log(1/\varepsilon)`$ even with arbitrarily many shots. The sharp time scale also contains a $`\beta\log\log(1/\varepsilon)/\pi`$ correction. At fixed finite bandwidth the error tends to zero at any positive cap, but it decays more slowly than any inverse power of the copy count.

The estimator for unrestricted frequencies samples a truncated real-time thermal kernel. At known bandwidth, a polynomial in a short-step cosine gives a linear combination of accessible autocorrelations. Positive spectra agreeing on many even moments give the matching adaptive lower bound. Each shot uses one supplied Gibbs copy, two probe measurements, and one uncontrolled evolution segment. The dimension is finite and may vary across instances. The bounds concern this binary readout model.

## Read and reproduce

- [Scientific account](science/README.md) for the model, proofs, and interpretation.
- [Educational bridge](learning/LIU_ET_AL_BRIDGE.md) and [30 milestones](learning/MILESTONES.md) for a self-directed route.
- [Verification](verification/README.md) for the finite checks and reproduction commands.
- [Related work](references/RELATED_WORK.md) and [reader guide](llms.txt) for source and claim retrieval.

## Companion result

The same fixed-bandwidth shot law governs prediction of a one-contact thermal backaction phase from free Ramsey trials. A finite difference of the fitted decay exponent gives the weighted cosine moments needed by the estimator. [Ramsey phase bridge](science/ramsey-phase-bridge.md) · [Thermal Markovian Resolution](https://github.com/GoGoKo699/Thermal-Markovian-Resolution/blob/main/science/finite_shot_phase.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
