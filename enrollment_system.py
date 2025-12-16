print("Feature Updated Version")
print("=== Enrollment System ===")

full_name = input("Enter Full Name:")
address = input("Enter Address:")
age = int(input("Enter Age:"))

print("\nAvailable Courses:")
print("1. BSIT")
print("2. BSCS")
print("3. BSEMC")

course_choice = input("Select course (1-3): ")

if course_choice == "1":
       course = "BSIT"
elif course_choice == "2":
       course = "BSCS"
elif course_choice == "3":
      course = "BSEMC"

else:
     course = "Unknown"

subjects = int(input("Enter number of subjects: "))
rate = 1500

total_payment = subjects * rate

print("\n=== ENROLLMENT SUMMARY ===")
print(f"Name: {full_name}")
print(f"Address: {address}")
print(f"Age: {age}")
print(f"Course: {course}")
print(f"Number of Subjects: {subjects}")
print(f"Rate per Subjects: {rate}")
print(f"Total Payment: PHP {total_payment}")


