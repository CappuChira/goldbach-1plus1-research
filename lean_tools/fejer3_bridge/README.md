# fejer3_bridge

A small, fully self-contained Lean 4 library (Lean `v4.36.0`, **zero Mathlib**, zero
dependencies) formalising

1. the **Fejér-3 universal-disc sum-of-squares certificate** for the kernel
   `F₃(θ) = (e(θ) + e(2θ) + e(4θ))/3`, and
2. the **binary bridge amplifier** that lifts a Goldbach verification up to
   `4·10^18` to the range `[2K+4, (2^(K+1) − 2)·2^61 + 4·10^18]`.

Every proof term is checked by the Lean kernel; the only assumptions used are
`propext`, `Classical.choice`, `Quot.sound` (see the audit below).

## What is proved

### `Fejer3/Sos.lean`

With `c = cos(2πθ)` and `P(c) = 24c⁴ − 20c³ − 28c² + 13c + 11`:

| tag | theorem | statement |
| --- | --- | --- |
| T1 | `fejer3_sos_identity` | `512·P(c) = (1−c)·[192(1−c)(8c+5)² + (32c+27)² + 103]` |
| T2 | `fejer3_sos_nonneg` | `c ≤ 1 → 0 ≤ 512·P(c)` |
| T3 | `fejer3_modulus_identity` | `(5(8c⁴−6c²+c)−3)² + 25(1−c²)(8c³−2c+1)² = −240c⁴+200c³+280c²−130c+34` |
| T4 | `fejer3_gap_identity` | `144 − (that) = 10·P(c)` |
| T5 | `fejer3_universal_disk_int` | `c ≤ 1 → (5(8c⁴−6c²+c)−3)² + 25(1−c²)(8c³−2c+1)² ≤ 144` |
| T6 | `fejer3_universal_disk_rat` | for `c : Rat`, `c ≤ 1 → ((8c⁴−6c²+c)/3 − 1/5)² + (1−c²)((8c³−2c+1)/3)² ≤ 16/25` |

T6 is the clean rational form of `|F₃(θ) − 1/5|² ≤ (4/5)²`; the intermediate scaled
rational form `… ≤ 144` is also exported as `fejer3_universal_disk_rat_scaled`.
Dividing T5 by 225 gives exactly T6 (`144/225 = 16/25`).

The identities are proved by **reflection**: `Poly`/`Expr`/`RingLaws` give a tiny
polynomial normaliser that is proved correct once and for all over an abstract ring,
and each concrete identity is then discharged by kernel computation of the two
(trimmed) normal forms.  Because core marks `Rat.add/mul/sub/inv` as `@[irreducible]`,
the `Rat` statements are obtained by transporting the integer certificates along the
ring homomorphism `Int → Rat` (`Expr.map`, `norm_map_cast`).

### `Fejer3/Bridge.lean`

| tag | theorem | statement |
| --- | --- | --- |
| T7 | `binary_bridge_amplifier` | `1 ≤ K`, `1 ≤ M ≤ 2^(K+1) − 2`, `K ≤ M` ⟹ `M·2^61` is a sum of exactly `K` powers of two, each of exponent `≥ 61` |
| T8 | `binary_goldbach_bridge` | a Goldbach base case up to `4·10^18` lifts to every even `N ∈ [2K+4, (2^(K+1)−2)·2^61 + 4·10^18]`, `1 ≤ K ≤ 61` |
| T9 | `bridge_ceiling_12` | `(2^13 − 2)·2^61 + 4·10^18 = 18888854245460153466880` |

Supporting definitions: `IsPrimeN` (a genuine primality predicate: `1 < n` and every
divisor is `1` or `n`), `Even` (core Lean 4.36 has no `Even`), `toPow2List` (binary
expansion), `bridgeList` (expansion shifted by `f`), `splitFirst`/`padN` (split one
exponent `k` into two copies of `k − 1` until the list has the prescribed length).

**Deviation from the original specification.** T7 as originally stated (without
`K ≤ M`) is *false*: for `K = 2`, `M = 1` the value `2^61` cannot be written as a sum
of two powers of two with exponents `≥ 61`.  The extra hypothesis `K ≤ M` is exactly
what is needed (together with `M ≤ 2^(K+1) − 2`, which bounds the number of binary
digits by `K`).  T8 is unaffected: it pads with floor `1`, and the padding hypothesis
`K·2 ≤ M·2^61` follows from `K ≤ 61` and `M ≥ 1`.

## File map

```
lean-toolchain     leanprover/lean4:v4.36.0
lakefile.toml      no dependencies; targets Fejer3 and AxiomsCheck
Fejer3.lean        library root (imports the two modules)
Fejer3/Sos.lean    reflection layer + T1..T6
Fejer3/Bridge.lean primality/parity, binary expansion, padding, T7..T9
AxiomsCheck.lean   `#print axioms` for every theorem
build_log.txt      output of the final `lake clean; lake build` and of the audit
```

## How to build

```powershell
cd D:\hajimi\research_hub\lean_tools\fejer3_bridge
$env:LEAN_NUM_THREADS=4
lake clean
lake build
```

No Mathlib, so no `lake exe cache get`; the build takes a few seconds.

## Audit output

`lake env lean AxiomsCheck.lean` prints:

```
'Fejer3.fejer3_sos_identity' depends on axioms: [propext]
'Fejer3.fejer3_sos_nonneg' depends on axioms: [propext, Quot.sound]
'Fejer3.fejer3_modulus_identity' depends on axioms: [propext]
'Fejer3.fejer3_gap_identity' depends on axioms: [propext]
'Fejer3.fejer3_universal_disk_int' depends on axioms: [propext, Quot.sound]
'Fejer3.fejer3_universal_disk_rat' depends on axioms: [propext, Classical.choice, Quot.sound]
'Fejer3.fejer3_universal_disk_rat_scaled' depends on axioms: [propext, Classical.choice, Quot.sound]
'Fejer3.binary_bridge_amplifier' depends on axioms: [propext, Classical.choice, Quot.sound]
'Fejer3.binary_goldbach_bridge' depends on axioms: [propext, Classical.choice, Quot.sound]
'Fejer3.bridge_ceiling_12' does not depend on any axioms
```
