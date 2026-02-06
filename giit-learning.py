num = int(input("Enter Your Number: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")
for i in range(2, 50):
    for j in range(2, i):
        if i % j == 0:  # Check if i is divisible by j
            break       # Not prime
    else:
        print(i, end=" "


#CODE Changes 4