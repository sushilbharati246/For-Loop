# 1. Write a Python script using a for loop and the range() function to iterate through the numbers from 1 up to and including 5.
# Inside the loop, check if each number is even or odd, and then print the result in the format: "Number X is [even/odd]."
# Output
# Number 1 is odd.
# Number 2 is even.
# Number 3 is odd.
# Number 4 is even.
# Number 5 is odd.
for num in range(1, 6):
    if num % 2 == 0:
        print(f"Number {num} is even.")
    else:
        print(f"Number {num} is odd.")

# 2. Write a Python script that uses a for loop to calculate the sum of all elements in the given list.
# list = [10,20,30,40]
# Your script must
# Initialize a variable to keep track of the running total.
# Iterate through the data list using a for loop.
# Inside the loop, print the value currently being added and the new running total.
# Finally, print the total sum after the loop finishes.
# Added 10. Running total is 10.
# Added 20. Running total is 30.
# Added 30. Running total is 60.
# Added 40. Running total is 100.
# ------------------------------
# Total Sum: 100
data = [10, 20, 30, 40]
total_sum = 0
for value in data:
    total_sum += value
    print(f"Added {value}. Running total is {total_sum}.")

print(f"Total Sum: {total_sum}")

# 3. Write a program that uses a for loop to iterate through the list student_names = ["Ram", "Hari", "Sita"] and
#  prints a personalized message for each student in the format 'Hi [Name], your course approval is ready!'.
#  Include the header ' --- Email Greetings Generated ---' before the loop.
student_names = ["Ram", "Hari", "Sita"]
print("--- Email Greetings Generated ---")
for name in student_names:
    print(f"Hi {name}, your course approval is ready!")

# 4. write a program that iterates through the list of chapter page counts [45, 30, 50, 40] and (starting the count at 1)
#  to print a message for each chapter in the format: 'Chapter [Number] has [Pages] pages.'. 
# Include the header '--- Book Chapter Summary ---'."
page_counts = [45, 30, 50, 40]
print("--- Book Chapter Summary ---")
for i, pages in enumerate(page_counts, start=1):
    print(f"Chapter {i} has {pages} pages.")

# 5. Write a Python script to calculate the product (multiplication) of all numeric elements in a given list. given list=[4,5,3,2]
numbers = [4, 5, 3, 2]
product = 1
for n in numbers:
    product *= n
print("Product:", product)

# 6. multiplication table of a given number. number= 11
num = 11
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

# 7. reverse a list given list = [3,2,1,4,5]
my_list = [3, 2, 1, 4, 5]
reversed_list = []
for i in range(len(my_list) - 1, -1, -1):
    reversed_list.append(my_list[i])
print(reversed_list)

# 8.  You have two lists of numbers, and you need to find out which numbers appear in both lists. 
# Given two lists of numbers [1,2,3,4,5] and [3,4,5,6,7] write a for  loop to find the common elements.
list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]
common_elements = []
for num in list1:
    if num in list2:
        common_elements.append(num)
print("Common elements:", common_elements)

# 9. Given list is lst=[1,2,3,4] but print 1 and 4 only with indexing use loop
lst = [1, 2, 3, 4]
for i in range(len(lst)):
    if i == 0 or i == 3:
        print(lst[i])

# 10.  Write a program that removes all vowels (a, e, i, o, u) from a string.
input_string = str(input("Enter a string: "))
vowels = "aeiouAEIOU"
result = ""
for char in input_string:
    if char not in vowels:
        result += char
print("String after removing vowels:", result)

# 11.  Write a program that counts the total number of vowels and consonants in a given sentence, ignoring spaces and special characters. 
# given input: 
# 'Loops are Fun'
# expected Output:
# vowels: 5
# consonants: 7 
sentence = "Loops are Fun"
vowels = "aeiouAEIOU"
vowel_count = 0
consonant_count = 0

for char in sentence:
    if char.isalpha():
        if char in vowels:
            vowel_count += 1
        else:
            consonant_count += 1
print("vowels:", vowel_count)
print("consonants:", consonant_count)

# 12. Given list is [1,2,3,4,5] separate the elements into odd and even categories.
numbers = [1, 2, 3, 4, 5]
odd_numbers = []
even_numbers = []

for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)
    else:
        odd_numbers.append(num)

print("Odd numbers:", odd_numbers)
print("Even numbers:", even_numbers)

# 13. Write a program to determine whether a given number is a prime number.
num = int(input("Enter a number: "))
if num > 1:
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            print(num, "is not a prime number.")
            break
    else:
        print(num, "is a prime number.")

# 14. Given list is [1,2,3,4,"a","b"] append each elements datatypes to separate lists.
my_list = [1, 2, 3, 4, "a", "b"]
integers = []
strings = []
for item in my_list:
    if isinstance(item, int):
        integers.append(item)
    elif isinstance(item, str):
        strings.append(item)

print("Integers:", integers)
print("Strings:", strings)

# 15. Python program that accepts a string and calculate the number of digits and letters
input_string = input("Enter a string: ")
digit_count = 0
letter_count = 0
for char in input_string:
    if char.isdigit():
        digit_count += 1
    elif char.isalpha():
        letter_count += 1

print("Digits:", digit_count)
print("Letters:", letter_count)

# 16. Python program to check the validity of username and password input by users
username = input("Enter username: ")
password = input("Enter password: ")
if len(username) >= 5 and len(password) >= 8:
    print("Username and password are valid.")
else:
    print("Username must be at least 5 characters and password must be at least 8 characters long.")

# 17. program to print the given number is odd or even
num = int(input("Enter a number: "))
if num % 2 == 0:
    print(num, "is even.")
else:
    print(num, "is odd.")

# 18. factorial of a given number
num = int(input("Enter a number: "))
factorial = 1
for i in range(1, num + 1):
    factorial *= i
print("Factorial:", factorial)

# 19. Print multiplication table of  1,2,3,4,5,6,7,8 
for num in range(1, 9):
    print(f"Multiplication Table of {num}:")
    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")
    print() 

# 20. Given list is lst=[1,2,3,4] but print 1 and 2 only
lst = [1, 2, 3, 4]
for i in lst:
    if i == 1 or i == 2:
        print(i)

# 21. Python program to calculate the sum of all the odd numbers within the given range.
total_sum = 0
for num in range(1, 101):
    if num % 2 != 0:
        total_sum += num
print("Sum of odd numbers:", total_sum)

# 22. Python program to calculate the sum of all the even numbers within the given range.
total_sum = 0
for num in range(1, 101):
    if num % 2 == 0:
        total_sum += num
print("Sum of even numbers:", total_sum)

# 23. Python program to count the space of a given string
input_string = input("Enter a string: ")
space_count = 0
for char in input_string:
    if char == " ":
        space_count += 1
print("Number of spaces:", space_count)

# 24. given list is [1,2,3,4] but expected output is [1,8,27,64]
lst = [1, 2, 3, 4]
cubed_list = []
for num in lst:
    cubed_list.append(num ** 3)
print("Cubed list:", cubed_list)

# 25. reverse of a string a="programming". 
a = "programming"
reversed_string = ""
for char in a:
    reversed_string = char + reversed_string
print("Reversed string:", reversed_string)

# 26. Place a break statement in the for loop so that it prints from 0 to 7 only (including 7). Given range(50)
for i in range(50):
    if i > 7:
        break
    print(i)

# 27. Write a for loop that iterates through a string and prints every letter.
input_string = input("Enter a string: ")
for char in input_string:
    print(char) 

# 28. Write a for loop which print "Hello!, " plus each name in the list. i.e.: "Hello!, Ram". Hint a=["ram","shyam",1,2] 
# expected output:  Hello!ram Hello!shyam
names = ["ram", "shyam", 1, 2]
for name in names:
    if isinstance(name, str):
        print("Hello!" + name)

# 29. Using a for loop and .append() method append each item with a Dr. prefix to the lst. Hint a=["ram","shyam"]
#  expected output:  ['Dr.ram', 'Dr.shyam','Dr.1','Dr.2']
a = ["ram", "shyam", 1, 2]
prefixed_list = []
for item in a:
    prefixed_list.append("Dr." + str(item))
print("Prefixed list:", prefixed_list)

# 30. Write a for loop which appends the square of each number to the new list.
numbers = [1, 2, 3, 4, 5]
squared_list = []
for num in numbers:
    squared_list.append(num ** 2)
print("Squared list:", squared_list)

# 31. Write a for loop using an if statement, that appends each number to the new list if it's positive. given lst1=[111, 32, -9, -45, -17, 9, 85, -10]
lst1 = [111, 32, -9, -45, -17, 9, 85, -10]
positive_list = []
for num in lst1:
    if num > 0:
        positive_list.append(num)
print("Positive numbers:", positive_list)

# 32. Write a Python program that prints all the numbers from 0 to 6 except 3 and 6. given list=[0,1,2,3,4,5,6]
list = [0, 1, 2, 3, 4, 5, 6]
for num in list:
    if num != 3 and num != 6:
        print(num)

# 33. Write a for loop which appends the type of each element in the first list to the second list.
lst1 = [111, 32, -9, -45, -17, 9, 85, -10]
types_list = []
for item in lst1:
    types_list.append(type(item))
print("Types list:", types_list)

# 34. Use else block to display a message “Done” after successful execution of for loop.
for i in range(5):
    print(i)
else:
    print("Done")

# 35. Write a for loop statement to print the following series: 
# 105 98 -------7
for i in range(105, 0, -7):
    print(i)

# 36. removal bad characters from the given string. Given bad_chars = [';', ':', '!', "*"], string = "py;th* o:n ! ;py * t*h:o !n". 
#  Expected output = pythonpython
bad_chars = [';', ':', '!', "*"]
string = "py;th* o:n ! ;py * t*h:o !n"
for char in bad_chars:
    string = string.replace(char, "")
print("Cleaned string:", string)

# 37. Python program to count the number of even and odd numbers from a series of numbers.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_count = 0
odd_count = 0
for num in numbers:
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1
print("Even numbers:", even_count)
print("Odd numbers:", odd_count)

# 38. Write a for loop to find the sum of all multiples of 3 or 5 below a given number range from 3 to 99.
total_sum = 0
for num in range(3, 100):
    if num % 3 == 0 or num % 5 == 0:
        total_sum += num
print("Sum of multiples of 3 or 5:", total_sum)

# 39. Write a for loop to find the sum of even and odd numbers separately in a range from 1 to 100.
even_sum = 0
odd_sum = 0
for num in range(1, 101):
    if num % 2 == 0:
        even_sum += num
    else:
        odd_sum += num
print("Sum of even numbers:", even_sum)
print("Sum of odd numbers:", odd_sum)

# 40. Given a list of numbers, use a loop to count how many times a specific number appears. 
#list1 = [10,20,10,30,10,40,50]
#target = 10
list1 = [10, 20, 10, 30, 10, 40, 50]
target = 10
count = 0
for num in list1:
    if num == target:
        count += 1
print(f"The number {target} appears {count} times in the list.")