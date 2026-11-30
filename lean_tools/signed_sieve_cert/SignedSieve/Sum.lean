/-!
# Finite integer sums over `List Nat`

The whole library is built on one structural sum,

```
sumMap f [a, b, c] = f a + f b + f c + 0
```

together with the algebraic rules (`sumMap_add`, `sumMap_sub`, `sumMap_mul_left`,
`sumMap_mul_right`), the swap of a double sum, and the reflection `m ↦ n - m` of
`List.range (n + 1)`.  These are the only "analysis" the two-slot identities need; they are
proved by induction on lists, so every later theorem rests on the kernel alone.

Zero Mathlib, zero `sorry`, zero axioms.
-/

namespace SignedSieve

/-- `sumMap f l = Σ_{x ∈ l} f x` (structural recursion on the list). -/
def sumMap (f : Nat → Int) : List Nat → Int
  | [] => 0
  | x :: xs => f x + sumMap f xs

@[simp] theorem sumMap_nil (f : Nat → Int) : sumMap f [] = 0 := rfl

@[simp] theorem sumMap_cons (f : Nat → Int) (a : Nat) (t : List Nat) :
    sumMap f (a :: t) = f a + sumMap f t := rfl

theorem sumMap_zero (l : List Nat) : sumMap (fun _ => 0) l = 0 := by
  induction l with
  | nil => rfl
  | cons a t ih => simp only [sumMap, ih, Int.add_zero]

theorem sumMap_congr {f g : Nat → Int} (l : List Nat) (h : ∀ x, f x = g x) :
    sumMap f l = sumMap g l := by
  induction l with
  | nil => rfl
  | cons a t ih => simp only [sumMap, h a, ih]

theorem sumMap_congr_on {f g : Nat → Int} (l : List Nat) (h : ∀ x ∈ l, f x = g x) :
    sumMap f l = sumMap g l := by
  induction l with
  | nil => rfl
  | cons a t ih =>
    simp only [sumMap, h a (List.mem_cons_self ..), ih (fun x hx => h x (List.mem_cons_of_mem a hx))]

theorem sumMap_add (f g : Nat → Int) (l : List Nat) :
    sumMap (fun x => f x + g x) l = sumMap f l + sumMap g l := by
  induction l with
  | nil => simp [sumMap]
  | cons a t ih =>
    simp only [sumMap, ih]
    ac_rfl

theorem sumMap_sub (f g : Nat → Int) (l : List Nat) :
    sumMap (fun x => f x - g x) l = sumMap f l - sumMap g l := by
  have h : ∀ l : List Nat, sumMap (fun x => f x + -g x) l = sumMap f l + -sumMap g l := by
    intro l
    induction l with
    | nil => simp [sumMap]
    | cons a t ih =>
      simp only [sumMap, ih, Int.neg_add]
      ac_rfl
  simpa only [Int.sub_eq_add_neg] using h l

theorem sumMap_mul_left (c : Int) (f : Nat → Int) (l : List Nat) :
    sumMap (fun x => c * f x) l = c * sumMap f l := by
  induction l with
  | nil => simp [sumMap]
  | cons a t ih =>
    simp only [sumMap, ih, Int.mul_add]

theorem sumMap_mul_right (c : Int) (f : Nat → Int) (l : List Nat) :
    sumMap (fun x => f x * c) l = sumMap f l * c := by
  induction l with
  | nil => simp [sumMap]
  | cons a t ih =>
    simp only [sumMap, ih, Int.add_mul]

theorem sumMap_append (f : Nat → Int) (l₁ l₂ : List Nat) :
    sumMap f (l₁ ++ l₂) = sumMap f l₁ + sumMap f l₂ := by
  induction l₁ with
  | nil => simp [sumMap]
  | cons a t ih => simp only [List.cons_append, sumMap, ih, Int.add_assoc]

theorem sumMap_reverse (f : Nat → Int) (l : List Nat) :
    sumMap f l.reverse = sumMap f l := by
  induction l with
  | nil => rfl
  | cons a t ih =>
    rw [List.reverse_cons, sumMap_append, ih]
    simp only [sumMap, Int.add_zero, Int.add_comm]

theorem sumMap_map (f : Nat → Int) (h : Nat → Nat) (l : List Nat) :
    sumMap f (l.map h) = sumMap (fun x => f (h x)) l := by
  induction l with
  | nil => rfl
  | cons a t ih => simp only [List.map_cons, sumMap, ih]

/-- Swap of a double sum. -/
theorem sumMap_swap (k : Nat → Nat → Int) (l₁ l₂ : List Nat) :
    sumMap (fun x => sumMap (fun y => k x y) l₂) l₁
      = sumMap (fun y => sumMap (fun x => k x y) l₁) l₂ := by
  induction l₁ with
  | nil =>
    simp only [sumMap]
    exact (sumMap_zero l₂).symm
  | cons a t ih =>
    simp only [sumMap, ih, ← sumMap_add]

/-- A sum of products: `Σ_x (Σ_y a y * b x) = Σ_y (a y * Σ_x b x)`. -/
theorem sumMap_swap_mul (a : Nat → Int) (b : Nat → Int) (l₁ l₂ : List Nat) :
    sumMap (fun x => sumMap (fun y => a y * b x) l₂) l₁
      = sumMap (fun y => a y * sumMap b l₁) l₂ := by
  induction l₁ with
  | nil =>
    simp only [sumMap, Int.mul_zero]
    exact (sumMap_zero l₂).symm
  | cons c t ih =>
    simp only [sumMap, ih]
    rw [← sumMap_add]
    congr 1
    funext y
    rw [Int.mul_add]

/-- Reflection of `List.range (n + 1)` under `m ↦ n - m` (the two slots of a convolution). -/
theorem sumMap_range_complement (g : Nat → Int) (n : Nat) :
    sumMap g (List.range (n + 1)) = sumMap (fun m => g (n - m)) (List.range (n + 1)) := by
  have h : (List.range (n + 1)).reverse
      = List.map (fun x => n - x) (List.range (n + 1)) := by
    have h1 : (List.range (n + 1)).reverse = (List.range' 0 (n + 1)).reverse := by
      rw [List.range_eq_range']
    rw [h1, List.reverse_range']
    congr 1
    funext x
    omega
  rw [← sumMap_reverse, h, sumMap_map]

/-- A single indicator inside `List.range`: `Σ_{d < n} [d = p] c = [p < n] c`. -/
theorem sumMap_range_ind (p : Nat) (c : Int) (n : Nat) :
    sumMap (fun d => if d = p then c else 0) (List.range n) = if p < n then c else 0 := by
  induction n with
  | zero => simp [sumMap]
  | succ k ih =>
    rw [List.range_succ, sumMap_append, ih]
    simp only [sumMap, Int.add_zero]
    by_cases h : p < k
    · have h1 : p < k + 1 := Nat.lt_succ_of_lt h
      have h2 : ¬ (k = p) := by omega
      simp [h, h1, h2]
    · by_cases h2 : k = p
      · subst h2; simp
      · have h3 : ¬ (p < k + 1) := by omega
        simp [h, h2, h3]

/-- The algebraic core of every "flip" identity: `(a - 2b)(c - 2d) = ac - 2(ad + bc) + 4bd`. -/
theorem mul_sub_two (a b c d : Int) :
    (a - 2 * b) * (c - 2 * d) = a * c - 2 * (a * d + b * c) + 4 * (b * d) := by
  have h22 : (2 : Int) * 2 = 4 := rfl
  calc (a - 2 * b) * (c - 2 * d)
      = a * c - 2 * (a * d + b * c) + 2 * 2 * (b * d) := by
          simp only [Int.mul_add, Int.add_mul, Int.sub_eq_add_neg, Int.mul_neg, Int.neg_add,
            Int.neg_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm, Int.add_assoc,
            Int.add_comm, Int.add_left_comm]
    _ = a * c - 2 * (a * d + b * c) + 4 * (b * d) := by rw [h22]

end SignedSieve
