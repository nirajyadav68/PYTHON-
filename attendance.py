# Attendance Management in Python

# Generate roll numbers using range()
roll_numbers = list(range(1, 6))  # Roll numbers from 1 to 5
names = ["Aman", "Riya", "Sohan", "Priya", "Arjun"]

# Dictionary to store attendance (roll_no: "Present"/"Absent")
attendance = {}

# Taking attendance input
print("Mark Attendance (P for Present, A for Absent):\n")
for roll, name in zip(roll_numbers, names):
    status = input(f"Roll {roll} - {name}: ").strip().upper()
    if status == "P":
        attendance[roll] = "Present"
    else:
        attendance[roll] = "Absent"

# Show full attendance list
print("\n📋 Attendance Report:")
for roll, name in zip(roll_numbers, names):
    print(f"Roll {roll} - {name}: {attendance[roll]}")

# Find who is present
present_students = [names[i] for i, roll in enumerate(roll_numbers) if attendance[roll] == "Present"]

# Find who is absent
absent_students = [names[i] for i, roll in enumerate(roll_numbers) if attendance[roll] == "Absent"]

print("\n✅ Present Students:", present_students)
print("❌ Absent Students:", absent_students)
