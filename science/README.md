# Scientific account

An equilibrium autocorrelation gives direct real-time data about a Gibbs state. The SLD Fisher information for a Hamiltonian perturbation is a weighted integral of that correlation. The weights fall on a thermal time scale. The central question is how much information stays recoverable when the experiment has access only to short evolution times.

| Question | Authoritative account |
| --- | --- |
| What is measured and how does it encode the Fisher information? | [Gibbs response from a binary autocorrelation](model.md) |
| Which time cap and number of shots suffice uniformly? | [Unrestricted transition frequencies](unrestricted-spectrum.md) |
| How does a known transition band change the answer? | [Finite bandwidth at fixed evolution time](finite-bandwidth.md) |
| How does the finite-band estimator transfer to a thermal Ramsey likelihood? | [One-contact backaction phase](ramsey-phase-bridge.md) |
| What do the bounds mean in an experiment? | [Resource interpretation](resources.md) |

The two lower bounds use pairs of finite Gibbs realizations. Short evolutions make their binary records hard to distinguish, while their spectral weight under the Fisher filter remains different. The upper bounds turn that same filter into protocols using the measured correlator. [Finite checks](../verification/README.md) and [source comparisons](../references/RELATED_WORK.md) accompany the proofs.
