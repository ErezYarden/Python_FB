# List comprehensions = A way to create a new list with less syntax
#                       can mimic certain lambda functions, easier to read
#                       list = [expression for item in iterable]
#                       list = [expression for item in iterable if conditional]
#                       list = [expression if/else for item in iterable]

# squares = []                # creating an empty list
# for i in range(1,11):       # creating a for loop
#     squares.append(i**2)    # define what each loop iteration should do

# print(squares)

# squares2 = [i*i for i in range(1,11)]
# print(squares2)

students_grades = [100, 90, 80, 70, 60, 50, 40, 30, 0]

# passing_students = list(filter(lambda x: x>= 60, students_grades))
# print(passing_students)

# passed_students = [i for i in students_grades if i >=60]
# print(passed_students)

passed_students = [i if i >=60 else "Failed" for i in students_grades]
print(passed_students)
