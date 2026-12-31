/-!
Signal and energy checks for the rational models in H04, H06, H08 and H10.
These are conditional identities. No empirical response slope is assumed to
have been measured, and none of the identities implies positive net output.
-/

namespace Electricity.Signals

/- H04. k is the response per unit flux, and b is the electrode offset. -/
def wick (b k flux₁ flux₂ : Rat) : Rat := b + k * (flux₁ - flux₂) / 2

/-- Swapping two fluxes removes a fixed offset in the linear response. -/
theorem shutter_difference (b k x y : Rat) :
    (wick b k x y - wick b k y x) / 2 = k * (x - y) / 2 := by
  unfold wick
  grind

/-- An equally timed ABBA sequence also cancels linear drift d per reading.
    Any other shutter-correlated odd effect can survive this operation. -/
theorem shutter_abba (b d k x y : Rat) :
    (wick b k x y - wick (b+d) k y x - wick (b+2*d) k y x +
      wick (b+3*d) k x y) / 4 = k * (x - y) / 2 := by
  unfold wick
  grind

/- H06. Each patch's effective gain g includes its area and coefficient μ.
   c is common curvature, and s is the opposed curvature of an S-bend. -/
def bridge (g₁ g₂ c s : Rat) : Rat := (g₁ * (c+s) - g₂ * (c-s)) / 2

/-- A matched pair rejects common curvature and retains the opposed signal. -/
theorem bridge_matched (g c s : Rat) : bridge g g c s = g*s := by
  unfold bridge
  grind

/-- Half-mismatch e between gains adds exactly e*c of common-mode leakage. -/
theorem bridge_leakage (g e c s : Rat) :
    bridge (g+e) (g-e) c s = g*s + e*c := by
  unfold bridge
  grind

/- H08. Store energies are total joules in all buffers, for instance
   Σ Cᵢ Vᵢ² / 2 for fixed linear capacitors. Each interval supplies its end
   state. The next interval inherits that state as its starting energy. -/
structure Interval where
  load : Rat
  external : Rat
  stored : Rat

def corrected (initial : Rat) : List Interval → Rat
  | [] => 0
  | t :: ts => t.load + (t.stored - initial) - t.external + corrected t.stored ts

def delivered : List Interval → Rat
  | [] => 0
  | t :: ts => t.load - t.external + delivered ts

def finalStore (initial : Rat) : List Interval → Rat
  | [] => initial
  | t :: ts => finalStore t.stored ts

/-- Over any finite record, only the endpoint storage correction survives. -/
theorem buffers_telescope (initial : Rat) (ts : List Interval) :
    corrected initial ts = delivered ts + (finalStore initial ts - initial) := by
  induction ts generalizing initial with
  | nil =>
    rw [corrected, delivered, finalStore]
    grind
  | cons t ts ih =>
    rw [corrected, delivered, finalStore, ih t.stored]
    grind

/-- The total correction vanishes when the initial stored energy is restored. -/
theorem buffers_periodic (initial : Rat) (ts : List Interval)
    (closed : finalStore initial ts = initial) :
    corrected initial ts = delivered ts := by
  rw [buffers_telescope, closed]
  grind

/- H10. A record contains (voltage, signed charge increment) pairs.
   Positive charge enters the cell. Subtract auxiliaries once per record. -/
def charge : List (Rat × Rat) → Rat
  | [] => 0
  | (_, dq) :: xs => dq + charge xs

def work (bias : Rat) : List (Rat × Rat) → Rat
  | [] => 0
  | (v, dq) :: xs => -(v + bias) * dq + work bias xs

/-- A common voltmeter offset changes the discrete output work by
    minus the offset times the residual charge imbalance. -/
theorem work_offset (xs : List (Rat × Rat)) (bias : Rat) :
    work bias xs = work 0 xs - bias * charge xs := by
  induction xs with
  | nil =>
    rw [work, work, charge]
    grind
  | cons x xs ih =>
    obtain ⟨v, dq⟩ := x
    rw [work, work, charge, ih]
    grind

/-- The offset cancels for a charge-balanced cycle with equal auxiliary
    debit. This does not prove a preferred timing or recovery of the brine. -/
theorem closed_work_invariant (xs : List (Rat × Rat)) (bias aux : Rat)
    (closed : charge xs = 0) :
    work bias xs - aux = work 0 xs - aux := by
  rw [work_offset, closed]
  grind

end Electricity.Signals
