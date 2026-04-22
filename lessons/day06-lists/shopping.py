shopping_list = []

print("=== Shopping List App ===")
print("Type 'done' jab list complete ho jaye")
print()

while True:
    item = input("Item add karo: ")
    if item == "done":
        break
    shopping_list.append(item)
    print(f"Added! Total items: {len(shopping_list)}")

print("\n=== Aapki Shopping List ===")
for i in range(len(shopping_list)):
    print(f"{i + 1}. {shopping_list[i]}")

print(f"\nTotal: {len(shopping_list)} items")
