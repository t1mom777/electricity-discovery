/-!
H01. Exact arithmetic for a two-node thermoelectric model.
The only import is Lean's implicit Init. Quantities are rational in SI units
unless a definition explicitly states otherwise. These are conditional model
results. No claim about the measured parameters of a physical module follows.
-/
namespace Electricity.Thermal

/-- Signed heat input less signed heat output equals load dissipation
when the Seebeck emf balances the series voltage drop. The equal Joule split
is the one used in simulate.py, including during current reversal. -/
theorem heatBalance (k s tf tb i ri rl : Rat)
    (circuit : s * (tf - tb) = i * (ri + rl)) :
    (k * (tf - tb) + s * tf * i - i^2 * ri / 2) -
    (k * (tf - tb) + s * tb * i + i^2 * ri / 2) = i^2 * rl := by
  have work := congrArg (fun v : Rat => v * i) circuit
  grind

/-- At a fixed open voltage, the matched-load bound after clearing
positive denominators is just nonnegativity of the mismatch loss. -/
theorem mismatchIdentity (v ri rl : Rat) :
    v^2 * (ri + rl)^2 - 4 * ri * (v^2 * rl) = v^2 * (ri - rl)^2 := by
  grind

private theorem ratioLt (u v h k : Rat) (hh : 0 < h) (hk : 0 < k) :
    u / h < v / k ↔ u * k < v * h := by
  rw [Rat.div_lt_iff hh]
  have move : (v / k) * h = (v * h) / k := by grind
  rw [move, Rat.lt_div_iff hk]

private theorem square (a : Rat) : 0 ≤ a^2 := by
  by_cases ha : 0 ≤ a
  · exact Rat.pow_nonneg ha
  · have hn : 0 ≤ -a := by grind
    have hh : 0 ≤ (-a)^2 := Rat.pow_nonneg hn
    grind

/-- Bound for a fixed Thévenin equivalent. A changing thermal gradient
can change the emf, so this does not optimize the complete thermal model. -/
theorem matchedLoadBound (v ri rl : Rat) (hi : 0 < ri) (hl : 0 < rl) :
    v^2 * rl / (ri + rl)^2 ≤ v^2 / (4 * ri) := by
  have h1 : 0 < ri + rl := by grind
  have h2 : 0 < 4 * ri := by grind
  have diff := Rat.mul_nonneg (square v) (square (ri - rl))
  have mismatch := mismatchIdentity v ri rl
  have test := ratioLt (v^2) (v^2 * rl) (4 * ri) ((ri + rl)^2) h2 (Rat.pow_pos h1)
  grind

/- For a sinusoidal source with fixed air, let q = ω². The quantities g,h,k
are source, rear and loaded module conductances. The symbols x,y denote
front and rear heat capacities. These functions give |G Y|² and
|X Y + K(X+Y)|² for X = G+iωx and Y = H+iωy. -/
def num (g y h q : Rat) : Rat := g^2 * (h^2 + y^2 * q)
def den (g k x y h q : Rat) : Rat :=
  (g*h + k*(g+h) - x*y*q)^2 + q * (x*(h+k) + y*(g+k))^2

def gainSq (g k x y h q : Rat) : Rat := num g y h q / den g k x y h q

/-- With positive parameters and nonzero drive frequency, the denominator
is strictly positive even when its real part vanishes. -/
theorem denominatorPositive (g k x y h q : Rat)
    (hg : 0 < g) (hk : 0 < k) (hx : 0 < x) (hy : 0 < y)
    (hh : 0 < h) (hq : 0 < q) : 0 < den g k x y h q := by
  have xf := Rat.mul_pos hx (show 0 < h+k by grind)
  have yf := Rat.mul_pos hy (show 0 < g+k by grind)
  have sum : 0 < x*(h+k) + y*(g+k) := by grind
  have imag := Rat.mul_pos hq (Rat.pow_pos (n := 2) sum)
  have realPart := square (g*h + k*(g+h) - x*y*q)
  unfold den
  grind

/-- A scalar sign test for two mounts that differ only in rear leakage.
Use a for the sleeved value and b for the larger exposed value. -/
def margin (g k x y a b q : Rat) : Rat :=
  2*k*(g^2 + g*k + x^2*q)*(y^2*q - a*b) -
    k^2 * (g^2 + (x^2 + 2*x*y)*q) * (a+b)

/-- Cross multiplication cancels the common part of both transfer functions. -/
theorem gainFactor (g k x y a b q : Rat) :
    num g y a q * den g k x y b q - num g y b q * den g k x y a q =
    g^2 * (b-a) * margin g k x y a b q := by
  unfold num den margin
  grind

/-- At positive frequency, the sign of the margin exactly selects the
larger raw squared gain. Explicit denominator premises exclude singularities. -/
theorem sleeveWinsIff (g k x y a b q : Rat) (hg : 0 < g) (hab : a < b)
    (da : 0 < den g k x y a q) (db : 0 < den g k x y b q) :
    gainSq g k x y b q < gainSq g k x y a q ↔ 0 < margin g k x y a b q := by
  unfold gainSq
  rw [ratioLt _ _ _ _ db da, Rat.lt_iff_sub_pos, gainFactor]
  have p : 0 < g^2 * (b - a) :=
    Rat.mul_pos (Rat.pow_pos hg) ((Rat.lt_iff_sub_pos a b).mp hab)
  have m := Rat.mul_lt_mul_left (a := 0) (b := margin g k x y a b q) p
  grind

/-- Loaded K = 0.55 + 0.050² × 296 / (2+2) = 0.735 W/K. -/
theorem loadedConductance :
    (55 : Rat)/100 + (5/100)^2 * 296 / (2+2) = 147/200 := by decide +kernel

def nominal (q : Rat) := margin 2 (147/200) 12 108 (3/100) (35/100) q

private theorem coefficients (g k x y a b q : Rat) :
    margin g k x y a b q =
      (2*k*x^2*y^2) * q^2 +
      (2*k*((g^2+g*k)*y^2 - x^2*a*b) - k^2*(x^2+2*x*y)*(a+b)) * q -
      (2*k*(g^2+g*k)*a*b + k^2*g^2*(a+b)) := by
  unfold margin
  grind

/-- The nominal sign rule reduces to a quadratic in squared frequency. -/
theorem nominalQuadratic (q : Rat) :
    nominal q = 61725888/25 * q^2 + 11653146729/125000 * q -
      18111429/20000000 := by
  unfold nominal
  rw [coefficients]
  have eqs :
      2*(147/200 : Rat)*12^2*108^2 = 61725888/25 ∧
      2*(147/200 : Rat)*((2^2+2*(147/200))*108^2 - 12^2*(3/100)*(35/100)) -
        (147/200)^2*(12^2+2*12*108)*(3/100+35/100) = 11653146729/125000 ∧
      2*(147/200 : Rat)*(2^2+2*(147/200))*(3/100)*(35/100) +
        (147/200)^2*2^2*(3/100+35/100) = 18111429/20000000 := by decide +kernel
  rw [eqs.1, eqs.2.1, eqs.2.2]

/-- Only one sign transition is possible on the nonnegative q axis. -/
theorem nominalIncreasing (u v : Rat) (hu : 0 ≤ u) (huv : u < v) :
    nominal u < nominal v := by
  have hp : 0 < (61725888/25 : Rat) * (v+u) + 11653146729/125000 := by grind
  have diff : 0 < v-u := by grind
  have step := Rat.mul_pos diff hp
  rw [nominalQuadratic, nominalQuadratic, Rat.lt_iff_sub_pos]
  have factor :
      (61725888/25*v^2 + 11653146729/125000*v - 18111429/20000000) -
      (61725888/25*u^2 + 11653146729/125000*u - 18111429/20000000) =
      (v-u) * (61725888/25*(v+u) + 11653146729/125000) := by grind
  rw [factor]
  exact step

/-- No two distinct nonnegative squared frequencies tie by the sign test. -/
theorem uniqueTie (u v : Rat) (hu : 0 ≤ u) (hv : 0 ≤ v)
    (zu : nominal u = 0) (zv : nominal v = 0) : u = v := by
  by_cases less : u < v
  · have strict := nominalIncreasing u v hu less
    grind
  · by_cases more : v < u
    · have strict := nominalIncreasing v u hv more
      grind
    · grind

/-- Stated finite approximation to π. These checks do not bound true π. -/
def freqSq (seconds : Rat) : Rat :=
  (2 * (3141592653589793 / 1000000000000000) / seconds)^2

/-- For ±5 K, 25 mV/K loaded and 2 Ω, mean power in microwatts. -/
def rawMicroW (seconds h : Rat) : Rat :=
  (5 * 25)^2 / 4 * gainSq 2 (147/200) 12 108 h (freqSq seconds)

def sleeved (seconds : Rat) := rawMicroW seconds (3/100)
def exposed (seconds : Rat) := rawMicroW seconds (35/100)

/-- A sign bracket in seconds. This statement is about the two rational
samples and makes no assertion that a rational zero exists between them. -/
theorem reversalBracket :
    exposed (201623/100) < sleeved (201623/100) ∧
    sleeved (201624/100) < exposed (201624/100) := by decide +kernel

/-- The predicted 15-minute advantage is between 25.0% and 25.1%. -/
theorem fifteenMinutes :
    1320 < sleeved 900 ∧ sleeved 900 < 1321 ∧
    1055 < exposed 900 ∧ exposed 900 < 1056 ∧
    1250 * exposed 900 < 1000 * sleeved 900 ∧
    1000 * sleeved 900 < 1251 * exposed 900 := by decide +kernel

/-- A one-hour period reverses the ranking. -/
theorem oneHour :
    212 < sleeved 3600 ∧ sleeved 3600 < 213 ∧
    400 < exposed 3600 ∧ exposed 3600 < 401 := by decide +kernel

/-- A weak bare sink fails the 10% engineering gate in the same model. -/
theorem weakBareSink :
    10 * sleeved 900 < 11 * rawMicroW 900 (64/1000) := by decide +kernel

end Electricity.Thermal
