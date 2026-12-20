def iszigzag(getallen):
    zigzag=True

    for i in range(1,len(getallen)-1):
        if getallen[i]>getallen[i-1] and getallen[i]>getallen[i+1] or getallen[i]<getallen[i-1] and getallen[i]<getallen[i+1]:
            zigzag=True
        else:
            return False
    return zigzag


def zigzag_traag(getallen):
    getallen.sort()
    for i in range(0,len(getallen)-1,2):
        getallen[i], getallen[i + 1] = getallen[i + 1], getallen[i]

    print([getallen])


def zigzag_snel(getallen):
    for i in range(0,len(getallen),2):
        if i > 0 and getallen[i]<getallen[i-1]:
           getallen[i], getallen[i - 1] = getallen[i - 1], getallen[i]
        if i + 1 < len(getallen) and getallen[i]<getallen[i+1]:
            getallen[i], getallen[i + 1] = getallen[i + 1], getallen[i]

    print([getallen])

        



reeks = [10, 90, 49, 2, 1, 5, 23]

print(iszigzag([20, 5, 10, 2, 80, 6, 100, 3]))

zigzag_traag(reeks)

reeks = [10, 90, 49, 2, 1, 5, 23]
zigzag_snel(reeks)