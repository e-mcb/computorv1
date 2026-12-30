import unittest

from computorv1.complex_num import Complex
from computorv1.errors import ComputorError, LexerError, MathError, ParserError
from computorv1.polynomial import Polynomial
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
from computorv1.solver import solve_polynomial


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


class TestComplex(unittest.TestCase):
    def test_init_and_helpers(self) -> None:
        z = Complex()
        self.assertTrue(z.is_zero())
        self.assertTrue(z.is_real())

        w = Complex(Rational(3), Rational(-4))
        self.assertFalse(w.is_zero())
        self.assertFalse(w.is_real())
        self.assertEqual(w.conjugate(), Complex(Rational(3), Rational(4)))

    def test_str_and_repr(self) -> None:
        self.assertEqual(str(Complex(Rational(3), Rational(0))), "3")
        self.assertEqual(str(Complex(Rational(0), Rational(1))), "i")
        self.assertEqual(str(Complex(Rational(0), Rational(-1))), "-i")
        self.assertEqual(str(Complex(Rational(0), Rational(2))), "2i")
        self.assertEqual(str(Complex(Rational(1), Rational(1))), "1 + i")
        self.assertEqual(str(Complex(Rational(1), Rational(-1))), "1 - i")
        self.assertEqual(str(Complex(Rational(1), Rational(2))), "1 + 2i")
        self.assertEqual(str(Complex(Rational(1), Rational(-2))), "1 - 2i")
        self.assertEqual(
            repr(Complex(Rational(1), Rational(2))),
            "Complex(Rational(1, 1), Rational(2, 1))",
        )

    def test_arithmetic(self) -> None:
        a = Complex(Rational(1), Rational(2))
        b = Complex(Rational(3), Rational(-4))
        self.assertEqual(a + b, Complex(Rational(4), Rational(-2)))
        self.assertEqual(a - b, Complex(Rational(-2), Rational(6)))
        self.assertEqual(a * b, Complex(Rational(11), Rational(2)))
        self.assertEqual(
            a / b,
            Complex(Rational(-5, 25), Rational(10, 25)),
        )
        self.assertEqual(-a, Complex(Rational(-1), Rational(-2)))
        self.assertEqual(a, Complex(Rational(1), Rational(2)))
        self.assertNotEqual(a, "not a complex")

        with self.assertRaises(MathError):
            a / Complex(Rational(0), Rational(0))

    def test_sqrt(self) -> None:
        r_pos = Complex(Rational(4), Rational(0)).sqrt()
        self.assertEqual(r_pos, Complex(Rational(2), Rational(0)))

        r_neg = Complex(Rational(-4), Rational(0)).sqrt()
        self.assertEqual(r_neg, Complex(Rational(0), Rational(2)))

        z = Complex(Rational(3), Rational(4))
        root = z.sqrt()
        self.assertEqual(root * root, z)

        z_neg_im = Complex(Rational(3), Rational(-4))
        root_neg = z_neg_im.sqrt()
        self.assertEqual(root_neg * root_neg, z_neg_im)

        z_zero = Complex(Rational(0), Rational(0)).sqrt()
        self.assertTrue(z_zero.is_zero())


class TestPolynomial(unittest.TestCase):
    def test_init_degree_and_coeff(self) -> None:
        empty = Polynomial()
        self.assertTrue(empty.is_zero())
        self.assertTrue(empty.is_real())
        self.assertEqual(empty.degree(), 0)
        self.assertEqual(empty.coeff(2), Complex())

        raw = {
            0: Complex(Rational(5)),
            2: Complex(Rational(0)),
            3: Complex(Rational(-2)),
        }
        p = Polynomial(raw)
        # Ensure zero term dropped and original dict mutation does not alias
        raw[1] = Complex(Rational(99))
        self.assertEqual(p.degree(), 3)
        self.assertEqual(p.coeff(0), Complex(Rational(5)))
        self.assertEqual(p.coeff(1), Complex())
        self.assertEqual(p.coeff(2), Complex())
        self.assertEqual(p.coeff(3), Complex(Rational(-2)))
        self.assertFalse(p.is_zero())
        self.assertTrue(p.is_real())

        c_poly = Polynomial({1: Complex(Rational(1), Rational(2))})
        self.assertFalse(c_poly.is_real())

        with self.assertRaises(MathError):
            Polynomial({-1: Complex(Rational(1))})

    def test_arithmetic(self) -> None:
        # p1 = 1 + X, p2 = 2 - X
        p1 = Polynomial({0: Complex(Rational(1)), 1: Complex(Rational(1))})
        p2 = Polynomial({0: Complex(Rational(2)), 1: Complex(Rational(-1))})

        self.assertEqual(p1 + p2, Polynomial({0: Complex(Rational(3))}))
        self.assertEqual(
            p1 - p2,
            Polynomial({0: Complex(Rational(-1)), 1: Complex(Rational(2))}),
        )
        self.assertEqual(
            -p1,
            Polynomial({0: Complex(Rational(-1)), 1: Complex(Rational(-1))}),
        )
        # (1 + X)(2 - X) = 2 + X - X^2
        expected_mul = Polynomial({
            0: Complex(Rational(2)),
            1: Complex(Rational(1)),
            2: Complex(Rational(-1)),
        })
        self.assertEqual(p1 * p2, expected_mul)
        self.assertNotEqual(p1, "not a polynomial")

    def test_derivative_and_evaluate(self) -> None:
        # P(X) = 5 + 4X - 3X^2 + X^3
        p = Polynomial({
            0: Complex(Rational(5)),
            1: Complex(Rational(4)),
            2: Complex(Rational(-3)),
            3: Complex(Rational(1)),
        })
        # P'(X) = 4 - 6X + 3X^2
        dp = p.derivative()
        self.assertEqual(
            dp,
            Polynomial({
                0: Complex(Rational(4)),
                1: Complex(Rational(-6)),
                2: Complex(Rational(3)),
            }),
        )
        # P''(X) = -6 + 6X
        ddp = dp.derivative()
        self.assertEqual(
            ddp,
            Polynomial({0: Complex(Rational(-6)), 1: Complex(Rational(6))}),
        )
        # P(2) = 5 + 8 - 12 + 8 = 9
        self.assertEqual(
            p.evaluate(Complex(Rational(2))),
            Complex(Rational(9)),
        )
        # P(0) = 5
        self.assertEqual(p.evaluate(Complex()), Complex(Rational(5)))

    def test_str(self) -> None:
        self.assertEqual(str(Polynomial()), "0 * X^0")
        p = Polynomial({
            0: Complex(Rational(-5)),
            1: Complex(Rational(4)),
            2: Complex(Rational(-93, 10)),
        })
        self.assertEqual(str(p), "-5 * X^0 + 4 * X^1 - 93/10 * X^2")
        cp = Polynomial({1: Complex(Rational(1), Rational(2))})
        self.assertEqual(str(cp), "(1 + 2i) * X^1")


class TestSolver(unittest.TestCase):
    def test_degree_0(self) -> None:
        all_reals = solve_polynomial(Polynomial())
        self.assertEqual(all_reals.degree, 0)
        self.assertEqual(all_reals.status, "all_reals")

        no_sol = solve_polynomial(Polynomial({0: Complex(Rational(-5))}))
        self.assertEqual(no_sol.degree, 0)
        self.assertEqual(no_sol.status, "no_solution")

    def test_degree_1(self) -> None:
        # 1 + 4X = 0 -> X = -1/4
        p = Polynomial({0: Complex(Rational(1)), 1: Complex(Rational(4))})
        res = solve_polynomial(p)
        self.assertEqual(res.degree, 1)
        self.assertEqual(res.status, "unique")
        self.assertEqual(res.solutions, [Complex(Rational(-1, 4))])

    def test_degree_2_double(self) -> None:
        # 1 - 2X + X^2 = 0 -> X = 1
        p = Polynomial({
            0: Complex(Rational(1)),
            1: Complex(Rational(-2)),
            2: Complex(Rational(1)),
        })
        res = solve_polynomial(p)
        self.assertEqual(res.status, "double")
        self.assertTrue(res.discriminant.is_zero())
        self.assertEqual(res.solutions, [Complex(Rational(1))])

    def test_degree_2_two_real(self) -> None:
        # 6 - 5X + X^2 = 0 -> X = 3, 2
        p = Polynomial({
            0: Complex(Rational(6)),
            1: Complex(Rational(-5)),
            2: Complex(Rational(1)),
        })
        res = solve_polynomial(p)
        self.assertEqual(res.status, "two_real")
        self.assertEqual(res.discriminant, Complex(Rational(1)))
        self.assertEqual(
            res.solutions,
            [Complex(Rational(3)), Complex(Rational(2))],
        )

    def test_degree_2_two_complex_real_coeffs(self) -> None:
        # Subject example: 1 + 2X + 5X^2 = 0 -> -1/5 +/- 2/5i
        p = Polynomial({
            0: Complex(Rational(1)),
            1: Complex(Rational(2)),
            2: Complex(Rational(5)),
        })
        res = solve_polynomial(p)
        self.assertEqual(res.status, "two_complex")
        self.assertEqual(res.discriminant, Complex(Rational(-16)))
        self.assertEqual(
            res.solutions,
            [
                Complex(Rational(-1, 5), Rational(2, 5)),
                Complex(Rational(-1, 5), Rational(-2, 5)),
            ],
        )

    def test_degree_2_complex_coeffs(self) -> None:
        # X^2 + 1 = 0 with complex coeff check: X^2 + i = 0
        p = Polynomial({
            0: Complex(Rational(0), Rational(1)),
            2: Complex(Rational(1)),
        })
        res = solve_polynomial(p)
        self.assertEqual(res.status, "two_complex")
        for sol in res.solutions:
            self.assertTrue(p.evaluate(sol).is_zero())

    def test_degree_gt_2(self) -> None:
        p = Polynomial({0: Complex(Rational(5)), 3: Complex(Rational(1))})
        res = solve_polynomial(p)
        self.assertEqual(res.degree, 3)
        self.assertEqual(res.status, "unsolvable_degree")


if __name__ == "__main__":
    unittest.main()
