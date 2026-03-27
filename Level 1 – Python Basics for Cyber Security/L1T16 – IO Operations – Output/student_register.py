# Practical Task

# User inputs the number of students
students_num = int(input("Enter number of students: "))

# Open & create file in write mode
with open("reg_form.txt", "w") as file:
    
    # Text document heading
    file.write("Exam Venue Attendance Register\n\n")
    
    # for-loop to loop through students
    for i in range(students_num):
        
        # Input for student ID
        student_id = input(f"Enter ID for student {i + 1}: ")
        
        # Student ID and dotted lines
        file.write(f"Student ID: {student_id}\n")
        file.write("Signature: " + "." * 30 + "\n")

# File Creation confirming message
print("reg_form.txt file created successfully.")