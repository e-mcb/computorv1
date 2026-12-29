import unittest

from computorv1.errors import ComputorError, LexerError, MathError, ParserError
from computorv1.math_utils import (
    E,
    PI,
    abs_val,
    factorial,
    gcd,
    int_pow,
    is_close,
    isqrt,
    perfect_sqrt,
    real_sqrt,
)
from computorv1.rational import Rational


class TestErrors(unittest.TestCase):
    def test_hierarchy(self) -> None:
        self.assertTrue(issubclass(LexerError, ComputorError))
        self.assertTrue(issubclass(ParserError, ComputorError))
        self.assertTrue(issubclass(MathError, ComputorError))


class TestMathUtils(unittest.TestCase):
    def test_abs_val(self) -> None:
        self.assertEqual(abs_val(-5), 5)
        self.assertEqual(abs_val(0), 0)
        self.assertEqual(abs_val(-0), 0)
        self.assertEqual(abs_val(-5435436340), 5435436340)
        self.assertEqual(abs_val(5435436340), 5435436340)
        self.assertEqual(abs_val(-5435436.340), 5435436.340)

    def test_constants(self) -> None:
        self.assertTrue(is_close(PI, 3.1415, 1e-4))
        self.assertTrue(is_close(PI, 3.141592653589793))
        self.assertTrue(is_close(E, 2.718281828459045))

    def test_is_close(self) -> None:
        self.assertTrue(is_close(1.0, 1.0 + 1e-13))
        self.assertFalse(is_close(1.0, 1.0 + 1e-9))
        self.assertTrue(is_close(1.0, 1.05, tol=0.1))

    def test_gcd(self) -> None:
        self.assertEqual(gcd(12, 8), 4)
        self.assertEqual(gcd(-12, 8), 4)
        self.assertEqual(gcd(0, 5), 5)
        self.assertEqual(gcd(5, 0), 5)
        self.assertEqual(gcd(7, 13), 1)

    def test_int_pow(self) -> None:
        self.assertEqual(int_pow(2, 0), 1)
        self.assertEqual(int_pow(2, 10), 1024)
        self.assertEqual(int_pow(-3, 3), -27)
        self.assertTrue(is_close(int_pow(1.5, 4), 5.0625))
        with self.assertRaises(MathError):
            int_pow(2, -1)

    def test_isqrt(self) -> None:
        with self.assertRaises(MathError):
            isqrt(-1)
        self.assertEqual(isqrt(0), 0)
        self.assertEqual(isqrt(1), 1)
        self.assertEqual(isqrt(15), 3)
        self.assertEqual(isqrt(16), 4)

    def test_perfect_sqrt(self) -> None:
        self.assertEqual(perfect_sqrt(0), 0)
        self.assertEqual(perfect_sqrt(1), 1)
        self.assertEqual(perfect_sqrt(25), 5)
        self.assertIsNone(perfect_sqrt(26))
        self.assertIsNone(perfect_sqrt(-4))

    def test_real_sqrt(self) -> None:
        self.assertEqual(real_sqrt(0.0), 0.0)
        self.assertTrue(is_close(real_sqrt(2.0), 1.4142135623730951))
        self.assertTrue(is_close(real_sqrt(0.25), 0.5))
        self.assertTrue(is_close(real_sqrt(9.0), 3.0))
        with self.assertRaises(MathError):
            real_sqrt(-9.0)

    def test_factorial(self) -> None:
        self.assertEqual(factorial(0), 1)
        self.assertEqual(factorial(1), 1)
        self.assertEqual(factorial(5), 120)
        with self.assertRaises(MathError):
            factorial(-3)


class TestRational(unittest.TestCase):
    def test_init_and_normalization(self) -> None:
        r = Rational(6, -8)
        self.assertTrue(r.is_exact)
        self.assertEqual(r.num, -3)
        self.assertEqual(r.den, 4)

        z = Rational(0, 5)
        self.assertEqual(z.num, 0)
        self.assertEqual(z.den, 1)

        a = Rational(approx=PI)
        self.assertFalse(a.is_exact)
        self.assertTrue(is_close(a.to_float(), PI))

        with self.assertRaises(MathError):
            Rational(1, 0)

    def test_str_and_repr(self) -> None:
        self.assertEqual(str(Rational(3, 1)), "3")
        self.assertEqual(str(Rational(-3, 4)), "-3/4")
        self.assertEqual(str(Rational(approx=1.5)), "1.5")
        self.assertEqual(repr(Rational(3, 4)), "Rational(3, 4)")
        self.assertEqual(repr(Rational(approx=1.5)), "Rational(approx=1.5)")

    def test_arithmetic_exact(self) -> None:
        a = Rational(1, 2)
        b = Rational(1, 3)
        self.assertEqual(a + b, Rational(5, 6))
        self.assertEqual(a - b, Rational(1, 6))
        self.assertEqual(a * b, Rational(1, 6))
        self.assertEqual(a / b, Rational(3, 2))
        self.assertEqual(-a, Rational(-1, 2))
        # Ensure negation did not mutate original
        self.assertEqual(a, Rational(1, 2))

        with self.assertRaises(MathError):
            a / Rational(0, 1)

    def test_arithmetic_approx_promotion(self) -> None:
        a = Rational(1, 2)
        p = Rational(approx=PI)
        s = a + p
        self.assertFalse(s.is_exact)
        self.assertTrue(is_close(s.to_float(), 0.5 + PI))
        self.assertTrue(is_close((p - a).to_float(), PI - 0.5))
        self.assertTrue(is_close((a * p).to_float(), 0.5 * PI))
        self.assertTrue(is_close((p / a).to_float(), 2.0 * PI))
        self.assertFalse((-p).is_exact)
        self.assertTrue(is_close((-p).to_float(), -PI))

        with self.assertRaises(MathError):
            p / Rational(0, 1)

    def test_is_zero(self) -> None:
        self.assertTrue(Rational(0, 1).is_zero())
        self.assertFalse(Rational(5, 1).is_zero())
        self.assertTrue(Rational(approx=1e-13).is_zero())
        self.assertFalse(Rational(approx=0.1).is_zero())

    def test_comparisons(self) -> None:
        self.assertEqual(Rational(2, 4), Rational(1, 2))
        self.assertEqual(Rational(2, 1), Rational(approx=2.0))
        self.assertNotEqual(Rational(1, 2), "not a rational")
        self.assertTrue(Rational(1, 3) < Rational(1, 2))
        self.assertTrue(Rational(1, 2) <= Rational(2, 4))
        self.assertTrue(Rational(3, 4) > Rational(1, 2))
        self.assertTrue(Rational(3, 4) >= Rational(3, 4))
        self.assertTrue(Rational(3, 1) < Rational(approx=PI))

    def test_sqrt(self) -> None:
        z = Rational(0, 1).sqrt()
        self.assertTrue(z.is_exact)
        self.assertEqual(z, Rational(0, 1))

        exact = Rational(9, 4).sqrt()
        self.assertTrue(exact.is_exact)
        self.assertEqual(exact, Rational(3, 2))

        irrat = Rational(2, 1).sqrt()
        self.assertFalse(irrat.is_exact)
        self.assertTrue(is_close(irrat.to_float(), 1.4142135623730951))

        with self.assertRaises(MathError):
            Rational(-4, 1).sqrt()
        with self.assertRaises(MathError):
            Rational(approx=-2.0).sqrt()


if __name__ == "__main__":
    unittest.main()
