def add(P,Q):
    return P+Q

def sub(P,Q):
    return P-Q

def prod(P,Q):
    return P*Q

def div(P,Q):
    return P/Q

print("Please select an operation")
print("a. Add")
print("b. Subtract")
print("c. Multiply")
print("d.Divide")

choice = input("Please enter choice either a/b/c/d.")
P=int(input("Please enter the 1st value"))
Q=int(input("Please enter the 2nd value"))

if choice == 'a':
    print(P, "+", Q, "=", add(P,Q))
elif choice=='b':
    print(P, "-", Q, "=", sub(P,Q))
elif choice=='c':
    print(P, "*", Q, "=", prod(P,Q))
elif choice=='d':
    print(P, "/", Q, "=", div(P,Q))
else:
    print("This is an invalid input")