#26. Convert days into years, weeks and days.

n =int(input("Enter number of days:"))

years = n // 365
r = n % 365
weeks = r // 7
r = r % 7

print(f"{n} days if {years} year/s , {weeks} week/s and {r} day/s.")