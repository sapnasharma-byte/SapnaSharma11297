
import re
from collections import Counter
from datetime import datetime

# 1. Generate sample server log file
logs = [
    "2026-12-20 09:00:01 INFO Server started successfully",
    "2026-12-20 09:01:10 INFO User logged in",
    "2026-12-20 09:02:15 WARNING High memory usage detected",
    "2026-12-20 09:03:20 ERROR Database connection failed",
    "2026-12-20 09:04:30 INFO Request processed successfully",
    "2026-12-20 09:05:40 INFO User logged in",
    "2026-12-20 09:06:50 WARNING Disk space is low",
    "2026-12-20 09:07:10 ERROR File not found",
    "2026-12-20 09:08:20 INFO Server running normally",
    "2026-12-20 09:09:30 INFO Request processed successfully",
    "2026-12-20 09:10:40 WARNING High memory usage detected",
    "2026-12-20 09:11:50 ERROR Database connection failed",
    "2026-12-20 09:12:10 INFO User logged out",
    "2026-12-20 09:13:20 INFO Server started successfully",
    "2026-12-20 09:14:30 WARNING Disk space is low",
    "2026-12-20 09:15:40 ERROR File not found",
    "2026-12-20 09:16:50 INFO Request processed successfully",
    "2026-12-20 09:17:10 INFO User logged in",
    "2026-12-20 09:18:20 ERROR Database connection failed",
    "2026-12-20 09:19:30 INFO Server running normally"
]

with open("server.log", "w") as file:
    for log in logs:
        file.write(log + "\n")

print("server.log created successfully.")

# 2. Read and analyze log file
with open("server.log", "r") as file:
    content = file.read()

lines = content.splitlines()

total_lines = len(lines)
total_words = len(content.split())
total_characters = len(content)

# 3. Count severity levels
severity_count = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

for line in lines:
    for severity in severity_count:
        if re.search(r"\b" + severity + r"\b", line):
            severity_count[severity] += 1

# 4. Find top 5 frequent words
words = re.findall(r"\b[a-zA-Z]+\b", content.lower())

word_frequency = Counter(words)
top_words = word_frequency.most_common(5)

# 5. Generate report
report = []

report.append("========== SERVER LOG ANALYSIS REPORT ==========")
report.append("Total Lines: " + str(total_lines))
report.append("Total Words: " + str(total_words))
report.append("Total Characters: " + str(total_characters))

report.append("\nSeverity Level Count:")

for severity, count in severity_count.items():
    report.append(severity + ": " + str(count))

report.append("\nTop 5 Most Frequent Words:")

for word, count in top_words:
    report.append(word + ": " + str(count))

report.append("\nReport Generated: " + str(datetime.now()))

# 6. Write report to report.txt
with open("report.txt", "w") as file:
    file.write("\n".join(report))

# 7. Append execution timestamp to audit.txt
with open("audit.txt", "a") as file:
    file.write("Program executed at: " +
               str(datetime.now()) + "\n")

print("\nReport generated successfully!")
print("Audit log updated successfully.")

print("\n".join(report))
