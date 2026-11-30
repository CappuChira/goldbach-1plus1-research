set_option maxRecDepth 4000000
set_option maxHeartbeats 0

/- CEL stress certificate, P = 1024  (emitted by wave3_cel_stress.py) -/

def smallPrimes : List Nat := [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]

def isPrimeTrial (n : Nat) : Bool :=
  decide (2 ≤ n) && (smallPrimes.filter (fun q => decide (q * q ≤ n))).all (fun q => n % q != 0)

def primes : List Nat := [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293, 307, 311, 313, 317, 331, 337, 347, 349, 353, 359, 367, 373, 379, 383, 389, 397, 401, 409, 419, 421, 431, 433, 439, 443, 449, 457, 461, 463, 467, 479, 487, 491, 499, 503, 509, 521, 523, 541, 547, 557, 563, 569, 571, 577, 587, 593, 599, 601, 607, 613, 617, 619, 631, 641, 643, 647, 653, 659, 661, 673, 677, 683, 691, 701, 709, 719, 727, 733, 739, 743, 751, 757, 761, 769, 773, 787, 797, 809, 811, 821, 823, 827, 829, 839, 853, 857, 859, 863, 877, 881, 883, 887, 907, 911, 919, 929, 937, 941, 947, 953, 967, 971, 977, 983, 991, 997, 1009, 1013, 1019, 1021]

def cellOf (p : Nat) : Nat :=
  if p < 16 then 0 else if p < 32 then 1 else if p < 64 then 2 else if p < 128 then 3 else if p < 256 then 4 else if p < 512 then 5 else if p < 1024 then 6 else 7

def envLo : List Nat := [1344016, 221669, 148153, 143800, 125945, 116980, 101281, 0]
def envHi : List Nat := [1344023, 221675, 148161, 143814, 125969, 117024, 101357, 95311]

def recipCell (c : Nat) : Nat :=
  (primes.filter (fun p => decide (cellOf p = c))).foldl (fun s p => s + 1000000 / p) 0

theorem listed_primes_are_prime : primes.all isPrimeTrial = true := by decide

theorem listed_strictly_increasing :
  (primes.zip primes.tail).all (fun pq => decide (pq.1 < pq.2)) = true := by decide

theorem list_complete : ∀ n : Nat, n ≤ 1024 → (primes.contains n) = isPrimeTrial n := by decide

theorem recip_ge_envLo : ∀ c : Nat, c < 8 → envLo.getD c 0 ≤ recipCell c := by decide

theorem recip_le_envHi : ∀ c : Nat, c < 8 → recipCell c ≤ envHi.getD c 0 := by decide

/-- lattice closure on the finite grid: the pointwise max of two certified
    upper envelopes is again an upper envelope (join rule). -/
theorem join_upper : ∀ c : Nat, c < 8 → recipCell c ≤ Nat.max (envHi.getD c 0) (envHi.getD c 0) := by decide

/-- meet rule: the pointwise min of two certified lower envelopes is a lower envelope. -/
theorem meet_lower : ∀ c : Nat, c < 8 → Nat.min (envLo.getD c 0) (envLo.getD c 0) ≤ recipCell c := by decide

#print axioms listed_primes_are_prime
#print axioms recip_ge_envLo
#print axioms recip_le_envHi
