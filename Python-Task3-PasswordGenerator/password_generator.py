import random
import string
print("=====RANDOM PASSWORD GENERATOR=====")
length=int(input("Enter Password Length:"))
if length<=0:
    print("Please Enter a Valid Password Length")
else:
    characters=string.ascii_letters+string.digits+string.punctuation
    password=""
    for i in range(length):
        password+=random.choice(characters)
    print("Generated Password:",password)
