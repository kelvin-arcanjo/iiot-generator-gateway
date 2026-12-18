high_income = False
good_credit = True
student = False


if (high_income or good_credit) and not student:
    print("Eligible")

else:
    print("Not Eligible")

# Short-circuit Evaluations --- 
# --- when one of the conditions is False, what comes after always be False  

if high_income and good_credit and not student:
    print("Eligible")

else:
    print("Not Eligible")