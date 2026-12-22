def overzicht(codes):
    engels=set()
    frans=set()
    duits=set()
    japan=set()
    rus=set()
    china=set()
    overig=set()
    fout=set()
    for code in codes:
        o=sum(int(code[i]) for i in range(0,12,2))
        e=sum(int(code[i]) for i in range(1,12,2))
        if (int(code[:3]) != 978 and int(code[:3]) != 979) or (10-(o+3*e)%10)%10 !=int(code[12]) :
            fout.add(code)
        else:
            match (int(code[3])):
                case 0|1:
                    engels.add(code)
                case 2:
                    frans.add(code)
                case 3:
                    duits.add(code)
                case 4:
                    japan.add(code)
                case 5:
                    rus.add(code)
                case 7:
                    china.add(code)
                case 6|8|9:
                    overig.add(code)

    overzicht=(f"overzicht(codes)\nEngelstalige landen: {len(engels)}\nFranstalige landen: {len(frans)}\nDuitstalige landen: {len(duits)}\nJapan: {len(japan)}\nRussischtalige landen: {len(rus)}\nChina: {len(china)}\nOverige landen: {len(overig)}\nFouten: {len(fout)}")

    return overzicht



codes = [
    '9789743159664', '9785301556616', '9797668174969', '9781787559554',
    '9780817481461', '9785130738708', '9798810365062', '9795345206033',
    '9792361848797', '9785197570819', '9786922535370', '9791978044523',
    '9796357284378', '9792982208529', '9793509549576', '9787954527409',
    '9797566046955', '9785239955499', '9787769276051', '9789910855708',
    '9783807934891', '9788337967876', '9786509441823', '9795400240705',
    '9787509152157', '9791478081103', '9780488170969', '9795755809220',
    '9793546666847', '9792322242176', '9782582638543', '9795919445653',
    '9796783939729', '9782384928398', '9787590220100', '9797422143460',
    '9798853923096', '9784177414990', '9799562126426', '9794732912038',
    '9787184435972', '9794455619207', '9794270312172', '9783811648340',
    '9799376073039', '9798552650309', '9798485624965', '9780734764010',
    '9783635963865', '9783246924279', '9797449285853', '9781631746260',
    '9791853742292', '9781796458336', '9791260591924', '9789367398012',
]

print(overzicht(codes))