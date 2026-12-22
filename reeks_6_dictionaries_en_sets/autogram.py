def letterfrequenties(zin):
    letters={
        "a":0,
        "b":0,
        "c":0,
        "d":0,
        "e":0,
        "f":0,
        "g":0,
        "h":0,
        "i":0,
        "j":0,
        "k":0,
        "l":0,
        "m":0,
        "n":0,
        "o":0,
        "p":0,
        "q":0,
        "r":0,
        "s":0,
        "t":0,
        "u":0,
        "v":0,
        "w":0,
        "x":0,
        "y":0,
        "z":0,
    }

    for letter in zin.lower():
        if letter in letters:
            letters[letter]+=1

    return letters




def letterposities(zin):


    frequenties=letterfrequenties(zin)
    for key in frequenties:
        frequenties[key]=set()
        for i in range(len(zin)):
            if key==zin[i].lower():
                frequenties[key].add(i)

    return frequenties









#frequentie = letterfrequenties("fifteen e's, seven f's, four g's, six h's, eight i's, four n's, five o's, six r's, eighteen s's, eight t's, four u's, three v's, two w's, three x's")
frequentie = letterfrequenties("sixteen e's, five f's, three g's, six h's, nine i's, five n's, four o's, six r's, eighteen s's, eight t's, three u's, three v's, two w's, four x's")
#print(frequentie['g'])

posities = letterposities("fifteen e's, seven f's, four g's, s ix h's, eight i's, four n's, five o's, six r's, eighteen s's, eight t's, four u's, three v's, two w's, three x's")


print(posities['f'])


