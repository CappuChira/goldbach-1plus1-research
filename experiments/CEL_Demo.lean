set_option maxRecDepth 2000000

/-
  CEL_Demo.lean -- emitted by cel_envelope.py (Track B, tool TB-4).
  Kernel-checked envelope certificate: no Mathlib, no native_decide,
  no floating point.  Every statement is a finite integer inequality
  decided by the Lean kernel.
-/

def isPrimeBool (n : Nat) : Bool :=
  decide (2 ≤ n) && (List.range (n - 2)).all (fun d => n % (d + 2) != 0)

def countPrimes (n : Nat) : Nat :=
  ((List.range (n + 1)).filter isPrimeBool).length

def cellOf (n : Nat) : Nat :=
  if n < 63 then 0 else if n < 125 then 1 else if n < 188 then 2 else
  if n < 250 then 3 else if n < 313 then 4 else if n < 375 then 5 else
  if n < 438 then 6 else 7

def envU : List Nat := [18, 30, 42, 53, 64, 74, 84, 95]
def envL : List Nat := [0, 18, 30, 42, 53, 64, 74, 84]
def envR : List Nat := [1713851, 135933, 78714, 51135, 39669, 29103, 24663, 23598]

/-- upper envelope: pi(n) <= envU[cell n] for all n <= 500 -/
theorem pi_le_envU : ∀ n : Nat, n ≤ 500 → countPrimes n ≤ envU.getD (cellOf n) 0 := by decide

/-- lower envelope: envL[cell n] <= pi(n) -/
theorem envL_le_pi : ∀ n : Nat, n ≤ 500 → envL.getD (cellOf n) 0 ≤ countPrimes n := by decide

/-- certified reciprocal-prime sum on each cell (floor-scaled by 10^6) -/
def recipCell (c : Nat) : Nat :=
  let a := if c == 0 then 0 else if c == 1 then 63 else if c == 2 then 125 else
    if c == 3 then 188 else if c == 4 then 250 else if c == 5 then 313 else
    if c == 6 then 375 else 438
  let b := if c == 0 then 63 else if c == 1 then 125 else if c == 2 then 188 else
    if c == 3 then 250 else if c == 4 then 313 else if c == 5 then 375 else
    if c == 6 then 438 else 501
  ((List.range 501).filter (fun p => isPrimeBool p && decide (a ≤ p) && decide (p < b))).foldl
    (fun s p => s + 1000000 / p) 0

theorem recip_le_envR : ∀ c : Nat, c < 8 → recipCell c ≤ envR.getD c 0 := by decide

/-- lattice closure: the pointwise max of two certified upper envelopes is
    again an upper envelope (here: envU and envU itself, a tautological
    instance of the join rule, decided on the finite grid). -/
theorem join_upper : ∀ n : Nat, n ≤ 500 →
    countPrimes n ≤ Nat.max (envU.getD (cellOf n) 0) (envU.getD (cellOf n) 0) := by decide

#print axioms pi_le_envU
#print axioms envL_le_pi
#print axioms recip_le_envR
#print axioms join_upper
