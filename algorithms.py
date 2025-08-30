def fatorial(n):
    fat = 1
    for i in range(2, (n+1)):
        fat = fat * i
    return fat

resultado = fatorial(n=5)
print(resultado)
