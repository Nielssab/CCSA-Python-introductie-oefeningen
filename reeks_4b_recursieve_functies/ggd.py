def grootsgemeenschappelijkedeler (getal1, getal2):
    grootste=0
    kleinste=0
    if getal1>getal2:
        grootste=getal1
        kleinste=getal2
    else:
        grootste=getal2
        kleinste=getal1

    def bepaaldeler(grootste,kleinste):
        if grootste%kleinste==0:
            
            return kleinste
        return bepaaldeler(kleinste,grootste%kleinste)
    
    return bepaaldeler(grootste, kleinste)

print(grootsgemeenschappelijkedeler(48,18))



        
