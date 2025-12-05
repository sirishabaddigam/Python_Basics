# Check if a number is Armstrong number
# Armstrong number: sum of its own digits^power = number itself
num = 153
order = len(str(num))
sum_val = 0

for digit in str(num):
    sum_val += int(digit) ** order

if sum_val == num:
    print(num, "is an Armstrong number")
else:
    print(num, "is NOT an Armstrong number")
