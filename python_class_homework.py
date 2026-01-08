"""
Homework Assignment: Introduction to Classes in Python

Instructions:
Create a Python program with two classes that model real-world objects. 
Each class should have attributes, methods, and a main program that demonstrates 
their functionality. Follow the steps below to complete the assignment.

Class 1: Person

Create a class named Person with the following attributes and methods:

Attributes:

name (str) - The name of the person.
age (int) - The age of the person.

Methods:

greeting(self) - A method that prints a greeting message using the person's name.
sleep(self) - A method that prints a message indicating that the person is going to sleep.

Class 2: Animal

Create a class named Animal with the following attributes and methods:

Attributes:

name (str) - The name of the animal.
age (int) - The age of the animal.
color (str) - The color of the animal
Methods:

eat(self) - A method that prints a message indicating that the animal is going to eat.
run(self) - A method that prints a message indicating that the animal is running.

Main Program:

Write a main program that demonstrates the use of the Person and Animal classes. 
Create instances of both classes and use their methods to show their behavior. 
For example, create a person and an animal, set their attributes, and call 
their appropriate methods for each of them.

Ensure that your program is well-documented and follows best practices for Python 
code formatting and style.

Quiz.
1. What is a class in Python?
    a) A class is a built-in function.
    b) A class is an instance of an object.
    c) A class is a blueprint for creating objects.
    d) A class is a reserved keyword in Python.

2. In Python, which keyword is used to define a class?
    a) class
    b) define
    c) struct
    d) object

3. How do you create an instance of a class in Python?
    a) By using the new keyword.
    b) By calling the class as a function.
    c) By using the instance keyword.
    d) By using the class name followed by parentheses.
    
4. Which of the following statements is true regarding attributes in a class?
    a) Attributes are methods defined within a class.
    b) Attributes are used to create instances of a class.
    c) Attributes are variables that store data in a class.
    d) Attributes are not allowed in Python classes.

5. Which keyword is used to access the attributes and methods of a class instance?
    a) access
    b) use
    c) this
    d) dot (.)
    
6. How do you create an instance of a class in Python?
    a) By using the new keyword.
    b) By calling the class as a function.
    
7. Which of the following statements is true regarding attributes in a class?
    a) Attributes are methods defined within a class.
    b) Attributes are variables that store data in a class.
    
8. What is an "object" in the context of classes?
    a) An instance of a class.
    b) A Python module.
    c) A function

9. What is the relationship between a class and an object in Python?
    a) A class is an instance of an object.
    b) An object is an instance of a class.
    
10. What are "attributes" in a class?
    a) Functions defined within a class.
    b) Variables that store data within a class.
    
11. In Python, how do you define a class?
    a) By using the class keyword followed by the class name and a colon.
    b) By using the def keyword followed by the class name and a colon.
"""
"""
Homework Assignment: Introduction to Classes in Python

Instructions:
Create a Python program with two classes that model real-world objects. 
Each class should have attributes, methods, and a main program that demonstrates 
their functionality. Follow the steps below to complete the assignment.

Class 1: Person

Create a class named Person with the following attributes and methods:

Attributes:

name (str) - The name of the person.
age (int) - The age of the person.

Methods:

greeting(self) - A method that prints a greeting message using the person's name.
sleep(self) - A method that prints a message indicating that the person is going to sleep.

Class 2: Animal

Create a class named Animal with the following attributes and methods:

Attributes:

name (str) - The name of the animal.
age (int) - The age of the animal.
color (str) - The color of the animal
Methods:

eat(self) - A method that prints a message indicating that the animal is going to eat.
run(self) - A method that prints a message indicating that the animal is running.

Main Program:

Write a main program that demonstrates the use of the Person and Animal classes. 
Create instances of both classes and use their methods to show their behavior. 
For example, create a person and an animal, set their attributes, and call 
their appropriate methods for each of them.

Ensure that your program is well-documented and follows best practices for Python 
code formatting and style.

Quiz.
1. What is a class in Python?
    a) A class is a built-in function.
    b) A class is an instance of an object.
    c) A class is a blueprint for creating objects.
    d) A class is a reserved keyword in Python.

2. In Python, which keyword is used to define a class?
    a) class
    b) define
    c) struct
    d) object

3. How do you create an instance of a class in Python?
    a) By using the new keyword.
    b) By calling the class as a function.
    c) By using the instance keyword.
    d) By using the class name followed by parentheses.
    
4. Which of the following statements is true regarding attributes in a class?
    a) Attributes are methods defined within a class.
    b) Attributes are used to create instances of a class.
    c) Attributes are variables that store data in a class.
    d) Attributes are not allowed in Python classes.

5. Which keyword is used to access the attributes and methods of a class instance?
    a) access
    b) use
    c) this
    d) dot (.)
    
6. How do you create an instance of a class in Python?
    a) By using the new keyword.
    b) By calling the class as a function.
    
7. Which of the following statements is true regarding attributes in a class?
    a) Attributes are methods defined within a class.
    b) Attributes are variables that store data in a class.
    
8. What is an "object" in the context of classes?
    a) An instance of a class.
    b) A Python module.
    c) A function

9. What is the relationship between a class and an object in Python?
    a) A class is an instance of an object.
    b) An object is an instance of a class.
    
10. What are "attributes" in a class?
    a) Functions defined within a class.
    b) Variables that store data within a class.
    
11. In Python, how do you define a class?
    a) By using the class keyword followed by the class name and a colon.
    b) By using the def keyword followed by the class name and a colon.
"""





# -------------------------------------
# - Introduction to Classes in Python -
# -------------------------------------


# Class 1: Person

class Person:       # Define the Person class
    def __init__(self, name: str, age: int):    # Initialize attributes
        self.name = name                        # Set the name attribute
        self.age = age                          # Set the age attribute

    def greeting(self):     # Method to print a greeting message
        print(f"Hello, my name is {self.name}.")    # Greeting message

    def sleep(self):        # Method to print a sleep message
        print(f"{self.name} is going to sleep.")    # Sleep message



human_1 = Person("Angela", 30)  # Create an instance of Person
human_1.greeting()  # Call the greeting method
human_1.sleep()     # Call the sleep method


human_2 = Person("Marcus", 25)  # Create another instance of Person
human_2.greeting()  # Call the greeting method
human_2.sleep()     # Call the sleep method



# Class 2: Animal

class Animal:           # Define the Animal class
    def __init__(self, name: str, age: int, color: str):    # Initialize attributes
        self.name = name    # Set the name attribute
        self.age = age      # Set the age attribute
        self.color = color  # Set the color attribute

    def eat(self):          # Method to print an eating message
        print(f"{self.name} is going to eat.")  # Eating message

    def run(self):        # Method to print a running message
        print(f"{self.name} is running.")   # Running message


pet_1 = Animal("Teddy", 5, "Brown") # Create an instance of Animal
pet_1.eat()     # Call the eat method
pet_1.run()     # Call the run method


pet_2 = Animal("Pluto", 3, "Black") # Create another instance of Animal
pet_2.eat()     # Call the eat method
pet_2.run()     # Call the run method





# --------
# - Quiz -
# --------
"""
1. What is a class in Python?
    c) A class is a blueprint for creating objects.

2. In Python, which keyword is used to define a class?
    a) class

3. How do you create an instance of a class in Python?
    d) By using the class name followed by parentheses.
    
4. Which of the following statements is true regarding attributes in a class?
    c) Attributes are variables that store data in a class.

5. Which keyword is used to access the attributes and methods of a class instance?
    d) dot (.)
    
6. How do you create an instance of a class in Python?
    b) By calling the class as a function.
    
7. Which of the following statements is true regarding attributes in a class?
    b) Attributes are variables that store data in a class.
    
8. What is an "object" in the context of classes?
    a) An instance of a class.

9. What is the relationship between a class and an object in Python?
    b) An object is an instance of a class.
    
10. What are "attributes" in a class?
    b) Variables that store data within a class.
    
11. In Python, how do you define a class?
    a) By using the class keyword followed by the class name and a colon.
"""
