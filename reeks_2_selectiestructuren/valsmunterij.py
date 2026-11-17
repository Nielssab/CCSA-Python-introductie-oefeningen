stand1 = input()
stand2 = input()
groep = 0
munt = 0

if stand1 == "links":
    groep=2
elif stand1 == "evenwicht":
    groep=3
elif stand1 == "rechts":
    groep=1

if stand2 == "links" and groep == 1:
    munt = 2
elif stand2 == "evenwicht" and groep == 1:
    munt = 3
elif stand2 == "rechts" and groep == 1:
    munt = 1

if stand2 == "links" and groep == 2:
    munt = 5
elif stand2 == "evenwicht" and groep == 2:
    munt = 6
elif stand2 == "rechts" and groep == 2:
    munt = 4

if stand2 == "links" and groep == 3:
    munt = 8
elif stand2 == "evenwicht" and groep == 3:
    munt = 9
elif stand2 == "rechts" and groep == 3:
    munt = 7

print(f"muntstuk #{munt} is vervalst")