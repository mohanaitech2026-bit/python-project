#---------ADHAAR VALIDATION-----------#

import re

aadhaar = "2345 6789 0123"
pattern = r"^[2-9][0-9]{3}\s[0-9]{4}\s[0-9]{4}$"

if re.fullmatch(pattern, aadhaar):
    print("Valid Aadhaar")
else:
    print("Invalid Aadhaar")
