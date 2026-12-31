# What Lean verifies

Lean 4.34.1 checks 41 public theorems in four independent files. They cover mathematical statements used in all ten hypotheses. The assumptions are explicit, including ideal loads, fixed conductances, linear sensors and matched components. No theorem establishes real-world efficiency, laboratory feasibility, novelty or a new physical law.

## A concrete result for the thermal sleeve

For H01 the numerical study predicted a sign change near 33.6 minutes. We can also check the algebra without trusting the numerical root finder. Take a single sinusoid about a fixed air temperature with zero mean bias. Hold the two heat capacities, the load and the source contact fixed. Only rear conductance changes, from a sleeved value a to a larger exposed value b.

Write q = ω². Let g be the source conductance, k the loaded conductance through the module, and x and y the front and rear heat capacities. The squared gain from source swing to face temperature difference is N(h)/D(h) for rear leakage h.

- N(h) = g²(h² + y²q)
- D(h) = [gh + k(g+h) − xyq]² + q[x(h+k) + y(g+k)]²

For positive parameters at positive frequency both denominators are strictly positive. Lean checks the identity N(a)D(b) − N(b)D(a) = g²(b−a) M(q), where

**M(q) = 2k(g² + gk + x²q)(y²q − ab) − k²[g² + (x² + 2xy)q] × (a+b).**

Thus a positive M favours the sleeve. For g = 2, k = 147/200, x = 12, y = 108, a = 3/100 and b = 35/100 in SI units, Lean reduces this expression to

**M(q) = (61725888/25)q² + (11653146729/125000)q − 18111429/20000000.**

The polynomial is strictly increasing for nonnegative rational q. There is at most one tie in this domain. For the published 5 K peak, 2 Ω test case, exact evaluations favour the sleeve at 2,016.23 seconds and the exposed block at 2,016.24 seconds. This brackets a sign change. The proof makes no claim that the root is rational. The period calculations use π ≈ 3141592653589793/10¹⁵ as a fixed rational. The symbolic identities do not depend on this approximation.

The two sample times describe numerical resolution only. Thermal contact, mean bias, waveform, converter startup and measurement uncertainty can move or eliminate a physical crossover. A different waveform requires a new comparison.

## Coverage by hypothesis

| ID | Checked statement | What remains empirical |
| --- | --- | --- |
| H01 | Heat balance including reversal, fixed-emf matched-load bound, transfer-function comparison, monotonic sign rule and nominal power intervals | Actual conductances, net power and duty cycle |
| H02 | Ideal independent loads bound either coil polarity on every finite trace. Modeled switching beats fixed above 8/27 correlation magnitude but loses to separate converters | Reaction force, sign prediction and control cost |
| H03 | Under linear mass scaling, split mean power cannot exceed the best feasible single mean | Worst-speed output, dwell time, bandwidth and travel limits |
| H04 | Equally timed ABBA reversal cancels a fixed offset and linear drift in the proposed wick response | Whether evaporation causes the measured signal |
| H05 | At 1.5× radius and 2.25× length, ionic resistance is unchanged, pressure drop at fixed flow scales to 4/9 and volume to 81/16 | Fittings, fouling, bypass and total pump draw |
| H06 | A matched bridge rejects common curvature. Gain half-mismatch e leaks exactly e times that curvature | Strain transfer, gain stability and noise |
| H07 | Reversal cancels constant offset. Three equally spaced calibrated channels reject an affine background | Other magnetization-odd artifacts and thermal spreading |
| H08 | For any finite sequence the storage correction is final energy minus initial energy | RF conversion, leakage and startup losses |
| H09 | Independent ideal Norton matching recovers R(I₁−I₂)²/8 over parallel loading. The ideal gain for a nonzero 2:1 pair is 1/9 | Optical losses, nonlinear response and disputed absolute power |
| H10 | A constant voltage offset changes discrete work by minus offset times residual charge, so cancels on balanced cycles | Whether heat timing improves net work |

## Reproduce the verification

With Lean 4.34.1 available as **lean** and Python 3.10 or newer, run these commands in the repository. The four source files use Lean's implicit Init library. They need no external Lean package or Mathlib checkout.

```text
lean --short-version
python check_lean.py
```

The **lean-toolchain** file selects the version for users of Elan. An isolated executable can be supplied with **python check_lean.py --lean "/path/to/lean"**. To check one file by itself, run **lean -j1 -DwarningAsError=true Thermal.lean**. The full checker also asks Lean to report every public theorem's axiom dependencies. It accepts only the standard foundations propext, Classical.choice and Quot.sound. No unfinished proof, project axiom or native evaluation shortcut is required.

**How the data check works.** The script requires the period, coils and tubes CSV tables to agree with their corresponding tables in results.json. It generates closed propositions from exact decimal fractions and asks Lean to check each inequality by kernel reduction. The absolute tolerance is 10⁻⁷ in the column's units, accounting for exported rounding.

| Table | Checked quantities | Individual values |
| --- | --- | ---: |
| period.csv | Raw sleeved and exposed powers in µW at all 120 periods | 240 |
| coils.csv | Switched net power in µW at all 101 correlations | 101 |
| tubes.csv | Ideal pressure and inventory ratios at all 81 radii | 162 |

These 503 comparisons cover five columns of three sweeps. They do not verify the entire Python program, numerical integration, optimizer, plots, untested columns or the original publications. The checker writes no files by default. After intentionally changing the models or proof sources, review the changes, run **python check_lean.py --write** to refresh lean-checks.json, then **python build.py** to rebuild the dashboard. The manifest records source hashes with line endings normalized. A different solver environment can change results.json and require rerunning the audit.
