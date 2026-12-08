# Saved outputs and the commands behind them

All commands are run from inside `code/`. Each file in this folder starts with the command that produced it.
The calibration is `β = 0.99`, `θ = 0.75`, `η = 6`, so the Calvo ceiling is 1.0592. In the outputs `D0` is the
initial dispersion `Δ₋₁`, `y` the initial normalized price level, and `err` the residual of the fixed point.

| Output file | Command | What it gives |
|---|---|---|
| `box.txt` | `python box.py` | Table 1: for each `φ`, `Δ₋₁` and `y`, the range `I(m)`, the smallest and largest reset price, the first reset relative to the inherited price level, and first-period inflation. Every path lies inside the range (`in=True`), also at `φ = 2`. About half a minute. |
| `unl.txt` | `python unl.py` | Section 7, starting guesses: three starting guesses at seven values of `y` from 0.001 to 10, `Δ₋₁` in {1, 2}, `φ` in {0.5, 1}; `spread_across_guesses` is the largest difference in the log of the first-period price level. About half a minute. |
| `unl2.txt` | `python unl2.py` | Section 7, the 60-point grid of `y` from 0.0001 to 20, `Δ₋₁` in {1, 1.3, 3}, `φ` in {0.5, 1}: two random starting guesses per point (largest difference 1.1e-08), and first-period inflation non-increasing in `y`. About twelve minutes. |
| `unls.txt` | `python unls.py` | Section 7, CRRA utility: `cond` is `φ(1 + |1 − 1/σ|)`, `L` the half-width of the symmetric range, `inbox` whether the path stays in it. It does in every case with `cond` below one; with `cond` above one some paths leave it, and all converge. Under a minute. |

`frisch.py` repeats the check for `φ` = 2, 3, 5 and 10 against bounds of another form. For the larger values
the iteration is slow and the run takes hours; no number in the paper depends on it, and its output is not
saved in this version. The paper's statement about `φ = 2` rests on `box.txt`.
