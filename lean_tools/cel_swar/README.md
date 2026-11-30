# cel_swar — zero-Mathlib SWAR / bitmask prime & envelope certificate library (Lean 4.36.0)

Third in-house Lean 4 tool library (after Wave 4B `parity_nogo` and Wave 5B `fejer3_bridge`).
**Zero Mathlib, zero `sorry`, zero `axiom`, zero `native_decide`, zero `unsafe`/`opaque`/
`extern`/`implemented_by`/`ofReduceBool`**; every exported theorem depends only on a subset of
`[propext, Classical.choice, Quot.sound]`.

## What it solves

Wave 3's CEL stress test found that the naive in-kernel completeness check

```lean
theorem list_complete : ∀ n : Nat, n ≤ P → (primes.contains n) = isPrimeTrial n := by decide
```

is `O(P · π(P))` list steps and **times out (> 30 min) for P ≥ 4096** (see `Negative/NaiveCompleteness_*.lean`
and `build_log.txt` for the measured baseline).  `cel_swar` replaces the list by a **bitmask** and the
per-number scan by **word-parallel (SWAR) bit operations**:

| object | Lean definition | kernel cost |
|---|---|---|
| primality bitmask of `[0,P)` | one `Nat` literal (`mask.testBit n`) | — |
| multiples mask of `q` in `[q²,P)` | `multMask q P` = OR of `2^m`, structural loop over the multiples | `P/q` steps, one `Nat.lor` each |
| **soundness** (no marked multiple) | `X &&& multMask q P == 0` for every `q ∈ small` | `π(√P)` word ops on `P`-bit integers |
| **completeness** (every unmarked number covered) | `(OR_q multMask q P) ||| X ||| 3 == 2^P - 1` | one OR-fold + one comparison |
| `small` well-formed | `q ≥ 2`, `q² < P`, marked, and contains every marked `q` with `q² < P` | `P` bit tests |

`checkAll X small P` is the conjunction; `sieve_sound` proves (strong induction, `PrimeN` defined
in-library) that it implies the **complete** statement

```lean
theorem primes_exact : ∀ n : Nat, n < P → (mask.testBit n = true ↔ PrimeN n)
```

i.e. the bitmask is the exact primality indicator on `[0, P)` — soundness *and* completeness — with
no prime list and no `List.contains` anywhere.  The reciprocal-prime envelope sums are read off the
same mask by a bit scan (`recipCell`, `primeCountCell`) and bounded by the certified envelopes
(exact below `P`, Rosser–Schoenfeld Mertens tail above `P`).

## Layout

| file | content |
|---|---|
| `CelSwar/Bits.lean` | `multMaskAux` / `multMask` (structural recursion on fuel), `testBit_multMask`, OR-fold lemma, 64-bit chunk view (`word`, `testBit_word`) |
| `CelSwar/Sieve.lean` | `PrimeN`, `exists_prime_factor`, the five Boolean checks, helper lemmas, `sieve_sound` |
| `CelSwar/Envelope.lean` | CEL lattice (`Env`, join / meet / add / scale / `sum_sound`) + bit-scan cell sums |
| `CelSwar/Cert4096.lean`, `CelSwar/Cert16384.lean` | generated certificates (`tools/emit_cert.py`) |
| `AxiomsCheck.lean` | `#print axioms` for every exported theorem |
| `Negative/` | four negative tests (must exit 1) + the naive `List.contains` baselines |
| `tools/emit_cert.py` | certificate emitter (pure stdlib, `decimal` outward rounding for the tail) |
| `tools/run_checks.py` | forbidden-token scan, clean build timing, axiom audit, negative tests, naive baseline |

## Reproduce

```bash
cd research_hub/lean_tools/cel_swar
export LEAN_NUM_THREADS=4
python -I tools/emit_cert.py --P 4096  --out CelSwar/Cert4096.lean
python -I tools/emit_cert.py --P 16384 --out CelSwar/Cert16384.lean
python -I tools/run_checks.py          # writes build_log.txt
```

## Implementation notes (reusable lessons)

1. **`decide` needs structurally recursive definitions.**  `multMaskAux` was first written with
   `termination_by`; `#eval`/`#reduce` worked but `by decide` got stuck at
   `(multMask 2 64).beq …` (the elaborator's `decide` does not unfold well-founded `fix`).
   Rewriting it as structural recursion on a fuel argument (`P` is always enough) fixed it.
2. **`2 ^ P` in a `decide` goal** needs `set_option exponentiation.threshold 100000000`
   (default 256: "exponentiation operation was not evaluated").
3. `set_option maxRecDepth 8000000` and `set_option maxHeartbeats 0` are required for the
   `P/q`-deep loops (kernel reduction is *not* heartbeat-interruptible).
4. `Nat.testBit_and` / `testBit_or` / `testBit_two_pow` / `testBit_two_pow_sub_one` /
   `testBit_mod_two_pow` / `testBit_shiftRight` are all in Lean core — no Mathlib needed for the
   bitwise reasoning; `Nat.land` / `Nat.lor` / `Nat.beq` are kernel primitives (GMP), so the
   word-parallel checks are cheap.
5. `Nat.sqrt` is *not* a kernel primitive; the `small`-completeness check is stated as
   "every marked `q` with `q² < P` is in `small`" over `List.range P` to avoid it.
