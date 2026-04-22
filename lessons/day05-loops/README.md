# Day 5 — Loops (Repeat karna)

Ek hi kaam baar-baar karna ho — loop use karo.

Example: 1 se 10 tak number print karna. Kya 10 baar `print()` likhoge? **Nahi!** Loop use karoge.

## `for` loop — `range()` ke saath

```python
for i in range(5):
    print(i)
```

Output:
```
0
1
2
3
4
```

`range(5)` matlab `0, 1, 2, 3, 4` (5 nahi aata — last number exclude hota hai).

### `range()` ke alag roop

```python
range(5)          # 0, 1, 2, 3, 4
range(1, 6)       # 1, 2, 3, 4, 5
range(1, 11, 2)   # 1, 3, 5, 7, 9  (step 2)
range(10, 0, -1)  # 10, 9, 8, ..., 1 (ulta)
```

### Example: 1 se 10 tak

```python
for i in range(1, 11):
    print(i)
```

### Example: Sum of 1 to 10

```python
total = 0
for i in range(1, 11):
    total = total + i

print("Sum hai:", total)   # 55
```

## `while` loop — "jab tak condition True ho"

```python
count = 1
while count <= 5:
    print(count)
    count = count + 1
```

Output: `1 2 3 4 5`

**Dhyan:** `count = count + 1` mat bhoolna, warna **infinite loop** chal jayega (program ruk hi nahi payega).

Agar phas jao to terminal me `Ctrl+C` dabao — ruk jayega.

## Loop me `if` use karna

```python
for i in range(1, 11):
    if i % 2 == 0:
        print(f"{i} even hai")
    else:
        print(f"{i} odd hai")
```

## `break` aur `continue`

- `break` — loop turant rok deta hai
- `continue` — is iteration ko skip karke agle pe jao

```python
for i in range(1, 11):
    if i == 5:
        break       # 5 aate hi ruk jao
    print(i)
# Output: 1 2 3 4
```

```python
for i in range(1, 11):
    if i % 2 == 0:
        continue    # even number skip karo
    print(i)
# Output: 1 3 5 7 9
```

---

## Example file: `multiplication.py`

Dekho — table print karta hai.

---

## Practice

`practice.md` kholo.

---

Next: → [day06-lists](../day06-lists/)
