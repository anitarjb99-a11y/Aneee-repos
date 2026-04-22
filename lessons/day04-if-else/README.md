# Day 4 — If-Else (Decisions lena)

Program ko **smart** banate hain — conditions ke hisaab se alag kaam.

Real life example:
- Agar baarish ho rahi hai → chhata le jao
- Warna → chhata ghar chhod do

Code me:
```python
if baarish_ho_rahi:
    print("Chhata le jao")
else:
    print("Chhata ghar chhod do")
```

## Basic Syntax

```python
if condition:
    # ye tab chalega jab condition True ho
else:
    # ye tab chalega jab condition False ho
```

**Bohot zaroori:** `if` ke baad `:` lagao, aur agli line me **4 spaces** (ya Tab) ki indent karo. Python me indent mandatory hai!

## Example

```python
age = int(input("Apni age batao: "))

if age >= 18:
    print("Aap vote kar sakte ho!")
else:
    print("Abhi aap vote nahi kar sakte.")
```

## Comparison operators

| Operator | Matlab | Example |
|----------|--------|---------|
| `==` | equal hai | `age == 18` |
| `!=` | equal nahi hai | `naam != "Raj"` |
| `>` | bada hai | `marks > 35` |
| `<` | chhota hai | `price < 100` |
| `>=` | bada ya equal | `age >= 18` |
| `<=` | chhota ya equal | `temp <= 0` |

> **Dhyan:** `=` (ek) assignment ke liye, `==` (do) comparison ke liye. Galti mat karna.

## elif (else if)

Multiple conditions check karne ke liye:

```python
marks = int(input("Marks batao: "))

if marks >= 90:
    print("Grade: A+")
elif marks >= 75:
    print("Grade: A")
elif marks >= 60:
    print("Grade: B")
elif marks >= 40:
    print("Grade: C")
else:
    print("Fail")
```

Upar se neeche check hoti hain — jo pehle True mile, wahi chalegi, baaki skip.

## and / or / not

Ek se zyada conditions jodne ke liye:

```python
age = 20
has_id = True

if age >= 18 and has_id:
    print("Entry allowed")
else:
    print("Entry denied")
```

- `and` — dono True honge tabhi True
- `or` — koi ek True ho to True
- `not` — ulta karta hai (True → False, False → True)

---

## Example file: `checker.py`

Dekho aur run karo.

---

## Practice

`practice.md` kholo.

---

Next: → [day05-loops](../day05-loops/)
