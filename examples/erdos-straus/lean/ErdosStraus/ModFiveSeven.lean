import ErdosStraus.Elementary

/-!
# The classes 2, 3 modulo 5 and 3, 5, 6 modulo 7 inside 1 modulo 24

Blueprint statement `mod-five-seven`. The five Mordell-type identities of the proof in words.
-/

namespace ErdosStraus

/-- Let `n ≥ 2` with `n ≡ 1 (mod 24)`. If `n ≡ 2, 3 (mod 5)` or `n ≡ 3, 5, 6 (mod 7)`, then `n` is
solvable. -/
theorem mod_five_seven (n : Nat) (hn : 2 ≤ n) (h24 : n % 24 = 1)
    (hc : n % 5 = 2 ∨ n % 5 = 3 ∨ n % 7 = 3 ∨ n % 7 = 5 ∨ n % 7 = 6) : Solvable n := by
  rcases hc with h | h | h | h | h
  · -- n ≡ 2 (mod 5): n = 15k + 7; 4/n = 1/(4n) + 1/(2(2k+1)) + 1/(4n(2k+1))
    obtain ⟨k, rfl⟩ : ∃ k, n = 15 * k + 7 := ⟨n / 15, by omega⟩
    exact ⟨hn, 4 * (15 * k + 7), 2 * (2 * k + 1), 4 * (15 * k + 7) * (2 * k + 1),
      by pos, by pos, by pos, by grind⟩
  · -- n ≡ 3 (mod 5): n = 40k + 33; 4/n = 1/(10(k+1)) + 1/(5n(k+1)) + 1/(2n(k+1))
    obtain ⟨k, rfl⟩ : ∃ k, n = 40 * k + 33 := ⟨n / 40, by omega⟩
    exact ⟨hn, 10 * (k + 1), 5 * (40 * k + 33) * (k + 1), 2 * (40 * k + 33) * (k + 1),
      by pos, by pos, by pos, by grind⟩
  · -- n ≡ 3 (mod 7): n = 7k + 3; 4/n = 1/(2n) + 1/(2k+1) + 1/(2n(2k+1))
    obtain ⟨k, rfl⟩ : ∃ k, n = 7 * k + 3 := ⟨n / 7, by omega⟩
    exact ⟨hn, 2 * (7 * k + 3), 2 * k + 1, 2 * (7 * k + 3) * (2 * k + 1),
      by pos, by pos, by pos, by grind⟩
  · -- n ≡ 5 (mod 7): n = 168k + 145; 4/n = 1/(42(k+1)) + 1/(21n(k+1)) + 1/(2n(k+1))
    obtain ⟨k, rfl⟩ : ∃ k, n = 168 * k + 145 := ⟨n / 168, by omega⟩
    exact ⟨hn, 42 * (k + 1), 21 * (168 * k + 145) * (k + 1), 2 * (168 * k + 145) * (k + 1),
      by pos, by pos, by pos, by grind⟩
  · -- n ≡ 6 (mod 7): n = 7k + 6; 4/n = 1/(2n) + 1/(2(k+1)) + 1/(2n(k+1))
    obtain ⟨k, rfl⟩ : ∃ k, n = 7 * k + 6 := ⟨n / 7, by omega⟩
    exact ⟨hn, 2 * (7 * k + 6), 2 * (k + 1), 2 * (7 * k + 6) * (k + 1),
      by pos, by pos, by pos, by grind⟩

end ErdosStraus
