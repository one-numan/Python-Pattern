[← Back to Main Notes](../README.md)

# Numerical Coding — Study Notes

> Core number-theory and base-conversion problems frequently asked in Python interviews.

---

## Files in This Section

| File | Topic |
| :--- | :--- |
| [bin_dec.py](./bin_dec.py) | Binary ↔ Decimal conversion |
| [prime_number_test.py](./prime_number_test.py) | Primality testing basics |
| [prime_numerical_check.py](./prime_numerical_check.py) | Numerical prime check variations |
| [prime_number_count.py](./prime_number_count.py) | Counting prime numbers in a range |

---

## Key Concepts to Remember

### 1. Prime Number Check
- Numbers `<= 1` are **not** prime.
- `2` is the only even prime.
- Only test divisors `d` from `2` up to `int(n ** 0.5) + 1`:
  - **Time complexity:** $O(\sqrt{n})$ per number.
- For counting many primes up to $N$, use the **Sieve of Eratosthenes** ($O(N \log \log N)$).

### 2. Binary ↔ Decimal
- **Decimal → Binary:** Repeatedly divide by `2` and collect remainders (`n % 2`) in reverse.
- **Binary → Decimal:** Multiply each bit by $2^{\text{position}}$ from right to left.
