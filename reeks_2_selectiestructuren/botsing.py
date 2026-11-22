x1 = int(input())
y1 = int(input())
x2 = int(input())
y2 = int(input())
x3 = int(input())
y3 = int(input())
x4 = int(input())
y4 = int(input())

overlappen = True


if x3 >= x1 and x3 >= x2:
    if x4 >= x1 and x4 >= x2:
        overlappen=False

if x3 <= x1 and x3 <= x2:
    if x4 <= x1 and x4 <= x2:
        overlappen=False
    
    
if y3 >= y1 and y3 >= y2:
    if y4 >= y1 and y4 >= y2:
        overlappen=False

if y3 <= y1 and y3 <= y2:
    if y4 <= y1 and y4 <= y2:
        overlappen=False


if overlappen == True:
    print("botsing")
else:
    print("geen botsing")



