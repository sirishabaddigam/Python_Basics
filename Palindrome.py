num = 123
value = num
reverse = 0
while num != 0:
  digit = num % 10
  reverse = 10 * reverse + digit
  num = num // 10
if value == reverse:
    print(f"{value} is Palindrome Number")
else:
  print(f"{value} is Not Palindrome Number")     