# Sort

# sort() method     = used with lists
# sort() function   = used with variables

# students = ("Squidward", "Sandy", "Patrick", "Spongebob", "Mr. Krabs")

# students.sort(reverse=True) # only for lists, not tuplets
#       sort method for lists can accept keyword arguments (there are 2 in this scenario: key & reverse)
# for i in students:
#     print(i)

# sorted_students = sorted(students)
#  # to pass keyword arguments ^, add the parameter to the variable - sorted_students = sorted(students, reverse=True)
# for i in sorted_students:
#     print(i)

# now trying it with a list of tuples
#       students = [("Squidward", "F", 60),
#                   ("Sandy", "A", 33),
#                   ("Patrick", "D", 36),
#                   ("Spongebob", "B", 20),
#                   ("Mr. Krabs", "C", 78)]

# grade = lambda grades:grades[1]
# students.sort(key=grade, reverse=True)

#       age = lambda ages:ages[2]
#       students.sort(key=age)

#       for i in students:
#           print(i)

# now trying with a tuple of tuples
students = (("Squidward", "F", 60),
            ("Sandy", "A", 33),
            ("Patrick", "D", 36),
            ("Spongebob", "B", 20),
            ("Mr. Krabs", "C", 78))

age = lambda ages:ages[2]
sorted_students = sorted(students, key=age)

for i in sorted_students:
    print(i)