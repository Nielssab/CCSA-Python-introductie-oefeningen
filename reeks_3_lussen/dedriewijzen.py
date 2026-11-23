getal = float(input())

t = int(getal*100)

a=0
b=0
c=0

isgevonden=False

for a in range (t):
    for b in range (a,t):
        c=t-a-b
        if a+b+c == t and a*b*c==t*10000 and b<=c:
            isgevonden=True
            break
    if isgevonden:
        break



print(f"€{a/100:.2f} + €{b/100:.2f} + €{c/100:.2f} = €{a/100:.2f} x €{b/100:.2f} x €{c/100:.2f} = €{t/100:.2f}")