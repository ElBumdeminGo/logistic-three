"""A numerical cross-check of (7), separate from the proof in note.pdf."""
from math import exp, expm1, fsum, log, log1p


def critical_constant(steps=1_000_000):
    # u_n = 1/y_n - 1. Accumulate u_n - n to avoid subtracting large numbers.
    excess = 1.0
    for n in range(steps):
        excess += 1.0 / (n + excess)
    # First-order acceleration of the limit, used only for this illustration.
    estimate = 1 + excess - log(steps)
    return estimate - (log(steps) + estimate - 0.5) / steps


def reciprocal_radius(delta):
    """Sum T_n in the telescoping identity, computing s^n by logarithms."""
    h = -log1p(-delta)

    def terms():
        error = 2.0
        n = 0
        while True:
            rn = -expm1(-n*h) / delta
            weight = exp(-n*h)
            term = weight**2 / (rn + error - weight)
            yield term
            error += term
            n += 1
            # Remaining T_j <= s^(2j), since x_j <= s^j/2.
            if exp(-2*n*h) < 1e-15 * delta:
                return

    return 2.0 + 1.0 / delta + fsum(terms())


if __name__ == "__main__":
    constant = critical_constant()
    print(f"Estimated C_* = {constant:.9f}")
    print("  delta    B^(-1)-1/delta-L    residual/(delta L^2)")
    for k in range(2, 6):
        d = 10.0**(-k)
        L = log(1/d)
        b = reciprocal_radius(d) - 1/d - L
        ratio = (b - (constant - 1)) / (d*L**2)
        print(f"{d:7.0e}       {b:12.9f}            {ratio:12.9f}")
    print("Limits predicted by (7) are C_* - 1 and 1/2, respectively.")
