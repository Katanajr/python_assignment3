def calculate_discount(price, discount_percent):
    # Check if discount is 20% or higher
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        # No discount applied
        return price


# Prompt the user for input
original_price = float(input("Enter the original price: "))
discount_percent = float(input("Enter the discount percentage: "))

# Call the function
final_price = calculate_discount(original_price, discount_percent)

# Display the result
if final_price < original_price:
    print(f"Final price after discount: {final_price}")
else:
    print(f"No discount applied. Final price: {original_price}")
