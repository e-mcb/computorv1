from computorv1.errors import MathError
from computorv1.math_utils import gcd, is_close, perfect_sqrt, real_sqrt


class Rational:
    """Represent an exact fraction or a float approximation for irrationals."""

    def __init__(
        self,
        num: int = 0,
        den: int = 1,
        approx: float | None = None,
    ) -> None:
        if approx is not None:
            self.is_exact: bool = False
            self.approx: float = float(approx)
            self.num: int = 0
            self.den: int = 1
            return

        if den == 0:
            raise MathError("Division by zero.")
        if den < 0:
            num = -num
            den = -den
        g = gcd(num, den)
        self.num = num // g
        self.den = den // g
        self.is_exact = True
        self.approx = 0.0

    def to_float(self) -> float:
        return self.num / self.den if self.is_exact else self.approx

    def __str__(self) -> str:
        if self.is_exact:
            if self.den == 1:
                return str(self.num)
            return f"{self.num}/{self.den}"
        return f"{self.approx:.6g}"

    def __repr__(self) -> str:
        if self.is_exact:
            return f"Rational({self.num}, {self.den})"
        return f"Rational(approx={self.approx})"

    def __neg__(self) -> "Rational":
        if self.is_exact:
            return Rational(-self.num, self.den)
        return Rational(approx=-self.approx)

    def __add__(self, other: "Rational") -> "Rational":
        if not (self.is_exact and other.is_exact):
            return Rational(approx=self.to_float() + other.to_float())
        return Rational(
            self.num * other.den + other.num * self.den,
            self.den * other.den,
        )

    def __sub__(self, other: "Rational") -> "Rational":
        if not (self.is_exact and other.is_exact):
            return Rational(approx=self.to_float() - other.to_float())
        return Rational(
            self.num * other.den - other.num * self.den,
            self.den * other.den,
        )

    def __mul__(self, other: "Rational") -> "Rational":
        if not (self.is_exact and other.is_exact):
            return Rational(approx=self.to_float() * other.to_float())
        return Rational(
            self.num * other.num,
            self.den * other.den,
        )

    def __truediv__(self, other: "Rational") -> "Rational":
        if not (self.is_exact and other.is_exact):
            if other.to_float() == 0:
                raise MathError("Division by zero")
            return Rational(approx=self.to_float() / other.to_float())
        return Rational(
            self.num * other.den,
            self.den * other.num,
        )

    def is_zero(self) -> bool:
        if self.is_exact:
            return self.num == 0
        return is_close(self.approx, 0.0)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Rational):
            return NotImplemented
        if self.is_exact and other.is_exact:
            return self.num == other.num and self.den == other.den
        return is_close(self.to_float(), other.to_float())

    def __lt__(self, other: "Rational") -> bool:
        if not isinstance(other, Rational):
            return NotImplemented
        if self.is_exact and other.is_exact:
            return self.num * other.den < other.num * self.den
        return self.to_float() < other.to_float()

    def __le__(self, other: "Rational") -> bool:
        if not isinstance(other, Rational):
            return NotImplemented
        return self < other or self == other

    def __gt__(self, other: "Rational") -> bool:
        if not isinstance(other, Rational):
            return NotImplemented
        return other < self

    def __ge__(self, other: "Rational") -> bool:
        if not isinstance(other, Rational):
            return NotImplemented
        return self > other or self == other

    def sqrt(self) -> "Rational":
        if self.is_exact:
            if self.num < 0:
                raise MathError(
                    "Sqrt undefined for negative numbers in the real plane"
                )
            num_root = perfect_sqrt(self.num)
            den_root = perfect_sqrt(self.den)
            if num_root is not None and den_root is not None:
                return Rational(num_root, den_root)
        return Rational(approx=real_sqrt(self.to_float()))
