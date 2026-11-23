getal1=int(input())
getal2=int(input())

somdelers1=0
somdelers2=0

for i in range (1,getal1-1):
    if(getal1%i==0):
        somdelers1+=i

for i in range (1,getal2-1):
    if(getal2%i==0):
        somdelers2 +=i

if somdelers1==getal2 and somdelers2 == getal1:
    print(f"{getal1} en {getal2} zijn bevriende getallen")
else:
    print(f"{getal1} en {getal2} zijn geen bevriende getallen")

print(f"{somdelers1}  {somdelers2}")