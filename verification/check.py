"""Deterministic finite checks of the thermal Fisher time-resolution laws."""

from cmath import exp as complex_exp
from math import acos, cos, cosh, exp, fsum, hypot, isclose, log, pi, sin, sinh, sqrt, tanh


def fisher_filter(beta, frequency):
    scaled = beta * frequency / 2
    return (tanh(scaled) / scaled) ** 2 if scaled else 1.0


def gibbs_blocks(beta, frequencies, centers, perturbation):
    """Normalized exp[-beta (center I + frequency Z/2 + perturbation X)]."""
    blocks = []
    for frequency, center in zip(frequencies, centers, strict=True):
        split = frequency / 2
        radius = hypot(split, perturbation)
        scale = exp(-beta * center)
        diagonal = cosh(beta * radius)
        slope = sinh(beta * radius) / radius if radius else beta
        blocks.append(
            (
                (scale * (diagonal - slope * split), -scale * slope * perturbation),
                (-scale * slope * perturbation, scale * (diagonal + slope * split)),
            )
        )
    normalizer = fsum(block[0][0] + block[1][1] for block in blocks)
    return [tuple(tuple(value / normalizer for value in row) for row in block) for block in blocks]


def direct_fisher(beta, frequencies, centers):
    step = 1e-5
    nominal = gibbs_blocks(beta, frequencies, centers, 0)
    above = gibbs_blocks(beta, frequencies, centers, step)
    below = gibbs_blocks(beta, frequencies, centers, -step)
    return fsum(
        2 * ((high[i][j] - low[i][j]) / (2 * step)) ** 2 / (block[i][i] + block[j][j])
        for block, high, low in zip(nominal, above, below, strict=True)
        for i in range(2)
        for j in range(2)
    )


def direct_outcome_probability(blocks, frequencies, duration, first, second):
    """Project onto X=first, evolve the collapsed state, then measure X=second."""
    norm = 1 / sqrt(2)
    first_state = (norm, first * norm)
    second_state = (norm, second * norm)
    conditionals = []
    for block, frequency in zip(blocks, frequencies, strict=True):
        angle = frequency * duration / 2
        amplitudes = (complex_exp(-1j * angle), complex_exp(1j * angle))
        overlap = sum(
            second_state[i] * amplitudes[i] * first_state[i] for i in range(2)
        )
        first_probability = sum(
            first_state[i] * block[i][i] * first_state[i] for i in range(2)
        )
        conditionals.append(first_probability * abs(overlap) ** 2)
    return fsum(conditionals)


def check_gibbs_realization():
    beta = 1.7
    frequencies = (0, 0.35, 1.9, 5.2)
    weights = (0.11, 0.23, 0.37, 0.29)
    centers = [
        log(2 * cosh(beta * frequency / 2) / weight) / beta
        for frequency, weight in zip(frequencies, weights, strict=True)
    ]
    blocks = gibbs_blocks(beta, frequencies, centers, 0)
    for block, target in zip(blocks, weights, strict=True):
        assert isclose(block[0][0] + block[1][1], target, abs_tol=1e-13)
    spectral = fsum(
        weight * fisher_filter(beta, frequency)
        for frequency, weight in zip(frequencies, weights, strict=True)
    )
    sld = direct_fisher(beta, frequencies, centers) / beta**2
    assert isclose(sld, spectral, rel_tol=1e-8)

    for duration in (0, 0.31, 1.4, 5.7):
        ideal = fsum(
            weight * cos(frequency * duration)
            for frequency, weight in zip(frequencies, weights, strict=True)
        )
        signs = (-1, 1)
        probabilities = {
            (first, second): direct_outcome_probability(
                blocks, frequencies, duration, first, second
            )
            for first in signs
            for second in signs
        }
        for (first, second), probability in probabilities.items():
            assert isclose(probability, (1 + first * second * ideal) / 4, abs_tol=1e-13)
    print(f"Gibbs blocks: normalized SLD {sld:.10f}, spectral filter {spectral:.10f}")


def scaled_laplace_sum_tail(first, second, cutoff):
    """Return exp(pi*cutoff) P(|X+Y|>cutoff) for Laplace rates first*pi, second*pi."""
    if first == second:
        return (1 + first * pi * cutoff / 2) * exp(-(first - 1) * pi * cutoff)
    low = min(first, second)
    high = max(first, second)
    return (
        high**2 * exp(-(low - 1) * pi * cutoff)
        - low**2 * exp(-(high - 1) * pi * cutoff)
    ) / (high**2 - low**2)


def check_filter_tail():
    # At beta=1 the single filter is a mixture over positive odd Laplace rates.
    rates = range(1, 200, 2)
    weights = {rate: 8 / (pi * rate) ** 2 for rate in rates}
    missing_mass = 1 - fsum(weights.values())
    limit = 32 / pi**3
    print("Two-sided kernel tail, divided by t exp(-pi t):")
    for cutoff in (2, 8, 32, 128):
        lower = fsum(
            weights[first] * weights[second] * scaled_laplace_sum_tail(first, second, cutoff)
            for first in rates
            for second in rates
        ) / cutoff
        # Missing pairs have probability at most twice the missing mixture mass.
        # Every pair's |X|+|Y| is dominated by a sum of two rate-pi exponentials.
        upper = lower + 2 * missing_mass * (1 + pi * cutoff) / cutoff
        print(f"  t={cutoff:3d}  [{lower:.7f}, {upper:.7f}]")
    assert limit < lower < upper < 1.02 * limit
    print(f"  predicted limit {limit:.7f}")


def finite_shifted_witness(cutoff):
    """Quadrature of the even spectral witness from a shifted box convolution."""
    spacing = 0.05
    max_frequency = 256
    frequencies = [(index + 0.5) * spacing for index in range(round(max_frequency / spacing))]
    width = 1 / 12
    shift = cutoff + 1
    # A six-fold convolution of boxes on [-width,width] has inverse
    # transform proportional to sinc(width * frequency)**6.
    signed = [
        cos(shift * frequency) * (sin(width * frequency) / (width * frequency)) ** 6
        for frequency in frequencies
    ]
    positive_mass = fsum(max(weight, 0) for weight in signed)
    negative_mass = fsum(max(-weight, 0) for weight in signed)
    pairs = [
        (frequency, max(weight, 0) / positive_mass - max(-weight, 0) / negative_mass)
        for frequency, weight in zip(frequencies, signed, strict=True)
    ]
    mesh_gap = max(
        abs(fsum(weight * cos(frequency * cutoff * index / 64) for frequency, weight in pairs))
        for index in range(65)
    )
    fisher_gap = abs(fsum(weight * fisher_filter(1, frequency) for frequency, weight in pairs))
    return mesh_gap, fisher_gap


def check_shifted_witness():
    print("Discretized shifted witnesses, sampled short-time gap and Fisher gap:")
    for cutoff in (0.5, 1, 2):
        correlation, fisher = finite_shifted_witness(cutoff)
        assert correlation < 1e-6
        assert fisher > 100 * correlation
        print(f"  T={cutoff:3.1f}  correlator gap {correlation:.3e}  Fisher gap {fisher:.3e}")


def check_chebyshev_witness():
    beta = 1.0
    bandwidth = 8 * pi
    nodes = 1536
    angles = [pi * (index + 0.5) / nodes for index in range(nodes)]
    scaled_frequencies = [cos(angle / 2) for angle in angles]
    samples = [fisher_filter(beta, bandwidth * frequency) for frequency in scaled_frequencies]
    pole_distance = 1 + 2 * (pi / (beta * bandwidth)) ** 2
    rho = pole_distance + sqrt(pole_distance**2 - 1)
    scale = (beta * bandwidth) ** 2 / 16
    residue_limit = 8 / (scale * (rho - 1 / rho)) ** 2
    scaled_coefficients = {}
    print("Chebyshev coefficients, divided by m rho^(-m):")
    for degree in (8, 16, 32, 64):
        signed = [cos(degree * angle) for angle in angles]
        for moment in range(degree):
            cancellation = fsum(
                weight * frequency ** (2 * moment)
                for weight, frequency in zip(signed, scaled_frequencies, strict=True)
            ) / nodes
            assert abs(cancellation) < 1e-13
        coefficient = 2 * fsum(
            weight * sample for weight, sample in zip(signed, samples, strict=True)
        ) / nodes
        assert (-1) ** degree * coefficient > 0
        observed = abs(coefficient) * rho**degree / degree
        scaled_coefficients[degree] = observed
        print(f"  m={degree:2d}  {observed:.7f}")
    # A simple-pole term adds an O(1/m) correction to the scaled coefficient.
    extrapolated = 2 * scaled_coefficients[64] - scaled_coefficients[32]
    assert isclose(extrapolated, residue_limit, rel_tol=0.01)
    print(f"  extrapolated limit {extrapolated:.7f}, predicted {residue_limit:.7f}")


def cosine_projection(samples, angles, degree):
    scale = 2 if degree else 1
    return scale * fsum(
        value * cos(degree * angle)
        for value, angle in zip(samples, angles, strict=True)
    ) / len(angles)


def chebyshev_value(coefficients, coordinate):
    previous = 0.0
    partial = 0.0
    for coefficient in reversed(coefficients[1:]):
        previous, partial = partial, coefficient + 2 * coordinate * partial - previous
    return coefficients[0] + coordinate * partial - previous


def finite_estimator(degree, bandwidth, cutoff):
    """Approximate the target by cos(k*h*frequency), k<=degree, h=cutoff/degree."""
    step = cutoff / degree
    width = 1 - cos(step * bandwidth)
    angles = [pi * (index + 0.5) / 512 for index in range(512)]
    values = [
        fisher_filter(1, acos(1 - width * (1 + cos(angle)) / 2) / step)
        for angle in angles
    ]
    expansion = [cosine_projection(values, angles, order) for order in range(degree + 1)]
    # This trigonometric polynomial has degree at most 'degree', so sampling
    # one period at 2*degree+1 equally spaced points yields its coefficients.
    phase_count = 2 * degree + 1
    phases = [2 * pi * index / phase_count for index in range(phase_count)]
    phase_values = [
        chebyshev_value(expansion, 2 * (1 - cos(phase)) / width - 1)
        for phase in phases
    ]
    coefficients = [
        cosine_projection(phase_values, phases, order) for order in range(degree + 1)
    ]
    return step, coefficients


def check_finite_estimator():
    beta = 1
    bandwidth = pi
    cutoff = 1.5
    mesh = [bandwidth * index / 512 for index in range(513)]
    previous_error = 1.0
    previous_norm = 0.0
    print("Hard-capped cosine estimator, spectral mesh error and coefficient L1 norm:")
    for degree in (2, 4, 6, 8):
        step, coefficients = finite_estimator(degree, bandwidth, cutoff)
        error = max(
            abs(
                fsum(value * cos(order * step * frequency)
                     for order, value in enumerate(coefficients))
                - fisher_filter(beta, frequency)
            )
            for frequency in mesh
        )
        norm = fsum(abs(value) for value in coefficients)
        assert degree * step <= cutoff
        assert error < previous_error and norm > previous_norm
        previous_error = error
        previous_norm = norm
        print(f"  m={degree:2d}  sampled filter error {error:.3e}  L1 norm {norm:.3e}")


def main():
    check_gibbs_realization()
    check_filter_tail()
    check_shifted_witness()
    check_chebyshev_witness()
    check_finite_estimator()
    print("All finite checks passed.")


if __name__ == "__main__":
    main()
