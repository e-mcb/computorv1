from computorv1.errors import MathError

EPSILON: float = 1e-12
PI: float = 3.141592653589793


def abs_val(x: int | float) -> int | float:
    return x if x >= 0 else -x


def is_close(a: int | float, b: int | float, tol: float = EPSILON) -> bool:
    return abs_val(a - b) <= tol


def gcd(a: int, b: int) -> int:
    a = abs_val(a)
    b = abs_val(b)
    while b != 0:
        a, b = b, a % b
    return a


def int_pow(base: int | float, exp: int) -> int | float:
    if exp < 0:
        raise MathError("Computorv1 only supports exponents n >= 0")
    if exp == 0:
        return 1
    temp = int_pow(base, exp // 2)
    if exp % 2 == 0:
        return temp * temp
    else:
        return base * temp * temp


def isqrt(n: int) -> int:
    if n < 0:
        raise MathError("Cannot compute isqrt of a negative number.")
    if n < 2:
        return n
    x = n
    y = (x + 1) // 2
    while y < x:
        x = y
        y = (x + n // x) // 2
    return x


def perfect_sqrt(n: int) -> int | None:
    if n < 0:
        return None
    root = isqrt(n)
    if root * root == n:
        return root
    else:
        return None


def real_sqrt(x: float, tol=1e-15, max_iter=1000):
    if x < 0:
        raise MathError(
            "Sqrt undefined for negative numbers in the real plane"
        )
    if x == 0:
        return 0.0
    y = x if x >= 1.0 else 1.0
    for _ in range(max_iter):
        nxt = 0.5 * (y + x / y)
        if abs_val(nxt - y) < tol * (1 + nxt):
            return nxt
        y = nxt
    return y


def factorial(n: int) -> int:
    if n < 0:
        raise MathError("Cannot compute the factorial of a negative integer")
    val = 1
    for k in range(2, n + 1):
        val *= k
    return val


def _compute_e(n: int = 25) -> float:
    e = 0.0
    fact = 1.0
    for k in range(n):
        if k > 0:
            fact *= k
        e += 1.0 / fact
    return e


E: float = _compute_e()
