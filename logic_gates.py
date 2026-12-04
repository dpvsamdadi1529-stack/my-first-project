
# ==================================================
# DIGITAL LOGIC GATES SIMULATOR
# Project: Digital Electronics using Python
# ==================================================

# AND Gate
def and_gate(a, b):
    return a & b


# OR Gate
def or_gate(a, b):
    return a | b


# NOT Gate
def not_gate(a):
    return 1 - a


# NAND Gate
def nand_gate(a, b):
    return 1 - (a & b)


# NOR Gate
def nor_gate(a, b):
    return 1 - (a | b)


# XOR Gate
def xor_gate(a, b):
    return a ^ b


# AND Gate Truth Table
print("\nAND GATE TRUTH TABLE")
print("A   B   OUTPUT")
for a in range(2):
    for b in range(2):
        print(a, b, and_gate(a, b))


# OR Gate Truth Table
print("\nOR GATE TRUTH TABLE")
print("A   B   OUTPUT")
for a in range(2):
    for b in range(2):
        print(a, b, or_gate(a, b))


# NOT Gate Truth Table
print("\nNOT GATE TRUTH TABLE")
print("A   OUTPUT")
for a in range(2):
    print(a, not_gate(a))


# NAND Gate Truth Table
print("\nNAND GATE TRUTH TABLE")
print("A   B   OUTPUT")
for a in range(2):
    for b in range(2):
        print(a, b, nand_gate(a, b))


# NOR Gate Truth Table
print("\nNOR GATE TRUTH TABLE")
print("A   B   OUTPUT")
for a in range(2):
    for b in range(2):
        print(a, b, nor_gate(a, b))


# XOR Gate Truth Table
print("\nXOR GATE TRUTH TABLE")
print("A   B   OUTPUT")
for a in range(2):
    for b in range(2):
        print(a, b, xor_gate(a, b))


print("\n================================")
print("ALL SIX LOGIC GATES COMPLETED!")
print("================================")
