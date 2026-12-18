"""
Viktorīna ar rezultātu tabulu.
Autors: Roberts Apse, 2026-12-18
Mērķis: nolasīt jautājumus no CSV un saglabāt piecus labākos rezultātus JSON failā.
"""
import csv
import json


def ielasit_jautajumus(cels):
    """Nolasa jautājumus no CSV faila un atgriež tos sarakstā."""
    jautajumi = []
    with open(cels, "r", encoding="utf-8") as fails:
        for rinda in csv.DictReader(fails):
            # Noņemam atstarpes un mainām burtu uz mazo, lai " B " derētu kā "b".
            rinda["pareiza"] = rinda["pareiza"].strip().lower()
            jautajumi.append(rinda)
    return jautajumi


def uzdot_jautajumus(jautajumi):
    """Uzdod jautājumus un atgriež iegūto punktu skaitu."""
    punkti = 0
    for nr, j in enumerate(jautajumi, 1):
        print(f"{nr}. {j['jautajums']}")
        print(f"   a) {j['a']}   b) {j['b']}   c) {j['c']}")
        atbilde = input("Tava atbilde (a/b/c): ").strip().lower()

        # Prasām vēlreiz, lai nejauši nospiests Enter neatņemtu punktu.
        while atbilde not in ["a", "b", "c"]:
            atbilde = input("Ievadi a, b vai c: ").strip().lower()

        if atbilde == j["pareiza"]:
            print("Pareizi!")
            punkti += 1
        else:
            print(f"Nepareizi. Pareizā atbilde: {j['pareiza']}")
    return punkti


jautajumi = ielasit_jautajumus("dati/jautajumi_66.csv")
print(f"Ielādēti {len(jautajumi)} jautājumi.")
vards = input("Tavs vārds: ").strip()
punkti = uzdot_jautajumus(jautajumi)
print(f"{vards}, tev ir {punkti} no {len(jautajumi)} punktiem.")
