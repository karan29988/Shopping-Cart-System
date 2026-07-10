cart_items = []
item_prices = {}
item_quantities = {}
unique_categories = set()

while True:
    print("\n1. Add Item  2. Remove Item  3. View Cart  4. Exit")
    choice = input("Choose an option (1-4): ").strip()

    if choice == "1":
        item = input("Enter item name: ").strip().lower()
        if not item:
            print("Item name cannot be empty.")
            continue

        try:
            price = float(input(f"Enter price for {item}: $"))
            category = input(f"Enter category for {item}: ").strip().lower()

            if item not in item_prices:
                cart_items.append(item)

            item_prices[item] = price
            item_quantities[item] = item_quantities.get(item, 0) + 1

            if category:
                unique_categories.add(category)

            print(f"Added {item} to your cart!")
        except ValueError:
            print("Invalid price. Please enter a number.")

    elif choice == "2":
        if not cart_items:
            print("Your cart is already empty.")
            continue

        item = input("Enter item name to remove: ").strip().lower()
        if item in cart_items:
            item_quantities[item] -= 1
            if item_quantities[item] <= 0:
                cart_items.remove(item)
                del item_prices[item]
                del item_quantities[item]
            print(f"Removed one {item} from your cart.")
        else:
            print("Item not found in cart.")

    elif choice == "3":
        if not cart_items:
            print("Your cart is empty.")
            continue

        print("\n--- Your Shopping Cart ---")
        total_bill = 0
        for item in cart_items:
            qty = item_quantities[item]
            subtotal = item_prices[item] * qty
            total_bill += subtotal
            print(f"🛍️ {item.title()} x{qty}: ${subtotal:.2f}")

        print("---")
        print(f"Total Bill: ${total_bill:.2f}")
        print(f"Unique Categories: {', '.join(c.title() for c in unique_categories)}")

    elif choice == "4":
        print("Goodbye! Happy shopping!")
        break
    else:
        print("Invalid choice. Please enter 1, 2, 3, or 4.")
