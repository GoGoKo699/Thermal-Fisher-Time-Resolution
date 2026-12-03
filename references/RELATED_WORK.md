# Related work

## Thermal Fisher information

- D. Patel and M. M. Wilde, *Natural gradient and parameter estimation for quantum Boltzmann machines*, arXiv:2410.24058v2. Theorem 1 expresses the Fisher–Bures matrix through a thermal channel, and the estimator in §IV.1 uses two independent classical draws from its real-time kernel. The [model](../science/model.md) specializes this identity to a single reflection and reduces the measurement to its ordinary sequential parity. The [time and sample bounds](../science/README.md) ask how accurately that Fisher functional can be evaluated with a hard cap on each evolution segment. [Primary source](https://arxiv.org/html/2410.24058v2)
- M. B. Hastings, *Quantum belief propagation: An algorithm for thermal quantum systems*, Phys. Rev. B **76**, 201102 (2007). Thermal perturbation theory produces the real-time response filter underlying the SLD representation. [Primary source](https://doi.org/10.1103/PhysRevB.76.201102)
- P. Hauke, M. Heyl, L. Tagliacozzo, and P. Zoller, *Measuring multipartite entanglement through dynamic susceptibilities*, Nature Physics **12**, 778–782 (2016). Their fluctuation-response relation accesses the Fisher information of a unitary generated from a thermal state. Here the parameter changes the Hamiltonian of a rethermalized Gibbs family, giving the squared thermal filter in the [model](../science/model.md). [Primary source](https://doi.org/10.1038/nphys3700)

## Extrapolation and alternative access

- D. Batenkov, L. Demanet, and H. N. Mhaskar, *Stable soft extrapolation of entire functions*, arXiv:1806.09749. The estimate of extrapolation stability for entire functions motivates the comparison with a window-limited spectral problem. The [bounded-spectrum result](../science/finite-bandwidth.md) evaluates a particular analytic thermal functional with adaptive binary data and positive spectra realizable by finite Gibbs systems. Its logarithmic rate constant comes from the closest double pole of the thermal filter. [Primary source](https://arxiv.org/abs/1806.09749)
- C.-F. Chen and A. Gilyén, *Efficiently estimating quantum thermal properties from exponentially fewer samples*, arXiv:2603.16845v2. Detailed-balanced measurements and controlled Hamiltonian simulation allow a Gibbs state to be reused for many known observable expectations. The [readout model](../science/model.md) supplies a fresh copy per autocorrelation shot and asks for a model-dependent functional of an unknown spectrum. [Primary source](https://arxiv.org/abs/2603.16845v2)

The [educational bridge](../learning/LIU_ET_AL_BRIDGE.md) gives the source and reading sections for the general SLD formalism.
