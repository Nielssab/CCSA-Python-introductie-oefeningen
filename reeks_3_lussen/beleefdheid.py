getal=int(input())
begingetal=1
teller=0
som=0
oplossingen=0


while begingetal < getal:
    while som < getal:
        som+=teller
        teller+=1
        if som == getal:
            oplossingen+=1
    begingetal+=1        
    teller=begingetal
    som=0



print(oplossingen)