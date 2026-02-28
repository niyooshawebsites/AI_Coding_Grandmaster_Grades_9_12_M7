# Exam Eligibility Program

# Taking input from user
total_working_days = int(input("Enter total number of working days: "))
total_absent_days = int(input("Enter total number of days absent: "))

# Calculating attended days
total_present_days = total_working_days - total_absent_days

# Calculating attendance percentage
attendance_percentage = (total_present_days / total_working_days) * 100

# Display attendance percentage
print(f"Attendance Percentage: {attendance_percentage:.2f}%")

# Checking eligibility
if attendance_percentage >= 75:
    print("You are eligible to sit in the exam.")
else:
    print("You are NOT eligible to sit in the exam.")