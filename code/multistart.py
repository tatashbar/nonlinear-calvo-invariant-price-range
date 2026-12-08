# Whole-path comparison across starting guesses (added in version 1.1).
# unl.py and unl2.py compare only the first-period price level across starting guesses. This program
# compares the whole path. After a deflation the iteration reaches different solutions from different
# guesses: they share the first-period price level and differ in the date at which the price level,
# having climbed above its steady-state value, falls back.
#
# Printed for each solve: err (the residual of the fixed point in log z), x0/y (first-period inflation),
# fall (the first date at which log z is below half of phi*log(m)), peak_x (the highest normalized price
# level), peak_Delta (the highest dispersion), PV/y (the present value of a unit tax stream relative to
# the inherited price level), dist (the largest difference of log z from the path of the first guess),
# in_range (whether every reset price lies in I(m) = [m^(-phi^2), m^phi]) and end (the distance of the last
# price level from the steady state).
import numpy as np
from unl import solve, beta, theta, eta

K = 600
D0 = 1.0


def fall_date(lz, top):
    return int(np.argmax(lz < 0.5 * top)) if np.any(lz < 0.5 * top) else -1


def pv(x, y):
    return (np.sum(beta ** np.arange(len(x)) * x) + beta ** len(x) / (1 - beta)) / y


def report(tag, y, phi, guess, ref=None):
    top = phi * np.log(D0 / y)
    x, D, lz, err, it = solve(y, D0, phi, guess=guess, omega=0.5, maxit=40000)
    dist = 0.0 if ref is None else float(np.max(np.abs(lz - ref)))
    print(f"{tag}: err={err:.0e} x0/y={x[0] / y:.6f} fall={fall_date(lz, top):3d} peak_x={x.max():.4g} "
          f"peak_Delta={D.max():.4g} PV/y={pv(x, y):.5g} dist={dist:.2e} "
          f"in_range={bool(lz.min() >= -phi * top - 1e-9 and lz.max() <= top + 1e-9)} end={abs(x[-1] - 1):.0e}", flush=True)
    return lz, x, D, err


print("Part A. Three starting guesses: zero, half of log(1/y) (a guess of unl.py), and phi*log(m).")
for phi in [0.5, 1.0, 2.0]:
    for y in [0.5, 0.2, 0.1, 0.01, 0.001]:
        top = phi * np.log(D0 / y)
        ref = report(f"phi={phi:g} y={y:g} guess=zero", y, phi, None)[0]
        report(f"phi={phi:g} y={y:g} guess=half", y, phi, np.full(K, np.log(1 / y) * 0.5), ref)
        report(f"phi={phi:g} y={y:g} guess=top ", y, phi, np.full(K, top), ref)

print("Part B. phi=1, y=0.01: guesses that hold log z at phi*log(m) until date T and at zero afterwards.")
phi, y = 1.0, 0.01
top = phi * np.log(D0 / y)
ref = None
found = {}
for T in range(90, 171):
    g = np.concatenate([np.full(T, top), np.zeros(K - T)])
    lz, x, D, err = report(f"T={T:3d}", y, phi, g, ref)
    if ref is None:
        ref = lz
    if err < 1e-10:
        found[fall_date(lz, top)] = (float(x.max()), float(D.max()), float(pv(x, y)))
dates = sorted(found)
print(f"distinct fall dates among converged solves: {len(dates)}, from {dates[0]} to {dates[-1]}; "
      f"consecutive: {dates == list(range(dates[0], dates[-1] + 1))}")
print(f"peak_x from {found[dates[0]][0]:.4g} to {found[dates[-1]][0]:.4g}; "
      f"PV/y from {found[dates[0]][2]:.5g} to {found[dates[-1]][2]:.5g}")

print("Part C. phi=1, y=0.01, guess zero: the path around the fall.")
x, D, lz, err, it = solve(y, D0, phi)
for s in [0, 50, 100, 104, 105, 106, 107, 108, 110, 120, 150]:
    prev = y if s == 0 else x[s - 1]
    print(f"s={s:3d} z={np.exp(lz[s]):.5g} x={x[s]:.5g} Delta={D[s]:.5g} x_s/x_(s-1)={x[s] / prev:.5f}")

print("Part D. Residual of the fixed point in 60-digit arithmetic (needs mpmath), phi=1, y=0.01.")
try:
    import mpmath as mp
    mp.mp.dps = 60

    def resid(lz):
        b_, th, et, ph = mp.mpf(beta), mp.mpf(theta), mp.mpf(eta), mp.mpf(phi)
        z = [mp.e ** mp.mpf(float(v)) for v in lz]
        xs, Ds, xp, Dp = [], [], mp.mpf(y), mp.mpf(D0)
        for s in range(K):
            xv = (th * xp ** (1 - et) + (1 - th) * z[s] ** (1 - et)) ** (1 / (1 - et))
            Dv = (1 - th) * (z[s] / xv) ** (-et) + th * (xv / xp) ** et * Dp
            xs.append(xv); Ds.append(Dv); xp, Dp = xv, Dv
        tail = (b_ * th) ** K / (1 - b_ * th)
        ca, cb, r = tail, tail, mp.mpf(0)
        for s in range(K - 1, -1, -1):
            ca = Ds[s] ** ph * xs[s] ** (et - 1 - ph) + b_ * th * ca
            cb = xs[s] ** (et - 1) + b_ * th * cb
            r = max(r, abs(mp.log(ca / cb) - mp.mpf(float(lz[s]))))
        return float(r)

    for T in [106, 125, 150]:
        g = np.concatenate([np.full(T, top), np.zeros(K - T)])
        x, D, lz, err, it = solve(y, D0, phi, guess=g, omega=0.5, maxit=40000)
        print(f"T={T}: fall={fall_date(lz, top)} err={err:.1e} residual in 60 digits={resid(lz):.2e}")
except ImportError:
    print("mpmath is not installed; part D skipped.")
