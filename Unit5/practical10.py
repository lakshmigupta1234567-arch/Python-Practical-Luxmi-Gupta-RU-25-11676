# Name: Luxmi Gupta
# Roll Number: RU-25-11676
# Unit: 5
# Question: 5.2


import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create student dataset
data = {
    "Name": [
        "Aman", "Riya", "Rahul", "Priya", "Neha",
        "Rohit", "Anjali", "Karan", "Pooja", "Arjun",
        "Simran", "Vikas", "Sneha", "Aakash", "Meena",
        "Ravi", "Isha", "Varun", "Kavya", "Mohit"
    ],
    "Python": [85, 90, 70, 95, 60, 75, 88, 55, 92, 68,
               80, 72, 96, 65, 78, 83, 91, 58, 87, 74],
    "Java": [80, 88, 65, 92, 55, 70, 85, 60, 90, 72,
             78, 68, 94, 62, 75, 80, 89, 57, 84, 71],
    "Maths": [75, 92, 68, 90, 58, 80, 85, 62, 95, 70,
              82, 65, 93, 60, 77, 86, 88, 55, 89, 73],
    "English": [88, 85, 72, 94, 65, 78, 90, 58, 87, 75,
                80, 70, 96, 68, 82, 84, 91, 60, 86, 76],
    "Science": [82, 89, 66, 91, 62, 76, 87, 55, 93, 71,
                79, 69, 95, 64, 80, 85, 90, 59, 88, 74]
}

df = pd.DataFrame(data)

# Step 2: Calculate total and percentage
subjects = ["Python", "Java", "Maths", "English", "Science"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

# Step 3: Assign grades
def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

print("Student Performance Report:")
print(df)

# Step 4: Calculate average marks per subject
average_marks = df[subjects].mean()

# Chart 1: Bar Chart
plt.figure(figsize=(8, 5))

bars = plt.bar(
    subjects,
    average_marks,
    label="Average Marks"
)

plt.bar_label(bars, fmt="%.1f")
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.legend()
plt.grid(axis="y")
plt.savefig("subject_average.png", dpi=300)
plt.show()

# Chart 2: Pie Chart
grade_count = df["Grade"].value_counts()

explode = [0.1 if value == grade_count.max() else 0
           for value in grade_count]

plt.figure(figsize=(7, 7))

plt.pie(
    grade_count,
    labels=grade_count.index,
    autopct="%1.1f%%",
    explode=explode,
    startangle=90
)

plt.title("Student Grade Distribution")
plt.savefig("grade_distribution.png", dpi=300)
plt.show()

# Chart 3: Histogram
plt.figure(figsize=(8, 5))

plt.hist(
    df["Percentage"],
    bins=5,
    edgecolor="black",
    label="Student Percentage"
)

plt.title("Student Performance Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.legend()
plt.grid(axis="y")
plt.savefig("performance_histogram.png", dpi=300)
plt.show()

# Step 5: Save final report
df.to_csv("student_performance_report.csv", index=False)

print("\nAll charts and report saved successfully!")
