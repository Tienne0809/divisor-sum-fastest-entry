# 128 Big Numbers — Divisor Sum Fastest

[![make.fun](https://make.fun/badge.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Entry for the [make.fun bounty](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063): given N (1 ≤ N ≤ 128) integers X (2 ≤ X ≤ 4611686018427387903), print the sum of all positive divisors of each X.

## Approach

- Trial division by all primes ≤ 1000 (sieve at startup).
- Deterministic Miller–Rabin for 64-bit integers (bases 2, 325, 9375, 28178, 450775, 9780504, 1795265022).
- Pollard–Brent factorization with batched GCD for hard composites.
- Sigma computed from prime exponents: ∏ (p^(e+1) − 1)/(p − 1).
- Duplicate inputs are factored once.
- When many hard composites remain and the projected pure-Python cost is high, an optional native accelerator (same Miller–Rabin + Pollard–Brent algorithms, Montgomery multiplication) is compiled on the fly if a C compiler is available; its factor output is verified by product before use, and any failure falls back to the pure-Python path.

## Usage

```sh
python3 main.py < input.txt
```

Input: first line N, then N integers. Output: N lines, the divisor sum of each.
If `/input/*.in` files exist, each is processed to `/output/<id>.out` instead.

## License

MIT — see [LICENSE](LICENSE).
