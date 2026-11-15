aantalAppels = int(input())
restappels = aantalAppels%20
kisten = aantalAppels//20
palletten = kisten//35
overgeblevenkisten = kisten%35

print(palletten)
print(overgeblevenkisten)
print(restappels)