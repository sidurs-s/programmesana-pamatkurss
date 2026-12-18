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


def ielasit_rezultatus(cels):
    """Nolasa iepriekšējos rezultātus vai atgriež tukšu sarakstu."""
    try:
        with open(cels, "r", encoding="utf-8") as fails:
            return json.load(fails)
    except FileNotFoundError:
        return []


def saglabat_rezultatus(cels, rezultati):
    """Saglabā labākos rezultātus JSON failā."""
    with open(cels, "w", encoding="utf-8") as fails:
        json.dump(rezultati, fails, indent=4, ensure_ascii=False)


def pec_punktiem(ieraksts):
    """Atgriež spēlētāja punktus rezultātu kārtošanai."""
    return ieraksts["punkti"]


jautajumi = ielasit_jautajumus("dati/jautajumi_66.csv")
print(f"Ielādēti {len(jautajumi)} jautājumi.")
vards = input("Tavs vārds: ").strip()
punkti = uzdot_jautajumus(jautajumi)
print(f"{vards}, tev ir {punkti} no {len(jautajumi)} punktiem.")

rezultati = ielasit_rezultatus("dati/rezultati_66.json")
rezultati.append({"vards": vards, "punkti": punkti})
rezultati.sort(key=pec_punktiem, reverse=True)
rezultati = rezultati[:5]
saglabat_rezultatus("dati/rezultati_66.json", rezultati)

print("TOP 5:")
summa = 0
for vieta, ieraksts in enumerate(rezultati, 1):
    print(f"{vieta}. {ieraksts['vards']} - {ieraksts['punkti']}")
    summa += ieraksts["punkti"]

# Dalām ar ierakstu skaitu, jo sākumā var būt mazāk par piecām spēlēm.
videjais = summa / len(rezultati)
print(f"Vidēji: {videjais:.1f}")
