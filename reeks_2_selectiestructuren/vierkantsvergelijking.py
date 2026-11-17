a = float(input())
b = float(input())
c = float(input())

delta = b**2 - 4*a*c

if delta < 0:
    print("geen wortels")
elif delta == 0:
    print("een wortel")
    print((b*-1)/2*a)
elif delta > 0:
    print("twee wortels")
    print(((b*-1)+delta**0.5)/2*a)
    print(((b*-1)-delta**0.5)/2*a)