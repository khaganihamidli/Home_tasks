"""""
=========================
=       ZIP TASKS       =
=========================

# EASY

1. Write a function that takes two lists and returns a list of tuples by zipping them together.

2. Create a function that zips three lists and prints each tuple on a separate line.

3. Write a function that zips two lists and returns a dictionary (first list as keys, second as values).

4. Create a function that accepts two lists and returns only the elements where both lists have the same index.

5. Write a function that takes two lists of numbers and returns a list of their sums using zip.

6. Write a function that zips two strings and returns a list of concatenated characters.

7. Create a function that zips a list of names with a list of ages and prints "Name is Age years old" for each pair.

8. Write a function that zips two lists and returns only the pairs where the first element is greater than the second.

9. Write a function that unzips a list of tuples into two separate lists.

10. Create a function that takes a list of tuples and prints each tuple in "key: value" format.

# MEDIUM

11. Write a function that zips multiple lists of different lengths and fills missing values with None.

12. Create a function that zips a list of students with a list of scores and returns a dictionary only for students with scores above 50.

13. Write a function that zips two lists and multiplies each paired element together.

14. Create a function that takes a list of products and a list of prices, zips them, and returns the most expensive product.

15. Write a function that zips three lists and returns a new list of tuples where the sum of elements in each tuple is even.

16. Create a function that zips a list of dates with a list of events and prints them in "Date -> Event" format.

17. Write a function that zips two lists and returns a list sorted by the second element of each tuple.

18. Create a function that zips two lists and returns a dictionary, but only includes keys where the value is not None.

19. Write a function that zips a list of names, scores, and grades and prints only the top 3 students based on scores.

20. Implement a function that zips multiple lists and returns a list of dictionaries with keys provided by a separate list.

# HARD

21. Write a function that takes multiple lists and zips them recursively into nested tuples.

22. Create a function that zips multiple lists of different lengths and returns a dictionary of lists, filling missing values with a default.

23. Write a function that zips a list of tuples with another list and merges them into a single list of dictionaries.

24. Create a function that zips multiple lists and calculates the cumulative sum of each zipped tuple.

25. Write a function that simulates a CSV reader: takes headers and multiple rows (lists), zips them, and returns a list of dictionaries.

"""




# -------------
# - ZIP TASKS -
# -------------


# EASY

# 1
def zip_two_lists(list1, list2):
    """Zips two lists into a list of tuples."""
    return list(zip(list1, list2))

list1 = [1, 2, 3]
list2 = ["a", "b", "c"]

print(zip_two_lists(list1, list2))


# 2
def zip_three_lists(list1, list2, list3):
    """Zips three lists and prints each tuple."""
    for item in zip(list1, list2, list3):
        print(item)

list1 = [1, 2, 3]
list2 = ["a", "b", "c"]
list3 = [10, 20, 30]

zip_three_lists(list1, list2, list3)


# 3
def zip_to_dict(list1, list2):
    """Zips two lists into a dictionary."""
    return dict(zip(list1, list2))

list1 = ["name", "age", "city"]
list2 = ["Alice", 30, "New York"]

print(zip_to_dict(list1, list2))


# 4
def zip_same_index(list1, list2):
    """Zips two lists into a list of tuples using elements of the same index."""
    return [(a, b) for a, b in zip(list1, list2)]

list1 = [1, 2, 3]
list2 = ["a", "b", "c"]

print(zip_same_index(list1, list2))


# 5
def zip_sum_lists(list1, list2):
    """Zips two lists and returns a list with sums of paired elements."""
    return [a + b for a, b in zip(list1, list2)]

list1 = [1, 2, 3]
list2 = [4, 5, 6]

print(zip_sum_lists(list1, list2))


# 6
def zip_strings(str1, str2):
    """Zips two strings and concatenates corresponding characters."""
    return [a + b for a, b in zip(str1, str2)]

str1 = "abc"
str2 = "123"

print(zip_strings(str1, str2))


# 7
def zip_names_ages(names, ages):
    """Zips names and ages and prints each name with its age."""
    for name, age in zip(names, ages):
        print(f"{name} is {age} years old")


names = ["Alice", "Bob", "Charlie"]
ages = [30, 25, 35]

zip_names_ages(names, ages)


# 8
def zip_greater_pairs(list1, list2):
    """Zips two lists and returns tuples where the first element is greater than the second."""
    return [(a, b) for a, b in zip(list1, list2) if a > b]

list1 = [5, 2, 8]
list2 = [3, 4, 7]

print(zip_greater_pairs(list1, list2))


# 9
def unzip_tuples(tuples_list):
    """Unzips a list of tuples into separate tuples."""
    return list(zip(*tuples_list))

tuples_list = [(1, "a"), (2, "b"), (3, "c")]

print(unzip_tuples(tuples_list))


# 10
def print_key_value(tuples_list):
    """Prints each tuple as key: value."""
    for key, value in tuples_list:
        print(f"{key}: {value}")

tuples_list = [("name", "Alice"), ("age", 30), ("city", "New York")]

print_key_value(tuples_list)


# MEDIUM

# 11
def zip_fill_none(*lists):
    """Zips lists of different lengths, filling missing values with None."""
    max_length = max(len(lst) for lst in lists)
    filled_lists = [lst + [None] * (max_length - len(lst)) for lst in lists]
    return list(zip(*filled_lists))

list1 = [1, 2, 3]
list2 = ["a", "b"]
list3 = [True, False, True, False]

result = zip_fill_none(list1, list2, list3)
print(result)


# 12
def zip_students_scores(students, scores):
    """Zips students and scores, returning only those with score above 50."""
    return {student: score for student, score in zip(students, scores) if score > 50}

students = ["Alice", "Bob", "Charlie"]
scores = [60, 45, 75]
result = zip_students_scores(students, scores)

print(result)


# 13
def zip_multiply_lists(list1, list2):
    """Zips two lists and multiplies paired elements."""
    return [a * b for a, b in zip(list1, list2)]

list1 = [1, 2, 3]
list2 = [4, 5, 6]

print(zip_multiply_lists(list1, list2))


# 14
def most_expensive_product(products, prices):
    """Returns the product with the highest price."""
    combined = list(zip(products, prices))
    
    max_price = 0
    expensive_product = ""

    for product, price in combined:

        if price > max_price:
            max_price = price
            expensive_product = product
    
    return expensive_product

products = ["apple", "banana", "cherry"]
prices = [1.2, 0.5, 2.5]

print(most_expensive_product(products, prices))


# 15
def zip_even_sum(list1, list2, list3):
    """Zips three lists and returns tuples whose sum is even."""
    result = []
    for a, b, c in zip(list1, list2, list3):
        if (a + b + c) % 2 == 0:
            result.append((a, b, c))
    return result

list1 = [1, 2, 3, 4]
list2 = [5, 6, 7, 8]
list3 = [9, 10, 11, 12]

print(zip_even_sum(list1, list2, list3))


# 16
def zip_dates_events(dates, events):
    """Zips dates and events and prints them in 'date -> event' format."""
    for date, event in zip(dates, events):
        print(f"{date} -> {event}")

dates = ["2026-01-01", "2026-02-14", "2026-12-25"]
events = ["New Year", "Valentine's Day", "Christmas"]

zip_dates_events(dates, events)


# 17
def zip_sort_by_second(list1, list2):
    """Zips two lists and sorts by the second element of each tuple."""
    zipped = list(zip(list1, list2))
    return sorted(zipped, key=lambda x: x[1])

list1 = [1, 3, 2]
list2 = [30, 10, 20]

print(zip_sort_by_second(list1, list2))


# 18
def zip_dict_exclude_none(list1, list2):
    """Zips two lists into a dictionary, excluding None values."""
    result = {}
    for key, value in zip(list1, list2):
        if value is not None:
            result[key] = value
    return result

list1 = ["a", "b", "c"]
list2 = [1, None, 3]

print(zip_dict_exclude_none(list1, list2))


# 19
def top_students(names, scores, grades):
    """Prints the top 3 students by score from names, scores, and grades."""
    combined = list(zip(names, scores, grades))
    sorted_combined = sorted(combined, key=lambda x: x[1], reverse=True)
    top_3 = sorted_combined[:3]
    
    for name, score, grade in top_3:
        print(f"{name}: Score: {score}, Grade: {grade}")

names = ["Alice", "Bob", "Charlie", "David", "Eva"]
scores = [85, 92, 78, 90, 88]
grades = ["A", "A+", "B", "A", "B+"]

top_students(names, scores, grades)


# 20
def zip_to_dicts(keys, *lists):
    """Zips multiple lists with keys and returns a list of dictionaries."""
    result = []
    for values in zip(*lists):
        result.append({key: value for key, value in zip(keys, values)})
    return result

keys = ["name", "age", "city"]
list1 = ["Alice", "Bob"]
list2 = [30, 25]
list3 = ["New York", "Los Angeles"]

print(zip_to_dicts(keys, list1, list2, list3))


# HARD

# 21
def recursive_zip(*lists):
    """Recursively zips multiple lists into nested tuples."""
    if len(lists) == 1:
        return lists[0]
    else:
        return tuple(recursive_zip(*[list(t) for t in zip(*lists)]))
    
list1 = [1, 2]
list2 = ["a", "b"]
list3 = [True, False]

print(recursive_zip(list1, list2, list3))


# 22
def zip_fill_default(default, *lists):
    """Zips lists of different lengths, filling missing elements with a default value and returning a dictionary."""
    max_length = max(len(lst) for lst in lists)
    filled_lists = [lst + [default] * (max_length - len(lst)) for lst in lists]
    result = {}
    for i, lst in enumerate(filled_lists):
        result[f"list {i}"] = lst
    return result

list1 = [1, 2]
list2 = ["a", "b", "c"]
print(zip_fill_default("N/A", list1, list2))


# 23
def zip_tuples_to_dicts(tuples_list, values):
    """Converts a list of tuples and corresponding values into a list of dictionaries with indexed keys."""
    result = []
    for tpl, value in zip(tuples_list, values):
        dict = {f"key {i}": v for i, v in enumerate(tpl)}
        dict["value"] = value
        result.append(dict)
    return result

tuples_list = [(1, "a"), (2, "b"), (3, "c")]
values = [10, 20, 30]

print(zip_tuples_to_dicts(tuples_list, values))


# 24
def zip_cumulative_sum(*lists):
    """Zips multiple lists and returns a list of cumulative sums of paired elements."""
    result = []
    for items in zip(*lists):
        cumulative_sum = sum(items)
        result.append(cumulative_sum)
    return result

list1 = [1, 2, 3]
list2 = [4, 5, 6]
list3 = [7, 8, 9]

print(zip_cumulative_sum(list1, list2, list3))


# 25
def csv_reader(headers, *rows):
    """Simulates a CSV reader: zips headers with rows and returns a list of dictionaries."""
    result = []
    for row in rows:
        result.append({header: value for header, value in zip(headers, row)})
    return result

headers = ["Name", "Age", "City"]
row1 = ["Alice", 30, "New York"]
row2 = ["Bob", 25, "Los Angeles"]
row3 = ["Charlie", 35, "Chicago"]

print(csv_reader(headers, row1, row2, row3))
