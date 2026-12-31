/-!
# Motion harvesters (H02 and H03)

Exact rational arithmetic. The H02 samples are prescribed open-circuit
voltages from two sources of equal positive resistance. Ideal resistive
matching, no mutual coupling and no mechanical feedback are assumed.
Branch powers in H03 are means on the same input spectrum, normalized
to the same total moving mass.
-/
namespace Electricity.Motion

/-- Ideal power with a series connection. Encode reversed polarity by negating y. -/
def series (x y r : Rat) : Rat := (x+y)^2 / (8*r)

/-- Sum of independently matched powers. -/
def separate (x y r : Rat) : Rat := (x^2+y^2) / (4*r)

/-- The exact loss relative to separate loads is the other polarity's power. -/
theorem polarity_gap (x y r : Rat) (hr : 0 < r) :
    series x y r + series x (-y) r = separate x y r := by
  unfold series separate
  grind

theorem series_nonnegative (x y r : Rat) (hr : 0 < r) : 0 ≤ series x y r := by
  unfold series
  rw [Rat.div_def]
  apply Rat.mul_nonneg
  · by_cases h : 0 ≤ x + y
    · rw [show (x+y)^2 = (x+y)*(x+y) by grind]
      exact Rat.mul_nonneg h h
    · have hn : 0 ≤ -(x+y) := by grind
      rw [show (x+y)^2 = (-(x+y))*(-(x+y)) by grind]
      exact Rat.mul_nonneg hn hn
  · exact Rat.le_of_lt (Rat.inv_pos.mpr (Rat.mul_pos (by decide) hr))

/-- Even per-sample polarity selection cannot outperform independent matching. -/
theorem independent_bound (x y r : Rat) (hr : 0 < r) :
    series x y r ≤ separate x y r ∧ series x (-y) r ≤ separate x y r := by
  have h := polarity_gap x y r hr
  have ha := series_nonnegative x y r hr
  have hb := series_nonnegative x (-y) r hr
  grind

/-- The series bound also holds for a finite trace, with arbitrary polarity
at each sample. This compares unscaled sums, equivalent to comparing energies
after multiplying both sides by the same positive sampling interval. -/
theorem trace_bound (r : Rat) (hr : 0 < r) (trace : List (Rat × Rat × Bool)) :
    (trace.map fun (x, y, flip) => series x (if flip then -y else y) r).sum ≤
    (trace.map fun (x, y, _) => separate x y r).sum := by
  induction trace with
  | nil => simp
  | cons sample tail ih =>
    obtain ⟨x, y, flip⟩ := sample
    have h := independent_bound x y r hr
    have hs : series x (if flip then -y else y) r ≤ separate x y r := by
      cases flip
      · exact h.1
      · exact h.2
    simp only [List.map_cons, List.sum_cons]
    grind

/-- Matching voltages saturate the upper bound. Reversing one coil cancels them. -/
theorem equal_voltage (x r : Rat) (hr : 0 < r) :
    series x x r = separate x x r ∧ series x (-x) r = 0 := by
  have h := polarity_gap x x r hr
  have z : series x (-x) r = 0 := by unfold series; grind
  grind

/-- H02 in µW. Balanced sign windows, 25 µW ideal per pickup, 60% conversion,
95% correct decisions, 3 µW baseline and 4 µW extra for the switch. -/
def switchedNet (c : Rat) : Rat :=
  25 * (1 + (2*(19/20) - 1)*c) * (3/5) - 3 - 4

/-- Restrict c to [0,1] for the magnitude of a correlation. -/
theorem switching_threshold (c : Rat) :
    switchedNet c > 25 * (3/5) - 3 ↔ 8/27 < c := by
  unfold switchedNet
  grind

/-- At these costs even perfect magnitude cannot close the gap to
separate converters with their own standby draws. -/
theorem separate_net_wins (c : Rat) (hc : c ≤ 1) :
    switchedNet c < 2 * (25 * (3/5) - 3) := by
  unfold switchedNet
  grind

/-- At |correlation| = 4/5 the selector beats fixed wiring yet loses to
two separate converters. These comparisons include their specified overheads. -/
theorem nominal_power :
    switchedNet (4/5) = 94/5 ∧ (12 : Rat) < switchedNet (4/5) ∧
    switchedNet (4/5) < 2 * (25 * (3/5) - 3) := by
  decide +kernel

/-- H03. Linear mass scaling makes mean power a convex combination.
Any upper bound attained by a feasible single tuning bounds the split too.
This theorem does not apply to the minimum over multiple machine speeds. -/
theorem split_mean_bound (x y w best : Rat)
    (hw : 0 ≤ w) (hw' : w ≤ 1) (hx : x ≤ best) (hy : y ≤ best) :
    w*x + (1-w)*y ≤ best := by
  have ha := Rat.mul_le_mul_of_nonneg_left hx hw
  have hb := Rat.mul_le_mul_of_nonneg_left hy (show 0 ≤ 1-w by grind)
  have hc : w*best + (1-w)*best = best := by grind
  grind

end Electricity.Motion
