/-!
Exact rational model checks for H05, H07 and H09.

Physical laws, calibration and operating conditions are inputs. These proofs
make no claim about laboratory efficiency or measurement uncertainty.
-/

namespace Electricity.Transport

/- H05. For radius r and length L, let the new tube have radius a*r and
   length a²*L. Each coefficient c is a fixed rational model parameter.
   The same fluid and temperature are assumed in the two configurations. -/

/-- Ionic resistance c*L/r², with c representing 1/(πσ) for a uniform bore. -/
theorem ionicResistance_preserved (c L r a : Rat) (hr : 0 < r) (ha : 0 < a) :
    c * (a^2 * L) / (a*r)^2 = c*L / r^2 := by
  have original := Rat.div_mul_cancel (a := c*L) (b := r^2)
    (Rat.ne_of_gt (Rat.pow_pos hr))
  have factor : c * (a^2 * L) = (c*L / r^2) * (a*r)^2 := by grind
  exact Eq.trans (congrArg (fun z => z / (a*r)^2) factor)
    (Rat.mul_div_cancel (Rat.ne_of_gt (Rat.pow_pos (Rat.mul_pos ha hr))))

/-- Poiseuille pressure drop c*L/r⁴ at fixed flow, c representing 8μQ/π.
    Using c for 8μ/π gives hydraulic resistance, the quantity tested by E03. -/
theorem pressureDrop_scaled (c L r a : Rat) (hr : 0 < r) (ha : 0 < a) :
    c * (a^2 * L) / (a*r)^4 = (c*L / r^4) / a^2 := by
  have original := Rat.div_mul_cancel (a := c*L) (b := r^4)
    (Rat.ne_of_gt (Rat.pow_pos hr))
  have scaled := Rat.div_mul_cancel (a := c*L / r^4) (b := a^2)
    (Rat.ne_of_gt (Rat.pow_pos ha))
  have factor : c * (a^2 * L) = ((c*L / r^4) / a^2) * (a*r)^4 := by grind
  exact Eq.trans (congrArg (fun z => z / (a*r)^4) factor)
    (Rat.mul_div_cancel (Rat.ne_of_gt (Rat.pow_pos (Rat.mul_pos ha hr))))

/-- The fluid inventory increases by the fourth power of the radius factor.
    The common area coefficient c represents π. -/
theorem inventory_scaled (c L r a : Rat) :
    c * (a*r)^2 * (a^2 * L) = a^4 * (c * r^2 * L) := by grind

/-- For E03, a = 3/2 gives 4/9 of the original tube pressure loss p at
    the same flow and 81/16 of the original volume v. This excludes fittings. -/
theorem rinse_example (p v : Rat) :
    p / ((3 : Rat)/2)^2 = 4*p/9 ∧ ((3 : Rat)/2)^4 * v = 81*v/16 := by grind

/- H07. A reversible voltage component s*q changes sign, while an offset b
   does not. Any other odd component would survive the same subtraction. -/

/-- Demodulation with a nonzero signed calibration slope recovers q. -/
theorem reversal_cancels_offset (b s q : Rat) (hs : s ≠ 0) :
    ((b+s*q) - (b-s*q)) / (2*s) = q := by
  have h : 2*s ≠ 0 := by grind
  rw [show (b+s*q) - (b-s*q) = q * (2*s) by grind]
  exact Rat.mul_div_cancel h

/-- At equally spaced positions x−d, x and x+d, the middle channel's excess
    is retained exactly against an affine calibrated background. -/
theorem hotspot_rejects_affine (b m x d excess : Rat) :
    (b + m*x + excess) - ((b + m*(x-d)) + (b + m*(x+d))) / 2 = excess := by
  grind

/- H09. For a linear Norton source with signed current i and shunt resistance
   r, let j be current through the shunt. The load sees voltage r*j and
   receives current i-j. No nonlinear diode or optical model is assumed. -/

def loadPower (r i j : Rat) : Rat := r*j*(i-j)
def matched (r i : Rat) : Rat := r*i^2/4

private theorem square_nonnegative (x : Rat) : 0 ≤ x^2 := by
  rw [show x^2 = x*x by grind]
  by_cases h : 0 ≤ x
  · exact Rat.mul_nonneg h h
  · have hn : 0 ≤ -x := by grind
    rw [show x*x = (-x)*(-x) by grind]
    exact Rat.mul_nonneg hn hn

/-- The ideal matched load attains the upper bound at j = i/2. -/
theorem matching_optimal (r i j : Rat) (hr : 0 < r) :
    loadPower r i j ≤ matched r i ∧ loadPower r i (i/2) = matched r i := by
  have h := Rat.mul_nonneg (Rat.le_of_lt hr) (square_nonnegative (i-2*j))
  unfold loadPower matched
  have gap : r*i^2/4 - r*j*(i-j) = r*(i-2*j)^2/4 := by grind
  grind

/-- Two identical shunts in parallel have equivalent resistance r/2.
    Independent matching can recover exactly the squared mismatch term. -/
theorem mismatch_identity (r i₁ i₂ : Rat) :
    matched r i₁ + matched r i₂ - matched (r/2) (i₁+i₂) =
      r*(i₁-i₂)^2/8 := by
  unfold matched
  grind

/-- Electrical power before any added conditioning or optical losses. -/
theorem independent_dominates_parallel (r i₁ i₂ : Rat) (hr : 0 < r) :
    matched (r/2) (i₁+i₂) ≤ matched r i₁ + matched r i₂ := by
  have h := Rat.mul_nonneg (Rat.le_of_lt hr) (square_nonnegative (i₁-i₂))
  have gap := mismatch_identity r i₁ i₂
  grind

/-- For a 2:1 nonzero current ratio, the predicted pre-loss gain is 1/9.
    The equality also holds at zero current without forming a 0/0 ratio. -/
theorem two_to_one_example (r i : Rat) :
    matched r (2*i) + matched r i = (10/9) * matched (r/2) (2*i+i) := by
  unfold matched
  grind

end Electricity.Transport
