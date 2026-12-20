def driehoek(aantalrijen):
    assert(
        type(aantalrijen) is int
        and aantalrijen>=0
    ), "ongeldig aantal rijen"
    rijen=[]

    for r in range (aantalrijen):
        rij=[1]*(r+1)

        for k in range (1,r):
            rij[k]=rijen[r-1][k-1]+ rijen[r-1][k]

        rijen.append(rij)

    return rijen

def zeshoek(rij,kolom):
    assert (
        type (rij) is int
        and type (kolom) is int
        and rij>=3
        and kolom>1
        and kolom<rij
    ), "ongeldige interne positie"


    rijen=driehoek(rij+1)
    r=rij-1
    k=kolom-1
    rondomliggende=[
        (rijen[r-1][k-1]),
        (rijen[r-1][k]),
        (rijen[r][k+1]),
        (rijen[r+1][k+1]),
        (rijen[r+1][k]),
        (rijen[r][k-1])]
    return rondomliggende


def kwadraat(rij,kolom):
    factoren = " x ".join(str(g) for g in zeshoek(rij,kolom))
    product=1

    for getal in zeshoek(rij,kolom):
        product*=getal

    wortel=product**0.5

    return (f"{factoren} = {product} = {wortel} x {wortel}")
        




print(driehoek(5))
print(zeshoek(16  ,7))
print(kwadraat(16,7))
        