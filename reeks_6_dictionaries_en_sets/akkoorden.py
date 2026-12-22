def ontleding(akkoord):
    grondnoot=""
    type=""
    if len(akkoord)==1:
        grondnoot=akkoord[0]

    elif akkoord[1]=="#":
        grondnoot=akkoord[:2]
        type=akkoord[2:]
    else:
        grondnoot=akkoord[0]
        type=akkoord[1:]

    return grondnoot,type


def noten(noot, intervallen):

    toonintervallen=[]
    waarden= {
        "A":1,
        "A#":2,
        "B":3,
        "C":4,
        "C#":5,
        "D":6,
        "D#":7,
        "E":8,
        "F":9,
        "F#":10,
        "G":11,
        "G#":12,
    }
    grondnoot=waarden[noot]

    for interval in intervallen:
        
        for key, value in  waarden.items():
            if value==((grondnoot+interval-1)%12)+1:
                toonintervallen.append(key)

    return toonintervallen

def akkoord(verkort,types,symbolen):
    grondnoot,typekort=ontleding(verkort)
    type=symbolen[typekort]
    intervallen=types[type]

    return tuple(noten(grondnoot, intervallen))
    

    



akkoordtypes = {'majeur':[0, 4, 7], 'mineur':[0, 3, 7], 'dominant septiem':[0, 4, 7, 10], 'mineur septiem':[0, 3, 7, 10], 'majeur septiem':[0, 4, 7, 11]}
akkoordsymbolen = {'':'majeur', 'm':'mineur', '7':'dominant septiem', 'm7':'mineur septiem', 'M7':'majeur septiem'}


#print(ontleding('D#M7'))
#print(noten('D#', [0, 4, 7, 11]))
#print(akkoord('D#M7', akkoordtypes, akkoordsymbolen))
    