def binary_to_decimal(binary_str):
    decimal = 0
    for index, digit in enumerate(reversed(binary_str)):
        decimal += int(digit) * (2 ** index)
    return decimal

print(binary_to_decimal("1010"))  

