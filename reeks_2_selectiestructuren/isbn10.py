som = 0

for i in range (1,11):
    cijfer=int(input())
    som+=i*cijfer

if som % 11 ==0:
    print("geldig")
else:
    print("FOUT")
    