import FiveOverN.Families

/-! Referee scratch: read the four statements back from the compiled library, list their axioms,
and re-derive each one from a statement that I typed myself (so the hypotheses are the ones in
the lemma in words, not merely the ones in the author's file). -/

open FiveOverN

#check @familyA
#check @familyC
#check @familyB
#check @familyD
#print Solvable

#print axioms familyA
#print axioms familyC
#print axioms familyB
#print axioms familyD

-- My own transcription of the statement in words, proved from the author's lemmas.
example (n a b c d k : Nat) (hn : 0 < n) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hd : 0 < d)
    (h1 : a + b = c * k) (h2 : n + k = 5 * a * b * d) :
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) :=
  familyA n a b c d k hn ha hb hc hd h1 h2

example (n a b c d k : Nat) (hn : 0 < n) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hd : 0 < d)
    (h1 : a + b = c * k) (h2 : n * k + 1 = 5 * a * b * d) :
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) :=
  familyC n a b c d k hn ha hb hc hd h1 h2

example (n w s e₁ f₁ e₂ f₂ : Nat) (hn : 0 < n) (hw : 0 < w) (hs : 0 < s)
    (h1 : w = e₁ * f₁) (h2 : w = e₂ * f₂) (h : e₁ + n * e₂ + s = 5 * w * s) :
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) :=
  familyB n w s e₁ f₁ e₂ f₂ hn hw hs h1 h2 h

example (n x m s e₁ f₁ e₂ f₂ : Nat) (hn : 0 < n) (hx : 0 < x) (hs : 0 < s)
    (hx5 : 5 * x = n + m) (h1 : x = e₁ * f₁) (h2 : x = e₂ * f₂) (h : e₁ + n * e₂ = m * s) :
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) :=
  familyD n x m s e₁ f₁ e₂ f₂ hn hx hs hx5 h1 h2 h

-- The displayed triples themselves (the Lean lemmas only state `Solvable n`): the identities
-- of the statement in words, with the named denominators.
example (n a b c d k : Nat) (h1 : a + b = c * k) (h2 : n + k = 5 * a * b * d) :
    5 * (a * b * d) * (a * c * d * n) * (b * c * d * n)
      = n * ((a * c * d * n) * (b * c * d * n) + (a * b * d) * (b * c * d * n)
          + (a * b * d) * (a * c * d * n)) := by grind

example (n a b c d k : Nat) (h1 : a + b = c * k) (h2 : n * k + 1 = 5 * a * b * d) :
    5 * (a * b * d * n) * (a * c * d) * (b * c * d)
      = n * ((a * c * d) * (b * c * d) + (a * b * d * n) * (b * c * d)
          + (a * b * d * n) * (a * c * d)) := by grind

example (n w s e₁ f₁ e₂ f₂ : Nat) (h1 : w = e₁ * f₁) (h2 : w = e₂ * f₂)
    (h : e₁ + n * e₂ + s = 5 * w * s) :
    5 * (n * w) * (s * n * f₁) * (s * f₂)
      = n * ((s * n * f₁) * (s * f₂) + (n * w) * (s * f₂) + (n * w) * (s * n * f₁)) := by grind

example (n x m s e₁ f₁ e₂ f₂ : Nat) (hx5 : 5 * x = n + m) (h1 : x = e₁ * f₁) (h2 : x = e₂ * f₂)
    (h : e₁ + n * e₂ = m * s) :
    5 * x * (s * n * f₁) * (s * f₂)
      = n * ((s * n * f₁) * (s * f₂) + x * (s * f₂) + x * (s * n * f₁)) := by grind

-- Non-vacuity: one concrete certificate per family.
example : Solvable 3 := familyA 3 1 1 1 1 2 (by decide) (by decide) (by decide) (by decide) (by decide) rfl rfl
example : Solvable 2 := familyC 2 1 1 1 1 2 (by decide) (by decide) (by decide) (by decide) (by decide) rfl rfl
example : Solvable 3 := familyB 3 1 1 1 1 1 1 (by decide) (by decide) (by decide) rfl rfl rfl
example : Solvable 4 := familyD 4 1 1 5 1 1 1 1 (by decide) (by decide) (by decide) rfl rfl rfl rfl
