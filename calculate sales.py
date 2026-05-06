# Store items with fixed prices
store = {
    "apple": 2,
    "banana": 1,
    "milk": 5,
    "bread": 3
}

total = 0

print("🛒 Store")
print("Available items:")

# show items
for item in store:
    print(f"{item} = {store[item]}$")  # <-- $ on right

print("\nType 'done' to finish\n")

while True:
    item = input("Enter item: ").lower()

    if item == "done":
        break

    if item not in store:
        print("❌ Item not found")
        continue

    quantity = int(input("Enter quantity: "))

    price = store[item]
    item_total = price * quantity
    total += item_total

    print(f"{item} total = {item_total}$\n")  # <-- $ on right

print(f"💰 Final Total = {total}$")  # <-- $ on right