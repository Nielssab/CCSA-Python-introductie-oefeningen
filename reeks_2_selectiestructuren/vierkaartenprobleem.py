zijde = input()

if zijde == "kleur":
    kleur = input()
    waarde=0
elif zijde == "waarde":
    waarde = int(input())
    kleur=0

draaien = input()

if waarde == 2 or waarde == 4 or waarde == 6 or waarde == 8:
    if draaien == "ja":
        print(" juist, kaarten met waarde",waarde,"moetten gedraaid worden")
    elif draaien == "nee":
            print(" fout: kaarten met waarde",waarde,"moetten gedraaid worden")
elif waarde == 1 or waarde == 3 or waarde == 5 or waarde == 7 or waarde == 9:
    if draaien == "ja":
        print(" fout, kaarten met waarde",waarde,"moetten niet gedraaid worden")
    elif draaien == "nee":
            print(" juist: kaarten met waarde",waarde,"moetten niet gedraaid worden")

if kleur == "rood":
    if draaien == "ja":
        print(" fout, kaarten met kleur",kleur,"moetten niet gedraaid worden")
    elif draaien == "nee":
            print(" juist: kaarten met kleur",kleur,"moetten niet gedraaid worden")

elif kleur == "bruin":
    if draaien == "ja":
        print(" juist, kaarten met kleur",kleur,"moetten gedraaid worden")
    elif draaien == "nee":
            print(" fout: kaarten met kleur",kleur,"moetten gedraaid worden")

