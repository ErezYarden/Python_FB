# zip(*iterables) = aggregate elements from two or more iterables (list, tuples, ets, etc)
#                   creates a zip object with paired elements stored in tuples for each element

usernames = ["Dude", "Erez", "Mister"]
passwords = ["p@ssword", "abc123", "Rand0m"]

# now going to zip them together (like a zipper)

# users = dict(zip(usernames, passwords))

# print(type(users)

# for key, value in users.items():
#     print(key + ": " + value)

login_date = ["1/1/2025", "1/2/2025", "1/3/2025"]

users = list(zip(usernames, passwords, login_date))
for (key, value, date) in users:
    print(key, value, date)
