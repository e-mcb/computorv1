# AGENTS.md

Guidelines for AI assistants working on **computorv1** (42 subject v6.3).

## Project Goal
A Python polynomial equation solver for equations up to degree 2, with free-form input, exact rational arithmetic where possible, complex coefficients, derivative/convexity/inflection analysis, step-by-step output, and function plotting.

## Hard Subject Rules (`computrv1.pdf` v6.3)
- **No math library functions** for computation (only `+`, `-`, `*`, `/` on real numbers are permitted):
  - Do **not** use `math.sqrt`, `math.gcd`, `fractions.Fraction`, `cmath`, built-in `complex`, `numpy`, or `sympy` for solving/arithmetic.
  - Implement our own helpers in `math_utils.py`, `rational.py`, and `complex_num.py`.
  - Using `tkinter` (standard library GUI) for drawing pixels/axes in `plotter.py` is fine as long as polynomial evaluation uses our own code.
- **Stdin fallback**: If no CLI argument is provided, `./computor` must read the equation from `stdin`.
- **Mandatory output**: Reduced form, polynomial degree, discriminant polarity (when degree == 2), and solution(s), including edge cases (`0 = 0`, `c = 0` with `c != 0`, degree > 2).
- **Bonus structure**: Free-form entry is evaluated separately, plus 5 additional bonus features:
  1. Irreducible fractions (`rational.py`)
  2. Error handling for vocabulary/syntax mistakes (`errors.py`, `lexer.py`, `parser.py`)
  3. Derivatives, second derivatives, extrema, inflection points, and convexity
  4. Complex coefficients (`complex_num.py`)
  5. Function plotting (`plotter.py`)
  6. Intermediate calculation steps (buffer bonus; e.g. `--steps`)

## Working Style (User Writes the Code)
- **Do NOT write or edit source/test code files unless the user explicitly asks.** The user is learning Python by writing the project themselves.
- Act as a tutor and guide: explain Python concepts clearly, outline what to build next, review code the user writes, give hints/examples when helpful, and suggest unit tests for them to write.
- Keep explanations beginner-friendly (classes, magic methods, type hints, dicts, exceptions, `unittest`, etc.).
- Build bottom-up in small, testable steps.
- Keep mandatory CLI output clean and predictable; put extra analysis/steps behind optional flags or cleanly separated sections.

## Repository Layout
```text
computor                    # Executable entrypoint -> computorv1.cli.main()
computrv1.pdf               # Official 42 subject (v6.3)
computorv1/
  __init__.py
  errors.py                 # Custom exception hierarchy
  math_utils.py             # gcd, abs, int_pow, Newton sqrt, complex sqrt, constants (PI, E)
  rational.py               # Exact arbitrary-precision fractions (with float fallback plan for irrationals)
  complex_num.py            # Complex numbers built on our real number type
  polynomial.py             # Dict-based polynomial representation, reduction, eval, derivatives
  solver.py                 # Degree 0/1/2 solver (real & complex), steps, extrema/convexity/inflection
  lexer.py                  # Tokenizer for free-form expressions (numbers, X, i, pi, e, ops, parens)
  parser.py                 # Recursive-descent parser -> Polynomial equation
  cli.py                    # Argument parsing (argparse), stdin fallback, formatting
  plotter.py                # tkinter.Canvas function plotter (curve, axes, roots, extrema)
tests/
  test_computor.py          # unittest suite
```

## Coding Conventions
- Target standard Python 3 with no third-party dependencies.
- **flake8 / PEP 8 compliance** across all Python files (including `tests/`):
  - 4-space indentation, 79-char line limit (E501), 2 blank lines before top-level defs/classes, 1 blank line between methods, no trailing whitespace, single newline at EOF, no unused imports.
- Use clear type hints and short docstrings.
- Avoid `float` precision drift during algebraic manipulation: parse decimals directly into exact `Rational` values (e.g. `9.3` -> `93/10`).
- Only approximate to `float` when a value is genuinely irrational (`pi`, `e`, non-square `sqrt(d)`) or when rendering decimals / plot coordinates.
