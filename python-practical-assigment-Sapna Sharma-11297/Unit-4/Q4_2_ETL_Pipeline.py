
import csv
import json
import xml.etree.ElementTree as ET
import html

# 1. Create CSV file
students = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [101, "Rahul", "CSE", 85, "Pass"],
    [102, "Priya", "AI", 92, "Pass"],
    [103, "Aman", "CSE", 45, "Fail"],
    [104, "Neha", "ECE", 78, "Pass"],
    [105, "Rohan", "AI", 65, "Pass"],
    [106, "Simran", "CSE", 88, "Pass"],
    [107, "Karan", "ECE", 50, "Fail"],
    [108, "Anjali", "AI", 95, "Pass"],
    [109, "Vikas", "CSE", 72, "Pass"],
    [110, "Pooja", "ECE", 60, "Pass"]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(students)

print("CSV file created successfully.")

# 2. Read CSV file
records = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["Score"] = int(row["Score"])
        row["ID"] = int(row["ID"])
        records.append(row)

# 3. Calculate summary statistics
scores = [student["Score"] for student in records]

total = len(scores)
mean_score = sum(scores) / total
minimum = min(scores)
maximum = max(scores)

print("\n===== SUMMARY STATISTICS =====")
print("Total Students:", total)
print("Mean Score:", round(mean_score, 2))
print("Minimum Score:", minimum)
print("Maximum Score:", maximum)

# 4. Group students by branch
groups = {}

for student in records:
    branch = student["Branch"]

    if branch not in groups:
        groups[branch] = []

    groups[branch].append(student["Score"])

print("\n===== BRANCH-WISE SUMMARY =====")

for branch, marks in groups.items():
    print("\nBranch:", branch)
    print("Count:", len(marks))
    print("Mean:", round(sum(marks) / len(marks), 2))
    print("Minimum:", min(marks))
    print("Maximum:", max(marks))

# 5. Filter students scoring 60 or above
cleaned_records = [
    student for student in records
    if student["Score"] >= 60
]

print("\nStudents passing threshold:", len(cleaned_records))

# 6. Export to JSON
with open("students.json", "w") as file:
    json.dump(cleaned_records, file, indent=4)

print("JSON file created successfully.")

# 7. Export to XML
root = ET.Element("Students")

for student in cleaned_records:
    student_element = ET.SubElement(root, "Student")

    for key, value in student.items():
        element = ET.SubElement(student_element, key)
        element.text = str(value)

tree = ET.ElementTree(root)
ET.indent(tree, space="    ")

tree.write("students.xml", encoding="utf-8",
           xml_declaration=True)

print("XML file created successfully.")

# 8. Export to styled HTML
html_content = """
<html>
<head>
<title>Student Report</title>
<style>
body {
    font-family: Arial;
    background-color: #f2f2f2;
    padding: 20px;
}
h2 {
    color: darkblue;
    text-align: center;
}
table {
    width: 80%;
    margin: auto;
    border-collapse: collapse;
    background: white;
}
th, td {
    border: 1px solid black;
    padding: 10px;
    text-align: center;
}
th {
    background-color: lightblue;
}
</style>
</head>
<body>
<h2>Student Performance Report</h2>
<table>
<tr>
<th>ID</th>
<th>Name</th>
<th>Branch</th>
<th>Score</th>
<th>Status</th>
</tr>
"""

for student in cleaned_records:
    html_content += "<tr>"

    for key in ["ID", "Name", "Branch", "Score", "Status"]:
        value = html.escape(str(student[key]))
        html_content += "<td>" + value + "</td>"

    html_content += "</tr>"

html_content += """
</table>
</body>
</html>
"""

with open("students.html", "w") as file:
    file.write(html_content)

print("HTML report created successfully.")
print("\nETL Pipeline completed successfully!")
