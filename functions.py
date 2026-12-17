#  Positional and Keyword Arguments

# Create a function student_details() that accepts rollno, name, and age and prints all details.
def student_details(rollno,name,age):
    print(rollno,name,age)
student_details(1,'Priya',21)
student_details(age=20,name='Samiksha',rollno=2)

# Create a function employee_details() that accepts eid, ename, and salary and returns the employee details.
def employee_detail(eid,ename,salary):
    print(eid,ename,salary)
employee_detail(salary=800000,eid=101,ename='Prakash')
employee_detail(102,'Jay',700000)

# Create a function addition() that accepts two numbers and returns their addition.
def addition(a,b):
    result=a+b
    print(f'addition of {a} and {b}={result}')
addition(10,10)

# Create a function student_marks() that accepts a student's name and marks in three subjects and prints the total marks
def student_marks(student_name,m1,m2,m3):
    print(f'{student_name} and marks of three subject = {m1,m2,m3}')
student_marks('Riya',88,89,90)
student_marks(m1=90,m2=70,m3=85,student_name='Samruddhi')

# Create a function product_details() that accepts pid, pname, and price and prints the details.
def product_details(pid,pname,price):
    print(pid,pname,price)
product_details(1,'Bottel',20)
product_details(price=900000,pname='laptop',pid=2)

# Create a function rectangle_area() that accepts length and width and returns the area.
def rectangle_area(length,width):
    result=length*width
    print(result)
rectangle_area(10,30)

# Create a function student_info() and call it using keyword arguments in a different order.
def student_info(sname,rollno,marks):
    print(sname,rollno,marks)
student_info(rollno=1,sname='Vedika',marks=90)
student_info(marks=80,rollno=2,sname='Samiksha')

# Create a function bank_details() that accepts account number, customer name, and balance. Call the function using both positional and keyword arguments separately
def bank_detail(account_number,customer_name,balance):
    print(account_number,customer_name,balance)
bank_detail(1122,'Vaibhav',2000000)
bank_detail(balance=90000,account_number=1133,customer_name='Samiksha')


# Default Arguments

# Create a function student_details() with city='Pune' as a default argument.
def student_details(sname,rollno,city='Pune'):
    print(sname,rollno,city)
student_details('riya',1)
student_details('samiksha',2)
student_details('samruddhi',3)

# Create a function employee_details() with city='Pune' and company='TKA' as default arguments.
def employee_details(eid,ename,city='pune',company='TKA'):
    print(eid,ename,city,company)
employee_details(101,'prakash')
employee_details(102,'Vaibhav')

#  Create a function product_details() where quantity=1 is the default value.
def product_details(pname,price,quantity=1):
    print(pname,price,quantity)
product_details('laptopn',90000)
product_details('notebook',100)
product_details('pencil',20)

# Create a function bank_account() with a default branch name 'Karve Nagar'
def bank_account(acc_number,branch='Krave Nagar'):
    print(acc_number,branch)
bank_account(1003)
bank_account(1002)

#  Create a function course_details() with a default duration of '6 Months'
def course_details(course_name,duration='6 month'):
    print(course_name,duration)
course_details('python')
course_details('Django')

#Create a function movie_details() with language='Hindi' as a default argument.
def movie_details(name,laguage='Hindi'):
    print(name,laguage)
movie_details('ramanaya')
movie_details('eetha')


# return Statement 

# Create a function that accepts two numbers and returns their addition.
def addition(num1,num2):
    result=num1+num2
    return result
print(addition(10,10))

# Create a function that accepts three numbers and returns all three numbers as a tuple.
def numbers(num1,num2,num3):
    result=num1,num2,num3
    return result
print(numbers(10,11,12))

# Create a function that accepts a student's marks and returns 'Pass' or 'Fail'.
def student_marks(marks):
    result=marks
    if result > 50:
        return 'Pass'
    else:
        return 'Fail'
print(student_marks(90))
print(student_marks(40))

# Create a function that accepts a number and returns its square and cube.
def number(num):
    result=num*2
    return result
print(number(10))
print(number(4))

#Create a function that accepts two numbers and returns addition, subtraction, multiplication, and division.
def numbers(num1,num2):
    add=num1+num2
    sub=num1-num2
    multi=num1*num2
    div=num1/num2
    return add,sub,multi,div
print(numbers(10,10))