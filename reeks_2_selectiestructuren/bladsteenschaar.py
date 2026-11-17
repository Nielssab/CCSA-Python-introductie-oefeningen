KeuzeSpeler1 = input()
KeuzeSpeler2 = input()


if KeuzeSpeler1 == KeuzeSpeler2:
    print("gelijkspel")
elif KeuzeSpeler1 == "blad":
    if KeuzeSpeler2 == "steen" or KeuzeSpeler2 == "spock":
        print ("speler 1 wint")
    else:
        print("speler 2 wint")
elif KeuzeSpeler1 == "steen":
    if KeuzeSpeler2 == "schaar" or KeuzeSpeler2 == "hagedis":
        print ("speler 1 wint")
    else:
        print("speler 2 wint")
elif KeuzeSpeler1 == "schaar":
    if KeuzeSpeler2 == "blad" or KeuzeSpeler2 == "hagedis":
        print ("speler 1 wint")
    else:
        print("speler 2 wint")
elif KeuzeSpeler1 == "hagedis":
    if KeuzeSpeler2 == "blad" or KeuzeSpeler2 == "spock":
        print ("speler 1 wint")
    else:
        print("speler 2 wint")
elif KeuzeSpeler1 == "spock":
    if KeuzeSpeler2 == "schaar" or KeuzeSpeler2 == "steen":
        print ("speler 1 wint")
    else:
        print("speler 2 wint")