

# using list comprehension

import random
import string

#length of the password
password_len=8
charValues = string.ascii_letters + string.digits + string.punctuation

password = "".join([random.choice(charValues)for i in range(password_len)])

print("your random password is :",password)