"""
Homework #3: CSV Data Analysis with Python CSV Module
====================================================

This assignment focuses on working with CSV files using Python's built-in csv module.
You will perform basic calculations and data analysis tasks.

FILES TO WORK WITH:
- movie_ratings.csv
- stock_prices.csv
- restaurant_reviews.csv

TASKS:
1. Read each CSV file using the csv module
2. Perform basic calculations based on the requirements below
3. Display results in a clear, formatted way

SPECIFIC REQUIREMENTS:

MOVIE RATINGS:
- Find the movie with the highest rating
- Find the movie with the lowest rating
- Calculate average rating across all movies
- Count total number of movies

STOCK PRICES:
- Find the highest and lowest prices for each stock
- Calculate average price for each stock
- Find which stock had the highest average price
- Count total number of trading days

RESTAURANT REVIEWS:
- Find the restaurant with the highest rating
- Find the restaurant with the lowest rating
- Calculate average rating across all restaurants
- Count total number of restaurants

REQUIREMENTS:
- Use ONLY Python's built-in csv module (no pandas)
- Implement your own calculation logic
- Handle missing data appropriately
- Use proper error handling
- Format output clearly and professionally
- Use loops, conditional statements, and basic operations

EXAMPLE OUTPUT FORMAT:
Movie Ratings Analysis:
======================
Total Movies: 20
Highest Rated: The Shawshank Redemption (9.3)
Lowest Rated: Avatar (7.8)
Average Rating: 8.4

Good luck!
"""




import csv

# movie ratings
def analyze_movie_ratings(file_path):
    """
    Analyze movie ratings from a CSV file.

    Args:
        file_path (str): Path to the movie_ratings.csv file.
    """
    try:
        # open the CSV file
        with open(file_path, newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)

            total_movies = 0
            total_rating = 0
            highest = None
            lowest = None

            # read each row in CSV
            for row in reader:
                try:
                    title = row['Title']
                    rating = float(row['Rating'])

                    total_movies += 1
                    total_rating += rating

                    # check for highest rating
                    if highest is None or rating > highest[1]:
                        highest = (title, rating)

                    # check for lowest rating
                    if lowest is None or rating < lowest[1]:
                        lowest = (title, rating)

                except:
                    continue

            average = total_rating / total_movies if total_movies > 0 else 0

            # print results
            print("-----------------------")
            print("Movie Ratings Analysis:")
            print("-----------------------")
            print(f"Total Movies: {total_movies}")
            print(f"Highest Rated: {highest[0]} ({highest[1]})")
            print(f"Lowest Rated: {lowest[0]} ({lowest[1]})")
            print(f"Average Rating: {average:.2f}")
            print("-----------------------\n\n")

    except FileNotFoundError:
        print("movie ratings file not found\n")





# stock prices
def analyze_stock_prices(file_path):
    """
    Analyze stock prices from a CSV file.

    Args:
        file_path (str): Path to the stock_prices.csv file.
    """
    try:
        with open(file_path, newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)

            stocks = {}
            total_days = 0

            # read each row (each trading day)
            for row in reader:
                total_days += 1
                # iterate over all stock columns (skip Date column)
                for stock in reader.fieldnames[1:]:
                    try:
                        price = float(row[stock])
                        if stock not in stocks:
                            stocks[stock] = []
                        stocks[stock].append(price)
                    except:
                        continue

            highest_avg_stock = ""
            highest_avg_price = 0

            # print analysis for each stock
            print("-----------------------")
            print("Stock Prices Analysis:")
            print("-----------------------")
            for stock, prices in stocks.items():
                high = max(prices)
                low = min(prices)
                avg = sum(prices) / len(prices)
                print(f"{stock}: High - {high}, Low - {low}, Average - {avg:.2f}")

                # check which stock has highest average
                if avg > highest_avg_price:
                    highest_avg_price = avg
                    highest_avg_stock = stock

            # print summary
            print(f"\nStock with Highest Average Price: {highest_avg_stock}")
            print(f"Total Trading Days: {total_days}")
            print("-----------------------\n\n")

    except FileNotFoundError:
        print("Stock prices file not found\n")


# restaurant reviews
def analyze_restaurant_reviews(file_path):
    """
    Analyze restaurant reviews from a CSV file.

    Args:
        file_path (str): Path to the restaurant_reviews.csv file.
    """
    try:
        with open(file_path, newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)

            total_restaurants = 0
            total_rating = 0
            highest = None
            lowest = None

            for row in reader:
                try:
                    name = row['Restaurant']
                    rating = float(row['Rating'])

                    total_restaurants += 1
                    total_rating += rating

                    # check for highest rated restaurant
                    if highest is None or rating > highest[1]:
                        highest = (name, rating)
                    # check for lowest rated restaurant
                    if lowest is None or rating < lowest[1]:
                        lowest = (name, rating)

                except:
                    continue

            average = total_rating / total_restaurants if total_restaurants > 0 else 0

            # print results
            print("----------------------------")
            print("Restaurant Reviews Analysis:")
            print("----------------------------")
            print(f"Total Restaurants: {total_restaurants}")
            print(f"Highest Rated: {highest[0]} ({highest[1]})")
            print(f"Lowest Rated: {lowest[0]} ({lowest[1]})")
            print(f"Average Rating: {average:.2f}")
            print("----------------------------")

    except FileNotFoundError:
        print("Restaurant reviews file not found\n")


# main function
def main():
    """Run all CSV analysis functions"""
    analyze_movie_ratings("movie_ratings.csv")
    analyze_stock_prices("stock_prices.csv")
    analyze_restaurant_reviews("restaurant_reviews.csv")


if __name__ == "__main__":
    main()
