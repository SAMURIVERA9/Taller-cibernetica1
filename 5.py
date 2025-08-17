def puerta_not(a):
    
    w = -1
  
    umbral = 0

    
    suma = a * w

   
    if suma >= umbral:
        return 1
    else:
        return 0


entradas = [0, 1]

print("A | Salida (NOT A)")
for a in entradas:
    salida = puerta_not(a)
    print(f"{a} | {salida}")
