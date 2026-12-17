def fib (n):
    start=0
    eind=1

    def bereken(start, eind, n):
        if n==0:
            return start
        getal=start+eind
        return bereken(eind, getal,n-1)

    return bereken(start,eind,n)


print (fib(6))