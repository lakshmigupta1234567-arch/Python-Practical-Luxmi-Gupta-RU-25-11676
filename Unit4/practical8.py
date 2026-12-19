
# Name: Luxmi Gupta
# Roll Number: RU-25-11676
# Unit: 4
# Question: 4.2
# Program: Structured Data ETL Pipeline

import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict

# Create CSV file
students = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Rahul", "CSE", 85, "Pass"],
    [2, "Priya", "IT", 90, "Pass"],
    [3, "Aman", "CSE", 45, "Pass"],
    [4, "Neha", "IT", 35, "Fail"],
    [5, "Ravi", "ECE", 75, "Pass"],
    [6, "Simran", "CSE", 95, "Pass"],
    [7, "Karan", "ECE", 55, "Pass"],
    [8, "Anjali", "IT", 80, "Pass"],
    [9, "Mohit", "CSE", 30, "Fail"],
    [10, "Pooja", "ECE", 88, "Pass"]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(students)

# Read CSV file
records = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["ID"] = int(row["ID"])
        row["Score"] = int(row["Score"])
        records.append(row)

# Calculate statistics
total = sum(r["Score"] for r in records)
average = total / len(records)

print("\n--- STUDENT STATISTICS ---")
print("Total Students:", len(records))
print("Average Score:", average)
print("Minimum Score:", min(r["Score"] for r in records))
print("Maximum Score:", max(r["Score"] for r in records))

# Group-wise statistics
groups = defaultdict(list)

for record in records:
    groups[record["Branch"]].append(record["Score"])

print("\nBranch Wise Average:")

for branch, scores in groups.items():
    print(branch, ":", sum(scores) / len(scores))

# Filter students with score >= 50
filtered = [r for r in records if r["Score"] >= 50]

print("\nQualified Students:")
for student in filtered:
    print(student["Name"], student["Score"])

# Export JSON
with open("students.json", "w") as file:
    json.dump(filtered, file, indent=4)

# Export XML
root = ET.Element("Students")

for student in filtered:
    student_element = ET.SubElement(root, "Student")

    for key, value in student.items():
        ET.SubElement(student_element, key).text = str(value)

tree = ET.ElementTree(root)
tree.write("students.xml", encoding="utf-8", xml_declaration=True)

# Export HTML
with open("students.html", "w") as file:
    file.write("""
    <html>
    <head>
    <title>Student Report</title>
    <style>
    table {border-collapse: collapse; width: 70%;}
    th, td {border: 1px solid black; padding: 10px;}
    th {background-color: lightblue;}
    </style>
    </head>
    <body>
    <h2>Student Performance Report</h2>
    <table>
    <tr><th>ID</th><th>Name</th><th>Branch</th>
    <th>Score</th><th>Status</th></tr>
    """)

    for student in filtered:
        file.write("<tr>")
        for value in student.values():
            file.write("<td>" + str(value) + "</td>")
        file.write("</tr>")

    file.write("</table></body></html>")

print("\nCSV, JSON, XML and HTML files created successfully!")
