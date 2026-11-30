import CelSwar

/-! Axiom audit: every exported theorem must depend only on Lean's three standard
    axioms `[propext, Classical.choice, Quot.sound]` (or a subset). -/

#print axioms CelSwar.testBit_multMaskAux
#print axioms CelSwar.testBit_multMask
#print axioms CelSwar.testBit_foldl_or
#print axioms CelSwar.testBit_word
#print axioms CelSwar.exists_prime_factor
#print axioms CelSwar.sieve_sound
#print axioms CelSwar.no_marked_multiple
#print axioms CelSwar.marked_or_covered
#print axioms CelSwar.Env.sound_join
#print axioms CelSwar.Env.sound_meet
#print axioms CelSwar.Env.sum_sound
#print axioms CelSwar.Cert4096.checks
#print axioms CelSwar.Cert4096.primes_exact
#print axioms CelSwar.Cert4096.recip_ge_envLo
#print axioms CelSwar.Cert4096.recip_le_envHi
#print axioms CelSwar.Cert4096.join_upper
#print axioms CelSwar.Cert4096.meet_lower
#print axioms CelSwar.Cert4096.count_cell_0
#print axioms CelSwar.Cert16384.checks
#print axioms CelSwar.Cert16384.primes_exact
#print axioms CelSwar.Cert16384.recip_ge_envLo
#print axioms CelSwar.Cert16384.recip_le_envHi
#print axioms CelSwar.Cert16384.join_upper
#print axioms CelSwar.Cert16384.meet_lower
#print axioms CelSwar.Cert16384.count_cell_0
