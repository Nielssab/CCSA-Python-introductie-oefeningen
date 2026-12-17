def hanoi(aantalschijven):

    stappen=0
    def verplaats(van, naar, hulp, n):
        nonlocal stappen
        if n==0:
            return
        verplaats(van,hulp,naar,n-1)
        print(f"Schijf {n} van {van} naar {naar}")
        stappen+=1
        verplaats(hulp, naar, van, n-1)

    verplaats("A","C","B",aantalschijven)
    print(f"{stappen} stappen gedaan")

hanoi(4)
    

