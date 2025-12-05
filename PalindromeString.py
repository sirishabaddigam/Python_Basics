str = "Hello"
palindrome = True
for i in range(len(str)//2):
    if str[i] != str[len(str)-1-i]:
        palindrome = False
        break
if palindrome == True:
    print("Palindrome")
else:
    print("Not Palindrome")