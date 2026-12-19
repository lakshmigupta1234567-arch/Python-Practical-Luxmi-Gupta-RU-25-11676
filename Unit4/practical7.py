
# Name: Luxmi Gupta
# Roll Number: RU-25-11676
# Unit: 4
# Question: 4.1
# Program: Multi-File Log Analyzer & Report Generator

from collections import Counter
from datetime import datetime

# Create sample log file
logs = [
    "2026-12-19 09:00:00 INFO Server started successfully",
    "2026-12-19 09:05:00 INFO User logged in",
    "2026-12-19 09:10:00 WARNING High memory usage",
    "2026-12-19 09:15:00 ERROR Database connection failed",
    "2026-12-19 09:20:00 INFO Server running normally",
    "2026-12-19 09:25:00 INFO User logged out",
    "2026-12-19 09:30:00 WARNING Low disk space",
    "2026-12-19 09:35:00 ERROR File not found",
    "2026-12-19 09:40:00 INFO Backup completed",
    "2026-12-19 09:45:00 INFO New user registered",
    "2026-12-19 09:50:00 WARNING CPU usage high",
    "2026-12-19 09:55:00 ERROR Network failure",
    "2026-12-19 10:00:00 INFO System updated",
    "2026-12-19 10:05:00 INFO Login successful",
    "2026-12-19 10:10:00 WARNING Slow response",
    "2026-12-19 10:15:00 ERROR Server timeout",
    "2026-12-19 10:20:00 INFO Process completed",
    "2026-12-19 10:25:00 INFO Data saved",
    "2026-12-19 10:30:00 WARNING Storage almost full",
    "2026-12-19 10:35:00 ERROR Service unavailable"
]

with open("server.log", "w") as file:
    for line in logs:
        file.write(line + "\n")

# Read log file
with open("server.log", "r") as file:
    content = file.read()

lines = content.splitlines()

# Count words and characters
total_lines = len(lines)
total_words = len(content.split())
total_characters = len(content)

# Count severity levels
info = 0
warning = 0
error = 0

for line in lines:
    if "INFO" in line:
        info += 1
    elif "WARNING" in line:
        warning += 1
    elif "ERROR" in line:
        error += 1

# Find top 5 frequent words
words = content.lower().split()
clean_words = [word.strip(".,:") for word in words]
top_words = Counter(clean_words).most_common(5)

# Display report
print("\n--- SERVER LOG REPORT ---")
print("Total Lines:", total_lines)
print("Total Words:", total_words)
print("Total Characters:", total_characters)
print("INFO:", info)
print("WARNING:", warning)
print("ERROR:", error)

print("\nTop 5 Frequent Words:")
for word, count in top_words:
    print(word, ":", count)

# Write report
with open("report.txt", "w") as file:
    file.write("SERVER LOG ANALYSIS REPORT\n")
    file.write("Total Lines: " + str(total_lines) + "\n")
    file.write("Total Words: " + str(total_words) + "\n")
    file.write("Total Characters: " + str(total_characters) + "\n")
    file.write("INFO: " + str(info) + "\n")
    file.write("WARNING: " + str(warning) + "\n")
    file.write("ERROR: " + str(error) + "\n")
    file.write("\nTop 5 Frequent Words:\n")

    for word, count in top_words:
        file.write(word + " : " + str(count) + "\n")

# Append execution time
with open("audit.txt", "a") as file:
    file.write("Executed at: " + str(datetime.now()) + "\n")

print("\nReport saved in report.txt")
print("Audit time saved in audit.txt")
