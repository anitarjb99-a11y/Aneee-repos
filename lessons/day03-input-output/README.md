# Day 3 — Input/Output (User se baat karna)

Ab tak humne khud variables me value daali. Aaj seekhenge — **user se pucho!**

## `input()` function

`input()` user se ek line text maangta hai.

```python
naam = input("Apna naam batao: ")
print("Hello,", naam)
```

Jab ye chalaoge:
```
Apna naam batao: Aneee
Hello, Aneee
```

User ne `Aneee` type kiya, aur wo `naam` variable me save ho gaya.

## Important baat — `input()` hamesha string deta hai!

```python
age = input("Age kya hai? ")
print(age + 1)   # ❌ ERROR!
```

Ye error dega, kyunki `age` ek **string** hai (`"20"`), number nahi (`20`).

### Solution: `int()` ya `float()` se convert karo

```python
age = input("Age kya hai? ")
age = int(age)          # string ko integer banaya
print("Next year age hogi:", age + 1)
```

Ya ek line me:

```python
age = int(input("Age kya hai? "))
print("Next year age hogi:", age + 1)
```

## Conversion functions

| Function | Kya karta hai |
|----------|---------------|
| `int(x)` | `x` ko integer banata hai |
| `float(x)` | `x` ko decimal number banata hai |
| `str(x)` | `x` ko string banata hai |

## f-strings (fancy printing)

Agar string ke andar variable daalna ho, ye sabse easy tarika hai:

```python
naam = "Aneee"
age = 20

print(f"Mera naam {naam} hai, aur age {age} saal hai.")
```

Output:
```
Mera naam Aneee hai, aur age 20 saal hai.
```

`f` lagao `"` se pehle, aur variable ko `{}` me daalo. Bas!

---

## Example file: `greet.py`

Folder me dekho, run karo, khud likho.

---

## Practice

`practice.md` kholo.

---

Next: → [day04-if-else](../day04-if-else/)
