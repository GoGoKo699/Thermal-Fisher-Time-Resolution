# Thermal Fisher time resolution learning map

The 12 background/preliminaries milestones connect quantum equilibrium geometry with the binary observation model and the statistical resources. The 18 narrative/innovation milestones follow the two resource laws through their estimators, witnesses and physical interpretation. The [Liu et al. bridge](LIU_ET_AL_BRIDGE.md) identifies the educational anchor and introduces the one-transition example.

| Phase | Milestones | Connection established |
|---|---|---|
| Background/preliminaries | [M01](#m01-gibbs-copies)–[M04](#m04-the-symmetric-logarithmic-derivative) | Equilibrium states, energy gaps, Gibbs perturbations and the SLD |
| Background/preliminaries | [M05](#m05-the-information-metric-and-the-measurement)–[M08](#m08-fourier-filters-and-real-time-kernels) | Metric, physical readout, spectral measure and time kernel |
| Background/preliminaries | [M09](#m09-fixed-confidence-minimax-error)–[M12](#m12-the-complete-estimation-task) | Minimax guarantees, testing arguments and the operational model |
| Narrative/innovation | [M13](#m13-one-transition-across-both-descriptions)–[M16](#m16-the-tail-sets-a-logarithmic-time-scale) | Single-gap calculation, thermal filter and the hard-cap estimator |
| Narrative/innovation | [M17](#m17-a-correlation-difference-outside-the-window)–[M20](#m20-what-a-fixed-band-changes) | Matching time and shot witnesses, then bounded-band identifiability |
| Narrative/innovation | [M21](#m21-a-cosine-coordinate-for-short-times)–[M24](#m24-a-sampled-finite-bandwidth-approximation) | Polynomial approximation and sampling on a short cosine window |
| Narrative/innovation | [M25](#m25-moment-matching-on-the-frequency-band)–[M30](#m30-the-complete-scientific-story) | Adaptive converse, sharp exponent and synthesis |

## Phase I · Background and preliminaries

### M01 Gibbs copies

**Central question.** What does the apparatus receive at the start of a shot?

**Understanding target.** Define the Gibbs state as a trace-normalized exponential of the system Hamiltonian at a supplied inverse temperature. Identify a fresh preparation of this same nominal state as one copy.

**Prerequisites.** None within this map.

**Conceptual connection.** Conditional on the past and the time chosen for the current shot, the response law depends on that time alone. The history can influence the next setting through the classical strategy.

**Canonical sources.** [Gibbs copies and charged resources](../science/model.md#task-and-access).

### M02 Energy gaps and free evolution

**Central question.** Which part of the energy spectrum can affect an observable's evolution?

**Understanding target.** Use the energy basis to turn conjugation by the evolution into phases at energy differences. Identify the observable matrix elements that decide which frequencies are visible.

**Prerequisites.** [M01](#m01-gibbs-copies).

**Conceptual connection.** A global energy offset has no effect on free evolution of observables. Energy offsets between independent blocks can still change their Gibbs populations.

**Canonical sources.** [The cosine spectrum](../science/model.md#what-each-shot-measures).

### M03 The rethermalized state family

**Central question.** How does a hypothetical perturbation change the equilibrium state?

**Understanding target.** Specify the Gibbs family for the perturbed Hamiltonian and its tangent at zero perturbation. Track how differentiating its partition function centers the perturbing observable.

**Prerequisites.** [M01](#m01-gibbs-copies), [M02](#m02-energy-gaps-and-free-evolution).

**Conceptual connection.** Off-diagonal matrix elements of the tangent reflect a change of basis as the Hamiltonian changes. A rotation of the original density matrix is a different family.

**Canonical sources.** [Gibbs family](../science/model.md#task-and-access) · [Gibbs derivative](../science/model.md#the-fisher-filter).

### M04 The symmetric logarithmic derivative

**Central question.** How can a matrix encode the local derivative of a full-rank state?

**Understanding target.** Solve the symmetrized linear equation for the derivative by dividing each matrix entry by half the sum of the corresponding Gibbs probabilities. Explain why full rank makes that division safe.

**Prerequisites.** [M01](#m01-gibbs-copies), [M03](#m03-the-rethermalized-state-family).

**Conceptual connection.** The same eigenbasis represents the derivative, the SLD and the equilibrium weights. This supports a direct calculation without constructing an optimal measurement.

**Canonical sources.** [Full-rank SLD and the educational anchor](LIU_ET_AL_BRIDGE.md#educational-anchor) · [Model](../science/model.md).

### M05 The information metric and the measurement

**Central question.** Which quantity characterizes the state family and which data are actually measured?

**Understanding target.** Interpret the trace of the Gibbs state times the squared SLD as the Fisher information at the nominal point. Relate it to local Bures geometry and keep it distinct from the Fisher information of a particular likelihood.

**Prerequisites.** [M03](#m03-the-rethermalized-state-family), [M04](#m04-the-symmetric-logarithmic-derivative).

**Conceptual connection.** Estimating the information metric as a scalar functional is a different exercise from estimating the parameter that the metric describes. Units are fixed by dividing by the square of inverse temperature.

**Canonical sources.** [Notation and measurement distinction](LIU_ET_AL_BRIDGE.md#from-the-anchors-notation-to-the-experiment).

### M06 Two projective readouts and one bit

**Central question.** How does a sequence of two projective outcomes give a correlation?

**Understanding target.** Apply the projectors onto the two eigenvalues of a reflection before and after evolution. Derive the mean of the product from a symmetrized equilibrium expectation and recover the Bernoulli probability from that mean.

**Prerequisites.** [M01](#m01-gibbs-copies), [M02](#m02-energy-gaps-and-free-evolution), [M05](#m05-the-information-metric-and-the-measurement).

**Conceptual connection.** The first measurement changes the state. The anticommutator arises from the weighted sum of the two post-measurement branches, so the correlation is an operationally accessible quantity.

**Canonical sources.** [Sequential readout](../science/model.md#what-each-shot-measures).

### M07 A probability measure on frequencies

**Central question.** What unknown object accounts for all means of the binary measurement?

**Understanding target.** Collect Gibbs weights times squared matrix elements of the reflection at absolute energy gaps. Prove that these nonnegative weights have total mass one and that the correlator is their cosine transform.

**Prerequisites.** [M01](#m01-gibbs-copies), [M02](#m02-energy-gaps-and-free-evolution), [M06](#m06-two-projective-readouts-and-one-bit).

**Conceptual connection.** The unknown model enters as a positive measure. Spectra used for a converse must respect positivity and be realizable by finite quantum systems.

**Canonical sources.** [The positive cosine measure](../science/model.md#what-each-shot-measures) · [Realizing spectral measures](../science/model.md#positive-spectra-are-physical).

### M08 Fourier filters and real-time kernels

**Central question.** How can a spectral average be evaluated from an average over time?

**Understanding target.** Use the Fourier transform of a time density to represent a frequency filter. Relate a squared frequency filter to a convolution in time and identify why stationarity makes a single time difference useful.

**Prerequisites.** [M02](#m02-energy-gaps-and-free-evolution), [M07](#m07-a-probability-measure-on-frequencies).

**Conceptual connection.** The target can be a weighted average of the same correlator that the apparatus measures. This connects spectral geometry to a feasible estimation procedure.

**Canonical sources.** [From one transition to the time bounds](LIU_ET_AL_BRIDGE.md#from-one-transition-to-the-time-bounds) · [Model](../science/model.md).

### M09 Fixed-confidence minimax error

**Central question.** What does a guarantee for every allowed unknown Hamiltonian require?

**Understanding target.** Define the smallest error radius attainable with probability at least three quarters uniformly over the model class. Distinguish the number of copies from the maximal evolution time in any one shot.

**Prerequisites.** [M05](#m05-the-information-metric-and-the-measurement), [M06](#m06-two-projective-readouts-and-one-bit), [M07](#m07-a-probability-measure-on-frequencies).

**Conceptual connection.** A hard time cap restricts each chosen experiment. A minimax calculation must account for both deterministic approximation and random observations.

**Canonical sources.** [Minimax radius and resources](../science/model.md#task-and-access).

### M10 A pair of hard alternatives

**Central question.** How does poor distinguishability impose an estimation error?

**Understanding target.** Turn estimates accurate on two separated target values into a binary test. Use total variation to relate distinguishability of the observation laws to the minimum testing error.

**Prerequisites.** [M06](#m06-two-projective-readouts-and-one-bit), [M07](#m07-a-probability-measure-on-frequencies), [M09](#m09-fixed-confidence-minimax-error).

**Conceptual connection.** A useful witness has a visible gap in the target and a small gap in the complete observation record. Either property by itself is insufficient.

**Canonical sources.** [Two-point argument](../science/unrestricted-spectrum.md#lower-bound-from-missing-times).

### M11 Adaptive choices and transcript divergence

**Central question.** Can learning from early observations defeat a uniform per-shot closeness bound?

**Understanding target.** Condition on the transcript before each shot. Apply the relative-entropy chain rule or a coupling one step at a time to bound the separation of data laws through adaptive choices.

**Prerequisites.** [M06](#m06-two-projective-readouts-and-one-bit), [M09](#m09-fixed-confidence-minimax-error), [M10](#m10-a-pair-of-hard-alternatives).

**Conceptual connection.** A bound valid for every legal time also holds for a time chosen from prior records. This is why a pointwise comparison of means can lead to a statement about the whole protocol.

**Canonical sources.** [Adaptive coupling](../science/unrestricted-spectrum.md#finite-system-witnesses) · [Adaptive relative entropy](../science/finite-bandwidth.md#the-binary-records-stay-close).

### M12 The complete estimation task

**Central question.** Which features of the physical model determine the precise statistical question?

**Understanding target.** Combine the Gibbs tangent, normalized Fisher target, binary readout, finite but unrestricted system size, duration cap, and optional frequency promise into one model.

**Prerequisites.** [M03](#m03-the-rethermalized-state-family), [M05](#m05-the-information-metric-and-the-measurement), [M06](#m06-two-projective-readouts-and-one-bit), [M07](#m07-a-probability-measure-on-frequencies), [M08](#m08-fourier-filters-and-real-time-kernels), [M09](#m09-fixed-confidence-minimax-error), [M10](#m10-a-pair-of-hard-alternatives), [M11](#m11-adaptive-choices-and-transcript-divergence).

**Conceptual connection.** The experiment reveals short-time linear functionals of a positive frequency measure. The goal is a different linear functional of that same measure, so both approximation theory and statistical distinguishability matter.

**Canonical sources.** [Model and spectral representation](../science/model.md).

## Phase II · Narrative and innovation

### M13 One transition across both descriptions

**Central question.** Can one Gibbs qubit exhibit both the observed cosine and the target filter?

**Understanding target.** For a transverse reflection and one energy gap, recover the parity mean from a qubit rotation and the normalized Fisher information from the thermal tangent.

**Prerequisites.** [M03](#m03-the-rethermalized-state-family), [M04](#m04-the-symmetric-logarithmic-derivative), [M06](#m06-two-projective-readouts-and-one-bit), [M12](#m12-the-complete-estimation-task).

**Conceptual connection.** The example connects one measured frequency to one target weight and provides a physical unit check at zero gap.

**Canonical sources.** [One transition worked out](LIU_ET_AL_BRIDGE.md#one-transition-worked-out) · [Model](../science/model.md).

### M14 The thermal filter for every gap

**Central question.** Why does each matrix element of the reflection get the same functional form?

**Understanding target.** Combine the derivative of the matrix exponential with the SLD denominator. Use the ratio of the difference and sum of two Gibbs probabilities to produce the hyperbolic-tangent factor, including its zero-gap limit.

**Prerequisites.** [M04](#m04-the-symmetric-logarithmic-derivative), [M07](#m07-a-probability-measure-on-frequencies), [M13](#m13-one-transition-across-both-descriptions).

**Conceptual connection.** After squaring and taking the equilibrium trace, the target is an average of the single-gap filter over the same measure as the parity mean.

**Canonical sources.** [Thermal Fisher filter](../science/model.md#the-fisher-filter).

### M15 An estimator with a hard time cap

**Central question.** What statistic does the real-time filter suggest when long evolutions are unavailable?

**Understanding target.** Average parity outcomes over times sampled from the permitted part of the convolution kernel. Include the retained kernel mass in the sample weight and bound the contribution of discarded times using the fact that the mean parity has magnitude at most one.

**Prerequisites.** [M08](#m08-fourier-filters-and-real-time-kernels), [M09](#m09-fixed-confidence-minimax-error), [M14](#m14-the-thermal-filter-for-every-gap).

**Conceptual connection.** The shot term comes from concentration of bounded independent outputs. The time term comes from the tail of the kernel even when those allowed-time means can be measured very precisely.

**Canonical sources.** [Truncated-kernel estimator](../science/unrestricted-spectrum.md#estimator-and-time-kernel).

### M16 The tail sets a logarithmic time scale

**Central question.** Why does the time requirement include a logarithm of a logarithm?

**Understanding target.** Relate the even kernel's exponential tails to the convolution tail. Explain the factor proportional to the time cap, then solve the small-error relation for the required duration.

**Prerequisites.** [M08](#m08-fourier-filters-and-real-time-kernels), [M14](#m14-the-thermal-filter-for-every-gap), [M15](#m15-an-estimator-with-a-hard-time-cap).

**Conceptual connection.** The linear prefactor arises because both factors can share a large time with the same exponential cost. It changes the second-order duration requirement.

**Canonical sources.** [Time-kernel bounds](../science/unrestricted-spectrum.md#estimator-and-time-kernel) · [Required duration](../science/unrestricted-spectrum.md#resource-consequence).

### M17 A correlation difference outside the window

**Central question.** How can two spectra agree for every allowed time yet differ in the target?

**Understanding target.** Place a smooth even difference in the time domain outside the observation window, invert its Fourier transform, and split the resulting real signed spectrum into two positive measures of equal mass.

**Prerequisites.** [M07](#m07-a-probability-measure-on-frequencies), [M08](#m08-fourier-filters-and-real-time-kernels), [M10](#m10-a-pair-of-hard-alternatives), [M14](#m14-the-thermal-filter-for-every-gap), [M16](#m16-the-tail-sets-a-logarithmic-time-scale).

**Conceptual connection.** The shifted bump is invisible to short-time observations. Its overlap with the positive thermal time kernel forces a Fisher difference at the scale of the neglected tail.

**Canonical sources.** [Missing-time witness](../science/unrestricted-spectrum.md#lower-bound-from-missing-times).

### M18 From spectral witnesses to finite Gibbs systems

**Central question.** Why do the signed-measure witnesses imply a bound for finite Hamiltonians?

**Understanding target.** Approximate their positive spectra by finite atomic measures uniformly over the observed times and the target. Realize each atom with a two-level block and use offsets or multiplicities to choose its Gibbs weight.

**Prerequisites.** [M02](#m02-energy-gaps-and-free-evolution), [M07](#m07-a-probability-measure-on-frequencies), [M11](#m11-adaptive-choices-and-transcript-divergence), [M13](#m13-one-transition-across-both-descriptions), [M17](#m17-a-correlation-difference-outside-the-window).

**Conceptual connection.** Keeping the approximation finer than the reciprocal shot budget preserves closeness of adaptive transcripts. Finite dimension may increase with the requested accuracy.

**Canonical sources.** [Physical spectra](../science/model.md#positive-spectra-are-physical) · [Finite-system witnesses](../science/unrestricted-spectrum.md#finite-system-witnesses).

### M19 The independent shot limit

**Central question.** How can shot noise remain limiting even when long durations are allowed?

**Understanding target.** Compare two mixtures of a zero-frequency atom and a nonzero-frequency atom with mixing weights separated at order the reciprocal square root of the shot count. Bound the relative entropy of the two Bernoulli responses uniformly in time.

**Prerequisites.** [M09](#m09-fixed-confidence-minimax-error), [M10](#m10-a-pair-of-hard-alternatives), [M11](#m11-adaptive-choices-and-transcript-divergence), [M13](#m13-one-transition-across-both-descriptions), [M18](#m18-from-spectral-witnesses-to-finite-gibbs-systems).

**Conceptual connection.** This construction produces the counting-noise lower bound independently of the time-window witness. Together they match the upper estimator's two resources.

**Canonical sources.** [Shot lower bound](../science/unrestricted-spectrum.md#lower-bound-from-a-finite-number-of-shots).

### M20 What a fixed band changes

**Central question.** Why does infinite-precision short-time data determine the target under a bandwidth promise?

**Understanding target.** Use compact support to extend the cosine transform to an entire function. Infer that equality on an open interval propagates to all real times and thus to the full spectral measure.

**Prerequisites.** [M07](#m07-a-probability-measure-on-frequencies), [M12](#m12-the-complete-estimation-task), [M17](#m17-a-correlation-difference-outside-the-window), [M19](#m19-the-independent-shot-limit).

**Conceptual connection.** Finite statistical accuracy still permits large differences in the target between nearly equal observation laws. This creates a stability question in place of the permanent error floor.

**Canonical sources.** [What a spectral promise buys](../science/resources.md#what-a-spectral-promise-buys).

### M21 A cosine coordinate for short times

**Central question.** How can a degree-limited polynomial be evaluated through allowed measurement times?

**Understanding target.** Choose a time step that divides the maximal duration by the chosen degree. Map the range of its cosine to the interval from minus one to one, and relate polynomials in that coordinate to harmonics of the step.

**Prerequisites.** [M06](#m06-two-projective-readouts-and-one-bit), [M07](#m07-a-probability-measure-on-frequencies), [M14](#m14-the-thermal-filter-for-every-gap), [M20](#m20-what-a-fixed-band-changes).

**Conceptual connection.** Every harmonic in the degree-limited approximation is available as a legal time setting. The coordinate's narrow range is responsible for the large sampling weights.

**Canonical sources.** [Short-time estimator](../science/finite-bandwidth.md#estimator-using-only-times-in-the-window).

### M22 The complex approximation domain

**Central question.** Why does a thermal frequency scale control approximation error?

**Understanding target.** Use the squared inverse cosine to avoid the square-root branch at one. Continue the rescaled squared-frequency coordinate to fixed ellipses and locate the nearest pole of the thermal filter.

**Prerequisites.** [M08](#m08-fourier-filters-and-real-time-kernels), [M14](#m14-the-thermal-filter-for-every-gap), [M20](#m20-what-a-fixed-band-changes), [M21](#m21-a-cosine-coordinate-for-short-times).

**Conceptual connection.** The nearest pole determines the limiting geometric approximation rate as the mesh spacing decreases. The physical dimensionless quantity is the product of the inverse temperature and the bandwidth.

**Canonical sources.** [Approximation ellipse](../science/finite-bandwidth.md#estimator-using-only-times-in-the-window) · [Complex pole](../science/finite-bandwidth.md#a-pair-of-positive-spectra).

### M23 The statistical price of the coordinate change

**Central question.** Why does a good polynomial approximation still require many shots?

**Understanding target.** Expand the polynomial in cosine harmonics and bound the sum of absolute coefficients by propagating the affine scaling through the Chebyshev recurrence.

**Prerequisites.** [M15](#m15-an-estimator-with-a-hard-time-cap), [M21](#m21-a-cosine-coordinate-for-short-times), [M22](#m22-the-complex-approximation-domain).

**Conceptual connection.** The cosine coefficient norm grows with degree much faster than the approximation error decays. That norm connects the analytic argument to the variance of estimable quantities.

**Canonical sources.** [Trigonometric coefficient bound](../science/finite-bandwidth.md#estimator-using-only-times-in-the-window).

### M24 A sampled finite-bandwidth approximation

**Central question.** How can one shot contribute to a signed linear combination of correlations?

**Understanding target.** Sample a harmonic with probability proportional to the magnitude of its coefficient, measure its parity and give the result the coefficient's sign and the common normalization. Combine the resulting concentration bound with the approximation bias.

**Prerequisites.** [M09](#m09-fixed-confidence-minimax-error), [M15](#m15-an-estimator-with-a-hard-time-cap), [M21](#m21-a-cosine-coordinate-for-short-times), [M22](#m22-the-complex-approximation-domain), [M23](#m23-the-statistical-price-of-the-coordinate-change).

**Conceptual connection.** This procedure uses a predetermined collection of legal durations and classical randomness. Balancing its two errors sets the useful polynomial degree.

**Canonical sources.** [Sampling protocol and resources](../science/resources.md#measurement-protocol).

### M25 Moment matching on the frequency band

**Central question.** How can positive bounded spectra hide from low-order time observations?

**Understanding target.** Push a signed Chebyshev oscillation onto the squared-frequency interval and split it into positive and negative parts. Explain why their moments agree up to the chosen degree and how finite positive quadratures preserve these moments.

**Prerequisites.** [M07](#m07-a-probability-measure-on-frequencies), [M10](#m10-a-pair-of-hard-alternatives), [M18](#m18-from-spectral-witnesses-to-finite-gibbs-systems), [M20](#m20-what-a-fixed-band-changes), [M22](#m22-the-complex-approximation-domain).

**Conceptual connection.** On a finite band the hard alternatives cannot agree identically on the time interval. They can agree on the coefficients that control its first many Taylor orders.

**Canonical sources.** [Positive alternatives and finite quadrature](../science/finite-bandwidth.md#a-pair-of-positive-spectra).

### M26 Uniform comparison of nearly deterministic bits

**Central question.** How is the statistical lower bound kept valid near zero evolution time?

**Understanding target.** Use the cosine Taylor remainder to control the per-time difference and add a common spectral component to keep the rare outcome probable at order the square of time. Apply a uniform Bernoulli relative-entropy bound and compose it through adaptive shots.

**Prerequisites.** [M06](#m06-two-projective-readouts-and-one-bit), [M10](#m10-a-pair-of-hard-alternatives), [M11](#m11-adaptive-choices-and-transcript-divergence), [M21](#m21-a-cosine-coordinate-for-short-times), [M25](#m25-moment-matching-on-the-frequency-band).

**Conceptual connection.** Uniformity at zero time prevents a strategy from gaining an advantage by repeatedly choosing durations that make one outcome extremely rare.

**Canonical sources.** [Bernoulli and transcript comparison](../science/finite-bandwidth.md#the-binary-records-stay-close).

### M27 The pole gives a matching target gap

**Central question.** Why does the moment-matched pair retain a sufficiently large Fisher difference?

**Understanding target.** Express the difference as a Chebyshev coefficient of the thermal filter. Locate the unique nearest outer double pole in the Laurent representation and connect the pole order to the polynomial prefactor of that coefficient.

**Prerequisites.** [M14](#m14-the-thermal-filter-for-every-gap), [M22](#m22-the-complex-approximation-domain), [M25](#m25-moment-matching-on-the-frequency-band), [M26](#m26-uniform-comparison-of-nearly-deterministic-bits).

**Conceptual connection.** The same pole determines the estimator's approximation radius and the converse's witness size. This connects their leading constants.

**Canonical sources.** [Target gap and nearest pole](../science/finite-bandwidth.md#a-pair-of-positive-spectra).

### M28 Putting the bandwidth rates together

**Central question.** Where does the exact logarithmic shot exponent come from?

**Understanding target.** Compare the largest stable approximation degree with the smallest degree that hides the hard alternatives. Explain the factor of four from sampling and even Taylor orders and use the common pole radius to recover the leading constant.

**Prerequisites.** [M23](#m23-the-statistical-price-of-the-coordinate-change), [M24](#m24-a-sampled-finite-bandwidth-approximation), [M26](#m26-uniform-comparison-of-nearly-deterministic-bits), [M27](#m27-the-pole-gives-a-matching-target-gap).

**Conceptual connection.** This synthesis gives a quantitative sense in which bounded bandwidth removes the time floor while short measurements can remain statistically expensive.

**Canonical sources.** [Sharp finite-bandwidth limit](../science/finite-bandwidth.md#result) · [Adaptive converse](../science/finite-bandwidth.md#converse-for-adaptive-time-choices).

### M29 Finite checks and scientific scope

**Central question.** What can reproducible finite calculations establish about the two laws?

**Understanding target.** Interpret finite qubit and spectral calculations as checks of the filter, moment cancellation and numerical trends. Identify where the analytic argument supplies minimax and asymptotic claims.

**Prerequisites.** [M13](#m13-one-transition-across-both-descriptions), [M16](#m16-the-tail-sets-a-logarithmic-time-scale), [M18](#m18-from-spectral-witnesses-to-finite-gibbs-systems), [M25](#m25-moment-matching-on-the-frequency-band), [M27](#m27-the-pole-gives-a-matching-target-gap), [M28](#m28-putting-the-bandwidth-rates-together).

**Conceptual connection.** Resource conclusions depend on the measured parity, fresh inputs and duration promise. Inferring a stronger-access lower bound would require a new argument.

**Canonical sources.** [Finite verification route](../verification/README.md) · [Measurement scope](../science/resources.md#measurement-protocol).

### M30 The complete scientific story

**Central question.** When can additional copies substitute for longer coherent evolution?

**Understanding target.** Explain the two resource laws with their assumptions and the corresponding estimator and witness in each. Distinguish exact identifiability, finite-sample precision, the fixed-bandwidth limit and the role of a thermally determined frequency scale.

**Prerequisites.** [M12](#m12-the-complete-estimation-task), [M15](#m15-an-estimator-with-a-hard-time-cap), [M19](#m19-the-independent-shot-limit), [M20](#m20-what-a-fixed-band-changes), [M24](#m24-a-sampled-finite-bandwidth-approximation), [M28](#m28-putting-the-bandwidth-rates-together), [M29](#m29-finite-checks-and-scientific-scope).

**Conceptual connection.** The spectral representation explains why the same experiment shows a permanent duration penalty in one model and an ill-conditioned finite-copy tradeoff in the other.

**Canonical sources.** [Scientific account](../science/README.md) · [Time and copy interpretation](../science/resources.md).

