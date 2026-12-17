def varkenswoord (woord):
    varkenslatijn=""
    index=0
    if woord[index].lower() == "a" or woord[index].lower == "e" or woord[index].lower == "i" or woord[index].lower =="o" or woord[index].lower =="u":
        varkenslatijn=woord+"way"
    else:
        for letter in woord:
            if letter.lower() =="q":
                   if woord[index+1]=="u":
                       index+=2
            elif letter.lower() not in ["a", "e", "i", "o", "u"]:
                  index+=1
            elif letter.lower() in ["a", "e", "i", "o", "u"]:
                 break
            
        varkenslatijn=woord[index:]+woord[:index]+"ay"
        if woord[0].isupper():
             varkenslatijn=varkenslatijn[:1].upper() + varkenslatijn[1:]
        elif woord[index].islower():
             varkenslatijn=varkenslatijn[:1].lower() + varkenslatijn[1:]
             
    return varkenslatijn
    

def varkenslatijn (zin):
    woorden=zin.split()
    varkenslatijn_zin=""
    for woord in woorden:
        varkenslatijn_zin+=varkenswoord(woord)+" "
    return varkenslatijn_zin

print(varkenswoord("BaNaNa"))
print(varkenslatijn("And now for something completely different!"))





        

