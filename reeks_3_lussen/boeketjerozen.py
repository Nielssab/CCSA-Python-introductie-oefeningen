rodeEnWitte = int(input())
witteEnBlauwe = int(input())
groterofkleiner = input()

b=0
w=0
r=0

for b in range (rodeEnWitte+witteEnBlauwe):
    w=witteEnBlauwe-b
    r=rodeEnWitte - witteEnBlauwe + b
    geldig = (r + b > witteEnBlauwe) if groterofkleiner == ">" else (r + b < witteEnBlauwe)
    if b>=2 and w>=2 and r>=2 and geldig==True:
        break



print(b)
print(w)
print(r)




