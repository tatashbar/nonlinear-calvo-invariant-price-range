# Saved outputs and the commands behind them

All commands are run from inside `code/`. Each file in this folder starts with the command that produced it.
The calibration is `β = 0.99`, `θ = 0.75`, `η = 6`, so the Calvo ceiling is 1.0592. In the outputs `D0` is the
initial dispersion `Δ₋₁`, `y` the initial normalized price level, and `err` the residual of the fixed point.

| Output file | Command | What it gives |
|---|---|---|
| `box.txt` | `python box.py` | Table 1: for each `φ`, `Δ₋₁` and `y`, the range `I(m)`, the smallest and largest reset price, the first reset relative to the inherited price level, and first-period inflation. Every path lies inside the range (`in=True`), also at `φ = 2`. About half a minute. |
| `unl.txt` | `python unl.py` | Section 8, starting guesses: three starting guesses at seven values of `y` from 0.001 to 10, `Δ₋₁` in {1, 2}, `φ` in {0.5, 1}; `spread_across_guesses` is the largest difference in the log of the first-period price level. About half a minute. |
| `unl2.txt` | `python unl2.py` | Section 8, the 60-point grid of `y` from 0.0001 to 20, `Δ₋₁` in {1, 1.3, 3}, `φ` in {0.5, 1}: two random starting guesses per point (largest difference 1.1e-08), and first-period inflation non-increasing in `y`. About twelve minutes. |
| `unls.txt` | `python unls.py` | Section 8, CRRA utility: `cond` is `φ(1 + |1 − 1/σ|)`, `L` the half-width of the symmetric range, `inbox` whether the path stays in it. It does in every case with `cond` below one; with `cond` above one some paths leave it, and all converge. Under a minute. |
| `multistart.txt` | `python multistart.py` | Section 8, several solutions after a large deflation, and Table 2. Part A: three starting guesses at `φ` in {0.5, 1, 2} and `y` in {0.5, 0.2, 0.1, 0.01, 0.001}; `x0/y` is first-period inflation, `fall` is the first date at which `log z` is below half of `φ log m`, `peak_x` the highest normalized price level, `PV/y` the present value of a unit tax stream relative to the inherited price level, `peak_Delta` the highest dispersion, `dist` the largest difference of `log z` from the path of the first guess, `in_range` whether every reset price lies in `I(m)`, and `end` the distance of the last price level from the steady state. Part B: `φ = 1`, `y = 0.01`, guesses that hold `log z` at `φ log m` until date `T`: one solution for each fall date from 106 to 152. Part C: the path around the fall. Part D: the residual of three solutions in 60-digit arithmetic (needs `mpmath`). The iteration uses a damping factor of 0.5; with another factor a guess can reach a neighbouring solution. About five minutes. |

`unl.txt` and `unl2.txt` compare starting guesses only through the first-period price level. Version 1.0 of the
paper read them as showing a single solution; `multistart.txt` shows that the paths differ later.

`frisch.txt` (`python frisch.py`, about four hours) repeats the check for `φ` = 2, 3, 5 and 10, `Δ₋₁` in {1, 3} and six
values of `y`, against bounds of another form, with three starting guesses per case; `spread` is the largest
difference of `log z` across the guesses. No number in the paper depends on it. It was added after version 1.1
and shows three things. All 48 cases converge (`err` below 1e-10) and stay inside the bounds. In ten cases the
guesses reach different solutions (`spread` between 9 and 30): `φ` = 2 and 3 at `y` = 0.0001 and 0.01, and `φ` = 5
at `y` = 0.01; this is the multiplicity of Section 8. In six cases the path does not return to the steady state
within the 600 periods of the program (`x_end` far above one): `φ` = 5 at `y` = 0.0001, and `φ` = 10 at `y` = 0.0001
and 0.01. For these cases the program does not show convergence; a longer horizon was not tried. The solver
prints overflow warnings while it iterates in some of these cases; they are not kept in the file. The paper's
statement about `φ = 2` rests on `box.txt`.
