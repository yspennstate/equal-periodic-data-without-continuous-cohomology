"""Finite checks for Equal periodic data without continuous cohomology.

Python 3.9 or newer. No external modules, inputs or network. The cyclic
algebra is tested on arbitrary frames, not on samples of torus orbits.
The proof of convergence and the argument against a continuous transfer
are analytic. This program cannot verify those by sampling.
"""
from fractions import Fraction as Q
from itertools import product
from math import sqrt


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def base():
    """Use integer coordinates modulo four and validate both fixed and moving points."""
    def f(z):
        x, y = z
        return ((5*x + 2*y) % 4, (2*x + y) % 4)

    points = list(product(range(4), repeat=2))
    require(len({f(x) for x in points}) == 16, "not a permutation")
    fixed = sorted(x for x in points if f(x) == x)
    require(fixed == [(0, 0), (0, 2), (2, 0), (2, 2)], "fixed points")
    require(f((1, 1)) == (3, 3) and f((3, 3)) == (1, 1), "two-cycle")
    require(5*1-2**2 == 1, "determinant")
    print("Quarter grid | 4 fixed points and the indicated two-cycle")

    # A representative lift of each heteroclinic point is p+z.
    # Its displacement from q is z-(1/2,0).
    d = 3 + 2*sqrt(2)
    z = ((2+sqrt(2))/8, sqrt(2)/8)
    w = (z[0]-0.5, z[1])
    for (x, y), scale in ((z, d), (w, 1/d)):
        require(max(abs(5*x+2*y-scale*x), abs(2*x+y-scale*y)) < 1e-14, "eigenline")
    print("Two branches | expanding and contracting eigenline residuals below 1e-14")


def ends():
    """Expand both shifted sums independently in a formal bump basis."""
    examples = zeros = 0
    for lam in (Q(36), Q(79, 2), Q(256), Q(1024), Q(4096)):
        for n in range(1, 81):
            # Key k denotes the formal term phi composed with f to the power -k.
            left, right = {}, {}
            for j in range(-n, n+1):
                coefficient = lam**(-abs(j))
                left[j-1] = coefficient
                right[j] = coefficient*(lam if j < 0 else 1/lam)
            residual = {k: left.get(k, 0)-right.get(k, 0) for k in left.keys() | right.keys()}
            nonzero = {k: v for k, v in residual.items() if v}
            expected = {-n-1: lam**(-n), n: -lam**(-n-1)}
            require(nonzero == expected and len(residual) == 2*n+2, "shifted coefficient")
            examples += 1
            zeros += len(residual)-len(nonzero)
    print("Cancellation |", examples, "scales and ratios |", zeros, "interior zeros")


def multiply(left, right):
    # A pair (a,b) stands for the determinant-one triangular matrix
    # with first row (a,b) and second row (0,1/a).
    a, b = left
    c, d = right
    return (a*c, a*d + b/c)


def returns():
    # Each local state specifies s, exp(t*h/2) for t=log(4), sqrt(a).
    # t=0 uses the same local states with the middle coordinate set to 1.
    alphabet = ((0, 1, 4), (1, 1, Q(1, 4)), (0, 2, 4),
                (Q(1, 2), 2, Q(1, 4)), (1, 2, 1), (0, 1, 1))
    alphabet = tuple(tuple(map(Q, a)) for a in alphabet)
    words = unit = wrong_order = 0
    for length in range(1, 6):
        for sequence in product(alphabet, repeat=length):
            diag = Q(1)
            for _, _, factor in sequence:
                diag *= factor
            x = sequence[0][0]
            expected = (diag, x*(1/diag-diag))
            for use_t in (False, True):
                forward = reverse = (Q(1), Q(0))
                for i, (s, scale, ratio) in enumerate(sequence):
                    s_next, scale_next, _ = sequence[(i+1) % length]
                    root = ratio*scale_next/scale if use_t else ratio
                    a = (root, s_next/root - root*s)
                    forward = multiply(a, forward)
                    reverse = multiply(reverse, a)
                require(forward == expected, "periodic identity")
                if use_t and reverse != expected:
                    wrong_order += 1
            words += 1
            unit += int(diag == 1)
    require(words == 9330 and unit > 0 and wrong_order > 0, "test coverage")
    print("Cyclic algebra |", words, "words |", unit, "unit diagonal returns")
    print("Negative control | reversing the order fails on", wrong_order, "words for t = log(4)")


def constants():
    # The gap and plateau limits disagree unless d/c = exp((t-u)*i).
    # Choose exp(t-u)=2^k and test both centers without floating arithmetic.
    trials = 0
    for k in range(-80, 81):
        delta_ratio = Q(2)**k
        allowed = {delta_ratio**i for i in (0, 1)}
        require((len(allowed) == 1) == (k == 0), "plateau compatibility")
        trials += 1
    print("Two centers |", trials, "ratios | only t = u allows one constant")


if __name__ == "__main__":
    base()
    ends()
    returns()
    constants()
