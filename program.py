# reverse a string 
# text="Automation"

# reverse = text[::-1]

# print(reverse)

#***Palindrome

# text ="madam"

# if text==text[::-1]:
#     print("palindrome")
# else:
#     print("not palindrome")

numbers=[10,20,30,40,30,40,50]

duplicates=[]

for num in numbers:
    if numbers.count(num)>1 and num not in duplicates:
        duplicates.append(num)

print(duplicates)