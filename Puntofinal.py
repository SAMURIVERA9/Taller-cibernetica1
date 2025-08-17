
def mcp(weights, threshold, inputs):
    return 1 if sum(w*x for w, x in zip(weights, inputs)) >= threshold else 0

def AND(a, b):  return mcp([1, 1], 2, [a, b])
def OR(a, b):   return mcp([1, 1], 1, [a, b])
def NAND(a, b): return mcp([-1, -1], -1, [a, b])


def XOR(a, b):   return AND(OR(a, b), NAND(a, b))      # (A OR B) AND (A NAND B)
def XNOR(a, b):  return NAND(XOR(a, b), XOR(a, b))     # NOT(XOR)


print("A B | AND OR NAND XOR XNOR")
for A in [0, 1]:
    for B in [0, 1]:
        print(A, B, " | ", AND(A,B), OR(A,B), NAND(A,B), XOR(A,B), XNOR(A,B))