# HANDOFF.md

Current status, decisions, and roadmap for **computorv1**.

## Current State
- **17/17 unit tests passing** (`python3 -m unittest discover -s tests -v`).
- [computorv1/errors.py](file:///home/mzutter/Desktop/computorv1/computorv1/errors.py): complete (`ComputorError`, `LexerError`, `ParserError`, `MathError`).
- [computorv1/math_utils.py](file:///home/mzutter/Desktop/computorv1/computorv1/math_utils.py): complete (`EPSILON`, `PI`, `E` via `_compute_e`, `abs_val`, `is_close`, `gcd`, `int_pow`, `isqrt`, `perfect_sqrt`, `real_sqrt`, `factorial`).
- [computorv1/rational.py](file:///home/mzutter/Desktop/computorv1/computorv1/rational.py): complete (exact reduced fractions + `float` promotion via `approx`, arithmetic, comparisons, `is_zero`, `sqrt`).
- [computorv1/complex_num.py](file:///home/mzutter/Desktop/computorv1/computorv1/complex_num.py): implementation complete (including `sqrt`); **unit tests (`TestComplex`) still to write**.
- [computorv1/cli.py](file:///home/mzutter/Desktop/computorv1/computorv1/cli.py): 2-line stub (`build_parser`).
- [tests/test_computor.py](file:///home/mzutter/Desktop/computorv1/tests/test_computor.py): `TestErrors`, `TestMathUtils`, and `TestRational` complete and passing.
- All other modules (`polynomial.py`, `solver.py`, `lexer.py`, `parser.py`, `plotter.py`) are currently empty.
- **flake8 cleanup pending**: code (including `tests/`) should be **flake8 compliant** (line lengths, blank lines, trailing whitespace, EOF newlines, unused imports). `flake8` is not currently installed in this environment.

## Collaboration Rule
- **The user writes all code themselves** to learn Python hands-on. Do not create or edit `.py` files unless explicitly asked — guide, explain concepts, suggest structure, and review what they write.

## Confirmed Design Decisions
- Keep coefficients as exact integers / irreducible fractions (`Rational`) as long as possible.
- **Irrational fallback**: promote to `float` (`is_exact = False`) only when an irrational value enters the calculation (`pi`, `e`, or a non-perfect-square `sqrt(...)`). Exact `Rational` stays exact whenever possible.
- Support real coefficients outside `Q` (notably constants `pi`, `e`, and `sqrt(...)` in the parser).
- Support complex coefficients and complex square roots.
- Compute symbolic derivatives `P'(X)` and `P''(X)` for polynomials of **any** degree:
  - Exact extrema when `deg(P') <= 2` (i.e. `deg(P) <= 3`) for real polynomials.
  - Exact inflection points and convexity intervals (`P''(x) > 0` convex, `< 0` concave, sign change = inflection) when `deg(P'') <= 2` (i.e. `deg(P) <= 4`) for real polynomials.
- Free-form entry via a custom lexer and parser with clear syntax/vocabulary error messages.
- Plotting in a window using Python's built-in `tkinter.Canvas` (zero external dependencies).
- Optional intermediate calculation steps (`--steps`).

## Roadmap
- [x] Step 1: `errors.py` and `math_utils.py` (exceptions, `abs`, `gcd`, `int_pow`, `isqrt`, Newton `sqrt`, `PI`/`E` constants) + unit tests
- [x] Step 2: `rational.py` (exact irreducible fractions + `float` fallback wrapper) + unit tests
- [/] Step 3: `complex_num.py` (pair of real numbers + complex `sqrt`) — code done, needs `TestComplex` unit tests
- [ ] Step 4: `polynomial.py` (`dict[int, coeff]`, reduction, degree, evaluation, derivatives) + unit tests
- [ ] Step 5: `solver.py` (degree 0/1/2 real & complex, steps, extrema/convexity/inflection) + unit tests
- [ ] Step 6: `lexer.py` and `parser.py` (free-form input, `pi`, `e`, `sqrt`, `i`, `X`, error handling) + unit tests
- [ ] Step 7: `cli.py` (`argparse`, `stdin` fallback, clean formatting, flags)
- [ ] Step 8: `plotter.py` (`tkinter.Canvas` plot window)
- [ ] Polish: flake8 compliance pass across `computorv1/` and `tests/`

## Next Step
1. Add `TestComplex` unit tests to [tests/test_computor.py](file:///home/mzutter/Desktop/computorv1/tests/test_computor.py) to finish Step 3.
2. Start Step 4: guide the user through `computorv1/polynomial.py` (`dict[int, Complex]`, reduction, degree, evaluation, derivatives).
3. Keep all new code flake8-compliant (and do a quick cleanup pass on existing files).
