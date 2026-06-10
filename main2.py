lower = int(input("ENTER A LOWER RANGE NUMBER: "))
upper = int(input("ENTER AN UPPER RANGE NUMBER: "))

print("THE PRIME NUMBERS FROM ", lower, " TO ", upper, " ARE: ")
for num in range (lower, upper + 1):

    if num > 1:
        for i in range (2 , num):
            if (num % i) == 0:
                break

        else:
            print(num)