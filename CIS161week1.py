

# ---------------------------------------------------------
# 1. Pet Information with f-Strings
# ---------------------------------------------------------

# Setting variables for the pet
pet_type = "cat"
pet_name = "Runny"
pronoun = "his"

# Printing a sentence using an f-string
print("----- PET INFORMATION -----")
print(f"I have a {pet_type} and {pronoun} name is {pet_name}.")
print()  # blank line for spacing


# ---------------------------------------------------------
# 2. Input Statements and f-Strings
# ---------------------------------------------------------

print("----- PERSONAL INFORMATION -----")

# Asking the user for information
first_name = input("Enter your first name: ")
age = int(input("Enter your current age: "))
yearly_savings = int(input("Enter your yearly savings: "))

# Printing results using f-strings
print(f"Hello {first_name}! You are currently {age} years old.")
print(f"In 10 years, you will be {age + 10} years old.")
print(f"If you save ${yearly_savings} each year, in 5 years you will have saved ${yearly_savings * 5}.")
print(f"Your average monthly savings is ${yearly_savings / 12:.2f}.")
print()  # blank line for spacing


# ---------------------------------------------------------
# 3. Extra Credit: Seconds in a Month Using datetime + calendar
# ---------------------------------------------------------

print("----- SECONDS IN JANUARY (EXTRA CREDIT) -----")

import datetime
import calendar

# Getting the current year
year = datetime.datetime.now().year
month = 1  # January

# Finding how many days are in January
days_in_month = calendar.monthrange(year, month)[1]

# Calculating seconds
seconds_in_month = days_in_month * 24 * 60 * 60

print(f"The number of seconds in January {year} is {seconds_in_month}.")
print()  # blank line for spacing


# ---------------------------------------------------------
# 4. Dozens of Eggs Using // and %
# ---------------------------------------------------------

print("----- EGG CALCULATION -----")

# Asking the user for the number of eggs
eggs = int(input("Enter the number of eggs: "))

# Integer division and remainder
dozens = eggs // 12
leftover = eggs % 12

# Printing the result
print(f"This makes {dozens} dozen eggs with {leftover} left over.")