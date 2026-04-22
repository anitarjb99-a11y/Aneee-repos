# Day 6 — Lists (Data ka collection)

Ek variable me **ek** value rakh sakte ho. Lekin agar 10 students ke naam rakhne ho to?

Answer: **List!**

## List banana

```python
fruits = ["apple", "banana", "mango"]
numbers = [10, 20, 30, 40, 50]
mixed = ["Aneee", 20, True, 5.5]
```

Square brackets `[ ]` me comma se separate karo.

## List se items nikalna (indexing)

Python me counting **0 se shuru** hoti hai!

```python
fruits = ["apple", "banana", "mango"]
#           0        1         2

print(fruits[0])   # apple
print(fruits[1])   # banana
print(fruits[2])   # mango
```

Ulti counting bhi hoti hai:
```python
print(fruits[-1])   # mango  (last item)
print(fruits[-2])   # banana (second-last)
```

## Length nikalna

```python
fruits = ["apple", "banana", "mango"]
print(len(fruits))   # 3
```

## Item badalna

```python
fruits[0] = "orange"
print(fruits)   # ["orange", "banana", "mango"]
```

## Item add karna

```python
fruits.append("grapes")
print(fruits)   # ["orange", "banana", "mango", "grapes"]
```

## Item hatana

```python
fruits.remove("banana")
print(fruits)   # ["orange", "mango", "grapes"]
```

## List pe loop chalana

```python
fruits = ["apple", "banana", "mango"]

for fruit in fruits:
    print(fruit)
```

Output:
```
apple
banana
mango
```

## Useful list methods

```python
numbers = [5, 2, 8, 1, 9, 3]

print(len(numbers))       # 6
print(max(numbers))       # 9
print(min(numbers))       # 1
print(sum(numbers))       # 28

numbers.sort()
print(numbers)            # [1, 2, 3, 5, 8, 9]

numbers.reverse()
print(numbers)            # [9, 8, 5, 3, 2, 1]
```

## Check karna ki item list me hai ya nahi

```python
fruits = ["apple", "banana", "mango"]

if "apple" in fruits:
    print("Apple hai!")

if "orange" not in fruits:
    print("Orange nahi hai")
```

---

## Example file: `shopping.py`

Dekho aur run karo.

---

## Practice

`practice.md` kholo.

---

Next: → [day07-functions](../day07-functions/)
