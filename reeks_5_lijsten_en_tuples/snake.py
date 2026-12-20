def beweeg(coordinaten,pijltje):
    x,y=coordinaten
    match pijltje:
        case "<":
            x-=1
        case ">":
            x+=1
        case "v":
            y-=1
        case "^":
            y+=1
    return x,y



#print(beweeg((7, 3), '^'))

def teruggekeerd(pijltjes):
    pijl1,pijl2=pijltjes
    zijntegenovergesteld=False

    match pijl1:
        case "<":
            if pijl2==">":
                zijntegenovergesteld=True
        case ">":
            if pijl2=="<":
                zijntegenovergesteld=True
        case "^":
            if pijl2=="v":
                zijntegenovergesteld=True
        case "v":
            if pijl2=="^":
                zijntegenovergesteld=True
    return zijntegenovergesteld

#print(teruggekeerd(['>', 'v']))



def laatste_levende_positie(pijltjes):

    aantalgeldigezetten=0
    coordinaten=(0,0)
    levend=True

    for i in range(len(pijltjes)):
        if i == 0:
            coordinaten = beweeg(coordinaten, pijltjes[i])
            aantalgeldigezetten += 1
        else:
            if teruggekeerd([pijltjes[i - 1], pijltjes[i]]):
                levend = False
            else:
                aantalgeldigezetten += 1
                if levend:
                    coordinaten = beweeg(coordinaten, pijltjes[i])

        
    x,y=coordinaten
    return aantalgeldigezetten, x,y

print(laatste_levende_positie(['v', '>', 'v', '<', '^', '^']))


