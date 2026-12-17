def even_oneven (getal):
    even=0
    oneven=0
    for cijfer in getal:
        if int(cijfer)%2==0:
            even+=1
        else:
            oneven+=1
    print(f"({even},{oneven})")
    return str(even), str(oneven)

def volgende (getal):
    even,oneven=even_oneven(getal)
    resultaat=even+oneven+str(len(getal))
    print(f"({resultaat})")
    return resultaat

def stappen(getal):
    aantalstappen=0
    while getal != "123":
        getal=volgende(str(getal))
        aantalstappen+=1

    return aantalstappen

print(stappen(886328712442992))