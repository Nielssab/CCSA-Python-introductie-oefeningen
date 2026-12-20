def eerste(oplossing):

    for rij in oplossing:
        for getal in rij:
            if getal==1:
                r=oplossing.index(rij)
                k=rij.index(getal)

    return r,k


def opvolger(oplossing, rij,kolom):


    v=oplossing[rij][kolom]

    for row in oplossing:
        for getal in row:
            if getal==v+1 and (oplossing.index(row)==rij or oplossing.index(row)==rij+1 or oplossing.index(row)==rij-1)and(row.index(getal)==kolom or row.index(getal)==kolom+1 or row.index(getal)==kolom-1):
                r=oplossing.index(row)
                k=row.index(getal)
                return r,k

    return None,None


def laatste(oplossing):

    startrij,startkolom=eerste(oplossing)

    
    while True:
        rij,kolom=opvolger(oplossing,startrij,startkolom)
        if rij==None and kolom==None:
            return startrij,startkolom

        startrij, startkolom=rij,kolom



def hidato(oplossing):
    r,k=laatste(oplossing)
    if oplossing[r][k] ==len(oplossing)*len(oplossing[0]):
        return True
    return False


print(eerste(((18, 19, 20, 4, 5), (17, 1, 3, 6, 8), (16, 13, 2, 9, 7), (14, 15, 12, 11, 10))))
print(opvolger([[5, 4, 11, 2], [6, 10, 3, 12], [7, 8, 9, 1]], 2, 3))
print(laatste(((18, 19, 20, 4, 5), (17, 1, 3, 6, 8), (16, 13, 2, 9, 7), (14, 15, 12, 11, 10))))
print(hidato(((18, 19, 20, 4, 5), (17, 1, 3, 6, 8), (16, 13, 2, 9, 7), (14, 15, 12, 11, 10))))



            
                    
