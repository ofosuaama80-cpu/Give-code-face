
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

score1 = float(input("Enter your score for Course 1: "))
score2 = float(input("Enter your score for Course 2: "))
score3 = float(input("Enter your score for Course 3: "))

if (score1 < 0 or score1 > 100 or
    score2 < 0 or score2 > 100 or
    score3 < 0 or score3 > 100):

    print("Invalid score! Scores must be between 0 and 100.")

else:
    average = (score1 + score2 + score3) / 3

    grade1 = get_grade(score1)
    grade2 = get_grade(score2)
    grade3 = get_grade(score3)

    print("\nRESULTS")

    print("Course 1:", score1)
    print("Grade:", grade1)
    if score1 >= 50:
        print("Status: PASS")
    else:
        print("Status: FAIL")

    print("\nCourse 2:", score2)
    print("Grade:", grade2)
    if score2 >= 50:
        print("Status: PASS")
    else:
        print("Status: FAIL")

    print("\nCourse 3:", score3)
    print("Grade:", grade3)
    if score3 >= 50:
        print("Status: PASS")
    else:
        print("Status: FAIL")

    print("\nAverage score:", round(average, 2))

    if score1 >= 50 and score2 >= 50 and score3 >= 50:
        print("Overall verdict: YOU PASSED ALL THREE COURSES!")
    else:
        print("Overall verdict: YOU DID NOT PASS ALL THREE COURSES.")
