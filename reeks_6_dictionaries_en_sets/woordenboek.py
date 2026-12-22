def vertaling_toevoegen(woord,vertaling, dictionary):

    dictionary[woord]=vertaling

def vertaling(woord,dictionary):
    
    return dictionary.get(woord,"???")


woordenboek = {}
vertaling_toevoegen('plerzs', 'vrouw', woordenboek)
vertaling_toevoegen('nirtu', 'bloem', woordenboek)
vertaling_toevoegen('klinzoj', 'dorst', woordenboek)
vertaling_toevoegen('tilza', 'hond', woordenboek)
vertaling_toevoegen('zraidi', 'tijd', woordenboek)
woordenboek
{'klinzoj': 'dorst', 'zraidi': 'tijd', 'tilza': 'hond', 'plerzs': 'vrouw', 'nirtu': 'bloem'}

print(vertaling('tilza', woordenboek))
print(vertaling('guoles', woordenboek))