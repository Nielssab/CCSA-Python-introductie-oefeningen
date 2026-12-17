def codeer(boodschap,sleutelwoord):
    sleutel=""
    versleuteld=""
    while len(sleutel)<len(boodschap):
        i=0
        while i<len(sleutelwoord) and len(sleutel)<len(boodschap):
            sleutel+=sleutelwoord[i]
            i=i+1
    i=0
    for teken in boodschap:
        if teken.isalpha():
            versleuteld+=chr(((ord(teken) - ord('A')) + (ord(sleutel[i]) - ord('A'))) % 26 + ord('A'))
        else:
            versleuteld+=teken
        i+=1

    return versleuteld 

def decodeer(versleuteld, sleutelwoord):
    sleutel=""
    ontcijferd=""
    while len(sleutel)<len(versleuteld):
            i=0
            while i<len(sleutelwoord) and len(sleutel)<len(versleuteld):
                sleutel+=sleutelwoord[i]
                i=i+1
    i=0
    for teken in versleuteld:
        if teken.isalpha():
            ontcijferd+=chr(((ord(teken) - ord('A')) - (ord(sleutel[i]) - ord('A'))) % 26 + ord('A'))
        else:
            ontcijferd+=teken
        i+=1

    return ontcijferd     




print(codeer("DIT IS EXTREEM GEHEIM!", "ZODIAK"))
print(decodeer(codeer("DIT IS EXTREEM GEHEIM!", "ZODIAK"), "ZODIAK"))

