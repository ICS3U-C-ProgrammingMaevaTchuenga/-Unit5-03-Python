#!/usr/bin/env python3
# Created By: Maeva Tchuenga
# Date: 11, 02 2026
# Create a program that enters a student's grade and outputs the corresponding letter grade.
def calc_mark(level):
    # Get user input for the student's grade
    level = input("Enter the student's grade (0-100): ")

    try:
        level_float = float(level)
        if level_float < 0 or level_float > 100:
            raise ValueError("Grade must be between 0 and 100.")
        else:
            # Determine the letter grade
            if level_float >= 90:
                letter_grade = "A+"
            elif level_float >= 80:
                letter_grade = "A"
            elif level_float >= 70:
                letter_grade = "B"
            elif level_float >= 60:
                letter_grade = "C"
            elif level_float >= 50:
                letter_grade = "D"

            else:
                letter_grade = "F"

            print(f"The corresponding letter grade is: {letter_grade}")
    except ValueError as e:
        print(f"Error: {e}the user_level must be a positive number between 0 and 100.")
        return None


if __name__ == "__main__":
    calc_mark(85)  # Example value for the student's grade
