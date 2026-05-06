def decimal_to_binary(n):
    # Handle the zero case
    if n == 0:
        return "0"
    
    binary_str = ""
    while n > 0:
        remainder = n % 2           # Find the remainder (0 or 1)
        binary_str = str(remainder) + binary_str  # Prepend it to the result
        n = n // 2                  # Update n using integer division
        
    return binary_str

# Usage
num = 24432
print(f"The binary of {num} is: {decimal_to_binary(num)}")
