# AYASHA MARGAUX L. MUSCARA
# 8 -   SAMPAGUITA
# 9/17/26
# student id checker

import re

ID = input("Enter Student ID: ")

pattern = r"\d{4}-\d{4}"

if re.fullmatch(pattern, ID):
    print("Valid Student ID")
else:
    print("Invalid Student ID")