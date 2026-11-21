import FiveOverN.Key

namespace FiveOverN

theorem mod_9373210_677671 (n : Nat) (hn : 2 ≤ n) (h : n % 9373210 = 677671) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9373210 * t + 677671 := ⟨n / 9373210, by omega⟩
  exact key _ (1874642 * t + 135642) 539 (60482420 * t + 4372801) 1 (3478 * (9373210 * t + 677671)) ((9373210 * t + 677671) * (1874642 * t + 135642)) (539 * t + 39)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9373210_9047851 (n : Nat) (hn : 2 ≤ n) (h : n % 9373210 = 9047851) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9373210 * t + 9047851 := ⟨n / 9373210, by omega⟩
  exact keyI _ 11 170422 87 (1959 * t + 1891) 1959 (by omega) (by omega) (by omega)

theorem mod_9434075_9358406 (n : Nat) (hn : 2 ≤ n) (h : n % 9434075 = 9358406) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9434075 * t + 9358406 := ⟨n / 9434075, by omega⟩
  exact keyI _ (1084054 * t + 1075359) 8695 (1 * t + 1) 217 1084054 (by omega) (by omega) (by omega)

theorem mod_9466450_9329601 (n : Nat) (hn : 2 ≤ n) (h : n % 9466450 = 9329601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9466450 * t + 9329601 := ⟨n / 9466450, by omega⟩
  exact keyI _ (5949 * t + 5863) 86 (1 * t + 1) 22015 5949 (by omega) (by omega) (by omega)

theorem mod_9511590_6212251 (n : Nat) (hn : 2 ≤ n) (h : n % 9511590 = 6212251) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9511590 * t + 6212251 := ⟨n / 9511590, by omega⟩
  exact key _ (1902318 * t + 1243385) 4674 (75295 * t + 49177) 11 (37 * (9511590 * t + 6212251)) ((9511590 * t + 6212251) * (172938 * t + 113035)) (51414 * t + 33605)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9519380_1131001 (n : Nat) (hn : 2 ≤ n) (h : n % 9519380 = 1131001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9519380 * t + 1131001 := ⟨n / 9519380, by omega⟩
  exact key _ (1903876 * t + 226689) 2444 (3034205 * t + 360495) 1 (779 * (9519380 * t + 1131001)) ((9519380 * t + 1131001) * (1903876 * t + 226689)) (2444 * t + 291)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9519380_5033861 (n : Nat) (hn : 2 ≤ n) (h : n % 9519380 = 5033861) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9519380 * t + 5033861 := ⟨n / 9519380, by omega⟩
  exact key _ (1903876 * t + 1006928) 779 (9519380 * t * t + 10068501 * t + 2662326) 1222 ((779 * t + 412) * (9519380 * t + 5033861)) ((9519380 * t + 5033861) * (1558 * t + 824)) 2444
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9519380_6622461 (n : Nat) (hn : 2 ≤ n) (h : n % 9519380 = 6622461) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9519380 * t + 6622461 := ⟨n / 9519380, by omega⟩
  exact key _ (1903876 * t + 1324648) 779 (29865680 * t + 20777015) 1 (2444 * (9519380 * t + 6622461)) ((9519380 * t + 6622461) * (1903876 * t + 1324648)) (779 * t + 542)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9519380_7612281 (n : Nat) (hn : 2 ≤ n) (h : n % 9519380 = 7612281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9519380 * t + 7612281 := ⟨n / 9519380, by omega⟩
  exact key _ (1903876 * t + 1522945) 2444 (3895 * t + 3115) 779 (1 * (9519380 * t + 7612281)) ((9519380 * t + 7612281) * (2444 * t + 1955)) (1903876 * t + 1522945)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9524130_7319761 (n : Nat) (hn : 2 ≤ n) (h : n % 9524130 = 7319761) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9524130 * t + 7319761 := ⟨n / 9524130, by omega⟩
  exact key _ (1904826 * t + 1467294) 16709 (9524130 * t * t + 14656231 * t + 5638437) 2 ((16709 * t + 12871) * (9524130 * t + 7319761)) ((9524130 * t + 7319761) * (952413 * t + 733647)) 114
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9571450_6085801 (n : Nat) (hn : 2 ≤ n) (h : n % 9571450 = 6085801) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9571450 * t + 6085801 := ⟨n / 9571450, by omega⟩
  exact key _ (1914290 * t + 1217275) 574 (11122225 * t + 7071828) 5 (667 * (9571450 * t + 6085801)) ((9571450 * t + 6085801) * (382858 * t + 243455)) (2870 * t + 1825)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9625365_6445981 (n : Nat) (hn : 2 ≤ n) (h : n % 9625365 = 6445981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9625365 * t + 6445981 := ⟨n / 9625365, by omega⟩
  exact key _ (1925073 * t + 1289450) 1269 (9625365 * t * t + 12893231 * t + 4317639) 41 ((1269 * t + 850) * (9625365 * t + 6445981)) ((9625365 * t + 6445981) * (46953 * t + 31450)) 1517
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9625365_9313111 (n : Nat) (hn : 2 ≤ n) (h : n % 9625365 = 9313111) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9625365 * t + 9313111 := ⟨n / 9625365, by omega⟩
  exact key _ (1925073 * t + 1862876) 1269 (1 * t + 1) 41 (1269 * t + 1228) ((9625365 * t + 9313111) * (46953 * t + 45436)) (1517 * (9625365 * t + 9313111))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9691220_9408981 (n : Nat) (hn : 2 ≤ n) (h : n % 9691220 = 9408981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9691220 * t + 9408981 := ⟨n / 9691220, by omega⟩
  exact key _ (1938244 * t + 1882100) 1519 (1 * t + 1) 44 (1519 * t + 1475) ((9691220 * t + 9408981) * (44051 * t + 42775)) (1276 * (9691220 * t + 9408981))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9786700_2682681 (n : Nat) (hn : 2 ≤ n) (h : n % 9786700 = 2682681) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9786700 * t + 2682681 := ⟨n / 9786700, by omega⟩
  exact keyI _ 217 9020 3 (3079 * t + 844) 3079 (by omega) (by omega) (by omega)

theorem mod_9786700_9783621 (n : Nat) (hn : 2 ≤ n) (h : n % 9786700 = 9783621) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9786700 * t + 9783621 := ⟨n / 9786700, by omega⟩
  exact key _ (1957340 * t + 1957340) 3079 (3) 217 9020 ((9786700 * t + 9783621) * (9020 * t + 9020)) ((9786700 * t + 9783621) * (217 * t + 217))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9841260_3339181 (n : Nat) (hn : 2 ≤ n) (h : n % 9841260 = 3339181) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9841260 * t + 3339181 := ⟨n / 9841260, by omega⟩
  exact key _ (1968252 * t + 668109) 1364 (9841260 * t * t + 6679726 * t + 1133461) 1 ((1364 * t + 463) * (9841260 * t + 3339181)) ((9841260 * t + 3339181) * (1968252 * t + 668109)) 1443
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9841260_6023161 (n : Nat) (hn : 2 ≤ n) (h : n % 9841260 = 6023161) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9841260 * t + 6023161 := ⟨n / 9841260, by omega⟩
  exact key _ (1968252 * t + 1204905) 1364 (9841260 * t * t + 12047686 * t + 3687199) 1 ((1364 * t + 835) * (9841260 * t + 6023161)) ((9841260 * t + 6023161) * (1968252 * t + 1204905)) 1443
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9841260_6340621 (n : Nat) (hn : 2 ≤ n) (h : n % 9841260 = 6340621) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9841260 * t + 6340621 := ⟨n / 9841260, by omega⟩
  exact key _ (1968252 * t + 1268397) 1364 (21645 * t + 13946) 481 (3 * (9841260 * t + 6340621)) ((9841260 * t + 6340621) * (4092 * t + 2637)) (656084 * t + 422799)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9875670_3449881 (n : Nat) (hn : 2 ≤ n) (h : n % 9875670 = 3449881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9875670 * t + 3449881 := ⟨n / 9875670, by omega⟩
  exact keyI _ (85469 * t + 29857) 141081 (1 * t + 2) 14 85469 (by omega) (by omega) (by omega)

theorem mod_9875670_9790201 (n : Nat) (hn : 2 ≤ n) (h : n % 9875670 = 9790201) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9875670 * t + 9790201 := ⟨n / 9875670, by omega⟩
  exact keyI _ (16301459 * t + 16160378) 141081 (1 * t + 1) 14 16301459 (by omega) (by omega) (by omega)

theorem mod_9890430_3463921 (n : Nat) (hn : 2 ≤ n) (h : n % 9890430 = 3463921) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9890430 * t + 3463921 := ⟨n / 9890430, by omega⟩
  exact key _ (1978086 * t + 692859) 374 (1084245 * t + 379735) 129 (41 * (9890430 * t + 3463921)) ((9890430 * t + 3463921) * (15334 * t + 5371)) (48246 * t + 16899)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9904370_1764771 (n : Nat) (hn : 2 ≤ n) (h : n % 9904370 = 1764771) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9904370 * t + 1764771 := ⟨n / 9904370, by omega⟩
  exact key _ (1980874 * t + 353192) 1189 (9904370 * t * t + 3530731 * t + 314662) 1666 ((1189 * t + 212) * (9904370 * t + 1764771)) ((9904370 * t + 1764771) * (1189 * t + 212)) 1666
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9904370_3697331 (n : Nat) (hn : 2 ≤ n) (h : n % 9904370 = 3697331) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9904370 * t + 3697331 := ⟨n / 9904370, by omega⟩
  exact key _ (1980874 * t + 739704) 1189 (9904370 * t * t + 7395851 * t + 1380670) 1666 ((1189 * t + 444) * (9904370 * t + 3697331)) ((9904370 * t + 3697331) * (1189 * t + 444)) 1666
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9914520_7913641 (n : Nat) (hn : 2 ≤ n) (h : n % 9914520 = 7913641) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9914520 * t + 7913641 := ⟨n / 9914520, by omega⟩
  exact key _ (1982904 * t + 1586301) 17864 (555 * t + 443) 111 (1 * (9914520 * t + 7913641)) ((9914520 * t + 7913641) * (17864 * t + 14291)) (1982904 * t + 1586301)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9978900_3840781 (n : Nat) (hn : 2 ≤ n) (h : n % 9978900 = 3840781) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9978900 * t + 3840781 := ⟨n / 9978900, by omega⟩
  exact key _ (1995780 * t + 768800) 3219 (9978900 * t * t + 7684781 * t + 1479518) 2 ((3219 * t + 1240) * (9978900 * t + 3840781)) ((9978900 * t + 3840781) * (997890 * t + 384400)) 620
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_9978900_4873081 (n : Nat) (hn : 2 ≤ n) (h : n % 9978900 = 4873081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 9978900 * t + 4873081 := ⟨n / 9978900, by omega⟩
  exact key _ (1995780 * t + 975260) 3219 (9978900 * t * t + 9749381 * t + 2381285) 2 ((3219 * t + 1573) * (9978900 * t + 4873081)) ((9978900 * t + 4873081) * (997890 * t + 487630)) 620
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_10151624_9292949 (n : Nat) (hn : 2 ≤ n) (h : n % 10151624 = 9292949) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10151624 * t + 9292949 := ⟨n / 10151624, by omega⟩
  exact keyII _ (1265 * t + 1158) 107 1265 15 (1 * t + 1) (by omega) (by omega) (by omega)

theorem mod_10231550_1086751 (n : Nat) (hn : 2 ≤ n) (h : n % 10231550 = 1086751) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10231550 * t + 1086751 := ⟨n / 10231550, by omega⟩
  exact key _ (2046310 * t + 217465) 574 (10231550 * t * t + 2174076 * t + 115491) 23 ((574 * t + 61) * (10231550 * t + 1086751)) ((10231550 * t + 1086751) * (88970 * t + 9455)) 3565
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_10320520_8909881 (n : Nat) (hn : 2 ≤ n) (h : n % 10320520 = 8909881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10320520 * t + 8909881 := ⟨n / 10320520, by omega⟩
  exact keyI _ (8399 * t + 7251) 1148 (1 * t + 1) 1798 8399 (by omega) (by omega) (by omega)

theorem mod_10320520_8944041 (n : Nat) (hn : 2 ≤ n) (h : n % 10320520 = 8944041) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10320520 * t + 8944041 := ⟨n / 10320520, by omega⟩
  exact keyI _ 41 50344 15 (3359 * t + 2911) 3359 (by omega) (by omega) (by omega)

theorem mod_10337415_10274731 (n : Nat) (hn : 2 ≤ n) (h : n % 10337415 = 10274731) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10337415 * t + 10274731 := ⟨n / 10337415, by omega⟩
  exact key _ (2067483 * t + 2067483) 62684 (1) 33 62651 ((10337415 * t + 10274731) * (62651 * t + 62651)) ((10337415 * t + 10274731) * (33 * t + 33))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_10345940_10341101 (n : Nat) (hn : 2 ≤ n) (h : n % 10345940 = 10341101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10345940 * t + 10341101 := ⟨n / 10345940, by omega⟩
  exact keyI _ (5434879 * t + 5432337) 2542 (1 * t + 1) 814 5434879 (by omega) (by omega) (by omega)

theorem mod_10350450_10053631 (n : Nat) (hn : 2 ≤ n) (h : n % 10350450 = 10053631) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10350450 * t + 10053631 := ⟨n / 10350450, by omega⟩
  exact key _ (2070090 * t + 2010845) 594 (1 * t + 1) 17 (594 * t + 577) ((10350450 * t + 10053631) * (121770 * t + 118285)) (3485 * (10350450 * t + 10053631))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_10357410_9993901 (n : Nat) (hn : 2 ≤ n) (h : n % 10357410 = 9993901) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10357410 * t + 9993901 := ⟨n / 10357410, by omega⟩
  exact keyI _ (3989 * t + 3849) 55986 (1 * t + 15) 37 3989 (by omega) (by omega) (by omega)

theorem mod_10357410_10353421 (n : Nat) (hn : 2 ≤ n) (h : n % 10357410 = 10353421) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10357410 * t + 10353421 := ⟨n / 10357410, by omega⟩
  exact keyI _ (145367249 * t + 145311263) 55986 (1 * t + 1) 37 145367249 (by omega) (by omega) (by omega)

theorem mod_10504815_10468051 (n : Nat) (hn : 2 ≤ n) (h : n % 10504815 = 10468051) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10504815 * t + 10468051 := ⟨n / 10504815, by omega⟩
  exact key _ (2100963 * t + 2098440) 24149 (1 * t + 1) 29 (24149 * t + 24120) ((10504815 * t + 10468051) * (72447 * t + 72360)) (87 * (10504815 * t + 10468051))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_10581075_4931731 (n : Nat) (hn : 2 ≤ n) (h : n % 10581075 = 4931731) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10581075 * t + 4931731 := ⟨n / 10581075, by omega⟩
  exact key _ (2116215 * t + 986420) 369 (32890225 * t + 15329798) 5 (1147 * (10581075 * t + 4931731)) ((10581075 * t + 4931731) * (423243 * t + 197284)) (1845 * t + 860)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_10598280_9730561 (n : Nat) (hn : 2 ≤ n) (h : n % 10598280 = 9730561) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10598280 * t + 9730561 := ⟨n / 10598280, by omega⟩
  exact keyI _ (99959 * t + 91775) 8184 (1 * t + 1) 259 99959 (by omega) (by omega) (by omega)

theorem mod_10724450_8912931 (n : Nat) (hn : 2 ≤ n) (h : n % 10724450 = 8912931) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10724450 * t + 8912931 := ⟨n / 10724450, by omega⟩
  exact key _ (2144890 * t + 1783045) 2294 (10724450 * t * t + 17828156 * t + 7409311) 17 ((2294 * t + 1907) * (10724450 * t + 8912931)) ((10724450 * t + 8912931) * (126170 * t + 104885)) 935
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_10724450_10324781 (n : Nat) (hn : 2 ≤ n) (h : n % 10724450 = 10324781) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10724450 * t + 10324781 := ⟨n / 10724450, by omega⟩
  exact key _ (2144890 * t + 2065415) 2294 (1 * t + 1) 85 (2294 * t + 2209) ((10724450 * t + 10324781) * (25234 * t + 24299)) (935 * (10724450 * t + 10324781))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_10787535_4706956 (n : Nat) (hn : 2 ≤ n) (h : n % 10787535 = 4706956) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10787535 * t + 4706956 := ⟨n / 10787535, by omega⟩
  exact keyI _ (18314 * t + 7991) 10323 (1 * t + 1) 209 18314 (by omega) (by omega) (by omega)

theorem mod_10787535_10769221 (n : Nat) (hn : 2 ≤ n) (h : n % 10787535 = 10769221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10787535 * t + 10769221 := ⟨n / 10787535, by omega⟩
  exact keyI _ (6080579 * t + 6070256) 10323 (1 * t + 1) 209 6080579 (by omega) (by omega) (by omega)

theorem mod_10903530_581221 (n : Nat) (hn : 2 ≤ n) (h : n % 10903530 = 581221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10903530 * t + 581221 := ⟨n / 10903530, by omega⟩
  exact keyI _ 22 99123 5 (19829 * t + 1057) 19829 (by omega) (by omega) (by omega)

theorem mod_10903530_4299331 (n : Nat) (hn : 2 ≤ n) (h : n % 10903530 = 4299331) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10903530 * t + 4299331 := ⟨n / 10903530, by omega⟩
  exact key _ (2180706 * t + 860288) 2109 (485980 * t + 191625) 11 (94 * (10903530 * t + 4299331)) ((10903530 * t + 4299331) * (198246 * t + 78208)) (23199 * t + 9152)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_10903530_10470151 (n : Nat) (hn : 2 ≤ n) (h : n % 10903530 = 10470151) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10903530 * t + 10470151 := ⟨n / 10903530, by omega⟩
  exact key _ (2180706 * t + 2094237) 1034 (1 * t + 3) 2109 (1034 * t + 993) ((10903530 * t + 10470151) * (1034 * t + 993)) (2109 * (10903530 * t + 10470151))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_10903530_10617601 (n : Nat) (hn : 2 ≤ n) (h : n % 10903530 = 10617601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10903530 * t + 10617601 := ⟨n / 10903530, by omega⟩
  exact keyI _ (132629 * t + 129151) 3478 (1 * t + 1) 627 132629 (by omega) (by omega) (by omega)

theorem mod_10903530_10702141 (n : Nat) (hn : 2 ≤ n) (h : n % 10903530 = 10702141) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10903530 * t + 10702141 := ⟨n / 10903530, by omega⟩
  exact key _ (2180706 * t + 2140635) 1034 (1 * t + 1) 19 (1034 * t + 1015) ((10903530 * t + 10702141) * (114774 * t + 112665)) (2109 * (10903530 * t + 10702141))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_10903530_10770901 (n : Nat) (hn : 2 ≤ n) (h : n % 10903530 = 10770901) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10903530 * t + 10770901 := ⟨n / 10903530, by omega⟩
  exact keyI _ (285929 * t + 282451) 3478 (1 * t + 1) 627 285929 (by omega) (by omega) (by omega)

theorem mod_10983900_6344221 (n : Nat) (hn : 2 ≤ n) (h : n % 10983900 = 6344221) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10983900 * t + 6344221 := ⟨n / 10983900, by omega⟩
  exact key _ (2196780 * t + 1269000) 779 (10983900 * t * t + 12689221 * t + 3664826) 4 ((779 * t + 450) * (10983900 * t + 6344221)) ((10983900 * t + 6344221) * (549195 * t + 317250)) 2820
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_10985780_7131021 (n : Nat) (hn : 2 ≤ n) (h : n % 10985780 = 7131021) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 10985780 * t + 7131021 := ⟨n / 10985780, by omega⟩
  exact keyI _ (25219 * t + 16370) 84506 (1 * t + 4) 26 25219 (by omega) (by omega) (by omega)

theorem mod_11031020_10710701 (n : Nat) (hn : 2 ≤ n) (h : n % 11031020 = 10710701) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11031020 * t + 10710701 := ⟨n / 11031020, by omega⟩
  exact key _ (2206204 * t + 2142668) 2639 (1 * t + 1) 76 (2639 * t + 2563) ((11031020 * t + 10710701) * (29029 * t + 28193)) (836 * (11031020 * t + 10710701))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_11042185_4957996 (n : Nat) (hn : 2 ≤ n) (h : n % 11042185 = 4957996) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11042185 * t + 4957996 := ⟨n / 11042185, by omega⟩
  exact keyI _ (804 * t + 361) 1247 (1 * t + 2) 1771 804 (by omega) (by omega) (by omega)

theorem mod_11042185_11041381 (n : Nat) (hn : 2 ≤ n) (h : n % 11042185 = 11041381) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11042185 * t + 11041381 := ⟨n / 11042185, by omega⟩
  exact keyI _ (17126374 * t + 17125127) 1247 (1 * t + 1) 1771 17126374 (by omega) (by omega) (by omega)

theorem mod_11051345_10910881 (n : Nat) (hn : 2 ≤ n) (h : n % 11051345 = 10910881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11051345 * t + 10910881 := ⟨n / 11051345, by omega⟩
  exact keyI _ (2439 * t + 2408) 31 (1 * t + 1) 71299 2439 (by omega) (by omega) (by omega)

theorem mod_11051345_11048906 (n : Nat) (hn : 2 ≤ n) (h : n % 11051345 = 11048906) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11051345 * t + 11048906 := ⟨n / 11051345, by omega⟩
  exact keyI _ (140464 * t + 140433) 31 (1 * t + 1) 71299 140464 (by omega) (by omega) (by omega)

theorem mod_11057700_7772701 (n : Nat) (hn : 2 ≤ n) (h : n % 11057700 = 7772701) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11057700 * t + 7772701 := ⟨n / 11057700, by omega⟩
  exact key _ (2211540 * t + 1554720) 899 (6051600 * t + 4253803) 5 (492 * (11057700 * t + 7772701)) ((11057700 * t + 7772701) * (442308 * t + 310944)) (4495 * t + 3160)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_11057700_9039601 (n : Nat) (hn : 2 ≤ n) (h : n % 11057700 = 9039601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11057700 * t + 9039601 := ⟨n / 11057700, by omega⟩
  exact key _ (2211540 * t + 1808100) 899 (1 * t + 1) 164 (899 * t + 735) ((11057700 * t + 9039601) * (13485 * t + 11025)) (2460 * (11057700 * t + 9039601))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_11094820_87581 (n : Nat) (hn : 2 ≤ n) (h : n % 11094820 = 87581) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11094820 * t + 87581 := ⟨n / 11094820, by omega⟩
  exact key _ (2218964 * t + 17864) 1739 (8140880 * t + 64263) 1 (1276 * (11094820 * t + 87581)) ((11094820 * t + 87581) * (2218964 * t + 17864)) (1739 * t + 14)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_11094820_3368561 (n : Nat) (hn : 2 ≤ n) (h : n % 11094820 = 3368561) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11094820 * t + 3368561 := ⟨n / 11094820, by omega⟩
  exact keyI _ 44 50431 25 (2019 * t + 613) 2019 (by omega) (by omega) (by omega)

theorem mod_11094820_8872841 (n : Nat) (hn : 2 ≤ n) (h : n % 11094820 = 8872841) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11094820 * t + 8872841 := ⟨n / 11094820, by omega⟩
  exact key _ (2218964 * t + 1774916) 1739 (6380 * t + 5103) 1276 (1 * (11094820 * t + 8872841)) ((11094820 * t + 8872841) * (1739 * t + 1391)) (2218964 * t + 1774916)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_11273460_7041901 (n : Nat) (hn : 2 ≤ n) (h : n % 11273460 = 7041901) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11273460 * t + 7041901 := ⟨n / 11273460, by omega⟩
  exact keyI _ 132 17081 7 (2459 * t + 1536) 2459 (by omega) (by omega) (by omega)

theorem mod_11273460_11271001 (n : Nat) (hn : 2 ≤ n) (h : n % 11273460 = 11271001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11273460 * t + 11271001 := ⟨n / 11273460, by omega⟩
  exact key _ (2254692 * t + 2254692) 2459 (7) 132 17081 ((11273460 * t + 11271001) * (17081 * t + 17081)) ((11273460 * t + 11271001) * (132 * t + 132))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_11652200_2097201 (n : Nat) (hn : 2 ≤ n) (h : n % 11652200 = 2097201) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11652200 * t + 2097201 := ⟨n / 11652200, by omega⟩
  exact keyI _ (48999 * t + 8819) 40180 (1 * t + 1) 58 48999 (by omega) (by omega) (by omega)

theorem mod_11652200_11603201 (n : Nat) (hn : 2 ≤ n) (h : n % 11652200 = 11603201) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11652200 * t + 11603201 := ⟨n / 11652200, by omega⟩
  exact keyI _ (9554999 * t + 9514819) 40180 (1 * t + 1) 58 9554999 (by omega) (by omega) (by omega)

theorem mod_11694540_8530861 (n : Nat) (hn : 2 ≤ n) (h : n % 11694540 = 8530861) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11694540 * t + 8530861 := ⟨n / 11694540, by omega⟩
  exact keyI _ 116 20163 1 (20279 * t + 14793) 20279 (by omega) (by omega) (by omega)

theorem mod_11717160_11607961 (n : Nat) (hn : 2 ≤ n) (h : n % 11717160 = 11607961) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11717160 * t + 11607961 := ⟨n / 11717160, by omega⟩
  exact key _ (2343432 * t + 2322120) 2639 (1 * t + 1) 24 (2639 * t + 2615) ((11717160 * t + 11607961) * (97643 * t + 96755)) (888 * (11717160 * t + 11607961))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_11765445_6887551 (n : Nat) (hn : 2 ≤ n) (h : n % 11765445 = 6887551) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11765445 * t + 6887551 := ⟨n / 11765445, by omega⟩
  exact key _ (2353089 * t + 1377806) 1479 (11765445 * t * t + 13776581 * t + 4032873) 1 ((1479 * t + 866) * (11765445 * t + 6887551)) ((11765445 * t + 6887551) * (2353089 * t + 1377806)) 1591
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_11785890_516811 (n : Nat) (hn : 2 ≤ n) (h : n % 11785890 = 516811) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11785890 * t + 516811 := ⟨n / 11785890, by omega⟩
  exact key _ (2357178 * t + 103385) 114 (11785890 * t * t + 1033736 * t + 22673) 667 ((114 * t + 5) * (11785890 * t + 516811)) ((11785890 * t + 516811) * (3534 * t + 155)) 20677
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_11859980_3899301 (n : Nat) (hn : 2 ≤ n) (h : n % 11859980 = 3899301) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11859980 * t + 3899301 := ⟨n / 11859980, by omega⟩
  exact key _ (2371996 * t + 780208) 1739 (75020 * t + 24665) 124 (11 * (11859980 * t + 3899301)) ((11859980 * t + 3899301) * (19129 * t + 6292)) (215636 * t + 70928)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_11859980_11564981 (n : Nat) (hn : 2 ≤ n) (h : n % 11859980 = 11564981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11859980 * t + 11564981 := ⟨n / 11859980, by omega⟩
  exact key _ (2371996 * t + 2313344) 1739 (845680 * t + 824645) 11 (124 * (11859980 * t + 11564981)) ((11859980 * t + 11564981) * (215636 * t + 210304)) (19129 * t + 18656)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_11878110_10758421 (n : Nat) (hn : 2 ≤ n) (h : n % 11878110 = 10758421) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11878110 * t + 10758421 := ⟨n / 11878110, by omega⟩
  exact keyI _ (7829 * t + 7091) 738 (1 * t + 1) 3219 7829 (by omega) (by omega) (by omega)

theorem mod_11878110_11866051 (n : Nat) (hn : 2 ≤ n) (h : n % 11878110 = 11866051) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11878110 * t + 11866051 := ⟨n / 11878110, by omega⟩
  exact key _ (2375622 * t + 2375622) 12059 (197) 1 2375622 ((11878110 * t + 11866051) * (2375622 * t + 2375622)) ((11878110 * t + 11866051) * (1 * t + 1))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_11878110_11870281 (n : Nat) (hn : 2 ≤ n) (h : n % 11878110 = 11870281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11878110 * t + 11870281 := ⟨n / 11878110, by omega⟩
  exact keyI _ (1119689 * t + 1118951) 738 (1 * t + 1) 3219 1119689 (by omega) (by omega) (by omega)

theorem mod_11899225_6949346 (n : Nat) (hn : 2 ≤ n) (h : n % 11899225 = 6949346) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11899225 * t + 6949346 := ⟨n / 11899225, by omega⟩
  exact key _ (2379845 * t + 1390025) 779 (11899225 * t * t + 13899471 * t + 4058989) 1 ((779 * t + 455) * (11899225 * t + 6949346)) ((11899225 * t + 6949346) * (2379845 * t + 1390025)) 3055
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_11899225_8308821 (n : Nat) (hn : 2 ≤ n) (h : n % 11899225 = 8308821) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11899225 * t + 8308821 := ⟨n / 11899225, by omega⟩
  exact key _ (2379845 * t + 1661920) 779 (1 * t + 1) 235 (779 * t + 544) ((11899225 * t + 8308821) * (10127 * t + 7072)) (3055 * (11899225 * t + 8308821))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_11974680_8657101 (n : Nat) (hn : 2 ≤ n) (h : n % 11974680 = 8657101) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 11974680 * t + 8657101 := ⟨n / 11974680, by omega⟩
  exact key _ (2394936 * t + 1731600) 899 (11974680 * t * t + 17315101 * t + 6259306) 444 ((899 * t + 650) * (11974680 * t + 8657101)) ((11974680 * t + 8657101) * (5394 * t + 3900)) 2664
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_12014845_10253071 (n : Nat) (hn : 2 ≤ n) (h : n % 12014845 = 10253071) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12014845 * t + 10253071 := ⟨n / 12014845, by omega⟩
  exact keyI _ (1589 * t + 1356) 82861 (1 * t + 53) 29 1589 (by omega) (by omega) (by omega)

theorem mod_12120830_10876091 (n : Nat) (hn : 2 ≤ n) (h : n % 12120830 = 10876091) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12120830 * t + 10876091 := ⟨n / 12120830, by omega⟩
  exact key _ (2424166 * t + 2175378) 799 (1 * t + 1) 82 (799 * t + 717) ((12120830 * t + 10876091) * (29563 * t + 26529)) (3034 * (12120830 * t + 10876091))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_12217590_3999241 (n : Nat) (hn : 2 ≤ n) (h : n % 12217590 = 3999241) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12217590 * t + 3999241 := ⟨n / 12217590, by omega⟩
  exact key _ (2443518 * t + 800660) 4059 (1812020 * t + 593137) 1 (602 * (12217590 * t + 3999241)) ((12217590 * t + 3999241) * (2443518 * t + 800660)) (4059 * t + 1330)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_12232200_12224401 (n : Nat) (hn : 2 ≤ n) (h : n % 12232200 = 12224401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12232200 * t + 12224401 := ⟨n / 12232200, by omega⟩
  exact key _ (2446440 * t + 2446005) 5624 (1 * t + 1) 1 (5624 * t + 5623) ((12232200 * t + 12224401) * (2446440 * t + 2446005)) (435 * (12232200 * t + 12224401))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_12312300_12285001 (n : Nat) (hn : 2 ≤ n) (h : n % 12312300 = 12285001) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12312300 * t + 12285001 := ⟨n / 12312300, by omega⟩
  exact key _ (2462460 * t + 2459985) 14924 (1 * t + 1) 15 (14924 * t + 14909) ((12312300 * t + 12285001) * (164164 * t + 163999)) (165 * (12312300 * t + 12285001))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_12315990_2084881 (n : Nat) (hn : 2 ≤ n) (h : n % 12315990 = 2084881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12315990 * t + 2084881 := ⟨n / 12315990, by omega⟩
  exact key _ (2463198 * t + 417911) 4674 (12315990 * t * t + 4174436 * t + 353725) 17 ((4674 * t + 793) * (12315990 * t + 2084881)) ((12315990 * t + 2084881) * (144894 * t + 24583)) 527
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_12315990_12266521 (n : Nat) (hn : 2 ≤ n) (h : n % 12315990 = 12266521) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12315990 * t + 12266521 := ⟨n / 12315990, by omega⟩
  exact key _ (2463198 * t + 2454239) 4674 (1 * t + 1) 17 (4674 * t + 4657) ((12315990 * t + 12266521) * (144894 * t + 144367)) (527 * (12315990 * t + 12266521))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_12596430_10908661 (n : Nat) (hn : 2 ≤ n) (h : n % 12596430 = 10908661) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12596430 * t + 10908661 := ⟨n / 12596430, by omega⟩
  exact key _ (2519286 * t + 2181774) 209 (12596430 * t * t + 21817531 * t + 9447215) 294 ((209 * t + 181) * (12596430 * t + 10908661)) ((12596430 * t + 10908661) * (8569 * t + 7421)) 12054
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_12596430_12462031 (n : Nat) (hn : 2 ≤ n) (h : n % 12596430 = 12462031) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12596430 * t + 12462031 := ⟨n / 12596430, by omega⟩
  exact key _ (2519286 * t + 2518925) 132594 (1 * t + 1) 19 (132594 * t + 132575) ((12596430 * t + 12462031) * (132594 * t + 132575)) (19 * (12596430 * t + 12462031))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_12688225_10371626 (n : Nat) (hn : 2 ≤ n) (h : n % 12688225 = 10371626) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12688225 * t + 10371626 := ⟨n / 12688225, by omega⟩
  exact keyI _ (5499 * t + 4495) 17501 (1 * t + 4) 145 5499 (by omega) (by omega) (by omega)

theorem mod_12688225_12682726 (n : Nat) (hn : 2 ≤ n) (h : n % 12688225 = 12682726) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12688225 * t + 12682726 := ⟨n / 12688225, by omega⟩
  exact keyI _ (40381274 * t + 40363773) 17501 (1 * t + 1) 145 40381274 (by omega) (by omega) (by omega)

theorem mod_12697290_8316811 (n : Nat) (hn : 2 ≤ n) (h : n % 12697290 = 8316811) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12697290 * t + 8316811 := ⟨n / 12697290, by omega⟩
  exact key _ (2539458 * t + 1663821) 2294 (6127245 * t + 4013387) 1 (1107 * (12697290 * t + 8316811)) ((12697290 * t + 8316811) * (2539458 * t + 1663821)) (2294 * t + 1503)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_12697290_10154431 (n : Nat) (hn : 2 ≤ n) (h : n % 12697290 = 10154431) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12697290 * t + 10154431 := ⟨n / 12697290, by omega⟩
  exact key _ (2539458 * t + 2031345) 2294 (5535 * t + 4427) 1107 (1 * (12697290 * t + 10154431)) ((12697290 * t + 10154431) * (2294 * t + 1835)) (2539458 * t + 2031345)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_12698840_5708361 (n : Nat) (hn : 2 ≤ n) (h : n % 12698840 = 5708361) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12698840 * t + 5708361 := ⟨n / 12698840, by omega⟩
  exact key _ (2539768 * t + 1141976) 1519 (1 * t + 1) 836 (1519 * t + 683) ((12698840 * t + 5708361) * (3038 * t + 1366)) (1672 * (12698840 * t + 5708361))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_12817420_11689441 (n : Nat) (hn : 2 ≤ n) (h : n % 12817420 = 11689441) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12817420 * t + 11689441 := ⟨n / 12817420, by omega⟩
  exact keyI _ (24499 * t + 22343) 2156 (1 * t + 1) 1189 24499 (by omega) (by omega) (by omega)

theorem mod_12823460_2499901 (n : Nat) (hn : 2 ≤ n) (h : n % 12823460 = 2499901) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12823460 * t + 2499901 := ⟨n / 12823460, by omega⟩
  exact key _ (2564692 * t + 500092) 559 (105248720 * t + 20517971) 1 (4588 * (12823460 * t + 2499901)) ((12823460 * t + 2499901) * (2564692 * t + 500092)) (559 * t + 109)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_12823460_10253621 (n : Nat) (hn : 2 ≤ n) (h : n % 12823460 = 10253621) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12823460 * t + 10253621 := ⟨n / 12823460, by omega⟩
  exact key _ (2564692 * t + 2050836) 559 (22940 * t + 18351) 4588 (1 * (12823460 * t + 10253621)) ((12823460 * t + 10253621) * (559 * t + 447)) (2564692 * t + 2050836)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_12850740_12836881 (n : Nat) (hn : 2 ≤ n) (h : n % 12850740 = 12836881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12850740 * t + 12836881 := ⟨n / 12850740, by omega⟩
  exact key _ (2570148 * t + 2570148) 13859 (1) 188 13671 ((12850740 * t + 12836881) * (13671 * t + 13671)) ((12850740 * t + 12836881) * (188 * t + 188))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_12853090_10447981 (n : Nat) (hn : 2 ≤ n) (h : n % 12853090 = 10447981) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12853090 * t + 10447981 := ⟨n / 12853090, by omega⟩
  exact keyI _ (7129 * t + 5795) 1334 (1 * t + 1) 1927 7129 (by omega) (by omega) (by omega)

theorem mod_12853090_12845961 (n : Nat) (hn : 2 ≤ n) (h : n % 12853090 = 12845961) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12853090 * t + 12845961 := ⟨n / 12853090, by omega⟩
  exact keyI _ (2405109 * t + 2403775) 1334 (1 * t + 1) 1927 2405109 (by omega) (by omega) (by omega)

theorem mod_12932425_2392556 (n : Nat) (hn : 2 ≤ n) (h : n % 12932425 = 2392556) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 12932425 * t + 2392556 := ⟨n / 12932425, by omega⟩
  exact keyI _ 407 6355 3 (2254 * t + 417) 2254 (by omega) (by omega) (by omega)

theorem mod_13007720_11574281 (n : Nat) (hn : 2 ≤ n) (h : n % 13007720 = 11574281) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13007720 * t + 11574281 := ⟨n / 13007720, by omega⟩
  exact key _ (2601544 * t + 2315016) 799 (1 * t + 1) 88 (799 * t + 711) ((13007720 * t + 11574281) * (29563 * t + 26307)) (3256 * (13007720 * t + 11574281))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_13033020_1441441 (n : Nat) (hn : 2 ≤ n) (h : n % 13033020 = 1441441) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13033020 * t + 1441441 := ⟨n / 13033020, by omega⟩
  exact key _ (2606604 * t + 288561) 1364 (468195 * t + 51782) 39 (49 * (13033020 * t + 1441441)) ((13033020 * t + 1441441) * (66836 * t + 7399)) (53196 * t + 5889)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_13033020_5951401 (n : Nat) (hn : 2 ≤ n) (h : n % 13033020 = 5951401) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13033020 * t + 5951401 := ⟨n / 13033020, by omega⟩
  exact key _ (2606604 * t + 1190553) 1364 (1404585 * t + 641390) 13 (147 * (13033020 * t + 5951401)) ((13033020 * t + 5951401) * (200508 * t + 91581)) (17732 * t + 8099)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_13033020_6639361 (n : Nat) (hn : 2 ≤ n) (h : n % 13033020 = 6639361) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13033020 * t + 6639361 := ⟨n / 13033020, by omega⟩
  exact key _ (2606604 * t + 1328145) 1364 (6086535 * t + 3100640) 3 (637 * (13033020 * t + 6639361)) ((13033020 * t + 6639361) * (868868 * t + 442715)) (4092 * t + 2085)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_13199010_10555621 (n : Nat) (hn : 2 ≤ n) (h : n % 13199010 = 10555621) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13199010 * t + 10555621 := ⟨n / 13199010, by omega⟩
  exact key _ (2639802 * t + 2111331) 1034 (12765 * t + 10211) 2553 (1 * (13199010 * t + 10555621)) ((13199010 * t + 10555621) * (1034 * t + 827)) (2639802 * t + 2111331)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_13199010_12802261 (n : Nat) (hn : 2 ≤ n) (h : n % 13199010 = 12802261) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13199010 * t + 12802261 := ⟨n / 13199010, by omega⟩
  exact key _ (2639802 * t + 2560659) 1034 (32589045 * t + 31609451) 1 (2553 * (13199010 * t + 12802261)) ((13199010 * t + 12802261) * (2639802 * t + 2560659)) (1034 * t + 1003)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_13269240_2900881 (n : Nat) (hn : 2 ≤ n) (h : n % 13269240 = 2900881) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13269240 * t + 2900881 := ⟨n / 13269240, by omega⟩
  exact key _ (2653848 * t + 580232) 279 (452390720 * t + 98900287) 1 (9512 * (13269240 * t + 2900881)) ((13269240 * t + 2900881) * (2653848 * t + 580232)) (279 * t + 61)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_13269240_10605601 (n : Nat) (hn : 2 ≤ n) (h : n % 13269240 = 10605601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13269240 * t + 10605601 := ⟨n / 13269240, by omega⟩
  exact key _ (2653848 * t + 2121176) 279 (47560 * t + 38047) 9512 (1 * (13269240 * t + 10605601)) ((13269240 * t + 10605601) * (279 * t + 223)) (2653848 * t + 2121176)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_13454310_12378721 (n : Nat) (hn : 2 ≤ n) (h : n % 13454310 = 12378721) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13454310 * t + 12378721 := ⟨n / 13454310, by omega⟩
  exact key _ (2690862 * t + 2476203) 2294 (134895 * t + 124111) 51 (23 * (13454310 * t + 12378721)) ((13454310 * t + 12378721) * (52762 * t + 48553)) (116994 * t + 107661)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_13555740_1678081 (n : Nat) (hn : 2 ≤ n) (h : n % 13555740 = 1678081) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13555740 * t + 1678081 := ⟨n / 13555740, by omega⟩
  exact key _ (2711148 * t + 335768) 759 (15948980 * t + 1974343) 4 (893 * (13555740 * t + 1678081)) ((13555740 * t + 1678081) * (677787 * t + 83942)) (3036 * t + 376)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_13555740_6607441 (n : Nat) (hn : 2 ≤ n) (h : n % 13555740 = 6607441) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13555740 * t + 6607441 := ⟨n / 13555740, by omega⟩
  exact key _ (2711148 * t + 1321640) 759 (71440 * t + 34823) (4 * (13555740 * t + 6607441)) 893 (677787 * t + 330410) ((13555740 * t + 6607441) * (3036 * t + 1480))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_13555740_9072121 (n : Nat) (hn : 2 ≤ n) (h : n % 13555740 = 9072121) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13555740 * t + 9072121 := ⟨n / 13555740, by omega⟩
  exact key _ (2711148 * t + 1814576) 759 (3357680 * t + 2247113) 19 (188 * (13555740 * t + 9072121)) ((13555740 * t + 9072121) * (142692 * t + 95504)) (14421 * t + 9652)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_13804700_6333601 (n : Nat) (hn : 2 ≤ n) (h : n % 13804700 = 6333601) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13804700 * t + 6333601 := ⟨n / 13804700, by omega⟩
  exact key _ (2760940 * t + 1267105) 1924 (13804700 * t * t + 12669126 * t + 2906741) 1 ((1924 * t + 883) * (13804700 * t + 6333601)) ((13804700 * t + 6333601) * (2760940 * t + 1267105)) 1435
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_13943490_13821721 (n : Nat) (hn : 2 ≤ n) (h : n % 13943490 = 13821721) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13943490 * t + 13821721 := ⟨n / 13943490, by omega⟩
  exact keyI _ (9676589 * t + 9592083) 84506 (1 * t + 1) 33 9676589 (by omega) (by omega) (by omega)

theorem mod_13961115_13958911 (n : Nat) (hn : 2 ≤ n) (h : n % 13961115 = 13958911) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 13961115 * t + 13958911 := ⟨n / 13961115, by omega⟩
  exact key _ (2792223 * t + 2792223) 2204 (4) 329 8487 ((13961115 * t + 13958911) * (8487 * t + 8487)) ((13961115 * t + 13958911) * (329 * t + 329))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_14059815_4512166 (n : Nat) (hn : 2 ≤ n) (h : n % 14059815 = 4512166) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14059815 * t + 4512166 := ⟨n / 14059815, by omega⟩
  exact key _ (2811963 * t + 902541) 539 (1 * t + 10) 5217 (539 * t + 173) ((14059815 * t + 4512166) * (539 * t + 173)) (5217 * (14059815 * t + 4512166))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_14067030_13862791 (n : Nat) (hn : 2 ≤ n) (h : n % 14067030 = 13862791) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14067030 * t + 13862791 := ⟨n / 14067030, by omega⟩
  exact key _ (2813406 * t + 2773202) 3219 (1 * t + 1) 46 (3219 * t + 3173) ((14067030 * t + 13862791) * (61161 * t + 60287)) (874 * (14067030 * t + 13862791))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_14190715_11659306 (n : Nat) (hn : 2 ≤ n) (h : n % 14190715 = 11659306) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14190715 * t + 11659306 := ⟨n / 14190715, by omega⟩
  exact key _ (2838143 * t + 2332099) 1189 (14190715 * t * t + 23319801 * t + 9580441) 2387 ((1189 * t + 977) * (14190715 * t + 11659306)) ((14190715 * t + 11659306) * (1189 * t + 977)) 2387
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_14270900_14236321 (n : Nat) (hn : 2 ≤ n) (h : n % 14270900 = 14236321) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14270900 * t + 14236321 := ⟨n / 14270900, by omega⟩
  exact key _ (2854180 * t + 2847705) 2204 (1 * t + 1) 5 (2204 * t + 2199) ((14270900 * t + 14236321) * (570836 * t + 569541)) (1295 * (14270900 * t + 14236321))
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_14279070_4801681 (n : Nat) (hn : 2 ≤ n) (h : n % 14279070 = 4801681) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14279070 * t + 4801681 := ⟨n / 14279070, by omega⟩
  exact key _ (2855814 * t + 960492) 779 (1723020 * t + 579407) 39 (94 * (14279070 * t + 4801681)) ((14279070 * t + 4801681) * (73226 * t + 24628)) (30381 * t + 10218)
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_14279070_5058301 (n : Nat) (hn : 2 ≤ n) (h : n % 14279070 = 5058301) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14279070 * t + 5058301 := ⟨n / 14279070, by omega⟩
  exact key _ (2855814 * t + 1011816) 779 (14279070 * t * t + 10117381 * t + 1792158) 6 ((779 * t + 276) * (14279070 * t + 5058301)) ((14279070 * t + 5058301) * (475969 * t + 168636)) 3666
    (by omega) (by omega) (by grind) (by grind) (by grind)

theorem mod_14279070_7551181 (n : Nat) (hn : 2 ≤ n) (h : n % 14279070 = 7551181) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 14279070 * t + 7551181 := ⟨n / 14279070, by omega⟩
  exact key _ (2855814 * t + 1510392) 779 (14279070 * t * t + 15103141 * t + 3993695) 1833 ((779 * t + 412) * (14279070 * t + 7551181)) ((14279070 * t + 7551181) * (1558 * t + 824)) 3666
    (by omega) (by omega) (by grind) (by grind) (by grind)

end FiveOverN
