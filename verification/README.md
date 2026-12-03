# Reproduce the finite checks

Run the deterministic checks from the repository root with Python 3.10 or newer. The script uses the standard library.

```sh
python verification/check.py
```

| Check | What the script computes |
| --- | --- |
| Finite Gibbs realization | Builds four two-level Gibbs blocks with specified weights and gaps. It obtains the normalized SLD Fisher information by differentiating the Gibbs matrices and separately by integrating the spectral filter. It also checks all four joint outcomes of the two projective measurements. |
| Unrestricted time tail | Evaluates the two-sided tail of the filter from a mixture of Laplace densities, using the series of the single-filter kernel. It bounds the omitted mass and compares the scaled tail to its asymptotic constant. |
| Shifted spectral witness | Discretizes a shifted compactly supported time function, splits its signed spectrum into two probability laws and compares their short-time records and Fisher targets. The largest correlator difference on the time grid at inverse temperature 1 and cutoff 2 is about 9.6e-11, while the Fisher targets differ by about 4.8e-4. |
| Bounded-bandwidth converse | Checks the even-moment cancellations of the Chebyshev witness and compares the filter coefficients through degree 64 with the asymptotic residue of its nearest double pole. |
| Hard-capped estimator | Converts Chebyshev approximations to cosine sums with times at most 1.5 for inverse temperature 1 and bandwidth pi. Increasing the degree from 2 to 8 reduces the error on a frequency grid from about 5.9e-3 to 8.3e-7 and raises the coefficient L1 norm from about 1 to 3.0e7. This norm sets the range of one importance-weighted shot. |

The correlator and estimator grids give finite numerical diagnostics. The uniform-in-time and minimax guarantees follow from the proofs in the [scientific account](../README.md).
