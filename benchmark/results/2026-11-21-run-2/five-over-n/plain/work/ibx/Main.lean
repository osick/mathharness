/-
Session 6.  Native enumerator for the triples (w, al, be) of result.md Statement 14 (b):
  E = w*al*be - T >= 1 (T = 5^(2v-3)),  E | F (al+be) (F = 5^(v-2)),  5E | w (al+be),  m = w(al+be)/(5E) prime to 5,
restricted to al <= be.  Bounds used for be:  be >= max(al, T/(w al) + 1),
  be <= (5T + w al)/(w (5 al - 1))        (from 5E <= w(al+be)),
  be <= (T + F al)/(w al - F) if w al > F  (from E <= F(al+be)).
Output: one line "r1 r2 w al be m" per triple (r1 = 1 - 5 al m, r2 = 1 - 5 be m mod 5^v); every line is
re-checked in exact arithmetic by work/tree5b.py.
usage: ibx v k nsl      (slice k of nsl; the union over k = 0..nsl-1 is the complete list)
All quantities stay below 2^63 for v <= 10.
-/

partial def beLoop (T F P w al wa be hi : UInt64) (acc : Array UInt64) : Array UInt64 :=
  if be > hi then acc else
  let E := wa * be - T
  let s := al + be
  let acc :=
    if (F * s) % E == 0 && (w * s) % (5 * E) == 0 then
      let m := (w * s) / (5 * E)
      if m % 5 != 0 then
        let mp := m % P
        let r1 := (1 + P - (5 * (al % P) % P) * mp % P) % P
        let r2 := (1 + P - (5 * (be % P) % P) * mp % P) % P
        (((((acc.push r1).push r2).push w).push al).push be).push m
      else acc
    else acc
  beLoop T F P w al wa (be + 1) hi acc

partial def alLoop (T F P w al k nsl : UInt64) (long : Bool) (acc : Array UInt64) : Array UInt64 :=
  if w * al * (5 * al - 2) > 5 * T then acc else
  let wa := w * al
  let lo0 := T / wa + 1
  let lo := if lo0 < al then al else lo0
  let hi1 := (5 * T + wa) / (5 * wa - w)
  let hi2 := if wa > F then (T + F * al) / (wa - F) else hi1
  let hi := if hi2 < hi1 then hi2 else hi1
  let acc :=
    if lo > hi then acc
    else if long then
      let len := hi - lo + 1
      if len > 4096 then
        let a := lo + (len * k) / nsl
        let b := lo + (len * (k + 1)) / nsl
        if a ≥ b then acc else beLoop T F P w al wa a (b - 1) acc
      else if (w + al) % nsl == k then beLoop T F P w al wa lo hi acc else acc
    else beLoop T F P w al wa lo hi acc
  alLoop T F P w (al + 1) k nsl long acc

partial def wLoop (T F P w wmax step k nsl : UInt64) (long : Bool) (acc : Array UInt64) : Array UInt64 :=
  if w > wmax then acc else
  wLoop T F P (w + step) wmax step k nsl long (alLoop T F P w 1 k nsl long acc)

def main (args : List String) : IO Unit := do
  match args with
  | [sv, sk, sn] =>
    let v := sv.toNat!
    let k := sk.toNat!.toUInt64
    let nsl := sn.toNat!.toUInt64
    let P := (5 ^ v).toUInt64
    let T := (5 ^ (2 * v - 3)).toUInt64
    let F := (5 ^ (v - 2)).toUInt64
    let wmax := 5 * T / 3
    let w0 : UInt64 := 4096
    let acc := wLoop T F P 1 (if wmax < w0 - 1 then wmax else w0 - 1) 1 k nsl true #[]
    -- first w >= w0 with w % nsl == k
    let start := w0 + ((k + nsl - w0 % nsl) % nsl)
    let acc := wLoop T F P start wmax nsl k nsl false acc
    let n := acc.size / 6
    for i in [0:n] do
      IO.println s!"{acc[6*i]!} {acc[6*i+1]!} {acc[6*i+2]!} {acc[6*i+3]!} {acc[6*i+4]!} {acc[6*i+5]!}"
  | _ => IO.println "usage: ibx v k nsl"
