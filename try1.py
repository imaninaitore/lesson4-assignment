#TUPLES
#TRY IT OUT
#sort numbers in assending order
numbers = [45,22,54,12,76,32,10]
print(sorted(numbers))

#get largest number
l1 = [43, 89, 67, 56, 12]
print(max(l1))

#sum
list1 = [10, 20, 30, 40, 50]
print(sum(list1))

#removing duplicates
list2 = [23, 45, 67, -10, 23, 50, -10]
print(set(list2))

# list of numbers and print index
numbers = [15, 26, 37, 48, 59]
for i in range(len(numbers)):
    print(f"Index: {i}, Element: {numbers[i]}")

student_info = {
    "name": "imani",
    "age":"18",
    "grade":"A-"
}
print(student_info)

#simple calculations from operations in a tuple
operations= ("+" ,"-","/","*")
num1=float(input("Enter the first number"))
operator = input("Enter an operator within the following choices(+,-,/,*)")
num2=float(input("Enter the second number"))

if operator == "+":
 print(f"{num1} + {num2} = {num1 + num2}")

elif operator == "-":
 print(f"{num1} - {num2} = {num1 - num2}")

elif operator == "/":
 print(f"{num1} / {num2} = {num1 / num2}")

elif operator == "*":
 print(f"{num1} * {num2} = {num1 * num2}")

else:
  ("invalid operator !")

