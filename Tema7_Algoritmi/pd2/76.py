def aprekinat_minejumu(apaksa, augsa):
    """Atrod mazāko no vidējiem skaitļiem, ja tādi ir divi."""
    return (apaksa + augsa) // 2


def nolasit_atbildi(minejums):
    """Prasa atbildi, līdz ievadīts kāds no atļautajiem vārdiem."""
    print(f"Mans minējums ir {minejums}.")
    while True:
        atbilde = input("Tavs skaitlis ir lielaks, mazaks vai pareizi? ")
        atbilde = atbilde.strip().lower()

        if atbilde in ("lielaks", "mazaks", "pareizi"):
            return atbilde

        print("Ieraksti lielaks, mazaks vai pareizi.")


def spelet(apaksa, augsa):
    """Min skaitli dotajā diapazonā un saskaita minējumus."""
    print(f"Iedomājies veselu skaitli no {apaksa} līdz {augsa}.")
    minejumi = 0

    while True:
        if apaksa > augsa:
            print("Atbildes ir pretrunīgas. Spēle beidzas.")
            break

        minejums = aprekinat_minejumu(apaksa, augsa)
        minejumi += 1
        atbilde = nolasit_atbildi(minejums)

        if atbilde == "pareizi":
            print(f"Uzminēju! Minējumu skaits: {minejumi}.")
            break
        elif atbilde == "lielaks":
            apaksa = minejums + 1
        else:
            augsa = minejums - 1


if __name__ == "__main__":
    apaksa = 1
    augsa = 100
    spelet(apaksa, augsa)
