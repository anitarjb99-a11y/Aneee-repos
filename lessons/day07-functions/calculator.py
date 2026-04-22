def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: 0 se divide nahi kar sakte"
    return a / b


print("=== Simple Calculator ===")
print("1. Jod (+)")
print("2. Ghatao (-)")
print("3. Guna (*)")
print("4. Bhaag (/)")

choice = input("\nApna option choose karo (1-4): ")

a = float(input("Pehla number: "))
b = float(input("Dusra number: "))

if choice == "1":
    print(f"Answer: {add(a, b)}")
elif choice == "2":
    print(f"Answer: {subtract(a, b)}")
elif choice == "3":
    print(f"Answer: {multiply(a, b)}")
elif choice == "4":
    print(f"Answer: {divide(a, b)}")
else:
    print("Galat option!")
