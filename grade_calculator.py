# This program is a simple grade calculator.
# It asks for a student's name and four test scores.
# It calculates the average of the scores and determines the letter grade.
# It can do this for multiple students, based on user input.

def calculate_average(score1, score2, score3, score4):
    # Add four scores and divide by 4 to get average
    average = (score1 + score2 + score3 + score4) / 4
    return average

def determine_letter_grade(average):
    # Decide the letter grade based on average
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"

def display_grade_info(name, average, letter_grade):
    # Show the student's name, average, and grade
    print()
    print("Student:", name)
    print("Average:", round(average, 1))
    print("Letter Grade:", letter_grade)
    print("-------------------------")

def get_valid_score(prompt):
    while True:
        score = input(prompt)
        # Check if score is a number
        if score.isdigit():
            score = int(score)
            # Check if score is between 0 and 100
            if 0 <= score <= 100:
                return score
            else:
                print("Score must be 0 to 100. Try again.")
        else:
            print("Please enter a valid number.")

def main():
    print("Grade Calculator")
    print("====================")

    # Get number of students
    while True:
        students = input("How many students do you want to process? ")
        if students.isdigit() and int(students) > 0:
            students = int(students)
            break
        else:
            print("Enter a positive number.")

    for i in range(1, students + 1):
        print()
        print("Student #", i)
        name = input("Enter student name: ")

        # Get four scores
        score1 = get_valid_score("Enter test score 1: ")
        score2 = get_valid_score("Enter test score 2: ")
        score3 = get_valid_score("Enter test score 3: ")
        score4 = get_valid_score("Enter test score 4: ")

        # Calculate average and letter grade
        avg = calculate_average(score1, score2, score3, score4)
        grade = determine_letter_grade(avg)

        # Show results
        display_grade_info(name, avg, grade)

if __name__ == "__main__":
    main()
