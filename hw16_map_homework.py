"""
- Map -
A. Create a function that takes a list of numbers and uses the map() function to 
double each number in the list.
B. Write a function that takes a list of temperatures in Celsius and uses map() 
to convert them to Fahrenheit using the appropriate conversion formula.
C. Implement a function that takes a list of numbers and uses the map() function to 
D. Write a function that takes a list of names and uses map() to format them as "Hello, {name}!".
E. Create a function that takes a list of numbers and uses the map() function to generate a 
power series for each number, up to a specified exponent.
F. Write a function that takes two lists of strings and uses map() to concatenate the elements 
of the same index from both lists.
G. Create a function that takes a list of floats and uses the map() function to round each float 
to a specified number of decimal places.
H. Write a function that takes a list of prices and uses map() to apply a discount percentage to each price.
I. Implement a function that takes a list of sentences and uses map() to encrypt each sentence using 
a simple encryption algorithm.
J. Create a function that takes a list of words and uses map() to count the number of vowels in each word.
K. Write a function that takes a list of strings and uses map() to return a list of lengths for each string.

- Filter -
A. Create a function that takes a list of numbers and uses the filter() function to 
return a new list containing only the even numbers.
B. Write a function that takes a list of numbers and uses the filter() function to 
return a new list containing only the prime numbers.
C. Implement a function that filters a list of strings to return a new tuple containing 
only the words that are palindromes.
D. Given a list of dictionaries representing employees and their salaries, use filter() 
to create a new list of employees whose salary is above a specified threshold.
E. Write a function that takes a list of file names and filters it to return a new list 
containing only files with a specified file extension.
F. Create a function that takes a dictionary of student names and their corresponding grades, 
and uses filter() to return a new dictionary containing only students who passed (grades above 
a certain threshold).
G. Implement a function that takes a mixed list of data types (integers, strings, floats) and 
filters it to return separate lists for each data type.
H. Prompt the user to enter a condition, then use the filter() function to filter a given list 
of numbers based on the user-provided condition.
I. Write a function that takes a list of strings and filters it to return a new list containing 
only strings that contain a specific substring.
J. Implement a function that takes a list of strings and filters it to return a new list containing 
strings with a specified character appearing a certain number of times.
K. Create a function that takes a list of integers and uses the filter() function to return a 
new list containing only those numbers for which a specified mathematical function (e.g., square, 
cube) yields a prime result.
L. Write a function that takes a list of date objects and filters it to return a new list containing 
dates within a specified range.
M. Given a list of cities and their corresponding countries, use filter() to return a new list 
containing cities from a specific country.
N. Create a function that takes a list of product objects and uses the filter() function to return a 
new list containing only available products.
O. Implement a function that takes a list and uses filter() to return a new list containing only 
the unique elements.
P. Write a function that takes a list of words and filters it to return a new list containing only 
anagrams of a specified word.
Q. Given a list of numeric data, use filter() to return a new list containing elements within a 
specified range.
R. Create a function that takes a list of strings and uses filter() to return a new list containing 
only strings that match a specific regular expression.

- Reversed -
A. Write a function that takes a list of elements and uses the reversed() function to reverse the 
order of elements in the list.
B. Create a function that takes a string and uses reversed() to reverse the characters in the string.
C. Implement a function that takes a tuple and uses reversed() to reverse the order of elements in the tuple.
D. Write a function that takes a sentence and uses reversed() to reverse the order of words in the sentence.
E. Create a function that takes a dictionary and uses reversed() to reverse the order of keys and values.
F. Implement a function that takes a linked list and uses reversed() to reverse the order of nodes in the linked list.
G. Write a function that takes a queue and uses reversed() to reverse the order of elements in the queue.
H. Create a function that takes a stack and uses reversed() to reverse the order of elements in the stack.
I. Implement a function that takes a list of elements and uses reversed() to reverse the elements at odd 
indices, while keeping the elements at even indices unchanged.
J. Write a function that takes a binary number as a string and uses reversed() to reverse the binary digits.
K. Create a function that takes a 2D matrix and uses reversed() to reverse the rows of the matrix.
L. Implement a function that takes a string and uses reversed() to reverse the characters in each substring 
separated by a specific delimiter.

- Sorted -
A. Write a function that takes a list of numbers and uses the sorted() function to return a new list with 
the numbers sorted in ascending order.
B. Create a function that takes a list of numbers and uses the sorted() function to return a new list with 
the numbers sorted in descending order.
C. Implement a function that takes a list of strings and uses the sorted() function to return a new list 
with the strings sorted by their lengths.
D. Write a function that takes a list of tuples and uses the sorted() function to return a new list with 
the tuples sorted based on their second element.
E. Create a function that takes a dictionary and uses the sorted() function to return a new dictionary 
with its items sorted by their values.
F. Implement a function that takes a list of strings and uses the sorted() function to return a new list 
with the strings sorted in a case-insensitive manner.
G. Write a function that takes a list of custom objects and uses the sorted() function to return a new list 
with the objects sorted based on a specified attribute.
H. Create a function that takes a list of date objects and uses the sorted() function to return a new list 
with the dates sorted in chronological order.
I. Implement a function that takes a list of lists and uses the sorted() function to return a new list with 
the lists sorted based on the sum of their elements.
J. Write a function that takes a list of integers and uses the sorted() function to return a new list with 
the integers sorted based on the number of factors they have.
K. Create a function that takes a list of strings and uses the sorted() function to return a new list with 
the strings sorted based on their last characters.
L. Implement a function that takes a list of dictionaries and uses the sorted() function to return a new list 
with the dictionaries sorted based on their keys.
M. Sort the following list of strings alphabetically by the second letter:
string_list = ["Hello", "World", "Python", "Programming", "Example", "String", "List", "ChatGPT"]

Quiz.
1. What is the purpose of the filter() function in Python?
    A) To remove elements from an iterable based on a given condition
    B) To sort elements in an iterable
    C) To modify elements in an iterable
    D) To combine elements in an iterable

2. Which of the following data types can the filter() function be applied to?
    A) Lists
    B) Strings
    C) Tuples
    D) All of the above

3. What does the filter() function return?
    A) A new iterable containing filtered elements
    B) The original iterable with filtered elements
    C) A list of filtered elements
    D) A tuple of filtered elements

4. Which parameter does the filter() function take?
    A) A filter function
    B) An iterable
    C) Both A and B
    D) Neither A nor B

5. In the context of the filter() function, what does the filter function do?
    A) Defines the condition for filtering elements
    B) Specifies the data type of the iterable
    C) Sorts the iterable elements
    D) Combines the iterable elements

6. Which of the following statements is true about the filter() function?
    A) The filter function can only return True or False
    B) The filter function can return any data type
    C) The filter function must return a boolean
    D) The filter function is not required

7. What is the syntax for using the filter() function in Python?
    A) filter(condition, iterable)
    B) filter(iterable, condition)
    C) filter(function, iterable)
    D) filter(iterable, function)

8. When using the filter() function, what happens if the filter function returns False for an element?
    A) The element is removed from the iterable
    B) The element is included in the iterable
    C) An error is raised
    D) None of the above

9. Can the filter() function be used to filter elements based on multiple conditions?
    A) Yes
    B) No

10. In Python 3, what does the filter() function return by default?
    A) A filter object
    B) A list of filtered elements
    C) A tuple of filtered elements
    D) A set of filtered elements

11. What is the purpose of the map() function in Python?
    A) To apply a given function to each item in an iterable
    B) To filter elements from an iterable based on a given condition
    C) To sort elements in an iterable
    D) To combine elements in an iterable

12. Which of the following is an iterable that can be passed to the map() function?
    A) Lists
    B) Strings
    C) Tuples
    D) All of the above

13. What does the map() function return?
    A) A new iterable containing transformed elements
    B) The original iterable with transformed elements
    C) A list of transformed elements
    D) A tuple of transformed elements

14. What parameters does the map() function take?
    A) A mapping function and an iterable
    B) A single iterable
    C) A single mapping function
    D) A mapping function, followed by one or more iterables

15. In the context of the map() function, what does the mapping function do?
    A) Defines the transformation to be applied to each element
    B) Specifies the data type of the iterable
    C) Sorts the iterable elements
    D) Combines the iterable elements

16. Which of the following is true about the map() function?
    A) The mapping function can return any data type
    B) The mapping function must return a boolean
    C) The mapping function is not required
    D) The mapping function must return an integer

17. What is the syntax for using the map() function in Python?
    A) map(mapping_function, iterable)
    B) map(iterable, mapping_function)
    C) map(function, iterable)
    D) map(iterable, function)    

18. When using the map() function, what happens if the mapping function returns None for an element?
    A) The element is removed from the iterable
    B) The element remains unchanged in the iterable
    C) An error is raised
    D) None of the above

19. Can the map() function be used to transform elements from multiple iterables?
    A) Yes
    B) No

20. In Python 3, what does the map() function return by default?
    A) A map object
    B) A list of transformed elements
    C) A tuple of transformed elements
    D) A set of transformed elements

21. What is the purpose of the reversed() function in Python?
    A) To reverse the order of elements in an iterable
    B) To sort elements in an iterable
    C) To remove elements from an iterable
    D) To concatenate elements in an iterable

22. Which of the following is an iterable that can be passed to the reversed() function?
    A) Lists
    B) Strings
    C) Tuples
    D) All of the above

23. What does the reversed() function return?
    A) A new iterable containing reversed elements
    B) The original iterable with reversed elements
    C) A list of reversed elements
    D) A tuple of reversed elements

24. What parameter does the reversed() function take?
    A) An iterable
    B) A single element
    C) A number
    D) A mapping function

25. In the context of the reversed() function, what does "reversed elements" mean?
    A) The elements are in the opposite order
    B) The elements are sorted in ascending order
    C) The elements are concatenated
    D) The elements are multiplied

26. Which of the following is true about the reversed() function?
    A) The reversed elements are returned as a list
    B) The reversed elements are returned as a tuple
    C) The reversed elements are returned as an iterator
    D) The reversed elements are returned as a set

27. What is the syntax for using the reversed() function in Python?
    A) reversed(iterable)
    B) iterable.reversed()
    C) reversed(function, iterable)
    D) reversed(iterable, function)

28. When using the reversed() function, can it be applied to strings?
    A) Yes
    B) No

29. Can the reversed() function be used to reverse a dictionary?
    A) Yes
    B) No

30. In Python 3, what does the reversed() function return by default?
    A) A reversed object
    B) A list of reversed elements
    C) A tuple of reversed elements
    D) A set of reversed elements

31. What is the purpose of the sorted() function in Python?
    A) To sort elements in an iterable and return a sorted list
    B) To reverse the order of elements in an iterable
    C) To remove elements from an iterable
    D) To concatenate elements in an iterable

32. Which of the following is an iterable that can be passed to the sorted() function?
    A) Lists
    B) Strings
    C) Tuples
    D) All of the above
    
33. What does the sorted() function return?
    A) A new iterable containing sorted elements
    B) The original iterable with sorted elements
    C) A list of sorted elements
    D) A tuple of sorted elements

34. What parameters does the sorted() function take?
    A) An iterable
    B) A single element
    C) A mapping function
    D) A mapping function and an iterable

35. In the context of the sorted() function, what does "sorted elements" mean?
    A) The elements are arranged in ascending order
    B) The elements are arranged in descending order
    C) The elements are multiplied
    D) The elements are concatenated

36. Which of the following is true about the sorted() function?
    A) The sorted elements are returned as a tuple
    B) The sorted elements are returned as a set
    C) The sorted elements are returned as an iterator
    D) The sorted elements are returned as a list

37. What is the syntax for using the sorted() function in Python?
    A) sorted(iterable)
    B) iterable.sorted()
    C) sorted(function, iterable)
    D) sorted(iterable, function)

38. When using the sorted() function, can you specify a custom sorting order?
    A) Yes, by providing a custom sorting function
    B) No, the sorting order is always ascending
    C) Yes, by providing a reverse parameter
    D) No, the sorting order is always descending

39. Can the sorted() function be used to sort a dictionary based on its keys or values?
    A) Yes
    B) No

40. In Python 3, what does the sorted() function return by default?
    A) A list of sorted elements
    B) A sorted object
    C) A tuple of sorted elements
    D) A set of sorted elements
"""


from datetime import date

# -------
# - Map -
# -------


# A
def double_numbers(numbers: list) -> list:
    """Doubles each number in the list."""
    return list(map(lambda x: x * 2, numbers))
# 
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#
print(double_numbers(numbers))


# B
def celsius_to_fahrenheit(celsius_temps: list) -> list:
    """Converts each Celsius temperature to Fahrenheit."""
    return list(map(lambda c: (c * 9/5) + 32, celsius_temps))
#
celsius_temps = [0, 20, 37, 100]
#
print(celsius_to_fahrenheit(celsius_temps))


# C
def square_numbers(numbers: list) -> list:
    """Squares each number in the list."""
    return list(map(lambda x: x ** 2, numbers))
#
numbers = [1, 2, 3, 4, 5]
#
print(square_numbers(numbers))


# D
def greet_names(names: list) -> list:
    """Generates a greeting for each name in the list."""
    return list(map(lambda name: f"Hello, {name}!", names))
#
names = ["Alice", "Bob", "Charlie"]
#
print(greet_names(names))


# E
def power_series(numbers: list, exponent: int) -> list:
    """Generates a list of powers from 0 to exponent for each number."""
    return list(map(lambda x: [x ** i for i in range(exponent + 1)], numbers))
#
numbers = [2, 3, 4]
exponent = 3
#
print(power_series(numbers, exponent))


# F
def concatenate_strings(list1: list, list2: list) -> list:
    """Concatenates corresponding elements from two lists of strings."""
    return list(map(lambda x, y: x + y, list1, list2))
#
list1 = ["Hello, ", "Goodbye, ", "Welcome, "]
list2 = ["Alice", "Bob", "Charlie"]
#
print(concatenate_strings(list1, list2))


# G
def round_floats(float_list: list, decimal_places: int) -> list:
    """Rounds each float in the list to the specified number of decimal places."""
    return list(map(lambda x: round(x, decimal_places), float_list))
#
float_list = [3.14159, 2.71828, 1.61803]
decimal_places = 2
#
print(round_floats(float_list, decimal_places))


# H
def apply_discount(prices: list, discount_percentage: float) -> list:
    """Applies a discount to each price in the list."""
    return list(map(lambda price: price * (1 - discount_percentage / 100), prices))
#
prices = [100, 200, 300]
discount_percentage = 10
#
print(apply_discount(prices, discount_percentage))


# I
def encrypt_sentences(sentences: list) -> list:
    """Encrypts each sentence by shifting each character by 1 in ASCII."""
    return list(map(lambda s: ''.join(chr(ord(c) + 1) for c in s), sentences))
#
sentences = ["Hello World", "Python is fun"]
#
print(encrypt_sentences(sentences))


# J
def count_vowels(words: list) -> list:
    """Counts the number of vowels in each word."""
    vowels = "aeiouAEIOU"
    return list(map(lambda word: sum(1 for char in word if char in vowels), words))
#
words = ["hello", "world", "python", "programming"]
#
print(count_vowels(words))


# K
def string_lengths(strings: list) -> list:
    """Returns the length of each string in the list."""
    return list(map(len, strings))
#
strings = ["apple", "banana", "cherry"]
#
print(string_lengths(strings))




# ----------  
# - Filter -  
# ----------  


# A
def filter_even_numbers(numbers: list) -> list:
    """Filters and returns only even numbers from the list."""
    return list(filter(lambda x: x % 2 == 0, numbers))
#
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#
print(filter_even_numbers(numbers))


# B
def is_prime(n: int) -> bool:
    """Checks if a number is prime."""
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
#
def filter_prime_numbers(numbers: list) -> list:
    """Filters and returns only prime numbers from the list."""
    return list(filter(is_prime, numbers))
#
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# 
print(filter_prime_numbers(numbers))


# C
def filter_palindromes(words: list) -> tuple:
    """Filters and returns words that are palindromes as a tuple."""
    return tuple(filter(lambda word: word == word[::-1], words))
#
words = ["madam", "hello", "racecar", "world", "level", "radar"]
#
print(filter_palindromes(words))


# D
def filter_high_salary_employees(employees: list, threshold: float) -> list:
    """Returns employees with salary greater than the threshold."""
    return list(filter(lambda emp: emp["salary"] > threshold, employees))
#
employees = [
    {"name": "Alice", "salary": 70000}, 
    {"name": "Bob", "salary": 50000}, 
    {"name": "Charlie", "salary": 80000}
]
threshold = 60000
#
print(filter_high_salary_employees(employees, threshold))


# E
def filter_by_extension(file_names: list, extension: str) -> list:
    """Filters file names ending with a given extension."""
    return list(filter(lambda name: name.endswith(extension), file_names))
#
file_names = ["document.txt", "image.png", "notes.txt", "presentation.pptx"]
extension = ".txt"
#
print(filter_by_extension(file_names, extension))


# F
def filter_passing_students(students: dict, passing_threshold: float) -> dict:
    """Returns students with scores greater than passing threshold."""
    return dict(filter(lambda item: item[1] > passing_threshold, students.items()))
#
students = {"Alice": 85, "Bob": 55, "Charlie": 70, "David": 40}
passing_threshold = 60
#
print(filter_passing_students(students, passing_threshold))


# G
def separate_data_types(mixed_list: list) -> dict:
    """Separates integers, strings, and floats from a mixed list."""
    integers = list(filter(lambda x: isinstance(x, int), mixed_list))
    strings = list(filter(lambda x: isinstance(x, str), mixed_list))
    floats = list(filter(lambda x: isinstance(x, float), mixed_list))
    return {"integers": integers, "strings": strings, "floats": floats}
#
mixed_list = [1, "hello", 2.5, "world", 3, 4.0, "python"]
#
print(separate_data_types(mixed_list))


# H
def filter_by_user_condition(numbers: list, condition) -> list:
    """Filters numbers based on a user-defined condition function."""
    return list(filter(condition, numbers))
#
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
condition = lambda x: x > 5
#
print(filter_by_user_condition(numbers, condition))


# I
def filter_by_substring(strings: list, substring: str) -> list:
    """Filters strings containing a given substring."""
    return list(filter(lambda s: substring in s, strings))
#
strings = ["hello world", "python programming", "filter function", "map function"]
substring = "function"
#
print(filter_by_substring(strings, substring))


# J
def filter_by_character_count(strings: list, character: str, count: int) -> list:
    """Filters strings containing the given character at least 'count' times."""
    return list(filter(lambda s: s.count(character) >= count, strings))
#
strings = ["hello", "banana", "apple", "cherry", "avocado"]
character = "a"
count = 2
#
print(filter_by_character_count(strings, character, count))


# K
def filter_by_math_function_prime(numbers: list, math_function) -> list:
    """Applies a math function to numbers and returns results that are prime."""
    def is_prime(n: int) -> bool:
        if n <= 1:
            return False
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False
        return True
    return list(filter(lambda x: is_prime(math_function(x)), numbers))
#
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
math_function = lambda x: x ** 2
#
print(filter_by_math_function_prime(numbers, math_function))


# L
def filter_dates_in_range(dates: list, start_date: date, end_date: date) -> list:
    """Filters dates that fall within the given range [start_date, end_date]."""
    return list(filter(lambda d: start_date <= d <= end_date, dates))
#
dates = [date(2022, 1, 1), date(2022, 6, 15), date(2023, 3, 10), date(2023, 12, 25)]
start_date = date(2022, 5, 1)
end_date = date(2023, 5, 1)
#
print(filter_dates_in_range(dates, start_date, end_date))


# M
def filter_cities_by_country(cities: list, country: str) -> list:
    """Filters cities that belong to a specific country."""
    return list(filter(lambda city: city["country"] == country, cities))
#
cities = [
    {"name": "New York", "country": "USA"},
    {"name": "London", "country": "UK"},
    {"name": "Tokyo", "country": "Japan"},
    {"name": "Paris", "country": "France"}
]
#
print(filter_cities_by_country(cities, "USA"))


# N
def filter_available_products(products: list) -> list:
    """Filters products marked as available."""
    return list(filter(lambda product: product["available"], products))
#
products = [
    {"name": "Laptop", "available": True},
    {"name": "Mouse", "available": False},
    {"name": "Keyboard", "available": True},
    {"name": "Monitor", "available": False}
]
#
print(filter_available_products(products))


# O
def filter_unique_elements(elements: list) -> list:
    """Returns unique elements from the list."""
    return list(set(elements))
#
elements = [1, 2, 2, 3, 4, 4, 5]
#
print(filter_unique_elements(elements))


# P
def filter_anagrams(words: list, target_word: str) -> list:
    """Filters words that are anagrams of the target word."""
    sorted_target = sorted(target_word)
    return list(filter(lambda word: sorted(word) == sorted_target, words))
#
words = ["listen", "silent", "enlist", "hello", "world"]
target_word = "inlets"
#
print(filter_anagrams(words, target_word))


# Q
def filter_numbers_in_range(numbers: list, min_value: int, max_value: int) -> list:
    """Filters numbers within a specific range [min_value, max_value]."""
    return list(filter(lambda x: min_value <= x <= max_value, numbers))
#
numbers = [10, 25, 30, 45, 50, 60, 75]
min_value = 30
max_value = 60
#
print(filter_numbers_in_range(numbers, min_value, max_value))


# R
def filter_strings(strings, character):
    """Filters strings containing a specific character or substring."""
    return list(filter(lambda s: character in s,strings))

words = ["cat", "car", "dog", "cart", "bat"]
char = "ca"

print(filter_strings(words, char))





"""
# --------
# - Quiz -
# --------



1. What is the purpose of the filter() function in Python?
    A) To remove elements from an iterable based on a given condition

2. Which of the following data types can the filter() function be applied to?
    D) All of the above

3. What does the filter() function return?
    A) A new iterable containing filtered elements

4. Which parameter does the filter() function take?
    C) Both A and B

5. In the context of the filter() function, what does the filter function do?
    A) Defines the condition for filtering elements

6. Which of the following statements is true about the filter() function?
    C) The filter function must return a boolean

7. What is the syntax for using the filter() function in Python?
    C) filter(function, iterable)

8. When using the filter() function, what happens if the filter function returns False for an element?
    A) The element is removed from the iterable

9. Can the filter() function be used to filter elements based on multiple conditions?
    A) Yes

10. In Python 3, what does the filter() function return by default?
    A) A filter object

11. What is the purpose of the map() function in Python?
    A) To apply a given function to each item in an iterable

12. Which of the following is an iterable that can be passed to the map() function?
    D) All of the above

13. What does the map() function return?
    A) A new iterable containing transformed elements

14. What parameters does the map() function take?
    D) A mapping function, followed by one or more iterables

15. In the context of the map() function, what does the mapping function do?
    A) Defines the transformation to be applied to each element

16. Which of the following is true about the map() function?
    A) The mapping function can return any data type

17. What is the syntax for using the map() function in Python?
    A) map(mapping_function, iterable)

18. When using the map() function, what happens if the mapping function returns None for an element?
    B) The element remains unchanged in the iterable

19. Can the map() function be used to transform elements from multiple iterables?
    A) Yes

20. In Python 3, what does the map() function return by default?
    A) A map object

21. What is the purpose of the reversed() function in Python?
    A) To reverse the order of elements in an iterable

22. Which of the following is an iterable that can be passed to the reversed() function?
    D) All of the above

23. What does the reversed() function return?
    A) A new iterable containing reversed elements

24. What parameter does the reversed() function take?
    A) An iterable

25. In the context of the reversed() function, what does "reversed elements" mean?
    A) The elements are in the opposite order

26. Which of the following is true about the reversed() function?
    C) The reversed elements are returned as an iterator

27. What is the syntax for using the reversed() function in Python?
    A) reversed(iterable)

28. When using the reversed() function, can it be applied to strings?
    A) Yes

29. Can the reversed() function be used to reverse a dictionary?
    B) No

30. In Python 3, what does the reversed() function return by default?
    A) A reversed object

31. What is the purpose of the sorted() function in Python?
    A) To sort elements in an iterable and return a sorted list

32. Which of the following is an iterable that can be passed to the sorted() function?
    D) All of the above

33. What does the sorted() function return?
    C) A list of sorted elements

34. What parameters does the sorted() function take?
    A) An iterable

35. In the context of the sorted() function, what does "sorted elements" mean?
    A) The elements are arranged in ascending order

36. Which of the following is true about the sorted() function?
    D) The sorted elements are returned as a list

37. What is the syntax for using the sorted() function in Python?
    A) sorted(iterable)

38. When using the sorted() function, can you specify a custom sorting order?
    A) Yes, by providing a custom sorting function

39. Can the sorted() function be used to sort a dictionary based on its keys or values?
    A) Yes

40. In Python 3, what does the sorted() function return by default?
    A) A list of sorted elements

"""