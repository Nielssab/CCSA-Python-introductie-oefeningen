def waardering (prijs, wisselkoers):
    wisselkoersland=(prijs/4.07)
    verhouding = (wisselkoersland/wisselkoers*100)-100
    print (verhouding)
    if verhouding<=-25:
        return "sterk ondergewaardeerd"
    elif verhouding <=-5:
        return "ondergewaardeerd"
    elif verhouding <=5:
        return "ongeveer gelijk"
    elif verhouding <=25:
        return "overgewaardeerd"
    elif verhouding >25:
        return "sterk overgewaardeerd"

def wisselkoersanalyse(prijs, wisselkoers):
    hoeveelheid, eenheid = str(prijs).split(" ",1)
    return (f"de {eenheid} is {waardering(float(hoeveelheid), float(wisselkoers))} ten opzichte van de dollar")

prijs=input("prijs: ")
wisselkoers=input("wisselkoers: ")

print (wisselkoersanalyse(prijs, wisselkoers))



