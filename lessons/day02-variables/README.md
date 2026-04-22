# Day 2 — Variables aur Data Types

## Variable kya hota hai?

Variable ek **dabba (box)** hota hai jisme aap koi value rakh sakte ho, aur baad me use kar sakte ho.

Real life example:
- Ek dabbe pe likha hai "Sugar" — uske andar chini hai
- Ek dabbe pe likha hai "Rice" — uske andar chawal hai

Coding me bhi aisa hi hai:

```python
naam = "Aneee"
age = 20
city = "Delhi"
```

Yahan:
- `naam` ek variable hai jisme `"Aneee"` rakha hai
- `age` ek variable hai jisme `20` rakha hai
- `city` ek variable hai jisme `"Delhi"` rakha hai

## Variable use kaise karte hain?

```python
naam = "Aneee"
print(naam)
print("Hello", naam)
```

Output:
```
Aneee
Hello Aneee
```

## Data Types (kya-kya cheezein rakh sakte ho?)

| Type | Matlab | Example |
|------|--------|---------|
| `str` | String (text) | `"Aneee"`, `"Delhi"` |
| `int` | Integer (pura number) | `20`, `100`, `-5` |
| `float` | Decimal number | `3.14`, `99.5` |
| `bool` | True/False | `True`, `False` |

Example:

```python
naam = "Aneee"        # str (text, quotes me)
age = 20              # int (pura number)
height = 5.4          # float (decimal)
is_student = True     # bool (True ya False)

print(naam, age, height, is_student)
```

## Rules — variable ka naam rakhne ke

- Letters, numbers, aur `_` use kar sakte ho
- **Number se start nahi kar sakte:** `1name` ❌ — `name1` ✅
- Space nahi chalega: `my name` ❌ — `my_name` ✅
- Case-sensitive: `Name` aur `name` alag hain!

Good names:
```python
student_name = "Aneee"
total_marks = 95
is_passed = True
```

Bad names (kaam to karenge par confusing hain):
```python
x = "Aneee"    # kya hai ye? pata nahi
a1 = 95        # kya hai a1? pata nahi
```

**Rule:** Variable ka naam aisa rakho ki **kya rakha hai ye batata ho.**

---

## Example file: `variables.py`

Is folder me dekho, phir khud type karke run karo.

---

## Practice

`practice.md` kholo.

---

Next: → [day03-input-output](../day03-input-output/)
