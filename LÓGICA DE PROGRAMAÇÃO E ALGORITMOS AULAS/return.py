def soma3(x = 0,y = 0,z = 0):
    res = x + y + z
    return res

#programa principal
retornando = soma3(1,2,3)
print(retornando)
#forma alternativa simplificada
print(soma3(2,7))

retornando1 = soma3(1,2,3)
retornando2 = soma3(4,5,6)
retornando3 = soma3(7,8,9)
print(f"Somatórios: {retornando1}, {retornando2}, {retornando3}")