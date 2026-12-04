# Python-Pattern — Study Notes & Daily Coding Hub

> A personal **practice, revision, and interview-prep notebook** for Python patterns, numerical algorithms, generators, and coding consistency.

---

## Quick Navigation (GitHub Pages & Repo Index)

| Section | Focus | Notes & Files |
| :--- | :--- | :--- |
| **Star Patterns (190-Day Challenge)** | Loop mastery, symmetry, spacing, fractals & ASCII geometry | [star_pattern/README.md](./star_pattern/README.md) |
| **Interview Pattern Questions** | Real interview problems, logic building, edge cases | [interview_pattern_question/README.md](./interview_pattern_question/README.md) |
| **Numerical Coding** | Prime numbers, binary/decimal conversion, math logic | [Numerical_Coding/README.md](./Numerical_Coding/README.md) |
| **Python Generators** | `yield`, `next()`, lazy evaluation, memory efficiency | [generator/README.md](./generator/README.md) |
| **Test & Scratchpad** | Quick experiments and syntax warmups | [test_coding/README.md](./test_coding/README.md) |
| **Root Interview Script** | Recursion (`factorial`) & generator expression (`count_vowels`) | [dev_trust_interview.py](./dev_trust_interview.py) |

---

## Pattern-Printing Cheat Sheet (Quick Revision)

When solving any 2D pattern problem, break it into **4 questions**:
1. **How many rows?** (`outer loop`: `for r in range(n)`)
2. **How many leading spaces per row?** (alignment)
3. **How many stars/characters per row?** (`inner loop`)
4. **What is the boundary condition?** (for hollow patterns: `r == 0`, `r == n - 1`, `c == 0`, `c == width - 1`)

### Core Formulas (0-indexed `r` from `0` to `n - 1`)

| Shape | Leading Spaces | Stars per Row | Key Condition |
| :--- | :--- | :--- | :--- |
| **Solid Square** | `0` | `n` | Always print `*` |
| **Hollow Square** | `0` | `n` | `r in (0, n-1) or c in (0, n-1)` |
| **Left Triangle (Inc)** | `0` | `r + 1` | `c <= r` |
| **Left Triangle (Dec)** | `0` | `n - r` | `c < n - r` |
| **Right Triangle (Inc)** | `n - r - 1` | `r + 1` | `c >= n - r - 1` |
| **Full Pyramid** | `n - r - 1` | `2 * r + 1` | Odd width growth |
| **Inverted Pyramid** | `r` | `2 * (n - r) - 1` | Odd width shrink |
| **Diamond (Manhattan)** | — | Grid `(2n-1) x (2n-1)` | `abs(r - mid) + abs(c - mid) <= mid` (solid) or `== mid` (hollow) |
| **X Cross** | — | Grid `n x n` | `r == c or r + c == n - 1` |
| **Plus Cross (`+`)** | — | Grid `n x n` | `r == mid or c == mid` |

---

## Daily Study & Revision Workflow

1. **Daily Consistency:** Open today's dated file in [`star_pattern/`](./star_pattern/README.md) (`<YYYY-MM-DD>_<pattern_name>.py`).
2. **Think Before Coding:** Write down the row/space/star formula on paper or in a comment before running.
3. **Verify & Refactor:** Run the script, compare output against the docstring, then simplify nested loops where possible.
4. **Weekly Revision:** Revisit 2–3 files from [`interview_pattern_question/`](./interview_pattern_question/README.md) and [`Numerical_Coding/`](./Numerical_Coding/README.md) and trace them by hand.

---

## Enabling GitHub Pages

To publish these notes as a clean study site:
1. Go to your GitHub repository **Settings → Pages**.
2. Under **Build and deployment → Source**, select **Deploy from a branch**.
3. Choose branch `main` and folder `/ (root)`, then click **Save**.
4. Your notes will be live at `https://one-numan.github.io/Python-Pattern/`.
