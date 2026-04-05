# 1. Get input
score = int(input("Please enter your score: "))

# 2. Check conditions
if score >= 90:
    print("Grade: A+")
    print("YAY, CONGRATS!")
elif score >= 80:
    # This only runs if score is LESS than 90 BUT 80 or more
    print("Grade: A")
    print("GOOD JOB")
elif score >= 70:
    print("Grade: C")
    print("MEH ITS FINE")
else:
    # 'else' never takes a condition, it's just the final backup
    print("Grade: F")
    print("BETTER LUCK NEXT TIME")

# 3. Final Output (Using an f-string)
print(f"Your final recorded score was: {score}")