'''1. create a student dictionary to store a student's details:
		Name: Rahul
		Age: 20
		Branch: Computer Engineering
		
i) Display the complete dictionary.
ii) Write a program to display the student's age using the key Age.'''

student_dict = {
    "name":",rahul",
    "age": 20,
    "branch":"computer engineering"
}

print (student_dict)

for student_keys in student_dict.keys():
    print (student_keys)


'''2. Create a dictionary named products with the following data:
		'Laptop': 50000,
		'Mouse': 500,
		'Keyboard': 1000
		i) display the price of Mouse.
		ii) update price of keyboard to 1200'''

products_dict = {
        "laptop":50000,
        "mouse":500,
        "keyboard":1000
    }

products_dict["mouse"] = 500
print(products_dict)

products_dict["keyboard"] = 1200
print(products_dict)

'''3.Write a function calculate_grade() that accepts marks and returns:

	A for marks >= 90
	B for marks >= 75
	C for marks >= 50
	F for marks < 50'''

marks = float(input("Enter the marks:"))

def calculate_grade(marks):
    if marks>=90:
        return"A"
    elif marks>=70:
        return"B"
    elif marks >=50:
        return"C"
    else:
        return"F"

grade = calculate_grade(marks)

print("result:",grade)

'''4. Write a function reverse_number() that accepts an integer and returns the reversed number.'''


num = int(input("entre the no"))
def reverse_no(num):
    rev_no = 0

    while num > 0:
        digit = num % 10
        rev_no = rev_no * 10 + digit
        num = num // 10

    return rev_no

result = reverse_no(num)
print("reversed no:",result)