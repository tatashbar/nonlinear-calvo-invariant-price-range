# An Invariant Price Range for the Nonlinear Calvo Model

Tohid Atashbar. Version v1.0, 8 December 2026. Not yet peer reviewed.

Archived on Zenodo: https://doi.org/10.5281/zenodo.24960276 (all versions). Version 1.0: https://doi.org/10.5281/zenodo.24960277 .

## What this is

A paper (`paper/price_range_lemma.pdf`, 13 pages, with its LaTeX source), the programs behind its numbers
(`code/`) and their saved outputs (`outputs/`).

It is the companion of "Selecting the Fiscal Theory in a Sticky-Price Game: Re-Anchoring, Off-Path Booms and
the Price of Nominal Debt", https://github.com/tatashbar/fiscal-theory-sticky-price-game, which uses its
results.

## The question

Take the nonlinear Calvo pricing block, with price dispersion as a state, and hold the marginal utility of
nominal spending constant, as an interest-rate peg does. Does a path of reset prices exist, and does it
converge, from an arbitrary initial price level and an arbitrary initial price dispersion? The reset-price map
is decreasing, so monotone fixed-point arguments do not apply, and direct bounds on dispersion do not close.

## What is in the paper

- A change of variables. In the integrals `X = ∫ p^(1-η)` and `D = ∫ p^(-η)` the Calvo recursion is linear
  (Lemma 1). `R = D/X` is a weighted mean of the inherited value `m` (initial dispersion divided by the initial
  normalized price level) and of the reciprocals of past reset prices, and each reset price is a weighted mean
  of future values of a power of `R` (Lemma 2).
- An invariant range. With log utility and a Frisch elasticity `1/φ` of at least one, the reset map sends the
  range between `m^(-φ²)` and `m^φ` into itself (Lemma 3). With CRRA utility a symmetric range is invariant
  when `φ(1 + |1 - 1/σ|) ≤ 1` (Lemma 4).
- Existence and convergence. A solution exists in the range, and every solution in the range converges to the
  steady state (Theorems 1 and 2). When the CRRA condition is strict, every bounded solution lies in the range
  (Proposition 1).
- Deep deflations. As the initial price level goes to zero, every reset price relative to it goes to infinity,
  uniformly over solutions, so inflation goes to the Calvo ceiling `θ^(-1/(η-1))` in every period (Lemma 5).
  The nominal present value of capped taxes then diverges when `β` times the ceiling is at least one
  (Corollary 1).
- Uniqueness of the solution that starts at the steady state (Proposition 2).
- Why no range of this form exists for a Frisch elasticity below one (Remark 1), and numerical checks
  (Table 1).

## What is known and is used as such

- The Calvo model and the law of motion of price dispersion: Calvo (1983), Yun (1996).
- The Schauder–Tychonoff fixed-point theorem, as in Granas and Dugundji (2003).
- The bound `θ^(-1/(η-1))` on trend inflation in the Calvo model is in Ascari and Sbordone (2014).
- No earlier statement of the change of variables as a route to a global existence result, of the invariant
  range or of the deep-deflation limit was found.

## Limits

- The marginal utility of nominal spending is constant throughout. Paths along which it varies, as when the
  policy rate moves, are not covered.
- The range is proved for a Frisch elasticity of at least one with log utility, and under
  `φ(1 + |1 - 1/σ|) ≤ 1` with CRRA utility. For a Frisch elasticity below one, existence and convergence are
  computed, not proved.
- Uniqueness is proved only from the steady state. From other initial states it is supported by computations
  with several starting guesses and is otherwise open.
- The numerical checks use one calibration (`β = 0.99`, `θ = 0.75`, `η = 6`).

## How to check

Python 3 with `numpy`. Run the programs from inside `code/`. `outputs/README.md` lists the command and the
output file behind each number. To rebuild the paper: `pdflatex price_range_lemma.tex`, three times, in
`paper/`; the reference list is written out in the source, so no bibliography program is needed.

## How this work was carried out

The modeling work in this paper was carried out by the author with the use of two AI systems, Claude Fable 5.2
(Anthropic) and Astra 6.2 (OpenAI), inside his own AI modeling tool, Economic Modeling Studio ("The Studio"),
https://github.com/tatashbar/Economic-Modeling-Studio, under the author's direction and step-by-step guidance;
see the section of that name in the paper. The author is responsible for the content and for any errors.

The views expressed are those of the author and do not necessarily represent the views of the IMF, its Executive
Board, or IMF management.

## Licence

Paper, saved outputs and text: CC BY 4.0. Programs: MIT License. See `LICENSE`.
