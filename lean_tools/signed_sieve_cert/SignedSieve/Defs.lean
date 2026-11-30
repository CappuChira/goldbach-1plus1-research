import SignedSieve.Sum
/-!
# Two-slot signed-marker divisor sieve: definitions

A **marker** is a finitely supported signed weight `lam_d` (`d ≤ R`).  It induces the one-slot
weight `slot lam R m = Σ_{d | m, d ≤ R} lam_d` and the **two-slot weight**

```
two lam R n = Σ_{1 ≤ m < n} slot lam R m · slot lam R (n - m)
```

(the slot `m` and the slot `n - m` of a Goldbach-type convolution).  For every `n ≥ 1` the
two-slot weight has the exact quasi-polynomial decomposition `two = n·A − E` with `A`, `E`
periodic of period `lcm(1..R)`; `Aint` / `Eint` are the integer scalings by `L = lcm(1..R)`
used by the kernel certificates (`Identity.lean`).

`flipOne` / `flipLam` are the **M1′ adversarial flip**: the marker is negated on a list `F`
of primes (the Goldbach primes of `n` inside `(D, R]`).  `slot_flip` and `two_flip` below are
proved for *all* `m`, `n` and *all* flip lists by induction — they are the constructive part
of the library; everything else is a finite kernel `decide` certificate.

Zero Mathlib, zero `sorry`, zero axioms.
-/

namespace SignedSieve

set_option maxRecDepth 400000
set_option maxHeartbeats 0
set_option exponentiation.threshold 1000000

/-- Sieve level of the finite model. -/
def R : Nat := 8

/-- `lcm(1..R)`, the common period of `A` and `E`. -/
def L : Nat := 840

/-! ## Markers -/

/-- Read a marker off a table (index `d`, default `0` outside the table). -/
def ofList (l : List Int) (d : Nat) : Int := l.getD d 0

/-- Möbius marker `lam_d = μ(d)`, `d ≤ 8`  (`μ(1)=1, μ(2)=μ(3)=μ(5)=μ(7)=-1, μ(6)=1`). -/
def lamM : Nat → Int := ofList [0, 1, -1, -1, 0, -1, 1, -1, 0]

/-- Liouville marker `lam_d = Σ_{r² | d} μ(d/r²) = (−1)^Ω(d)`, `d ≤ 8`. -/
def lamL : Nat → Int := ofList [0, 1, -1, -1, 1, -1, 1, -1, -1]

/-- GPY-1 marker `lam_d = μ(d)·⌊1024·log(8/d)⌋`, `d ≤ 8`  (data emitted by
`tools/signed_divisor_sieve_lab.py`; the logarithm is not machine-checked). -/
def lamG1 : Nat → Int := ofList [0, 2129, -1419, -1004, 0, -481, 294, -136, 0]

/-- GPY-2 marker `lam_d = μ(d)·⌊1024·log(8/d)⌋²`, `d ≤ 8`. -/
def lamG2 : Nat → Int := ofList [0, 4532641, -2013561, -1008016, 0, -231361, 86436, -18496, 0]

/-- Unsigned twin of GPY-1 (the sign of `μ` removed): the "no sign" reference. -/
def lamA1 : Nat → Int := ofList [0, 2129, 1419, 1004, 709, 481, 294, 136, 0]

/-- Integer primality test (trial division; `Nat.Prime` does not exist in core Lean). -/
def isPrime (n : Nat) : Bool := n >= 2 && (List.range n).all (fun d => d < 2 || n % d != 0)

/-- Number of distinct prime divisors of `n` (`n ≤ 64` is all the library needs). -/
def nPrimes (n : Nat) : Nat :=
  ((List.range (n + 1)).filter (fun d => isPrime d && n % d == 0)).length

/-- `n` is divisible by the square of a prime. -/
def sqDiv (n : Nat) : Bool :=
  (List.range (n + 1)).any (fun d => isPrime d && n % (d * d) == 0)

/-- Möbius function computed from scratch (independent of the marker table). -/
def mu (n : Nat) : Int :=
  if n == 0 then 0 else if sqDiv n then 0 else if nPrimes n % 2 == 0 then 1 else -1

/-- Liouville function `λ(n) = (−1)^Ω(n)` computed from scratch: `Ω` is the number of prime
factors counted with multiplicity, obtained by stripping the smallest prime factor. -/
def omega : Nat → Nat
  | 0 => 0
  | n + 1 => omegaFuel n (n + 1)
where
  /-- strip prime factors (fuel = `n`). -/
  omegaFuel : Nat → Nat → Nat
    | 0, _ => 0
    | _ + 1, 0 => 0
    | k + 1, m + 1 =>
        if m + 1 == 1 then 0
        else
          let p := ((List.range (m + 2)).find? (fun d => d >= 2 && (m + 1) % d == 0)).getD 0
          if p == 0 then 0 else 1 + omegaFuel k ((m + 1) / p)

/-- Liouville function. -/
def liou (n : Nat) : Int := if omega n % 2 == 0 then 1 else -1

/-- Fuel-based binary logarithm (`Nat.log` is well-founded, `decide` does not unfold it). -/
def logFuel (b : Nat) : Nat → Nat → Nat
  | 0, _ => 0
  | _ + 1, 0 => 0
  | k + 1, n + 1 => if n + 1 < b then 0 else 1 + logFuel b k ((n + 1) / b)

/-- **Dyadic GPY marker**, fully machine-defined: `lam_d = μ(d)·⌊S·log₂(R/d)⌋` with `S = 1024`,
evaluated as `Nat.log 2 (R^S / d^S)` (floor division; the two agree because `S·log₂(R/d)` is
never within `d^{-S}` of an integer for `d ≤ R`). -/
def lamD0 (d : Nat) : Int :=
  mu d * (logFuel 2 3200 ((R ^ 1024) / (d ^ 1024)) : Int)

/-- The dyadic GPY marker as a table (the kernel checks `lamD = lamD0` on `d ≤ R` in
`Cert.lean`; the table keeps every later `decide` certificate cheap). -/
def lamD : Nat → Int := ofList [0, 3072, -2048, -1448, 0, -694, 424, -197, 0]

/-! ## One-slot and two-slot weights -/

/-- One-slot weight `slot lam R m = Σ_{d | m, 1 ≤ d ≤ R} lam_d`. -/
def slot (lam : Nat → Int) (R m : Nat) : Int :=
  sumMap (fun d => if d != 0 && m % d == 0 then lam d else 0) (List.range (R + 1))

/-- One-slot weight with the end points of the convolution removed (`m = 0`, `m = n`). -/
def slotNZ (lam : Nat → Int) (R n m : Nat) : Int :=
  if m = 0 ∨ m = n then 0 else slot lam R m

/-- Two-slot weight `two lam R n = Σ_{1 ≤ m < n} slot lam R m · slot lam R (n − m)`. -/
def two (lam : Nat → Int) (R n : Nat) : Int :=
  sumMap (fun m => slotNZ lam R n m * slotNZ lam R n (n - m)) (List.range (n + 1))

/-! ## The M1′ adversarial flip -/

/-- Negate the marker at one divisor. -/
def flipOne (p : Nat) (lam : Nat → Int) (d : Nat) : Int := if d = p then -lam d else lam d

/-- Negate the marker on a list of divisors. -/
def flipLam : List Nat → (Nat → Int) → Nat → Int
  | [], lam => lam
  | p :: F, lam => flipOne p (flipLam F lam)

/-- The flipped one-slot weight, written as an explicit correction of the original one:
`u m = Σ_{p ∈ F, p | m} lam_p`. -/
def flipU (lam : Nat → Int) (n m : Nat) (F : List Nat) : Int :=
  if m = 0 ∨ m = n then 0
  else sumMap (fun p => if p != 0 && m % p == 0 then lam p else 0) F

/-- Goldbach primes of `n` inside `(D, R]`: the flip set of the M1′ adversary. -/
def goldbachFlip (n D R : Nat) : List Nat :=
  ((List.range (R + 1)).filter (fun p => D < p && isPrime p && p < n && isPrime (n - p)))

/-! ## The quasi-polynomial decomposition `two = n·A − E` -/

/-- Lattice remainder `ρ_{d,e}(s)`, `s = n mod lcm(d,e)`: the solutions of `d | m`,
`e | s − m` form the class `m ≡ m₀ (mod l)`; `ρ ∈ (−l, l]` and `C_{d,e}(n) = (n − ρ)/l`. -/
def rho (d e s : Nat) : Int :=
  let l := Nat.lcm d e
  let g := Nat.gcd d e
  if s % g != 0 then 0
  else
    let m0 := ((List.range l).find? (fun m => m % d == 0 && (s + l - m) % e == 0)).getD 0
    if m0 == 0 then (if s == 0 then (l : Int) else (s : Int))
    else if s <= m0 then (s : Int)
    else (s : Int) - (l : Int)

/-- `Aint(n) = L·A(n)`, `A(n) = Σ_{(d,e): gcd(d,e) | n} lam_d lam_e / lcm(d,e)`. -/
def Aint (lam : Nat → Int) (R L n : Nat) : Int :=
  sumMap (fun d => sumMap (fun e =>
      if d != 0 && e != 0 && n % Nat.gcd d e == 0 then
        lam d * lam e * ((L / Nat.lcm d e : Nat) : Int)
      else 0) (List.range (R + 1))) (List.range (R + 1))

/-- `Eint(n) = L·E(n)`, `E(n) = Σ_{(d,e): gcd(d,e) | n} lam_d lam_e ρ_{d,e}(n)/lcm(d,e)`. -/
def Eint (lam : Nat → Int) (R L n : Nat) : Int :=
  sumMap (fun d => sumMap (fun e =>
      if d != 0 && e != 0 then
        lam d * lam e * ((L / Nat.lcm d e : Nat) : Int) * rho d e (n % Nat.lcm d e)
      else 0) (List.range (R + 1))) (List.range (R + 1))

/-! ## Constructive lemmas on the flip (all `n`, all flip lists) -/

theorem add_neg_two_mul (a : Int) : a + -2 * a = -a := by
  have h2 : (2 : Int) * a = a + a := by rw [Int.two_mul]
  rw [Int.neg_mul, h2, Int.neg_add, ← Int.add_assoc, Int.add_right_neg, Int.zero_add]

/-- Flipping one divisor changes the one-slot weight by `−2·lam_p` exactly when `p | m`. -/
theorem slot_flip_one (lam : Nat → Int) (R m p : Nat) :
    slot (flipOne p lam) R m = slot lam R m
      + sumMap (fun d => if d = p then (if p != 0 && m % p == 0 then -2 * lam p else 0) else 0)
          (List.range (R + 1)) := by
  unfold slot
  have h1 : (fun d => if d != 0 && m % d == 0 then flipOne p lam d else 0)
      = (fun d => (if d != 0 && m % d == 0 then lam d else 0)
          + (if d = p then (if p != 0 && m % p == 0 then -2 * lam p else 0) else 0)) := by
    funext d
    unfold flipOne
    by_cases hd : d = p
    · subst hd
      by_cases h : d != 0 && m % d == 0
      · simp only [h, ↓reduceIte, add_neg_two_mul]
      · simp [h]
    · simp [hd]
  rw [h1, sumMap_add]

/-- A divisor that is not flipped keeps its marker value. -/
theorem flipLam_of_not_mem {F : List Nat} {lam : Nat → Int} {p : Nat} (h : p ∉ F) :
    flipLam F lam p = lam p := by
  induction F with
  | nil => rfl
  | cons q t ih =>
    simp only [List.mem_cons, not_or] at h
    unfold flipLam flipOne
    rw [if_neg h.1]
    exact ih h.2

/-- **One-slot flip identity** (constructive): for every `m` and every duplicate-free flip list
`F` of divisors `≤ R`, `slot (flipLam F lam) R m = slot lam R m − 2·Σ_{p ∈ F, p | m} lam_p`. -/
theorem slot_flip (lam : Nat → Int) (R m : Nat) {F : List Nat} (hF : F.Nodup)
    (hR : ∀ p ∈ F, p < R + 1) :
    slot (flipLam F lam) R m
      = slot lam R m - 2 * sumMap (fun p => if p != 0 && m % p == 0 then lam p else 0) F := by
  induction F with
  | nil => simp [flipLam, sumMap]
  | cons p t ih =>
    have hpt : p ∉ t := (List.nodup_cons.mp hF).1
    have ht : t.Nodup := (List.nodup_cons.mp hF).2
    have hp : p < R + 1 := hR p (List.mem_cons_self ..)
    have hRt : ∀ q ∈ t, q < R + 1 := fun q hq => hR q (List.mem_cons_of_mem p hq)
    rw [flipLam, slot_flip_one, ih ht hRt, flipLam_of_not_mem hpt, sumMap_range_ind, sumMap_cons,
      if_pos hp]
    by_cases hm : p != 0 && m % p == 0
    · simp only [hm, ↓reduceIte, Int.mul_add, Int.sub_eq_add_neg, Int.neg_add]
      simp only [Int.neg_mul, Int.mul_neg]
      ac_rfl
    · simp [hm]

/-- The flip only changes signs, so `|lam*_d| = |lam_d|` for every `d`. -/
theorem flipLam_natAbs (F : List Nat) (lam : Nat → Int) (d : Nat) :
    (flipLam F lam d).natAbs = (lam d).natAbs := by
  induction F with
  | nil => rfl
  | cons p t ih =>
    unfold flipLam
    unfold flipOne
    split
    · rw [Int.natAbs_neg, ih]
    · exact ih

/-- The flip only changes signs, so the ℓ² energy of the marker is **exactly** invariant. -/
theorem flipLam_sq (F : List Nat) (lam : Nat → Int) (d : Nat) :
    flipLam F lam d * flipLam F lam d = lam d * lam d := by
  induction F with
  | nil => rfl
  | cons p t ih =>
    unfold flipLam
    unfold flipOne
    split
    · rw [Int.neg_mul_neg, ih]
    · exact ih

/-- **ℓ² energy invariance of the M1′ flip** (constructive, all `R`, all flip lists). -/
theorem flip_energy (F : List Nat) (lam : Nat → Int) (R : Nat) :
    sumMap (fun d => flipLam F lam d * flipLam F lam d) (List.range (R + 1))
      = sumMap (fun d => lam d * lam d) (List.range (R + 1)) := by
  apply sumMap_congr
  intro d
  exact flipLam_sq F lam d

/-- The flipped guarded one-slot weight. -/
theorem slotNZ_flip (lam : Nat → Int) (R n m : Nat) {F : List Nat} (hF : F.Nodup)
    (hR : ∀ p ∈ F, p < R + 1) :
    slotNZ (flipLam F lam) R n m = slotNZ lam R n m - 2 * flipU lam n m F := by
  unfold slotNZ flipU
  by_cases h : m = 0 ∨ m = n
  · simp [h]
  · simp only [h, ↓reduceIte]
    exact slot_flip lam R m hF hR

/-! ## The general two-slot flip identity (constructive) -/

/-- General two-slot flip: for any two weights `w`, `u` and every `n`,
`Σ_m (w m − 2u m)(w (n−m) − 2u (n−m)) = Σ_m w m w (n−m) − 4 Σ_m u m w (n−m) + 4 Σ_m u m u (n−m)`. -/
theorem two_flip_gen (w u : Nat → Int) (n : Nat) :
    sumMap (fun m => (w m - 2 * u m) * (w (n - m) - 2 * u (n - m))) (List.range (n + 1))
      = sumMap (fun m => w m * w (n - m)) (List.range (n + 1))
        - 4 * sumMap (fun m => u m * w (n - m)) (List.range (n + 1))
        + 4 * sumMap (fun m => u m * u (n - m)) (List.range (n + 1)) := by
  have hpt : ∀ m, (w m - 2 * u m) * (w (n - m) - 2 * u (n - m))
      = w m * w (n - m) - 2 * (w m * u (n - m) + u m * w (n - m))
        + 4 * (u m * u (n - m)) := fun m => mul_sub_two _ _ _ _
  calc sumMap (fun m => (w m - 2 * u m) * (w (n - m) - 2 * u (n - m))) (List.range (n + 1))
      = sumMap (fun m => w m * w (n - m) - 2 * (w m * u (n - m) + u m * w (n - m))
          + 4 * (u m * u (n - m))) (List.range (n + 1)) := by
        apply sumMap_congr
        intro m
        exact hpt m
    _ = sumMap (fun m => w m * w (n - m)) (List.range (n + 1))
        - sumMap (fun m => 2 * (w m * u (n - m) + u m * w (n - m))) (List.range (n + 1))
        + sumMap (fun m => 4 * (u m * u (n - m))) (List.range (n + 1)) := by
        rw [sumMap_add, sumMap_sub]
    _ = sumMap (fun m => w m * w (n - m)) (List.range (n + 1))
        - 2 * (sumMap (fun m => w m * u (n - m)) (List.range (n + 1))
            + sumMap (fun m => u m * w (n - m)) (List.range (n + 1)))
        + 4 * sumMap (fun m => u m * u (n - m)) (List.range (n + 1)) := by
        rw [sumMap_mul_left, sumMap_add, sumMap_mul_left]
    _ = sumMap (fun m => w m * w (n - m)) (List.range (n + 1))
        - 4 * sumMap (fun m => u m * w (n - m)) (List.range (n + 1))
        + 4 * sumMap (fun m => u m * u (n - m)) (List.range (n + 1)) := by
        have hsym : sumMap (fun m => u m * w (n - m)) (List.range (n + 1))
            = sumMap (fun m => w m * u (n - m)) (List.range (n + 1)) := by
          rw [sumMap_range_complement (fun m => u m * w (n - m)) n]
          apply sumMap_congr_on
          intro m hm
          rw [List.mem_range] at hm
          have h1 : n - (n - m) = m := by omega
          rw [h1, Int.mul_comm]
        have h2 : ∀ X : Int, (2 : Int) * (X + X) = 4 * X := by
          intro X
          rw [← Int.two_mul X, ← Int.mul_assoc]
          rfl
        rw [hsym, h2]

/-- **Two-slot flip identity** (constructive): for every `n` and every duplicate-free flip list
`F` of divisors `≤ R`,

```
two (flipLam F lam) R n = two lam R n
  − 4·Σ_{1 ≤ m < n} u(m)·w(n−m) + 4·Σ_{1 ≤ m < n} u(m)·u(n−m),   u(m) = Σ_{p ∈ F, p | m} lam_p.
```
-/
theorem two_flip (lam : Nat → Int) (R n : Nat) {F : List Nat} (hF : F.Nodup)
    (hR : ∀ p ∈ F, p < R + 1) :
    two (flipLam F lam) R n = two lam R n
      - 4 * sumMap (fun m => flipU lam n m F * slotNZ lam R n (n - m)) (List.range (n + 1))
      + 4 * sumMap (fun m => flipU lam n m F * flipU lam n (n - m) F) (List.range (n + 1)) := by
  unfold two
  have hpt : ∀ m, slotNZ (flipLam F lam) R n m * slotNZ (flipLam F lam) R n (n - m)
      = (slotNZ lam R n m - 2 * flipU lam n m F)
        * (slotNZ lam R n (n - m) - 2 * flipU lam n (n - m) F) := by
    intro m
    rw [slotNZ_flip lam R n m hF hR, slotNZ_flip lam R n (n - m) hF hR]
  calc sumMap (fun m => slotNZ (flipLam F lam) R n m * slotNZ (flipLam F lam) R n (n - m))
        (List.range (n + 1))
      = sumMap (fun m => (slotNZ lam R n m - 2 * flipU lam n m F)
          * (slotNZ lam R n (n - m) - 2 * flipU lam n (n - m) F)) (List.range (n + 1)) := by
        apply sumMap_congr
        intro m
        exact hpt m
    _ = _ := two_flip_gen (slotNZ lam R n) (fun m => flipU lam n m F) n

end SignedSieve
