

def maximale_blootstelling(decibel):
    if decibel>=80:
        resultaat=28800/(2**((decibel-80)//3))
    else: resultaat=-1
    print(resultaat)


maximale_blootstelling(int(input()))