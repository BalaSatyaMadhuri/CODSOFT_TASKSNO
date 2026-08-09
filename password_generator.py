import random
import string

print("\n---- PASSWORD GENERATOR ----")

lower = string.ascii_lowercase
upper = string.ascii_uppercase
numbers = string.digits
special = string.punctuation

all_characters = lower + upper + numbers + special

length = int(input("\nEnter Password Length: "))

if length<4:
    print("\nPassword length must be at least 4.")
else:
    password = [random.choice(lower),random.choice(upper),random.choice(numbers),random.choice(special)]
    
    remaining= list(set(all_characters)-set(password))
    
    password = password + random.sample(remaining,length-4)

    random.shuffle(password)

    password = "".join(password)

    print("Password: ", password)

