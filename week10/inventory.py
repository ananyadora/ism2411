#Reflection
#1. At first, I expected Python lists to work more like fixed-size arrays or structures that copy values. I was surprised to learn that they can grow dynamically and change in place, and that methods like .append() and .sort() return None. Negative indexing and step slicing also make it easier to work with lists than calculating offsets by hand.
#2. In retail or operations, storing SKUs, prices, or daily sales in a Python list makes it easy to filter by limits or apply discounts to many items with just a few lines of code. This also helps avoid mistakes from dragging formulas across dozens of Excel rows.

# Exercise 1
inventory = ["pen", "notebook", "stapler", "tape", "marker"]
print(inventory)
print(len(inventory))

# Exercise 2
first_item = inventory[0]
last_item = inventory[-1]
middle_item = inventory[len(inventory) // 2]
print(first_item, last_item, middle_item, sep=" | ")

# Exercise 3
first_three = inventory[:3]
last_two = inventory[-2:]
every_other = inventory[::2]
print(first_three, last_two, every_other, sep=" | ")

# Exercise 4
inventory.append("envelope")
print("After append:", inventory)

inventory.remove("tape")
print("After remove:", inventory)

inventory.sort()
print("Final sorted inventory:", inventory)

# Exercise 5
coords = (40.7128, -74.0060)
try:
    coords[0] = 99
except TypeError:
    print("Caught TypeError: tuples are immutable, which protects fixed coordinates like NYC from accidental edits.")
print(coords)

# Exercise 6
sales = [100, 250, 75, 480, 200]
total_sales = sum(sales)
count_sales = len(sales)
avg_sales = total_sales / count_sales
best_day = max(sales)
worst_day = min(sales)
print(f"Total: {total_sales} | Average: {avg_sales} | Best: {best_day} | Worst: {worst_day}")

# Exercise 7
prices = [9.99, 14.99, 4.99, 24.99, 1.99]
discounted = []
for price in prices:
    discounted.append(round(price * 0.90, 2))
print("Original:", prices)
print("Discounted:", discounted)

# Exercise 8
daily_sales = [340, 127, 589, 204, 467, 88, 731, 315, 62, 490]
high_sales = []
for amount in daily_sales:
    if amount > 300:
        high_sales.append(amount)

high_sales_count = len(high_sales)
high_sales_avg = sum(high_sales) / high_sales_count
print(f"High sales: {high_sales} | Count: {high_sales_count} | Avg: {high_sales_avg:.2f}")

