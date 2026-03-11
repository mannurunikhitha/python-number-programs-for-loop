# Check Automorphic Number or Not Using For Loop

num = int(input("Enter Number: "))
square = num * num

print("Square:", square)

if str(square).endswith(str(num)):
    print("Automorphic Number")
else:
    print("Not Automorphic Number")
