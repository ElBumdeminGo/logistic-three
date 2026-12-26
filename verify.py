"""Exact series and polynomial tests for the formulas in note.pdf. Python 3.10+."""
from fractions import Fraction as Q
from math import factorial


def multiply(p, q, size):
    r = [Q(0)] * size
    for i, a in enumerate(p[:size]):
        if a:
            for j, b in enumerate(q[:size - i]):
                r[i + j] += a * b
    return r


def invert(p, size):
    """Coefficients of 1/p by series division."""
    r = [1 / Q(p[0])]
    for k in range(1, size):
        r.append(-sum(p[j] * r[k-j] for j in range(1, k+1)) / p[0])
    return r


def tree_series(size):
    """Sum equation (2) by grouping trees by the two subtree sizes."""
    a = [Q(0), Q(1)]
    for k in range(2, size + 1):
        a.append(sum(a[j] * a[k-j] for j in range(1, k)) / (1 - 3**(k-1)))
        assert abs(a[k]) <= Q(1, factorial(k))
    return a


def disk_series(a, size):
    """Equation (3)."""
    r = multiply([Q(3, 2)] + [-x for x in a[1:]],
                 invert(a[1:], size), size)
    h, p = [Q(0)], [Q(1)]
    for m in range(1, size + 1):
        p = multiply(p, r, size)
        h.append(p[m-1] / m)
    return h


def polynomial(a, n):
    """Equation (5) evaluated at the coefficient level."""
    degree = 2**n
    r = invert(a[1:], degree)
    p, result = [Q(1)], [Q(0)]
    for k in range(1, degree + 1):
        p = multiply(p, r, degree)
        result.append(sum(Q(j, k) * 3**(n*j) * a[j] * p[k-j]
                          for j in range(1, k+1)))
    return result


def verify():
    if not __debug__:
        raise RuntimeError("Use Python without -O to run the checks.")
    a = tree_series(64)
    assert a[1:5] == [1, Q(-1, 2), Q(1, 8), Q(-1, 52)]
    # Compose psi and H by Horner's rule and compare with 3w/(2+2w).
    k = 24
    h = disk_series(a, k)
    composed = [Q(0)]
    for c in reversed(a[:k+1]):
        composed = multiply(composed, h, k+1)
        composed[0] += c
    assert composed == [0] + [Q(3, 2) * (-1)**i for i in range(k)]
    print(f"psi(H(w)) agrees with 3w/(2+2w) through degree {k}.")
    expected = [Q(0), Q(1)]
    for n in range(7):
        actual = polynomial(a, n)
        assert actual == expected, n
        print(f"n={n}, degree {len(actual)-1}, all coefficients agree.")
        if n == 2:
            assert actual == [0, 9, -36, 54, -27]
        if n < 6:
            expected = multiply([3*x for x in expected],
                                [1] + [-x for x in expected[1:]], 2**(n+1)+1)


if __name__ == "__main__":
    verify()
