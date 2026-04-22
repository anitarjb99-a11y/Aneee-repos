number = int(input("Kis number ka table chahiye? "))

print(f"\n{number} ka pahada:")
for i in range(1, 11):
    result = number * i
    print(f"{number} x {i} = {result}")
