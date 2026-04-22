number = int(input("Koi number batao: "))

if number > 0:
    print(f"{number} positive hai")
elif number < 0:
    print(f"{number} negative hai")
else:
    print("Number zero hai")

if number % 2 == 0:
    print(f"{number} even hai")
else:
    print(f"{number} odd hai")
