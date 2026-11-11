# Koda lauzējs

## Kā palaist

Terminālī atver mapi ar failu `76.py` un ieraksti:

```bash
python 76.py
```

Iedomājies veselu skaitli no 1 līdz 100. Pēc katra datora minējuma ieraksti
`lielaks`, ja tavs skaitlis ir lielāks par minējumu, vai `mazaks`, ja tas ir
mazāks. Kad dators trāpa, ieraksti `pareizi`.

## Kā programma min

Dators vienmēr min skaitli pa vidu starp abām robežām. Ja atbilde ir
`lielaks`, jaunā apakšējā robeža ir minējums plus 1. Ja atbilde ir `mazaks`,
jaunā augšējā robeža ir minējums mīnus 1. Ja apakšējā robeža kļūst lielāka
par augšējo, vairs nav neviena skaitļa, kas atbilst visām atbildēm.

## Cik minējumu vajag?

Pēc katra nepareiza minējuma paliek ne vairāk kā puse no variantiem.
Tāpēc, divkāršojot skaitļu daudzumu, pietiek ar ne vairāk kā vienu papildu
minējumu. Binārās meklēšanas sarežģītība ir **O(log n)**, kur `n` ir
skaitļu daudzums. Lineārā meklēšana pārbauda skaitļus pēc kārtas, tāpēc
sliktākajā gadījumā vajag `n` minējumus jeb **O(n)**.

Ar vienu minējumu var pārbaudīt 1 skaitli. Ar diviem var pārbaudīt līdz
3 skaitļiem, jo pēc pirmā minējuma katrā pusē var būt vēl viens skaitlis.
Ar trim minējumiem var pārbaudīt līdz 7 skaitļiem (1 + 3 + 3).
Tā turpinot, ar `k` minējumiem var pārbaudīt līdz `2^k - 1` skaitļiem.

- 100 skaitļiem ar 6 minējumiem nepietiek (`2^6 - 1 = 63`), bet ar 7
  pietiek (`2^7 - 1 = 127`).
- 1000 skaitļiem ar 9 minējumiem nepietiek (`2^9 - 1 = 511`), bet ar 10
  pietiek (`2^10 - 1 = 1023`).

| Diapazons | Pirmais minējums | Binārā meklēšana, maksimums | Lineārā meklēšana, maksimums |
|---|---:|---:|---:|
| 1–100 | 50 | 7 | 100 |
| 1–1000 | 500 | 10 | 1000 |

## Testu pieraksts

| Iedomātais skaitlis | Datora minējumi pēc kārtas | Minējumu skaits |
|---|---|---:|
| 1 | 50, 25, 12, 6, 3, 1 | 6 |
| 73 | 50, 75, 62, 68, 71, 73 | 6 |
| 100 | 50, 75, 88, 94, 97, 99, 100 | 7 |

Lielākais minējumu skaits šajās trīs spēlēs bija **7**. Pārbaudot
visus skaitļus no 1 līdz 100 un no 1 līdz 1000, lielākais minējumu skaits
bija attiecīgi 7 un 10.

- **Pretrunīga spēle.** Uz minējumiem 50, 25, 12, 6, 3 un 1 atbilde
  katru reizi bija `mazaks`. Pēc atbildes pie skaitļa 1 programma
  izdrukāja “Atbildes ir pretrunīgas. Spēle beidzas.”
- **Nederīga ievade.** Pie minējuma 50 vispirms tika ievadīts `nezinu`.
  Programma prasīja atbildi vēlreiz. Pēc atbildes `  PaReIzI  ` spēle
  beidzās ar vienu minējumu.
