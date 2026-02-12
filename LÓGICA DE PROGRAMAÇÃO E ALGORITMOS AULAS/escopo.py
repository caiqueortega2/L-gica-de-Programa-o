def soma3(x = 0, y = 0, z = 0):
    res = x + y + z 
    return res

retornando = soma3(1,2,3)
print(retornando)

print(soma3(2,2))

retornando1 = soma3(1,2,3)
retornando2 = soma3(1,2)
retornando3 = soma3()
print(f"Somátorios: {retornando1}, {retornando2}, {retornando3}")