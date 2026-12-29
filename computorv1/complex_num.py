from computorv1.errors import MathError
from computorv1.rational import Rational
from computorv1.math_utils import abs_val


class Complex:
    """Complex number z = a + bi where a and b are Rational components."""

    def __init__(
        self,
        re: Rational | None = None,
        im: Rational | None = None,
    ) -> None:
        self.re: Rational = re if re is not None else Rational(0)
        self.im: Rational = im if im is not None else Rational(0)

    def is_zero(self) -> bool:
        return self.re.is_zero() and self.im.is_zero()

    def is_real(self) -> bool:
        return self.im.is_zero()

    def conjugate(self) -> "Complex":
        return Complex(self.re, -self.im)

    def __repr__(self) -> str:
        return f"Complex({self.re!r}, {self.im!r})"

    def __str__(self) -> str:
        if self.is_real():
            return str(self.re)
        sign = "+" if self.im > Rational(0) else "-"
        im_abs = self.im if self.im > Rational(0) else -self.im
        im_str = "i" if im_abs == Rational(1) else f"{im_abs}i"
        if self.re.is_zero():
            return im_str if sign == "+" else f"-{im_str}"
        return f"{self.re} {sign} {im_str}"

    def __neg__(self) -> "Complex":
        return Complex(
            -self.re,
            -self.im,
        )

    def __add__(self, other: "Complex") -> "Complex":
        return Complex(
            self.re + other.re,
            self.im + other.im,
        )

    def __sub__(self, other: "Complex") -> "Complex":
        return Complex(
            self.re - other.re,
            self.im - other.im,
        )

    def __mul__(self, other: "Complex") -> "Complex":
        return Complex(
            self.re * other.re - self.im * other.im,
            self.re * other.im + self.im * other.re,
        )

    def __truediv__(self, other: "Complex") -> "Complex":
        denom = other.re * other.re + other.im * other.im
        if denom.is_zero():
            raise MathError("Division by zero.")
        return Complex(
            (self.re * other.re + self.im * other.im) / denom,
            (self.im * other.re - self.re * other.im) / denom,
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Complex):
            return NotImplemented
        return self.re == other.re and self.im == other.im

    def sqrt(self) -> "Complex":
        """Returns one square root of z (the other is its negation)."""
        if self.im.is_zero():
            if self.re >= Rational(0):
                return Complex(self.re.sqrt(), Rational(0))
            return Complex(Rational(0), (-self.re).sqrt())

        two = Rational(2)
        mod = (self.re * self.re + self.im * self.im).sqrt()
        re_part = (mod + self.re) / two
        im_part = (mod - self.re) / two
        # Guard against tiny negative float rounding residue (e.g. -1e-16)
        u = Rational(0) if re_part < Rational(0) else re_part.sqrt()
        v = Rational(0) if im_part < Rational(0) else im_part.sqrt()
        if self.im < Rational(0):
            v = -v
        return Complex(u, v)
