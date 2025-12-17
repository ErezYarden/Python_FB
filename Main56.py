# map() = applies a function to each item in an iterable (tuple, list, etc)
#
# map(function, iterable)


store = [("shirt", 20.00),
         ("pants", 25.00),
         ("jacket", 50.00),
         ("socks", 10.00)]

# to_euros = lambda data: (data[0], data[1] * 0.87)

# store_euros = list(map(to_euros, store))

# for i in store_euros:
#    print(i)

to_dollars = lambda dollars: (dollars[0], dollars[1] / 0.87)

store_dollars = list(map(to_dollars, store))

for i in store_dollars:
   print(i)