

som1=0
som2=0
kleinste=1

for i in range(1,101):
    som1+=1/i**2


while abs(som2 - 1.644934)>1/100:
    som2+=1/kleinste**2
    kleinste+=1

    

print (som1)
print (kleinste-1)
    
