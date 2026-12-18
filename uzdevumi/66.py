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


jautajumi = ielasit_jautajumus("dati/jautajumi_66.csv")
print(len(jautajumi))
print(jautajumi[0])
