"""
===============================
=   *args & **kwargs TASKS    =
===============================

# EASY

1. Write a function that accepts any number of positional arguments and prints them.

2. Write a function that sums all the numbers passed via *args.

3. Create a function that multiplies all numbers using *args.

4. Write a function that accepts any number of keyword arguments and prints them in key=value format.

5. Write a function that prints only the values from **kwargs.

6. Create a function that prints a greeting message using **kwargs with keys: name and age.

7. Write a function that combines *args and **kwargs and prints both.

8. Write a function that checks if a specific key exists in **kwargs.

9. Create a function that returns the longest word passed in *args.

10. Create a function that prints a formatted address using **kwargs (e.g., street, city, zip).

# MEDIUM

11. Write a function that filters only even numbers from *args.

12. Create a function that returns a dictionary combining both *args (as values) and **kwargs.

13. Create a function that takes a default tax rate via **kwargs and applies it to all *args prices.

14. Write a function that accepts student scores via **kwargs and returns the average.

15. Create a logger function that accepts *args as log messages and **kwargs for metadata (e.g., level, timestamp).

16. Build a function that uses *args to take any strings and **kwargs for formatting options like upper=True, reverse=True.

17. Create a function that finds the max of numbers from both *args and values in **kwargs.

18. Write a function that accepts any number of named configurations (**kwargs) and validates that required keys exist.

19. Write a decorator that uses *args and **kwargs to wrap and log function calls.

20. Implement a function that creates a formatted table where columns are defined via **kwargs and values via *args.

# HARD

21. Create a class with a method that accepts *args for dynamic field names and **kwargs for their values.

22. Write a function that groups items passed via **kwargs based on data type.

23. Design a function that builds a nested dictionary structure from **kwargs with dot notation (e.g., 'user.name': 'Ali').

24. Write a function that recursively sums all numbers passed via nested **kwargs.

25. Create a dynamic API router simulator function where *args represent endpoints and **kwargs represent methods and handlers.

"""




# --------------------
# - *args & **kwargs -
# --------------------


# EASY

# 1
def print_args(*args):
    """Prints all positional arguments passed to the function."""
    for arg in args:
        print(arg)
print_args(1, "hello", 3.14)


# 2
def sum_args(*args):
    """Returns the sum of all positional arguments passed to the function."""
    return sum(args)

print(sum_args(1, 2, 3, 4, 5))


# 3
def multiply_args(*args):
    """Returns the product of all positional arguments passed to the function."""
    result = 1
    for num in args:
        result *= num
    return result

print(multiply_args(1, 2, 3, 4, 5))


# 4
def print_kwargs(**kwargs):
    """Prints all keyword arguments in the format key=value."""
    for key, value in kwargs.items():
        print(f"{key}={value}")

print_kwargs(name="Alice", age=30, city="New York")


# 5
def print_kwargs_values(**kwargs):
    """Prints only the values of all keyword arguments."""
    for value in kwargs.values():
        print(value)

print_kwargs_values(name="Alice", age=30, city="New York")


# 6
def greet(**kwargs):
    """Prints a greeting message using 'name' and 'age' from keyword arguments."""
    name = kwargs.get("name", "Guest")
    age = kwargs.get("age", "unknown age")
    print(f"Hello, {name}! You are {age} years old.")

greet(name="Bob", age=25)


# 7
def print_args_kwargs(*args, **kwargs):
    """Prints positional arguments first, then keyword arguments."""
    print("Positional arguments:")
    for arg in args:
        print(arg)
    print("Keyword arguments:")
    for key, value in kwargs.items():
        print(f"{key}={value}")

print_args_kwargs(1, 2, name="Charlie", age=28)


# 8
def check_key_in_kwargs(key, **kwargs):
    """Checks if a given key exists in the keyword arguments."""
    return key in kwargs

print(check_key_in_kwargs("name", name="David", age=22))


# 9
def longest_word(*args):
    """Returns the longest string among the positional arguments."""
    if not args:
        return None
    return max(args, key=len)

print(longest_word("apple", "banana", "cherry", "date"))


# 10
def print_address(**kwargs):
    """Prints a formatted address using 'street', 'city', and 'zip' from keyword arguments."""
    street = kwargs.get("street", "Unknown Street")
    city = kwargs.get("city", "Unknown City")
    zip_code = kwargs.get("zip", "Unknown ZIP")
    print(f"Address: {street}, {city}, {zip_code}")

print_address(street="123 Main St", city="Springfield", zip="12345")


# MEDIUM

# 11
def filter_even_numbers(*args):
    """Returns a list of even numbers from the positional arguments."""
    return [num for num in args if num % 2 == 0]

print(filter_even_numbers(1, 2, 3, 4, 5, 6))


# 12
def combine_args_kwargs(*args, **kwargs):
    """Combines positional arguments and keyword arguments into a single dictionary."""
    combined = {}
    for i, value in enumerate(args):
        combined[f"key {i}"] = value
    combined.update(kwargs)
    return combined

print(combine_args_kwargs(1, 2, name="Eve", age=29))


# 13
def apply_tax(*args, **kwargs):
    """Applies a tax rate to each positional argument (price) and returns the updated list."""
    tax_rate = kwargs.get("tax_rate", 0.1)
    return [price + price * tax_rate for price in args]

print(apply_tax(100, 200, 300, tax_rate=0.15))


# 14
def average_scores(**kwargs):
    """Calculates the average of scores passed as keyword arguments."""
    scores = kwargs.values()
    return sum(scores) / len(scores) if scores else 0

print(average_scores(Alice=85, Bob=90, Charlie=78))


# 15
def logger(*args, **kwargs):
    """Prints messages with a given log level and timestamp from keyword arguments."""
    level = kwargs.get("level", "INFO")
    timestamp = kwargs.get("timestamp", "N/A")
    for message in args:
        print(f"[{timestamp}] [{level}] {message}")

logger("System started", "User logged in", level="DEBUG", timestamp="2024-01-01 10:00:00")


# 16
def format_strings(*args, **kwargs):
    """Formats strings based on 'upper' and 'reverse' flags from keyword arguments."""
    upper = kwargs.get("upper", False)
    reverse = kwargs.get("reverse", False)
    formatted = []
    for s in args:
        if upper:
            s = s.upper()
        if reverse:
            s = s[::-1]
        formatted.append(s)
    return formatted

print(format_strings("hello", "world", upper=True, reverse=True))


# 17
def max_of_args_kwargs(*args, **kwargs):
    """Returns the maximum value among positional and keyword arguments."""
    max_arg = max(args) if args else float('-inf')
    max_kwarg = max(kwargs.values()) if kwargs else float('-inf')
    return max(max_arg, max_kwarg)

print(max_of_args_kwargs(1, 5, 3, a=10, b=7))


# 18
def validate_required_keys(required_keys, **kwargs):
    """Checks if all required keys are present in the keyword arguments."""
    return all(key in kwargs for key in required_keys)

print(validate_required_keys(["name", "age"], name="Frank", age=35))


# 19
# pass


# 20
def create_table(*args, **kwargs):
    """Creates and prints a formatted table where columns are defined via keyword arguments and rows via positional arguments."""
    columns = list(kwargs.keys())
    
    header = " | ".join(columns)
    print(header)
    print("-" * len(header))
    
    for row in args:
        print(" | ".join(str(item) for item in row))

create_table(
    (1, "Alice", 25),
    (2, "Bob", 30),
    (3, "Charlie", 22),
    id=None, name=None, age=None
)


# HARD

# 21
# pass


# 22
# pass


# 23
# pass


# 24
def recursive_sum(**kwargs):
    """Recursively sums all numeric values passed via nested keyword arguments."""
    total = 0
    for value in kwargs.values():
        if isinstance(value, dict):
            total += recursive_sum(**value)
        elif isinstance(value, (int, float)):
            total += value
    return total

result = recursive_sum(
    a=5,
    b=10,
    c={"x": 2, "y": 3, "z": {"p": 1, "q": 4}}
)

print("Total sum:", result)


# 25
def api_router(*args, **kwargs):
    """Simulates a dynamic API router where *args are endpoints and **kwargs are methods with handlers."""
    router = {}

    for endpoint in args:
        if endpoint in kwargs:
            router[endpoint] = kwargs[endpoint]
        else:
            router[endpoint] = "No handler defined"

    return router

routes = api_router(
    "/users",
    "/posts",
    "/comments",
    **{
        "/users": {"GET": "get_users", "POST": "create_user"},
        "/posts": {"GET": "get_posts"},
        "/comments": {"GET": "get_comments", "POST": "add_comment"}
    }
)

for path, handlers in routes.items():
    print(f"Endpoint: {path}, Handlers: {handlers}")

