from computorv1.complex_num import Complex
from computorv1.errors import MathError
from computorv1.rational import Rational


class Polynomial:
    """Class representing the polynomial expression using a Dict[degree, coefficient]
    to represent each term of the polynomial"""

    def __init__(self, terms: dict[int, Complex] | None = None) -> None:
        self.terms: dict[int, Complex] = {}
        if terms is None:
            return
        for exp, coeff in terms.items():
            if exp < 0:
                raise MathError("Polynomial exponent must be non-negative")
            if not coeff.is_zero():
                self.terms[exp] = coeff

    def coeff(self, exp: int) -> Complex:
        return self.terms.get(exp, Complex())

    def degree(self) -> int:
        if self.terms:
            return max(self.terms.keys())
        return 0 

    def is_zero(self) -> bool:
        return not self.terms

    def is_real(self) -> bool:
        return all(coeff.is_real() for coeff in self.terms.values())

    def derivative(self) -> "Polynomial":
        result: dict[int, Complex] = {}
        for exp, coeff in self.terms.items():
            if exp > 0:
                result[exp - 1] = coeff * Complex(Rational(exp))
        return Polynomial(result)

    def __neg__(self) -> "Polynomial":
        opposite: dict[int, Complex] = {}
        for exp, coeff in self.terms.items():
            opposite[exp] = -coeff
        return Polynomial(opposite)
        
    def __add__(self, other: "Polynomial") -> "Polynomial":
        result = dict(self.terms)
        for exp, coeff in other.terms.items():
            result[exp] = result.get(exp, Complex()) + coeff
        return Polynomial(result)

    def __sub__(self, other: "Polynomial") -> "Polynomial":
        return self + (-other)

    def __mul__(self, other: "Polynomial") -> "Polynomial":
        result: dict[int, Complex] = {}
        for exp, coeff in other.terms.items():
            for exp2, coeff2 in self.terms.items():
                result[exp + exp2] = result.get(exp + exp2, Complex()) + coeff * coeff2
        return Polynomial(result)

    def __eq__(self, other: object) -> bool:
        if isinstance(other, Polynomial):
            return self.terms == other.terms
        return False

    def evaluate(self, x: Complex) -> Complex:
        total = Complex(Rational(0))
        for exp, coeff in self.terms.items():
            power = Complex(Rational(1))
            for _ in range(exp):
                power = power * x
            total = coeff * power + total
        return total

    def __str__(self) -> str:
        if self.is_zero():
            return "0 * X^0"
        parts: list[str] = []
        for i, exp in enumerate(sorted(self.terms.keys())):
            coeff = self.terms[exp]
            if coeff.is_real() and coeff.re < Rational(0):
                sign = "-" if i == 0 else "- "
                mag = str(-coeff.re)
            else:
                sign = "" if i == 0 else "+ "
                mag = str(coeff) if coeff.is_real() else f"({coeff})"
            parts.append(f"{sign}{mag} * X^{exp}")
        return " ".join(parts)

    def __repr__(self) -> str:
        return f"Polynomial({self.terms!r})"
            