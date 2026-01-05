"""
Homework #1: Text File Parsing
==============================

This assignment focuses on reading and parsing text files using Python.
You will work with three different text files and perform various analysis tasks.

FILES TO WORK WITH:
- students.txt
- weather_data.txt  
- inventory.txt

TASKS:
1. Read each file and display the total number of lines
2. For students.txt: Count how many students have grades above 85
3. For weather_data.txt: Find the highest and lowest temperatures
4. For inventory.txt: Calculate the total value of all items (quantity * price)

REQUIREMENTS:
- Use proper file handling with 'with' statements
- Handle potential file errors gracefully
- Use loops and conditional statements
- Display results in a clear, formatted way

EXAMPLE OUTPUT FORMAT:
File: students.txt
Total lines: 15
Students with grades > 85: 8

File: weather_data.txt
Total lines: 30
Highest temperature: 95°F
Lowest temperature: 32°F

File: inventory.txt
Total lines: 12
Total inventory value: $2,450.75

Good luck!
"""

# TODO: Write your code here
# Write your code to read and analyze each file

print("Homework #1: Text File Parsing")
print("=" * 40)
print("Please implement the required functionality!")
print("\n\n")

# Your code should go here
# 1. Read students.txt and analyze grades
# 2. Read weather_data.txt and find temperature extremes
# 3. Read inventory.txt and calculate total value 


# ----------------------------------------------------------------------------------------------------------------------------------------
# --------------------------------------------------------- Inventory Data Analysis -----------------------------------------------------------
# ----------------------------------------------------------------------------------------------------------------------------------------

print("-" * 30)
print("Inventory Data Analysis")
print("-" * 30, "\n")

try:
    # open the file safely
    with open("text_files/inventory.txt", "r") as f:
        lines = f.readlines()

    total_lines = len(lines)
    total_value = 0

    # loop through each line
    for line in lines:
        # each line format: Item,Quantity,Price
        parts = line.strip().split(",")
        if len(parts) == 3:
            try:
                quantity = float(parts[1])
                price = float(parts[2])
                total_value += quantity * price
            except ValueError:
                continue

    # print results
    print(f"Total lines: {total_lines}")
    print(f"Total inventory value: ${total_value:,.2f}")

except FileNotFoundError:
    print("inventory.txt file not found.")
except Exception as error:
    print(f"Unexpected error: {error}")





# ----------------------------------------------------------------------------------------------------------------------------------------
# ---------------------------------------------------------- Students Data Analysis -----------------------------------------------------------
# ----------------------------------------------------------------------------------------------------------------------------------------

print("\n\n")
print("-" * 30)
print("Students Data Analysis")
print("-" * 30, "\n")

try:
    # open the file safely
    with open("text_files/students.txt", "r") as f:
        lines = f.readlines()

    total_lines = len(lines)
    grades_above_85 = 0

    # loop through each line
    for line in lines:
        # each line format: Name,Grade
        parts = line.strip().split(",")
        if len(parts) == 2:
            try:
                grade = float(parts[1])
                if grade > 85:
                    grades_above_85 += 1
            except ValueError:
                continue

    # print results
    print(f"Total lines: {total_lines}")
    print(f"Students with grades > 85: {grades_above_85}")

except FileNotFoundError:
    print("students.txt file not found.")
except Exception as error:
    print(f"Unexpected error: {error}")





# ----------------------------------------------------------------------------------------------------------------------------------------
# ----------------------------------------------------------- Weather Data Analysis -----------------------------------------------------------
# ----------------------------------------------------------------------------------------------------------------------------------------

print("\n\n")
print("-" * 30)
print("Weather Data Analysis")
print("-" * 30, "\n")

try:
    # open the file safely
    with open("text_files/weather_data.txt", "r") as f:
        lines = f.readlines()

    total_lines = len(lines)
    temps = []

    # loop through each line
    for line in lines:
        # each line format: Date,Temperature
        parts = line.strip().split(",")
        if len(parts) == 2:
            try:
                temp = float(parts[1])
                temps.append(temp)
            except ValueError:
                continue

    # calculate highest and lowest temperature
    if temps:
        highest_temp = max(temps)
        lowest_temp = min(temps)
    else:
        highest_temp = lowest_temp = None

    # print results
    print(f"Total lines: {total_lines}")
    if highest_temp is not None:
        print(f"Highest temperature: {highest_temp}°F")
        print(f"Lowest temperature: {lowest_temp}°F")
    else:
        print("No valid temperature data found.")

except FileNotFoundError:
    print("weather_data.txt file not found.")
except Exception as error:
    print(f"Unexpected error: {error}")
