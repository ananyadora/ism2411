# --- Exercise 1 ---
def calculate_tax(price, rate):
    return price * rate

# Verify
tax_1 = calculate_tax(100, 0.07)
tax_2 = calculate_tax(250, 0.08)
print(f"Tax on $100 at 7%: ${tax_1:.2f}")
print(f"Tax on $250 at 8%: ${tax_2:.2f}")
print("-" * 40)


# --- Exercise 2 ---
def apply_discount(price, tier):
    if tier == "gold":
        return price * 0.85
    elif tier == "silver":
        return price * 0.90
    elif tier == "bronze":
        return price * 0.95
    else:
        return price

# Verify with price = $200
print(f"gold:   ${apply_discount(200, 'gold'):.2f}")
print(f"silver: ${apply_discount(200, 'silver'):.2f}")
print(f"bronze: ${apply_discount(200, 'bronze'):.2f}")
print(f"none:   ${apply_discount(200, 'none'):.2f}")
print("-" * 40)


# --- Exercise 3 ---

starting_price = 200
discounted = apply_discount(starting_price, "gold")
print(f"After gold discount: ${discounted:.2f}")

final_with_tax = discounted + calculate_tax(discounted, 0.07)
print(f"After tax: ${final_with_tax:.2f}")


def final_price(price, tier, tax_rate):
    discounted_price = apply_discount(price, tier)
    tax_amount = calculate_tax(discounted_price, tax_rate)
    return discounted_price + tax_amount

print(f"final_price(200, 'gold', 0.07) = ${final_price(200, 'gold', 0.07):.2f}")
print("-" * 40)


# --- Exercise 4 ---
orders = [(200, "gold"), (150, "silver"), (80, "bronze"), (500, "none")]
for price, tier in orders:
    total = final_price(price, tier, 0.07)
    print(f"Price: ${price} | Tier: {tier} | Final: ${total:.2f}")
print("-" * 40)


# --- Exercise 5 ---
# I was not able to attach the .py file with the error onto this .py file
def broken_sales_fixed(subtotal):

    tax = subtotal * 0.05
    return subtotal + tax

print(f"Fixed sales test: ${broken_sales_fixed(100):.2f}")
print("-" * 40)


# --- Exercise 6 ---
x = 100   # global variable

def double_it():
    x = 999   # local variable — different from global x!
    return x * 2

print(x)           # Prints 100
print(double_it()) # Prints 1998
print(x)           # Prints 100

# Scope Explanation:
# Python resolves variable names using scope rules (LEGB). When x = 999 is defined inside double_it(), it creates a local variable 'x' that is completely separate from the global variable 'x' defined outside the function. Modifying or accessing 'x' inside the function affects only the local scope, leaving the global 'x' intact.

#Self-Assessment Question 1: When working through Exercise 5, the first bug that showed up was usually a syntax mistake, an indentation problem, or a missing return statement that you could spot in the traceback or by talking through your code step by step. This demonstrates that paying close attention to tracebacks and explaining your code out loud as you go through it helps you find small mistakes really fast.
#Self-Assessment Question 2: The apply_discount(price, tier) function takes a number for the price and a string for the customer tier (which can be "gold", "silver", "bronze", or "none"), and it gives back the final discounted price as a float. Someone else could use this function without even looking at how it works inside because the names of the parameters and the discount rules are straightforward and easy to understand.
#Self-Assessment Question 3: I used AI to help me figure out what error messages meant without just copying the code solutions. This really helped me get better at reading tracebacks, spotting what was wrong, and fixing bugs on my own.