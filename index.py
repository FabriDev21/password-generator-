#!/usr/bin/env python3

import string 
import random

passcode = int(input("enter how many characters your password should have: "))

character = string.ascii_letters + string.digits + string.punctuation

#print(caracter)

password = "".join(random.choice(character) for i in range(passcode))

print(password)