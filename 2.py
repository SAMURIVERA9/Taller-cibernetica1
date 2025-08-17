
def mcp_or(x1, x2):
    pesos = [1, 1]
    umbral = 1
    suma = x1 * pesos[0] + x2 * pesos[1]
    return 1 if suma >= umbral else 0


print("Entrada A | Entrada B | Salida (A OR B)")
for a in [0, 1]:
    for b in [0, 1]:
        salida = mcp_or(a, b)
        print(f"    {a}     |     {b}     |       {salida}")
