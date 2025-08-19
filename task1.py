# Conversion Table

# Create a list of integers and floats
numbers = [1, 2.5, 3, 4.75, 5]

# Initialize an empty list for the conversion results
conversion_table = []

# Generate the conversion table
for num in numbers:
    if isinstance(num, int):
        float_num = float(num)
        complex_num = complex(num)
        conversion_table.append((num, float_num, complex_num))
    elif isinstance(num, float):
        int_num = int(num)
        complex_num = complex(num)
        conversion_table.append((num, int_num, complex_num))

# Print the conversion table
print("Original | Float | Complex")
print("---------------------------")
for row in conversion_table:
    print(f"{row[0]}       | {row[1]}  | {row[2]}") 