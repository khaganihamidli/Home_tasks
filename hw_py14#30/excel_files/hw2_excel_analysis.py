"""
Homework #2: Excel Data Analysis with Pandas and OpenPyXL
=========================================================

This assignment focuses on working with Excel files using pandas and openpyxl.
You will also learn to display data beautifully using the prettytable module.

FILES TO WORK WITH:
- employee_salaries.xlsx
- taxi_rides.xlsx
- sales_data.xlsx

TASKS:
1. Read each Excel file using pandas
2. Perform data analysis based on the requirements below
3. Display results using prettytable for better formatting

SPECIFIC REQUIREMENTS:

EMPLOYEE SALARIES:
- Calculate average salary by department
- Find the highest and lowest salaries
- Count employees in each department
- Display results in a pretty table

TAXI RIDES:
- Calculate total fare by day of week
- Find the longest and shortest rides
- Calculate average tip percentage
- Display results in a pretty table

SALES DATA:
- Find the highest and lowest total prices
- Calculate average order value
- Count total number of orders
- Display results in a pretty table

REQUIREMENTS:
- Install required packages: pip install pandas openpyxl prettytable
- Use pandas for data manipulation
- Use openpyxl for any advanced Excel operations
- Use prettytable for formatted output
- Handle missing data appropriately
- Add error handling for file operations

EXAMPLE OUTPUT FORMAT:
+----------------+-------------+------------------+
| Department     | Avg Salary  | Employee Count   |
+----------------+-------------+------------------+
| Engineering    | $85,000    | 25               |
| Marketing      | $72,000    | 18               |
| Sales          | $68,000    | 22               |
+----------------+-------------+------------------+

Good luck!
"""

import pandas as pd
from openpyxl import load_workbook
from prettytable import PrettyTable

# TODO: Write your code here
# Write your code to read and analyze each Excel file

print("Homework #2: Excel Data Analysis")
print("=" * 50)
print("Please implement the required functionality!")

# Your code should go here
# 1. Analyze employee_salaries.xlsx
# 2. Analyze taxi_rides.xlsx  
# 3. Analyze sales_data.xlsx 





# ---------------------------------------------------------------------------------------------------------------------------------------------------------------
# --------------------------------------------------------------------- Employee Salaries Analysis --------------------------------------------------------------
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------

print("Employee Salaries Analysis")
print("-" * 50)

try:
    # read the excel file
    df = pd.read_excel("employee_salaries.xlsx")

    # remove rows with missing department or salary
    df = df.dropna(subset=["Department", "Salary"])

    # calculate average salary for each department
    avg_salary = df.groupby("Department")["Salary"].mean()

    # count how many employees are in each department
    employee_count = df["Department"].value_counts()

    # find the highest salary
    highest_salary = df["Salary"].max()

    # find the lowest salary
    lowest_salary = df["Salary"].min()

    # create a pretty table
    table = PrettyTable()

    # set table column names
    table.field_names = ["Department", "Average Salary", "Employee Count"]

    # add rows to the table
    for department in avg_salary.index:
        table.add_row([
            department,
            f"${avg_salary[department]:,.2f}",
            employee_count[department]
        ])

    # print the table
    print(table)

    # print highest and lowest salaries
    print(f"Highest salary: ${highest_salary:,.2f}")
    print(f"Lowest salary: ${lowest_salary:,.2f}")

except FileNotFoundError:
    print("employee_salaries.xlsx file not found.")
except Exception as error:
    print(f"An error occurred: {error}")





# ---------------------------------------------------------------------------------------------------------------------------------------------------------------
# ----------------------------------------------------------------------- Sales Data Analysis -------------------------------------------------------------------
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------

print("\nSales Data Analysis")
print("-" * 50)

try:
    # read the Excel file
    df_sales = pd.read_excel("sales_data.xlsx")

    # remove rows with missing Total Price
    df_sales = df_sales.dropna(subset=["Total Price"])

    # find the highest and lowest Total Price
    highest_total = df_sales["Total Price"].max()
    lowest_total = df_sales["Total Price"].min()

    # calculate average order value
    avg_order_value = df_sales["Total Price"].mean()

    # count total number of orders
    total_orders = df_sales.shape[0]

    # create a pretty table
    table_sales = PrettyTable()
    table_sales.field_names = ["Metric", "Value"]

    # add rows to the table
    table_sales.add_row(["Highest Total Price", f"${highest_total:,.2f}"])
    table_sales.add_row(["Lowest Total Price", f"${lowest_total:,.2f}"])
    table_sales.add_row(["Average Order Value", f"${avg_order_value:,.2f}"])
    table_sales.add_row(["Total Orders", total_orders])

    # print the table
    print(table_sales)

except FileNotFoundError:
    print("sales_data.xlsx file not found.")
except Exception as error:
    print(f"Unexpected error: {error}")





# ---------------------------------------------------------------------------------------------------------------------------------------------------------------
# ----------------------------------------------------------------------- Taxi Rides Analysis -------------------------------------------------------------------
# ---------------------------------------------------------------------------------------------------------------------------------------------------------------

print("\nTaxi Rides Analysis")
print("-" * 50)

try:
    # read the Excel file
    df_taxi = pd.read_excel("taxi_rides.xlsx")

    # remove rows with missing Fare or Duration
    df_taxi = df_taxi.dropna(subset=["Fare ($)", "Duration (min)", "Tip %"])

    # total fare by day of week
    fare_by_day = df_taxi.groupby("Day of Week")["Fare ($)"].sum()

    # longest and shortest rides
    longest_ride = df_taxi["Duration (min)"].max()
    shortest_ride = df_taxi["Duration (min)"].min()

    # average tip percentage
    avg_tip_percent = df_taxi["Tip %"].mean()

    # create a pretty table
    table_taxi = PrettyTable()
    table_taxi.field_names = ["Metric", "Value"]

    # total fare by day (add each day as a row)
    for day, total_fare in fare_by_day.index:
        table_taxi.add_row([f"Total Fare ({day})", f"${total_fare:,.2f}"])

    # add longest and shortest ride
    table_taxi.add_row(["Longest Ride (min)", longest_ride])
    table_taxi.add_row(["Shortest Ride (min)", shortest_ride])

    # add average tip percentage
    table_taxi.add_row(["Average Tip %", f"{avg_tip_percent:.2f}%"])

    # print the table
    print(table_taxi)

except FileNotFoundError:
    print("taxi_rides.xlsx file not found.")
except Exception as error:
    print(f"Unexpected error: {error}")
