{"id": "type-two", "title": "Solutions of type two", "rests_on_open": false, "verdict": "pass", "reason": "The proof is a correct instantiation of the cited divisor identity with all its hypotheses verified, the Lean theorem `solvable_type_two` states exactly the blueprint statement non-vacuously, and exhaustive plus random exact checks found no counterexample.", "usd": 0.8618, "seconds": 93, "error": ""}
---
Still refereeing `type-two`; the checks are done and the report follows.

# Referee report: `blueprint/type-two.md` ("Solutions of type two")

## The statement in my words
If n, c₁, c₂, q, s are positive integers with n·s + c₁ + c₂ = 5·c₁·c₂·q·s, then n is solvable: there are positive integers x, y, z with 5xyz = n(yz + xz + xy). The witness is x = c₁c₂q, y = s·n·c₂·q, z = s·n·c₁·q.

## Reading the Lean theorem back
`FiveOverN.solvable_type_two` in `lean/FiveOverN/Basic.lean` takes `n c₁ c₂ q s : Nat`, five hypotheses `0 < ·` and `h : n * s + c₁ + c₂ = 5 * c₁ * c₂ * q * s`, and concludes `Solvable n`.
- It is the blueprint statement literally: same quantifiers, same five positivity hypotheses, same equation.
- There is no subtraction or division, so nothing is truncated in `Nat`.
- `Solvable` is the given definition in `Solvable.lean` and agrees with `[[solvable]]`.
- It is not vacuous: (n, c₁, c₂, q, s) = (3, 1, 1, 1, 1) satisfies 3 + 2 = 5 and gives 5/3 = 1/1 + 1/3 + 1/3.
- The file contains no `sorry`, `axiom` or `native_decide`. I did not rebuild the project; the build is taken as given.

## Attempts to break it
- **Exhaustive small cases:** for all c₁, c₂, q, s in 1..13 with s dividing 5c₁c₂qs − c₁ − c₂, there are 6955 tuples covering 2137 distinct n. In every one, x, y, z are positive, 5xyz = n(yz + xz + xy) holds exactly, and 5/n = 1/x + 1/y + 1/z holds in exact rationals. All three hypotheses of the divisor identity hold too. Failures: 0.
- **Large random cases:** 200000 tuples with c₁, c₂, q up to 10⁶ and s a divisor of c₁ + c₂, checked in exact integer arithmetic. Failures: 0.
- **Boundary n = 1 (not solvable, since 1/x + 1/y + 1/z ≤ 3 < 5):** the hypothesis cannot hold, because 5c₁c₂qs ≥ 5·max(s, c₁, c₂) > s + c₁ + c₂. The smallest n produced by the enumeration is 3, so the lemma never claims a false case.
- **Zero parameters:** the equation alone has degenerate solutions, for example all parameters 0, or n = c₁ = c₂ = 0 with any s. That would "prove" the non-solvable n = 0 (120 such tuples in the box 0..7). The statement and the Lean theorem both demand positivity of all five parameters, so these are excluded and no hypothesis is missing.
- **Symmetry and equality:** c₁ = c₂ is allowed and gives y = z; `[[solvable]]` explicitly permits equal denominators.

## The proof, step by step
1. **Instantiation** of `[[divisor-identity]]` with a = c₁c₂q, the same s, d₁ = c₁, e₁ = n·c₂·q, d₂ = c₂, e₂ = n·c₁·q. That lemma needs n, d₁, d₂ non-negative and a, s, e₁, e₂ positive.
   - a is positive as a product of c₁, c₂, q; s by hypothesis; e₁ and e₂ as products of n, cᵢ, q. This is where n > 0 is used. Holds.
2. **First hypothesis:** d₁e₁ = c₁·n·c₂·q = n·(c₁c₂q) = n·a. Holds by commutativity.
3. **Second hypothesis:** d₂e₂ = c₂·n·c₁·q = n·a. Holds.
4. **Third hypothesis:** d₁ + d₂ + n·s = 5·a·s reads c₁ + c₂ + n·s = 5·c₁c₂q·s, which is the assumption with the terms reordered. Holds.
5. **Conclusion:** the divisor identity gives that n is solvable, with x = a = c₁c₂q, y = s·e₁ = s·n·c₂·q, z = s·e₂ = s·n·c₁·q. This is exactly what was to be shown.

I also checked the result directly, without the cited lemma: 1/(c₁c₂q) + 1/(s·n·c₂·q) + 1/(s·n·c₁·q) = (n·s + c₁ + c₂)/(s·n·c₁c₂q) = 5c₁c₂qs/(s·n·c₁c₂q) = 5/n.

The Lean proof term is the same instantiation with the same seven arguments. Its positivity facts come from `Nat.mul_pos` and its three equalities from `grind`, so the prose proof and the formal proof coincide.

## Remarks outside the statement
The Notes section is not part of the statement, but I checked it anyway.
- The solution formula matches the proof.
- The class "n ≡ −(c₁+c₂)/s (mod 5c₁c₂) for s dividing c₁+c₂" is correct for every positive n in the class, because 0 < (c₁+c₂)/s < 5c₁c₂ forces q ≥ 1. Enumerating c₁, c₂ ≤ 8 with all such s and n < 6·5c₁c₂ gave 0 failures.
- The class "n·s ≡ −c₁ (mod 5c₁qs − 1)" is correct, since 5c₁qs − 1 ≥ 4 and c₂ = (ns + c₁)/(5c₁qs − 1) is then a positive integer.

No typos found. Every step holds, and the scope of the proof equals the scope of the statement.

REASON: The proof is a correct instantiation of the cited divisor identity with all its hypotheses verified, the Lean theorem `solvable_type_two` states exactly the blueprint statement non-vacuously, and exhaustive plus random exact checks found no counterexample.
VERDICT: pass
