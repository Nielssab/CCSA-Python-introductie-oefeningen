piraten = int(input())
kokosnoten = int(input())

a=kokosnoten
b=0
c=0
n=1

while n <= piraten:
    b=a//piraten
    c=a-b*piraten
    print(f"{a} noten = {b} voor piraat #{n} en {"geen noten" if c==0 else("1 noot" if c==1 else (f"{c} noten"))} voor de aap")
    a-=b+c
    n+=1

b=a//piraten
c=a-b*piraten
print(f"elke piraat krijgt {a//piraten} kokosnoten en {"geen noten" if c==0 else("1 noot" if c==1 else (f"{c} noten"))} voor de aap")
    