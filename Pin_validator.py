# AYASHA MARGAUX L. MUSCARA
# 8 -   SAMPAGUITA
# 9/17/26
# pin validator

pin = input("Enter your 6-digit PIN: ")

if len(pin) == 6:
    print("Valid length.")
else:
    print("Invalid PIN. Enter exactly 6 digits.")