import random
saraksts = [random.randint(100000, 999999) for _ in range(20)]
soli = 0
def linear_search(saraksts, mekletais):
    for i, elements in enumerate(saraksts): 
        soli += 1
        if elements == mekletais:
            return i
    return -1, soli
i = linear_search(saraksts, 123456)  # Example usage
print(i, soli)

saraksts.sort()
def binary_search(saraksts, mekletais):
    apaksa = 0
    augsa = len(saraksts) - 1
    while apaksa <= augsa:
        soli += 1
        vidus = (apaksa + augsa) // 2
        if saraksts[vidus] == mekletais:
            return vidus
        elif saraksts[vidus] < mekletais:
            apaksa = vidus + 1
        else:
            augsa = vidus - 1
    return -1, soli
vidus = binary_search(saraksts, 123456)  # Example usage
print(vidus, soli)