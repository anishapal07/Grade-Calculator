def calculate_grade():
    print("--- Student Grade Calculator ---")
    
    try:
        # Get user input for different subjects
        math = float(input("Enter marks for Math (out of 100): "))
        science = float(input("Enter marks for Science (out of 100): "))
        english = float(input("Enter marks for English (out of 100): "))
        
        # Calculate total and percentage
        total_marks = math + science + english
        percentage = (total_marks / 300) * 100
        
        # Determine the grade using conditional statements
        if percentage >= 90:
            grade = 'A'
        elif percentage >= 80:
            grade = 'B'
        elif percentage >= 70:
            grade = 'C'
        elif percentage >= 60:
            grade = 'D'
        else:
            grade = 'F'
            
        # Display the results
        print("\n--- Results ---")
        print(f"Total Marks: {total_marks}/300")
        print(f"Percentage: {percentage:.2f}%")
        print(f"Grade: {grade}")
        
    except ValueError:
        print("Invalid input! Please enter numerical values for marks.")

# Run the program
if __name__ == "__main__":
    calculate_grade()
    