def bovensteboven(getal):
    woord=str(getal)
    ondersteboven=""
    
    for cijfer in woord:
        if cijfer=="2" or cijfer =="4" or cijfer == "5" or cijfer =="7":
            return False
        elif cijfer=="6":
            ondersteboven="9"+ondersteboven
        elif cijfer=="9":
            ondersteboven="6"+ondersteboven
        else:
            ondersteboven=cijfer+ondersteboven
    
    if ondersteboven==woord:
        return True
    else: return False

def volgende(getal):
    getal=int(getal)
    getal+=1
    while bovensteboven(getal)==False:
        getal=int(getal)
        getal+=1
    return getal

    

omtedraaien=input()
boolean = bovensteboven(omtedraaien)
eerstvolgende=volgende(omtedraaien)
print("true" if boolean else "false")
print(eerstvolgende)

            
