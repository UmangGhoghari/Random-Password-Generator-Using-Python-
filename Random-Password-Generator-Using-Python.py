# random Password generator using Python : Basic : User Start Value + random Combinations of Ascii + Numbers
# instagram :@umang.66
#instagram : @thelatenightcoder

import random
import string 

user_start = input("Enter start of your password: ")  #

random_pass = random.choices(string.ascii_letters + string.digits, k = 15 )

# Join list to make it a single string
random_pass_str = ''.join(random_pass)

password = user_start + random_pass_str
print(f" Your Final Secured Generated Password is > {password}")

print("Thank You For Using Our Tool")


# random_pass_str = ''.join(random_pass)
# join NO Use List ne String ma convert Krva Mate kam Lage
