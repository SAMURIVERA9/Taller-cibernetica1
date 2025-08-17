def puerta_nand(a, b):
   
    w1, w2 = -1, -1
  
    umbral = -1.5


    suma = a * w1 + b * w2

 
    if suma >= umbral:
        return 1
    else:
        return 0

# Probar todas las combinaciones posibles
entradas = [(0, 0), (0, 1), (1, 0), (1, 1)]

print("A B | Salida (A NAND B)")
for a, b in entradas:
    salida = puerta_nand(a, b)
    print(f"{a} {b} | {salida}")
