def omgekeerd(dictionary):
    omgedraaid={}
    for key,value in dictionary.items():
        omgedraaid[value]=key

    return omgedraaid



def code39(zin, sleutel):
    zin=zin.upper()
    gecodeerd=[]

    for char in zin:
        gecodeerd.append(sleutel[char])

    return "s".join(gecodeerd)

def decode39(ASCII,omgekeerde):
    sleutel=omgekeerd(omgekeerde)
    zin=""
    for i in range(10,len(ASCII),10):
        zin+=sleutel[ASCII[i-10:i-1]]

    return zin


sleutel = {
'U': 'SbSbSbSsS', 'Z': 'SsBsSbBsS', 'P': 'BbSsSsBsS', 'R': 'SsSbBsBsS',
'H': 'SsBbBsSsS', 'W': 'SbBsSsBsS', 'D': 'SbBsSsSsB', 'K': 'BsSsSsBbS',
'-': 'SsSbBsSsB', 'M': 'SbSsSbSbS', 'O': 'SsSbSsBsB', '7': 'SsSbSbSbS',
'+': 'BsSsBbSsS', '1': 'SsSsBbBsS', ' ': 'SsBsBbSsS', '.': 'SsBbSsBsS',
'/': 'SsSsBsBbS', 'V': 'SbSsBsBsS', 'X': 'SbSbSsSbS', 'C': 'SbSsBsSsB',
'Y': 'BsSsSbBsS', 'G': 'BsBsSsSbS', '4': 'SsBbSsSsB', 'Q': 'SsBsSbSsB',
'J': 'SsSsSsBbB', 'F': 'BsSsSbSsB', 'A': 'SsBsSsSbB', '6': 'BsSsSsSbB',
'2': 'BsBsSbSsS', '$': 'SsSsSbBsB', '0': 'BsSbBsSsS', 'N': 'SsBsBsSbS',
'I': 'BsSbSsSsB', '9': 'BbSsBsSsS', 'L': 'BsSbSsBsS', ',': 'SsSsBsSbB',
'5': 'BsSsBsSbS', 'B': 'BbBsSsSsS', '%': 'SsBsSsBbS', 'S': 'BsBbSsSsS',
'3': 'SbBsBsSsS', 'T': 'BbSsSsSsB', '*': 'SsSsBbSsB', 'E': 'SbSsSsBsB',
}

#print(omgekeerd(sleutel))


gecodeerd = code39('Sulfur, so good.', sleutel)
#print(gecodeerd)

print(decode39(gecodeerd, sleutel))





        

