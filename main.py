
# GRADE CHECKER

print("WELCOME TO THE GRADE CHECKER")
print("----------------------------")

# Ask the user to enter three course scores
score1 = float(input("Enter your score for Course 1: "))
score2 = float(input("Enter your score for Course 2: "))
score3 = float(input("Enter your score for Course 3: "))

# Check that all scores are within the valid range
if (score1 < 0 or score1 > 100 or
    score2 < 0 or score2 > 100 or
    score3 < 0 or score3 > 100):

    print("Invalid score! Scores must be between 0 and 100.")

else:

    # Calculate the average score
    average = (score1 + score2 + score3) / 3

    # Check Course 1 grade
    if score1 >= 80:
        grade1 = "A"
    elif score1 >= 70:
        grade1 = "B"
    elif score1 >= 60:
        grade1 = "C"
    elif score1 >= 50:
        grade1 = "D"
    else:
        grade1 = "F"

    # Check Course 2 grade
    if score2 >= 80:
        grade2 = "A"
    elif score2 >= 70:
        grade2 = "B"
    elif score2 >= 60:
        grade2 = "C"
    elif score2 >= 50:
        grade2 = "D"
    else:
        grade2 = "F"

    # Check Course 3 grade
    if score3 >= 80:
        grade3 = "A"
    elif score3 >= 70:
        grade3 = "B"
    elif score3 >= 60:
        grade3 = "C"
    elif score3 >= 50:
        grade3 = "D"
    else:
        grade3 = "F"

    # Display the results
    print("\n------ COURSE RESULTS ------")

    print("Course 1:", grade1)
    if score1 >= 50:
        print("Status: PASS")
    else:
        print("Status: FAIL")

    print("Course 2:", grade2)
    if score2 >= 50:
        print("Status: PASS")
    else:
        print("Status: FAIL")

    print("Course 3:", grade3)
    if score3 >= 50:
        print("Status: PASS")
    else:
        print("Status: FAIL")

    # Display average
    print("\nAverage score:", round(average, 2))

    # Give an overall verdict
    if score1 >= 50 and score2 >= 50 and score3 >= 50:
        print("Overall verdict: YOU PASSED ALL THREE COURSES!")
    else:
        print("Overall verdict: YOU DID NOT PASS ALL THREE COURSES.")
