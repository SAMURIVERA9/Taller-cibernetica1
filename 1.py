
def mcp_and(x1, x2):
    pesos = [1, 1]
    umbral = 2
    suma = x1 * pesos[0] + x2 * pesos[1]
    return 1 if suma >= umbral else 0

print("Entrada A | Entrada B | Salida (A AND B)")
for a in [0, 1]:
    for b in [0, 1]:
        salida = mcp_and(a, b)
        print(f"    {a}     |     {b}     |        {salida}")
