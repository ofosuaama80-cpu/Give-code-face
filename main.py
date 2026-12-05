# Work out the letter grade for one score
def get_grade(score):
    if score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 50:
        return "D"
    else:
        return "F"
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
     
 # Calculate the average score
    average = (score1 + score2 + score3) / 3

    # Work out the letter grade for each course
    grade1 = get_grade(score1)
    grade2 = get_grade(score2)
    grade3 = get_grade(score3)

    # Display the results
    print("\n------ COURSE RESULTS ------")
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
