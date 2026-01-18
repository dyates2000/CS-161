


# ---------------------------------------------------------
# CS Assignment: Number Systems, Compression, Two's Complement
# ---------------------------------------------------------

# ---------------------------------------------------------
# 1. Print out the value of a variable in binary and decimal form
# ---------------------------------------------------------

x = 31
print("Decimal:", x, " Binary:", bin(x), " Hex:", hex(x))

# ---------------------------------------------------------
# 2. Identify the error when giving an incorrect input type
# ---------------------------------------------------------

x = 1.825

# If we try: bin(x) or hex(x), Python gives:
# TypeError: 'float' object cannot be interpreted as an integer
# This happens because bin() and hex() ONLY work with integers.

# Change x back to an integer
x = 18

# ---------------------------------------------------------
# 3. Assigning binary or hex values to a variable
# ---------------------------------------------------------

y = 0b1011      # binary for 11
z = 0xA3        # hex for 163
print("Binary y:", y, " Hex z:", z)

# ---------------------------------------------------------
# 4. Adding numbers in any representation
# ---------------------------------------------------------

w = x + y + z
print("The sum is", w)

# ---------------------------------------------------------
# COMPRESSION PROGRAM
# ---------------------------------------------------------

# Meaningful variable names
original_size = 240
dictionary_size = 25
compressed_size = 148

# Calculate total compressed size
total_size = compressed_size + dictionary_size

# Calculate percent compression
compression = 1 - (total_size / original_size)

# Print results with aligned formatting
print("\nCompression Results:")
print("Compressed text size: ", compressed_size, "characters")
print("    Dictionary size: ", dictionary_size, "characters")
print("               Total: ", total_size, "characters")
print("   Original text size:", original_size, "characters")
print("         Compression: ", round(compression * 100, 2), "%")

# ---------------------------------------------------------
# EXTRA CREDIT: TWO'S COMPLEMENT (8-bit)
# ---------------------------------------------------------

# User enters a number between -128 and 127
num = int(input("\nEnter a number (-128 to 127): "))

# For positive numbers, just convert normally
if num >= 0:
    binary = format(num, "08b")  # 8-bit binary
else:
    # For negative numbers, compute two's complement:
    # Add 256 (2^8) to wrap into 8-bit range
    binary = format((256 + num), "08b")

print("Two's complement (8-bit):", binary)