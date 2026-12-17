# *args - Variable Number of Arguments 

#  Create a function using *args to accept any number of integers and return them as a tuple.
def number(*args):
    return args
print(number(1,2,3,4,5))

#  Create a function using *args to calculate the sum of any number of values.
def add_numbers(*args):
    total = 0
    for num in args:
        total = total + num
    return total
print(add_numbers(100, 200))
print(add_numbers(10, 20, 30, 40))

# Create a function using *args to find the maximum number.
def find_max(*args):
    # Handle the case where no numbers are passed
    if not args:
        return None
    largest = args[0]
    for num in args:
        if num > largest:
            largest = num
    return largest
print(find_max(15, 42, 8, 99, 23))

# Create a function using *args to find the minimum number
def find_min(*args):
    if not args:
        return None
    smallest = args[0]
    for num in args:
        if num < smallest:
            smallest = num
    return smallest
print(find_min(45, 12, 89, 5, 30))  

# . Create a function using *args to calculate the average of all numbers.
def calculate_average(*args):
    if not args:
        return 0
    return sum(args) / len(args)
print(calculate_average(10, 20, 30, 40)) 

# Create a function using *args to print all student names passed to the function.
def print_students(*args):
    for name in args:
        print(name)
print_students("Raj", "Priya", "Vedika", "Amit")

# Create a function using *args that counts how many values are passed to the function.
def count_values(*args):
    return len(args)
print(count_values(10, "hello", True, 99, 5.5))  # Output: 5

#  Create a function using *args that returns all even numbers from the given arguments.
def get_even_numbers(*args):
    evens = []
    for num in args:
        if num % 2 == 0:
            evens.append(num)
    return evens
print(get_even_numbers(1, 2, 3, 4, 5, 6, 7, 8)) 


#  **kwargs - Keyword Variable Arguments

# Create a function using **kwargs to accept student details and return them as a dictionary.
def student_details(**kwargs):
    return kwargs
print(student_details(name="Vedika", rollno=101, marks=92))

# Create a function using **kwargs to accept employee information such as eid, ename, salary, and city.
def employee_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")
employee_info(eid=501, ename="Raj", salary=65000, city="Pune")

# Create a function using **kwargs to print all key-value pairs
def show_pairs(**kwargs):
    for key, value in kwargs.items():
        print(key, "->", value)
show_pairs(subject="Python", topic="kwargs", level="Beginner")

#Create a function using **kwargs to accept product details.
def product_details(**kwargs):
    print("Product Information:")
    for key, value in kwargs.items():
        print(f"- {key}: {value}")
product_details(name="Laptop", brand="Dell", price=55000, in_stock=True)

#Create a function using **kwargs to accept bank customer details.
def bank_customer(**kwargs):
    print("Customer Record:")
    for key, value in kwargs.items():
        print(f"{key.capitalize()}: {value}")
bank_customer(account_no=987654321, name="Priya", branch="Pune", balance=25000)

def bank_customer(**kwargs):
    print("Customer Record:")
    for key, value in kwargs.items():
        print(f"{key.capitalize()}: {value}")
bank_customer(account_no=987654321, name="Priya", branch="Pune", balance=25000)

# Create a function that prints 'Task Started', returns the **kwargs dictionary, and observe whether the code after return executes.
def task_demo(**kwargs):
    print("Task Started")
    return kwargs
result = task_demo(task="Data Backup", status="Pending")
print(result)

#  Create a function using **kwargs and count the total number of key-value pairs received.
def count_kwargs(**kwargs):
    return len(kwargs)
print(count_kwargs(a=10, b=20, c=30, d=40))


#Recursive Functions

#Create a recursive function to print numbers from 10 to 1.
def number(n):
    if n < 1:
        return
    print(n)
    number(n-1)
number(10)

#. Create a recursive function to print numbers from 1 to 10
def number(n):
    if n < 1:
        return
    number(n-1)
    print(n)
number(10)

# Create a recursive function to calculate the sum of the first n natural numbers.
def sum(n):
    if n <=1:
        return n
    return n + sum(n-1)
result=sum(5)
print(result)

# Create a recursive function to calculate the factorial of a number.
def fact(n):
    if n == 0 or n == 1:
        return 1
    return n * fact(n-1)
result=fact(5)
print(result)