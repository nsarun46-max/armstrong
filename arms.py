num = input("Enter a number: ")

sum = 0
for i in num:
    sum += int(i) ** 3

if sum == int(num):
    print("Armstrong number")
else:
    print("Not an Armstrong number")
    