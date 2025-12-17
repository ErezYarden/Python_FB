# time module

import time

# EPOCH = A date and time from which a computer measures system time
print(time.ctime(0)) # Finding my own EPOCH
# ctime - can convert a time expressed in seconds since epoch into a readable string

# print(time.ctime(1000000))

time.time()
print(time.time()) # returns the current seconds since epoch

print(time.ctime(time.time())) # prints the current date and time, 1 of 2 ways

time_object = time.localtime()
print(time_object) # Year, Month, Day, Hour, Minute, Second, Day of the Week, Day of the Year, Daylight Savings

local_time = time.strftime("%B %d %Y %H:%M:%S", time_object) # Only accepts certain directives in the format
        # %a - abbr day name (mon, tues, wed, etc)
        # %A - Full day name (Monday, Tuesday, etc)
        # %b - abbr month name (Jan, Feb, Mar, etc)
        # %B - Full month name (January, February, etc)
        # %c - Appropriate date and time representation
        # %d - Day of the month as a decimal number
        # %H - Hour as a decimal number (24 Hour Clock)
        # %I - Hour as a decimal number (12 Hour Clock)
        # %j - Day of the year as a decimal number
        # %m - Month as a decimal number
        # %M - Minute as a decimal number
        # %p - Equivalent of either AM or PM
        # %S - Second as a decimal number
        # %U - Week number of the year (Sunday as the first day of the week)
        # %w - Weekday as a decimal number
        # %W - Week number of the year (Monday as the first day of the week)
        # %x - Appropriate Date Representation
        # %X - Appropriate Time Representation
        # %y - Year without century as a decimal number
        # %Y - Year with century as a decimal number
        # %z - Time Zone difference from UTC/GMT
        # %Z - Time Zone Name
        # %% - A literal % Character
print(local_time)

time_string = "19 July, 2003"
time_object_2 = time.strptime(time_string, "%d %B, %Y")
print(time_object_2)

time_tuple = (2025, 1, 7, 13, 0, 0, 0, 0, 0)
time_string = time.asctime(time_tuple)
print(time_string) # asctime() will convert into a readable string

time_tuple_2 = (2025, 1, 6, 19, 0, 0, 0, 0, 0)
time_string = time.mktime(time_tuple_2)
print(time_string) # seconds since epoch


