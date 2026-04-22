# Day 7 — Functions (Apna code reusable banao)

Agar ek hi kaam baar-baar karna ho — **function** bana lo. Ek baar likho, 100 baar use karo.

## Function kya hai?

Function = ek **machine** jisme input daalo, output milta hai.

Example: Chai banane ki machine. Paani + chai patti + chini + doodh daala → chai nikli. Har baar same process.

## Basic syntax

```python
def greet():
    print("Hello!")
    print("Kaise ho?")

greet()        # function call kiya — yahan code chalega
greet()        # phir call — phir chalega
```

Output:
```
Hello!
Kaise ho?
Hello!
Kaise ho?
```

- `def` — function define karne ka keyword
- `greet` — function ka naam
- `()` — brackets (parameters yahan aate hain)
- `:` — colon zaroori
- Indent — function ka body

## Parameters — input lena

```python
def greet(naam):
    print(f"Hello, {naam}!")

greet("Aneee")     # Hello, Aneee!
greet("Raj")       # Hello, Raj!
greet("Priya")     # Hello, Priya!
```

`naam` ek **parameter** hai. Jab call karte ho to value pass karte ho.

## Multiple parameters

```python
def add(a, b):
    result = a + b
    print(f"{a} + {b} = {result}")

add(5, 3)     # 5 + 3 = 8
add(10, 20)   # 10 + 20 = 30
```

## `return` — output dena

`print` sirf screen pe dikhata hai. `return` **value wapas** deta hai jo use kar sako.

```python
def add(a, b):
    return a + b

result = add(5, 3)       # result me 8 aa gaya
print(result)            # 8
print(add(10, 20) + 1)   # 31
```

### Difference samjho:

```python
def add_print(a, b):
    print(a + b)            # sirf dikhata hai

def add_return(a, b):
    return a + b            # value wapas deta hai

x = add_print(5, 3)         # 8 print hua, par x = None
y = add_return(5, 3)        # kuch print nahi, par y = 8
```

**Rule:** Agar value use karni hai aage → `return`. Sirf dikhani hai → `print`.

## Real example — Calculator

```python
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: divide by zero"
    return a / b

print(add(10, 5))        # 15
print(subtract(10, 5))   # 5
print(multiply(10, 5))   # 50
print(divide(10, 5))     # 2.0
print(divide(10, 0))     # Error: divide by zero
```

## Default parameter

```python
def greet(naam, greeting="Hello"):
    print(f"{greeting}, {naam}!")

greet("Aneee")               # Hello, Aneee!
greet("Raj", "Namaste")      # Namaste, Raj!
```

---

## Example file: `calculator.py`

Pura calculator banaya hai functions ke saath. Dekho aur run karo.

---

## Practice

`practice.md` kholo.

---

**Mubarak ho! Aapne 7 din complete kar liye — Python basics tayar hain.** 🎉

Ab aap:
- Variables, data types samjhte ho
- Input/output kar sakte ho
- Conditions (if-else) handle kar sakte ho
- Loops chalana aata hai
- Lists manage karna aata hai
- Functions banana aata hai

Next steps:
- In sab ka practice karo (har practice file ka har task solve karo)
- Agar kuch bhi samjh nahi aaya to mujhe bolo — main explain kar dunga
- Bolne pe **Day 8 se aage** ke lessons bhi add kar dunga (strings in depth, dictionaries, files, OOP, projects)
