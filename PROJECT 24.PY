#---------pan card validation----------#

import re

pan = "ABCDE1234F"
pattern = r"^[A-Z]{5}[0-9]{4}[A-Z]$"

if re.fullmatch(pattern, pan):
    print("Valid PAN")
else:
    print("Invalid PAN")
