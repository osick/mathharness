/-
Session 6.  Faster enumerator for the triples (w, al, be), al <= be, of result.md Statement 14 (b), REGION A only:
  w*al < Wc.
(Region B, w*al >= Wc, is done in work/tree5b.py by enumerating (al, be) and the divisors of F(al+be).)
Method (result.md Statement 15 (b)): with wa = w*al, E = wa*be - T and X = F(al+be)/E one has
  E * (X*wa - F) = F * (T + w*al^2) =: N2,
so E is a divisor of N2 with E = -T mod wa and the co-divisor D2 = N2/E is = -F mod wa.  One of E, D2 is
<= S = isqrt(N2): both arithmetic progressions are run up to S.
Output: one line "r1 r2 w al be m" per triple; every line is re-checked in exact arithmetic by tree5b.py.
usage: ibx2 v k nsl Wc     (slice k of nsl: the w = k mod nsl)
All quantities stay below 2^64 for v <= 10 (N2 <= 2.67 * 5^(3v-5)).
-/

@[inline] def isqrt (n : UInt64) : UInt64 :=
  let s := (Float.sqrt n.toFloat).toUInt64
  let s := if s * s > n then s - 1 else s
  let s := if s * s > n then s - 1 else s
  let s := if (s + 1) * (s + 1) ≤ n then s + 1 else s
  if (s + 1) * (s + 1) ≤ n then s + 1 else s

@[inline] def cand (T F P w al wa E bmax : UInt64) (acc : Array UInt64) : Array UInt64 :=
  if (T + E) % wa != 0 then acc else
  let be := (T + E) / wa
  if be < al || be > bmax then acc else
  let s := al + be
  if (F * s) % E == 0 && (w * s) % (5 * E) == 0 then
    let m := (w * s) / (5 * E)
    if m % 5 != 0 then
      let mp := m % P
      let r1 := (1 + P - (5 * (al % P) % P) * mp % P) % P
      let r2 := (1 + P - (5 * (be % P) % P) * mp % P) % P
      (((((acc.push r1).push r2).push w).push al).push be).push m
    else acc
  else acc

partial def eLoop (T F P w al wa N2 e S bmax : UInt64) (acc : Array UInt64) : Array UInt64 :=
  if e > S then acc else
  eLoop T F P w al wa N2 (e + wa) S bmax (if N2 % e == 0 then cand T F P w al wa e bmax acc else acc)

partial def dLoop (T F P w al wa N2 d S bmax : UInt64) (acc : Array UInt64) : Array UInt64 :=
  if d > S then acc else
  let acc :=
    if N2 % d == 0 then
      let E := N2 / d
      if E > S then cand T F P w al wa E bmax acc else acc
    else acc
  dLoop T F P w al wa N2 (d + wa) S bmax acc

partial def alLoop (T F P Wc w al : UInt64) (acc : Array UInt64) : Array UInt64 :=
  let wa := w * al
  if wa ≥ Wc || wa * (5 * al - 2) > 5 * T then acc else
  let N2 := F * (T + wa * al)
  let S := isqrt N2
  let bmax := (5 * T + wa) / (5 * wa - w)
  let acc := eLoop T F P w al wa N2 (wa - T % wa) S bmax acc
  let acc := dLoop T F P w al wa N2 (wa - F % wa) S bmax acc
  alLoop T F P Wc w (al + 1) acc

partial def wLoop (T F P Wc w step : UInt64) (acc : Array UInt64) : Array UInt64 :=
  if w ≥ Wc then acc else
  wLoop T F P Wc (w + step) step (alLoop T F P Wc w 1 acc)

def main (args : List String) : IO Unit := do
  match args with
  | [sv, sk, sn, swc] =>
    let v := sv.toNat!
    let k := sk.toNat!.toUInt64
    let nsl := sn.toNat!.toUInt64
    let Wc := swc.toNat!.toUInt64
    let P := (5 ^ v).toUInt64
    let T := (5 ^ (2 * v - 3)).toUInt64
    let F := (5 ^ (v - 2)).toUInt64
    let acc := wLoop T F P Wc (if k == 0 then nsl else k) nsl #[]
    let n := acc.size / 6
    for i in [0:n] do
      IO.println s!"{acc[6*i]!} {acc[6*i+1]!} {acc[6*i+2]!} {acc[6*i+3]!} {acc[6*i+4]!} {acc[6*i+5]!}"
  | _ => IO.println "usage: ibx2 v k nsl Wc"
