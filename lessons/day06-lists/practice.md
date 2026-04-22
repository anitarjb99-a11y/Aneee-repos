# Day 6 — Practice

## Task 1: Friends List

Ek list banao jisme 5 friends ke naam ho. Phir loop se sabko wish karo:

```python
friends = ["Raj", "Sita", "Amit", "Priya", "Ravi"]
```

Expected:
```
Hello Raj!
Hello Sita!
Hello Amit!
Hello Priya!
Hello Ravi!
```

## Task 2: Sum aur Average

Ek list banao with 5 numbers. Sum aur average print karo.

```python
marks = [85, 72, 90, 65, 78]
```

Expected:
```
Total: 390
Average: 78.0
```

## Task 3: Largest and Smallest

User se 5 numbers mango, list me daalo. Phir sabse bada aur sabse chhota print karo.

Hint: `max()` aur `min()`.

## Task 4: Shopping List v2

`shopping.py` ki tarah app banao, lekin ek extra feature add karo:
- "remove" type kare to item hataa sako

```
Item add karo (ya 'remove', 'done'): apple
Item add karo: banana
Item add karo: remove
Kya hatana hai: apple
Hataa diya!
```

## Task 5 (Challenge): Attendance System

Ek list banao with 5 students:
```python
students = ["Raj", "Sita", "Amit", "Priya", "Ravi"]
```

Ek empty list:
```python
present = []
```

Loop chalao — har student ka naam print karo, user se pucho "present? (y/n)". `y` ho to `present` list me daal do.

End me print karo:
```
Present students: Raj, Amit, Ravi
Total present: 3/5
```

Hint: list ko comma-separated string banane ke liye:
```python
", ".join(present)
```

---

Done? → [day07-functions](../day07-functions/)
