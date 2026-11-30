/-!
# Fejer3.Bridge — the binary bridge amplifier

For `K ≥ 1` and `1 ≤ M ≤ 2^(K+1) − 2` the number `M·2^61` is a sum of exactly `K`
powers of two, each with exponent `≥ 61` — provided `K ≤ M` (see `binary_bridge_amplifier`;
without that hypothesis the statement is false, e.g. `K = 2`, `M = 1`).  This is the
combinatorial engine that lifts a Goldbach verification up to `4·10^18` to the range
`[2K+4, (2^(K+1) − 2)·2^61 + 4·10^18]`.

Everything is proved from scratch with core Lean only: `toPow2List` is the binary
expansion, `splitFirst`/`padN` split one exponent `k` into two copies of `k − 1` until
the list has the prescribed length, and `binary_goldbach_bridge` glues the padded list
to the Goldbach base case.
-/

namespace Fejer3

/-! ## 0. Primality and parity (core Lean has neither `Nat.Prime` nor `Even`) -/

/-- Primality: `n > 1` and every divisor of `n` is `1` or `n`. -/
def IsPrimeN (n : Nat) : Prop := 1 < n ∧ ∀ d : Nat, d ∣ n → d = 1 ∨ d = n

/-- `n` is twice a natural number. -/
def Even (n : Nat) : Prop := ∃ r : Nat, n = r + r

/-! ## 1. Binary expansion as a list of exponents -/

/-- `toPow2List b M` is the list of exponents of the binary expansion of `M`,
for `M < 2^b`. -/
def toPow2List : Nat → Nat → List Nat
  | 0, _ => []
  | b + 1, M => (toPow2List b (M / 2)).map (· + 1) ++ List.replicate (M % 2) 0

private theorem sum_map_succ (l : List Nat) :
    ((l.map (· + 1)).map (fun k => 2 ^ k)).sum = 2 * (l.map (fun k => 2 ^ k)).sum := by
  induction l with
  | nil => simp
  | cons a l ih =>
    simp only [List.map, List.sum_cons, ih, Nat.pow_succ, Nat.mul_add]
    rw [Nat.mul_comm (2 ^ a) 2]

/-- **Binary expansion is correct.** -/
theorem toPow2List_sum : ∀ (b M : Nat), M < 2 ^ b →
    ((toPow2List b M).map (fun k => 2 ^ k)).sum = M
  | 0, M, h => by
    rw [Nat.pow_zero] at h
    have hM : M = 0 := by omega
    subst hM
    rfl
  | b + 1, M, h => by
    have hM : M < 2 ^ b * 2 := by rw [← Nat.pow_succ]; exact h
    have hb : M / 2 < 2 ^ b := (Nat.div_lt_iff_lt_mul (by decide)).mpr hM
    rw [toPow2List, List.map_append, List.sum_append, sum_map_succ, toPow2List_sum b (M / 2) hb,
      List.map_replicate, Nat.pow_zero, List.sum_replicate_nat, Nat.mul_one]
    omega

/-- The expansion has at most `b` digits. -/
theorem toPow2List_length_le : ∀ (b M : Nat), (toPow2List b M).length ≤ b
  | 0, _ => by simp [toPow2List]
  | b + 1, M => by
    rw [toPow2List, List.length_append, List.length_map, List.length_replicate]
    have := toPow2List_length_le b (M / 2)
    have := Nat.mod_lt M (by decide : 0 < 2)
    omega

/-- All `b` digits are set only for `M = 2^b − 1`. -/
theorem toPow2List_length_eq : ∀ (b M : Nat), M < 2 ^ b →
    (toPow2List b M).length = b → M = 2 ^ b - 1
  | 0, M, h, _ => by
    rw [Nat.pow_zero] at h
    have hM : M = 0 := by omega
    subst hM
    rfl
  | b + 1, M, h, hlen => by
    have hM : M < 2 ^ b * 2 := by rw [← Nat.pow_succ]; exact h
    have hb : M / 2 < 2 ^ b := (Nat.div_lt_iff_lt_mul (by decide)).mpr hM
    rw [toPow2List, List.length_append, List.length_map, List.length_replicate] at hlen
    have hle := toPow2List_length_le b (M / 2)
    have hmod := Nat.mod_lt M (by decide : 0 < 2)
    have hmod1 : M % 2 = 1 := by omega
    have hlen' : (toPow2List b (M / 2)).length = b := by omega
    have ih := toPow2List_length_eq b (M / 2) hb hlen'
    have hdiv := Nat.div_add_mod M 2
    have hpow : 2 ^ (b + 1) = 2 ^ b * 2 := Nat.pow_succ 2 b
    have hpos : 1 ≤ 2 ^ b := Nat.one_le_two_pow
    rw [hpow]
    omega

/-- For `1 ≤ b` and `M ≤ 2^b − 2` at least one of the `b` digits is `0`. -/
theorem toPow2List_length_le_sub (b M : Nat) (hb : 1 ≤ b) (hM : M ≤ 2 ^ b - 2) :
    (toPow2List b M).length ≤ b - 1 := by
  have hpos : 1 ≤ 2 ^ b := Nat.one_le_two_pow
  have h2 : 2 ≤ 2 ^ b := by
    obtain ⟨b', hb'⟩ : ∃ b', b = b' + 1 := ⟨b - 1, by omega⟩
    rw [hb', Nat.pow_succ]
    have := Nat.one_le_two_pow (n := b')
    omega
  have hlt : M < 2 ^ b := by omega
  have hle := toPow2List_length_le b M
  have hne : (toPow2List b M).length ≠ b := by
    intro h
    have := toPow2List_length_eq b M hlt h
    omega
  have hlt' : (toPow2List b M).length < b := by omega
  omega

/-! ## 2. The shifted list -/

/-- The binary expansion of `M`, with every exponent raised by `f`. -/
def bridgeList (b M f : Nat) : List Nat := (toPow2List b M).map (· + f)

private theorem sum_map_shift (l : List Nat) (f : Nat) :
    ((l.map (· + f)).map (fun k => 2 ^ k)).sum = (l.map (fun k => 2 ^ k)).sum * 2 ^ f := by
  induction l with
  | nil => simp
  | cons a l ih =>
    simp only [List.map, List.sum_cons, ih, Nat.pow_add, Nat.add_mul]

theorem bridgeList_sum (b M f : Nat) (h : M < 2 ^ b) :
    ((bridgeList b M f).map (fun k => 2 ^ k)).sum = M * 2 ^ f := by
  rw [bridgeList, sum_map_shift, toPow2List_sum b M h]

theorem bridgeList_length (b M f : Nat) :
    (bridgeList b M f).length = (toPow2List b M).length := by
  rw [bridgeList, List.length_map]

theorem bridgeList_floor (b M f : Nat) : ∀ k ∈ bridgeList b M f, f ≤ k := by
  intro k hk
  rw [bridgeList, List.mem_map] at hk
  obtain ⟨j, _, rfl⟩ := hk
  omega

/-! ## 3. Splitting one exponent -/

/-- Replace the first exponent `> f` by two copies of its predecessor. -/
def splitFirst (f : Nat) : List Nat → List Nat
  | [] => []
  | k :: ks => if f < k then (k - 1) :: (k - 1) :: ks else k :: splitFirst f ks

theorem splitFirst_floor (f : Nat) : ∀ (ks : List Nat), (∀ k ∈ ks, f ≤ k) →
    ∀ j ∈ splitFirst f ks, f ≤ j
  | [], _, _ => by intro hj; cases hj
  | k :: ks, hall, j => by
    rw [splitFirst]
    split
    · rename_i h
      intro hj
      rcases List.mem_cons.mp hj with hjk | hj'
      · omega
      · rcases List.mem_cons.mp hj' with hjk2 | hj''
        · omega
        · exact hall j (List.mem_cons_of_mem k hj'')
    · rename_i h
      intro hj
      rcases List.mem_cons.mp hj with hjk | hj'
      · rw [hjk]; exact hall k (List.mem_cons_self ..)
      · exact splitFirst_floor f ks (fun x hx => hall x (List.mem_cons_of_mem k hx)) j hj'

theorem splitFirst_sum (f : Nat) : ∀ (ks : List Nat), (∀ k ∈ ks, f ≤ k) →
    ((splitFirst f ks).map (fun k => 2 ^ k)).sum = (ks.map (fun k => 2 ^ k)).sum
  | [], _ => rfl
  | k :: ks, hall => by
    rw [splitFirst]
    split
    · rename_i h
      simp only [List.map, List.sum_cons]
      have hk : 1 ≤ k := by omega
      have hpow : 2 ^ (k - 1) + 2 ^ (k - 1) = 2 ^ k := by
        have h1 : k - 1 + 1 = k := by omega
        calc 2 ^ (k - 1) + 2 ^ (k - 1) = 2 ^ (k - 1) * 2 := by omega
          _ = 2 ^ (k - 1 + 1) := (Nat.pow_succ _ _).symm
          _ = 2 ^ k := by rw [h1]
      rw [← Nat.add_assoc (2 ^ (k - 1)) (2 ^ (k - 1)), hpow]
    · rename_i h
      simp only [List.map, List.sum_cons]
      rw [splitFirst_sum f ks (fun x hx => hall x (List.mem_cons_of_mem k hx))]

theorem splitFirst_length (f : Nat) : ∀ (ks : List Nat), (∃ k ∈ ks, f < k) →
    (splitFirst f ks).length = ks.length + 1
  | [], h => by rcases h with ⟨k, hk, _⟩; cases hk
  | k :: ks, h => by
    rw [splitFirst]
    split
    · rename_i hlt
      simp only [List.length_cons]
    · rename_i hlt
      have hex : ∃ j ∈ ks, f < j := by
        rcases h with ⟨j, hj, hfj⟩
        rcases List.mem_cons.mp hj with rfl | hj'
        · exact absurd hfj hlt
        · exact ⟨j, hj', hfj⟩
      have := splitFirst_length f ks hex
      simp only [List.length_cons]
      omega

private theorem sum_eq_length_mul (f : Nat) : ∀ (ks : List Nat), (∀ k ∈ ks, k = f) →
    (ks.map (fun k => 2 ^ k)).sum = ks.length * 2 ^ f
  | [], _ => by simp
  | a :: ks, h => by
    simp only [List.map, List.sum_cons, List.length_cons]
    rw [h a (List.mem_cons_self ..), sum_eq_length_mul f ks
      (fun x hx => h x (List.mem_cons_of_mem a hx)), Nat.add_mul, Nat.one_mul, Nat.add_comm]

/-- A list that is too short to reach the target sum must contain an exponent above the floor. -/
theorem exists_gt (f : Nat) (ks : List Nat) (n : Nat) (hall : ∀ k ∈ ks, f ≤ k)
    (hlen : ks.length < n) (hsum : n * 2 ^ f ≤ (ks.map (fun k => 2 ^ k)).sum) :
    ∃ k ∈ ks, f < k := by
  by_cases h : ∃ k ∈ ks, f < k
  · exact h
  · exfalso
    have hk : ∀ k ∈ ks, k = f := by
      intro k hk'
      have h1 : f ≤ k := hall k hk'
      have h2 : ¬ f < k := fun hlt => h ⟨k, hk', hlt⟩
      omega
    have hsum' := sum_eq_length_mul f ks hk
    have hpow : 0 < 2 ^ f := Nat.pow_pos (by decide)
    have hlt : ks.length * 2 ^ f < n * 2 ^ f := Nat.mul_lt_mul_of_pos_right hlen hpow
    omega

/-! ## 4. Padding to a prescribed length -/

/-- Split `n` times. -/
def padN (f : Nat) : Nat → List Nat → List Nat
  | 0, ks => ks
  | n + 1, ks => padN f n (splitFirst f ks)

theorem padN_length (f : Nat) : ∀ (n : Nat) (ks : List Nat), (∀ k ∈ ks, f ≤ k) →
    (ks.length + n) * 2 ^ f ≤ (ks.map (fun k => 2 ^ k)).sum →
    (padN f n ks).length = ks.length + n
  | 0, _, _, _ => rfl
  | n + 1, ks, hall, hsum => by
    rw [padN]
    have hex : ∃ k ∈ ks, f < k := exists_gt f ks (ks.length + (n + 1)) hall (by omega) hsum
    have hlen := splitFirst_length f ks hex
    have hsum' := splitFirst_sum f ks hall
    have hfloor := splitFirst_floor f ks hall
    have hrec : ((splitFirst f ks).length + n) * 2 ^ f ≤
        ((splitFirst f ks).map (fun k => 2 ^ k)).sum := by
      rw [hlen, hsum']
      have h1 : ks.length + 1 + n = ks.length + (n + 1) := by omega
      rw [h1]
      exact hsum
    have := padN_length f n (splitFirst f ks) hfloor hrec
    omega

theorem padN_sum (f : Nat) : ∀ (n : Nat) (ks : List Nat), (∀ k ∈ ks, f ≤ k) →
    ((padN f n ks).map (fun k => 2 ^ k)).sum = (ks.map (fun k => 2 ^ k)).sum
  | 0, _, _ => rfl
  | n + 1, ks, hall => by
    rw [padN, padN_sum f n (splitFirst f ks) (splitFirst_floor f ks hall),
      splitFirst_sum f ks hall]

theorem padN_floor (f : Nat) : ∀ (n : Nat) (ks : List Nat), (∀ k ∈ ks, f ≤ k) →
    ∀ k ∈ padN f n ks, f ≤ k
  | 0, _, hall => hall
  | n + 1, ks, hall => by
    rw [padN]
    exact padN_floor f n (splitFirst f ks) (splitFirst_floor f ks hall)

/-- Padding: any list of exponents bounded below by `f`, of length `≤ K` and sum
`≥ K·2^f`, can be refined to a list of length exactly `K` with the same sum. -/
theorem exists_pad (f K : Nat) (ks : List Nat) (hall : ∀ k ∈ ks, f ≤ k) (hlen : ks.length ≤ K)
    (hsum : K * 2 ^ f ≤ (ks.map (fun k => 2 ^ k)).sum) :
    ∃ ks' : List Nat, ks'.length = K ∧ (∀ k ∈ ks', f ≤ k) ∧
      (ks'.map (fun k => 2 ^ k)).sum = (ks.map (fun k => 2 ^ k)).sum := by
  have hK : ks.length + (K - ks.length) = K := by omega
  have hsum' : (ks.length + (K - ks.length)) * 2 ^ f ≤ (ks.map (fun k => 2 ^ k)).sum := by
    rw [hK]
    exact hsum
  refine ⟨padN f (K - ks.length) ks, ?_, padN_floor f (K - ks.length) ks hall,
    padN_sum f (K - ks.length) ks hall⟩
  have h := padN_length f (K - ks.length) ks hall hsum'
  omega

/-! ## 5. The amplifier -/

/-- **T7** — the binary bridge amplifier.  For `K ≥ 1`, `1 ≤ M ≤ 2^(K+1) − 2` and
`K ≤ M`, the number `M·2^61` is a sum of exactly `K` powers of two, each of exponent
`≥ 61`.

The hypothesis `K ≤ M` is necessary: for `K = 2`, `M = 1` the value `2^61` cannot be
written as a sum of two powers of two with exponents `≥ 61`. -/
theorem binary_bridge_amplifier (K M : Nat) (hK : 1 ≤ K) (hM1 : 1 ≤ M)
    (hM2 : M ≤ 2 ^ (K + 1) - 2) (hM3 : K ≤ M) :
    ∃ ks : List Nat, ks.length = K ∧ (∀ k ∈ ks, 61 ≤ k) ∧
      (ks.map (fun k => 2 ^ k)).sum = M * 2 ^ 61 := by
  have hpos : 1 ≤ 2 ^ (K + 1) := Nat.one_le_two_pow
  have hlt : M < 2 ^ (K + 1) := by
    have := hM1
    omega
  have hlen : (bridgeList (K + 1) M 61).length ≤ K := by
    rw [bridgeList_length]
    have := toPow2List_length_le_sub (K + 1) M (by omega) hM2
    omega
  have hsum : ((bridgeList (K + 1) M 61).map (fun k => 2 ^ k)).sum = M * 2 ^ 61 :=
    bridgeList_sum (K + 1) M 61 hlt
  have hfloor : ∀ k ∈ bridgeList (K + 1) M 61, 61 ≤ k := bridgeList_floor (K + 1) M 61
  have hpad : K * 2 ^ 61 ≤ ((bridgeList (K + 1) M 61).map (fun k => 2 ^ k)).sum := by
    rw [hsum]
    exact Nat.mul_le_mul_right (2 ^ 61) hM3
  obtain ⟨ks, h1, h2, h3⟩ := exists_pad 61 K (bridgeList (K + 1) M 61) hfloor hlen hpad
  exact ⟨ks, h1, h2, by rw [h3, hsum]⟩

/-- `M = ⌈D/C⌉` satisfies `D ≤ M·C ≤ D + C − 1`, and `M ≥ 1` when `D ≥ 1`. -/
private theorem ceilDiv_bounds {D C M : Nat} (hC : 0 < C) (hM : M = (D + C - 1) / C)
    (hD : 1 ≤ D) : 1 ≤ M ∧ D ≤ M * C ∧ M * C ≤ D + C - 1 := by
  have h1 : C ≤ D + C - 1 := by omega
  have hpos : 0 < (D + C - 1) / C := Nat.div_pos h1 hC
  have hM1 : 1 ≤ M := by rw [hM]; omega
  have hhi : M * C ≤ D + C - 1 := by
    have h := Nat.div_mul_le_self (D + C - 1) C
    rw [← hM] at h
    exact h
  have hlo : D ≤ M * C := by
    have hdam := Nat.div_add_mod (D + C - 1) C
    rw [← hM] at hdam
    have hmod := Nat.mod_lt (D + C - 1) hC
    have hcomm : M * C = C * M := Nat.mul_comm _ _
    omega
  exact ⟨hM1, hlo, hhi⟩

/-- **T8** — the Goldbach bridge.  A Goldbach verification up to `4·10^18` lifts to
every even `N` in `[2K+4, (2^(K+1) − 2)·2^61 + 4·10^18]`, for `1 ≤ K ≤ 61`. -/
theorem binary_goldbach_bridge (K N : Nat) (hK1 : 1 ≤ K) (hK61 : K ≤ 61)
    (base : ∀ n : Nat, 4 ≤ n → n ≤ 4000000000000000000 → Even n →
      ∃ a b : Nat, IsPrimeN a ∧ IsPrimeN b ∧ a + b = n)
    (hEven : Even N) (hLo : 2 * K + 4 ≤ N)
    (hHi : N ≤ (2 ^ (K + 1) - 2) * 2 ^ 61 + 4000000000000000000) :
    ∃ p1 p2 : Nat, ∃ ks : List Nat, IsPrimeN p1 ∧ IsPrimeN p2 ∧ ks.length = K ∧
      (∀ k ∈ ks, 1 ≤ k) ∧ p1 + p2 + (ks.map (fun k => 2 ^ k)).sum = N := by
  by_cases hsmall : N ≤ 4000000000000000000
  · -- small range: K copies of 2^1
    have hrep_len : (List.replicate K 1).length = K := List.length_replicate
    have hrep_floor : ∀ k ∈ List.replicate K 1, 1 ≤ k := by
      intro k hk
      rw [List.mem_replicate] at hk
      omega
    have hrep_sum : ((List.replicate K 1).map (fun k => 2 ^ k)).sum = 2 * K := by
      rw [List.map_replicate]
      have h2 : (2 : Nat) ^ 1 = 2 := by decide
      rw [h2, List.sum_replicate_nat]
      omega
    have hn4 : 4 ≤ N - 2 * K := by omega
    have hnhi : N - 2 * K ≤ 4000000000000000000 := by omega
    have hnEven : Even (N - 2 * K) := by
      rcases hEven with ⟨r, hr⟩
      refine ⟨r - K, ?_⟩
      omega
    obtain ⟨p1, p2, hp1, hp2, h12⟩ := base (N - 2 * K) hn4 hnhi hnEven
    exact ⟨p1, p2, List.replicate K 1, hp1, hp2, hrep_len, hrep_floor, by rw [hrep_sum]; omega⟩
  · -- large range: the amplifier
    have hN : 4000000000000000000 < N := by omega
    obtain ⟨D, hD⟩ : ∃ D : Nat, D = N - 4000000000000000000 := ⟨_, rfl⟩
    obtain ⟨M, hM⟩ : ∃ M : Nat, M = (D + 2 ^ 61 - 1) / 2 ^ 61 := ⟨_, rfl⟩
    have hD1 : 1 ≤ D := by omega
    have hDle : D ≤ (2 ^ (K + 1) - 2) * 2 ^ 61 := by omega
    have hC : 1 ≤ 2 ^ 61 := Nat.one_le_two_pow
    obtain ⟨hM1, hMlo, hMhi⟩ := ceilDiv_bounds (C := 2 ^ 61) (by decide) hM hD1
    have hM2 : M ≤ 2 ^ (K + 1) - 2 := by
      have h2 : 2 ≤ 2 ^ (K + 1) := by
        have hp : 2 ^ (K + 1) = 2 ^ K * 2 := Nat.pow_succ 2 K
        have := Nat.one_le_two_pow (n := K)
        omega
      have hX : (2 ^ (K + 1) - 2) * 2 ^ 61 + 2 ^ 61 = (2 ^ (K + 1) - 1) * 2 ^ 61 := by
        calc (2 ^ (K + 1) - 2) * 2 ^ 61 + 2 ^ 61
            = (2 ^ (K + 1) - 2) * 2 ^ 61 + 1 * 2 ^ 61 := by rw [Nat.one_mul]
          _ = ((2 ^ (K + 1) - 2) + 1) * 2 ^ 61 := (Nat.add_mul _ _ _).symm
          _ = (2 ^ (K + 1) - 1) * 2 ^ 61 := by
            have h3 : (2 ^ (K + 1) - 2) + 1 = 2 ^ (K + 1) - 1 := by omega
            rw [h3]
      have hlt : M * 2 ^ 61 < (2 ^ (K + 1) - 1) * 2 ^ 61 := by omega
      have hlt' : M < 2 ^ (K + 1) - 1 := Nat.lt_of_mul_lt_mul_right hlt
      have hpos : 1 ≤ 2 ^ (K + 1) := Nat.one_le_two_pow
      omega
    have hltM : M < 2 ^ (K + 1) := by
      have hpos : 1 ≤ 2 ^ (K + 1) := Nat.one_le_two_pow
      omega
    have hlen : (bridgeList (K + 1) M 61).length ≤ K := by
      rw [bridgeList_length]
      have := toPow2List_length_le_sub (K + 1) M (by omega) hM2
      omega
    have hsum : ((bridgeList (K + 1) M 61).map (fun k => 2 ^ k)).sum = M * 2 ^ 61 :=
      bridgeList_sum (K + 1) M 61 hltM
    have hfloor : ∀ k ∈ bridgeList (K + 1) M 61, 1 ≤ k := by
      intro k hk
      have := bridgeList_floor (K + 1) M 61 k hk
      omega
    have hpad : K * 2 ^ 1 ≤ ((bridgeList (K + 1) M 61).map (fun k => 2 ^ k)).sum := by
      rw [hsum]
      have h21 : (2 : Nat) ^ 1 = 2 := by decide
      rw [h21]
      have hK2 : K * 2 ≤ 122 := by omega
      have hC122 : 122 ≤ 2 ^ 61 := by decide
      have hMC : 2 ^ 61 ≤ M * 2 ^ 61 := Nat.mul_le_mul_right (2 ^ 61) hM1
      omega
    obtain ⟨ks, hks_len, hks_floor, hks_sum⟩ :=
      exists_pad 1 K (bridgeList (K + 1) M 61) hfloor hlen hpad
    have hn4 : 4 ≤ N - M * 2 ^ 61 := by
      have hC4 : 2 ^ 61 ≤ 4000000000000000000 - 3 := by decide
      have hN' : 4000000000000000000 ≤ N := by omega
      omega
    have hnhi : N - M * 2 ^ 61 ≤ 4000000000000000000 := by
      have hN' : 4000000000000000000 ≤ N := by omega
      omega
    have hnEven : Even (N - M * 2 ^ 61) := by
      rcases hEven with ⟨r, hr⟩
      refine ⟨r - M * 2 ^ 60, ?_⟩
      have hrel : M * 2 ^ 61 = 2 * (M * 2 ^ 60) := by
        rw [Nat.pow_succ, ← Nat.mul_assoc, Nat.mul_comm (M * 2 ^ 60) 2]
      have h2 : 4 ≤ N - M * 2 ^ 61 := hn4
      omega
    obtain ⟨p1, p2, hp1, hp2, h12⟩ := base (N - M * 2 ^ 61) hn4 hnhi hnEven
    exact ⟨p1, p2, ks, hp1, hp2, hks_len, hks_floor, by rw [hks_sum, hsum]; omega⟩

/-- **T9** — the ceiling of the bridge for `K = 12`. -/
theorem bridge_ceiling_12 :
    (2 ^ 13 - 2) * 2 ^ 61 + 4000000000000000000 = 18888854245460153466880 := by decide

end Fejer3
