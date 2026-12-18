#13. Calculate the perimeter of a square.

def circle():
    r = int(input("Enter radius length:"))
    return(2*(22/7)*r)

def square():
    s = int(input("Enter side length :"))
    return(s*4)

def rectangle():
    l = int(input("Enter Length:"))
    b = int(input("Enter Breath:"))
    return(2*(l+b))

print(" -- Perimeter Calculater ---")
print("Choose the shape:")
print("1) Square")
print("2)Circle")
print('3)Rectangle')

n = int(input("Enter your choice(1/2/3):"))
if n == 1:
    print("Perimeter -",square())
elif n == 2:
    print("Perimeter -",circle())
elif n == 3:
    print("Perimeter -",rectangle())
else:
    print("Invalid input")