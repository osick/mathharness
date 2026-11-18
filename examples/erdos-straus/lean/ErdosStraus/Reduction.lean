import ErdosStraus.Elementary

/-!
# Only the residue class 1 modulo 24 is left

Blueprint statement `reduction`, from the five elementary lemmas.
-/

namespace ErdosStraus

/-- Every integer `n ≥ 2` with `n ≢ 1 (mod 24)` is solvable. -/
theorem reduction (n : Nat) (hn : 2 ≤ n) (h24 : n % 24 ≠ 1) : Solvable n := by
  -- Case 1: n even.
  by_cases he : n % 2 = 0
  · exact even n hn he
  -- Case 2: 3 ∣ n; then n is a multiple of the solvable integer 3.
  by_cases h3 : n % 3 = 0
  · have h : n = (n / 3) * 3 := by omega
    rw [h]
    exact multiples 3 (n / 3) (three_mod_four 3 (by omega) (by omega)) (by omega)
  -- Case 3: n ≡ 2 (mod 3).
  by_cases h2 : n % 3 = 2
  · exact two_mod_three n hn h2
  -- Case 4: n odd, n ≡ 1 (mod 3); look at n modulo 8.
  by_cases h34 : n % 4 = 3
  · exact three_mod_four n (by omega) h34
  by_cases h58 : n % 8 = 5
  · exact five_mod_eight n (by omega) h58
  -- What is left is n ≡ 1 (mod 8) and n ≡ 1 (mod 3), i.e. n ≡ 1 (mod 24): excluded.
  omega

end ErdosStraus
