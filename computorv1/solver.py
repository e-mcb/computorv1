from dataclasses import dataclass, field

from computorv1.complex_num import Complex
from computorv1.polynomial import Polynomial
from computorv1.rational import Rational


@dataclass
class SolutionResult:
    """Structured output from solving a reduced polynomial P(X) = 0."""

    degree: int
    status: str  # "all_reals", "no_solution", "unique", "double",
    # "two_real", "two_complex", "unsolvable_degree"
    discriminant: Complex | None = None
    solutions: list[Complex] = field(default_factory=list)
    steps: list[str] = field(default_factory=list)


def solve_polynomial(poly: Polynomial) -> SolutionResult:
    """Solve a reduced polynomial equation P(X) = 0 up to degree 2."""
    deg = poly.degree()
    match deg:
        case 0:
            status = "all_reals" if poly.is_zero() else "no_solution"
            return SolutionResult(degree=0, status=status)
        case 1:
            a, b = poly.coeff(1), poly.coeff(0)
            x = -b / a
            steps = [f"X = -({b}) / ({a}) = {x}"]
            return SolutionResult(
                degree=1,
                status="unique",
                solutions=[x],
                steps=steps,
            )
        case 2:
            a, b, c = poly.coeff(2), poly.coeff(1), poly.coeff(0)
            disc = b * b - Complex(Rational(4)) * a * c
            two_a = Complex(Rational(2)) * a
            if disc.is_zero():
                x = -b / two_a
                steps = [
                    f"Delta = ({b})^2 - 4 * ({a}) * ({c}) = {disc}",
                    f"X = -({b}) / ({two_a}) = {x}",
                ]
                return SolutionResult(
                    degree=2,
                    status="double",
                    discriminant=disc,
                    solutions=[x],
                    steps=steps,
                )
            sqrt_d = disc.sqrt()
            x1 = (-b + sqrt_d) / two_a
            x2 = (-b - sqrt_d) / two_a
            is_two_real = (
                poly.is_real()
                and disc.is_real()
                and disc.re > Rational(0)
            )
            status = "two_real" if is_two_real else "two_complex"
            steps = [
                f"Delta = ({b})^2 - 4 * ({a}) * ({c}) = {disc}",
                f"sqrt(Delta) = {sqrt_d}",
                f"X1 = (-({b}) + {sqrt_d}) / ({two_a}) = {x1}",
                f"X2 = (-({b}) - {sqrt_d}) / ({two_a}) = {x2}",
            ]
            return SolutionResult(
                degree=2,
                status=status,
                discriminant=disc,
                solutions=[x1, x2],
                steps=steps,
            )
        case _:
            return SolutionResult(degree=deg, status="unsolvable_degree")
