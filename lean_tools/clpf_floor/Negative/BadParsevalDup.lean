import Clpf

/-!
# Negative test — Parseval without the distinct-frequency hypothesis

`Clpf.parseval` is stated for lists with pairwise distinct frequencies
(`NodupMask`).  With a repeated frequency the coefficients add coherently and the
identity is FALSE.  The kernel must reject the claim below (exit code 1).

Counterexample: `d = 2`, `m = (true, true)`, `l = [(m, 1), (m, −1)]`.
Then `D l t = χ_m(t) − χ_m(t) = 0` for every `t`, so the left-hand side is `0`,
while the right-hand side is `2^2 · (1 + 1) = 8`.
-/

namespace Clpf.Negative.BadParsevalDup

open Clpf

def m : Bit 2 := fun _ => true

def l : List (Bit 2 × Int) := [(m, 1), (m, -1)]

/-- FALSE (and must be rejected): the finite Parseval identity for a list with a
    repeated frequency. -/
theorem bad_parseval_dup :
    ((allVecs 2).map (fun t => D l t * D l t)).sum =
      (2 ^ 2 : Int) * (l.map (fun p => p.2 * p.2)).sum := by
  decide

end Clpf.Negative.BadParsevalDup
