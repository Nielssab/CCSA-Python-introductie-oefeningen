def nieuw_kaartspel(kleuren, waarden):
    kleurenwaarden=[]

    for kleur in kleuren:
        for waarde in waarden:
            kleurenwaarden.append((f"{kleur} {waarde}"))

    return kleurenwaarden

#print(nieuw_kaartspel(['blad ', 'steen ', 'schaar '],['1', '2', '3']))

def splits_kaartenspel(kaartenlijst):
    if len(kaartenlijst)%2==0:
        return kaartenlijst[:(len(kaartenlijst)//2)], kaartenlijst[(len(kaartenlijst)//2):]
    else:
        return kaartenlijst[:(len(kaartenlijst)//2)], kaartenlijst[(len(kaartenlijst)//2):]

#print(splits_kaartenspel(['blad 1', 'blad 2', 'blad 3', 'steen 1', 'steen 2', 'steen 3', 'schaar 1', 'schaar 2', 'schaar 3']))


def faro_shuffle(lijst1, lijst2):

    lijst=[]
    for i in range(len(lijst1)):
        lijst.append(lijst1[i])
        lijst.append(lijst2[i])

    if len(lijst2)>len(lijst1):
        lijst.append(lijst2[len(lijst2)-1])

    return lijst

#print (faro_shuffle(['blad 1', 'blad 2', 'blad 3', 'steen 1'],['steen 2', 'steen 3', 'schaar 1', 'schaar 2', 'schaar 3']))

