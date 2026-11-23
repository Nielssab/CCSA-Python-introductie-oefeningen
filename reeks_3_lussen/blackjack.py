eindespel=False
som=0


while eindespel==False:
    waarde=int(input())
    som+=waarde
    if som>21:
        print(f"Verbrand ({som})")
        eindespel=True
    elif som==21:
        print ("Gewonnen!")
        eindespel=True
    elif som<21 and waarde==0:
        print(f"Voorzichtig gespeeld ({som})")
        eindespel=True
