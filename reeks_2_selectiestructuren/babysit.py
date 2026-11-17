startuur = int(input())
startminuut = int(input())
einduur = int(input())
eindminuut = int(input())

start = startuur * 60 + startminuut
eind = einduur * 60 + eindminuut
switch = 21*60 + 30
bedrag=0

while start<eind:
    if start < switch:
        bedrag += 2
    elif start >= switch:
        bedrag += 4
    start += 1

if bedrag==0:
    print("ongeldige invoer")
else:
    print(bedrag/60)


















