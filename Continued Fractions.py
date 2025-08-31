from fractions import Fraction
from mpmath import mp
import math


def to_continued_fraction(x, max_terms=20):
    """
    Convert a number to its continued fraction representation.
    Returns a list of integers [a0, a1, a2, ...] such that:
        x ≈ a0 + 1/(a1 + 1/(a2 + ...))
    """

    terms = []
    for _ in range(max_terms):
        integer_part = int(x)
        terms.append(integer_part)
        frac_part = x - integer_part
        if frac_part == 0:
            break
        x = 1 / frac_part
    return terms

def from_continued_fraction(terms):
    """
    Convert a list of continued fraction terms back to a Fraction.
    Computes the 'convergent' - the rational approximation.
    """
    result = Fraction(terms[-1])
    for term in reversed(terms[:-1]):
        result = term + 1 / result
    return result



###   Example usage: approximating 13/8   ###

x = Fraction(13, 8)
print(x)
cf = to_continued_fraction(x)
print("Continued fraction terms:", cf)
approximation = from_continued_fraction(cf)
print("Reconstructed fraction:", approximation, "\n")


###   Example usage: approximating sqrt 3   ###

mp.dps = 50  # 50 decimal places
# Example: sqrt(3) to high precision
sqrt3 = mp.sqrt(3)
# Get continued fraction terms
cf = to_continued_fraction(sqrt3, max_terms=15)
print("Continued fraction for sqrt(3):", cf)
# Get the best approximation
approx = from_continued_fraction(cf)
print("Best rational approximation:", approx, " = ", float(approx))
print("Error: ", float(approx) - sqrt3)
print("\n")


###   Example usage: approximating π   ###

cf = to_continued_fraction(math.pi, max_terms=10)
print(math.pi)
print("Continued fraction for π:", cf)
approx = from_continued_fraction(cf)
print("Best rational approximation:", approx, " = ", float(approx))
print("Error: ", float(approx) - math.pi)
