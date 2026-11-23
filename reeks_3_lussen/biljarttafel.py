hoogte = int(input())
breedte = int(input())


x=0
y=0
richting="rechtsboven"
inpocket=False

while inpocket==False:
    if richting=="rechtsboven":
        x+=1
        y+=1

    elif richting=="rechtsonder":
            x+=1
            y-=1

    elif richting=="linksboven":
            x-=1
            y+=1
    
    elif richting=="linksonder":
            x-=1
            y-=1

    if y==0 and x==0:
            print(f"linkeronderpocket({x}, {y})")
            inpocket=True
            break
    if y==hoogte and x==0:
            print(f"linkerbovenpocket({x}, {y})")
            inpocket=True
            break
    if y==0 and x==breedte:
            print(f"rechteronderpocket({x}, {y})")
            inpocket=True
            break
    if y==hoogte and x==breedte:
              print(f"rechterbovenpocket({x}, {y})")
              inpocket=True
              break

    if x==breedte or x==0:
          if richting=="rechtsboven":
                richting="linksboven"
                print(f"rechterband({x}, {y})")
          
          elif richting=="rechtsonder":
                richting="linksonder"
                print(f"rechterband({x}, {y})")
          
          elif richting=="linksboven":
                richting="rechtsboven"
                print(f"linkerband({x}, {y})")
              
          elif richting=="linksonder":
                richting="rechtsonder"
                print(f"linkerband({x}, {y})")



    if y==hoogte or y==0:
              if richting=="rechtsboven":
                    richting="rechtsonder"
                    print(f"bovenband({x}, {y})")
              
              elif richting=="rechtsonder":
                    richting="rechtsboven"
                    print(f"onderband({x}, {y})")
              
              elif richting=="linksboven":
                    richting="linksonder"
                    print(f"bovenband({x}, {y})")
                  
              elif richting=="linksonder":
                    richting="linksboven"
                    print(f"onderband({x}, {y})")

    
    
        
          