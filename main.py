import csv
from fpdf import FPDF


import csv

marks = []
students = []   # to store full data if needed later

with open("data.csv", mode="r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        roll_no = int(row["Roll_No"])
        name = row["Name"]
        mark = int(row["Marks"])

        marks.append(mark)
        students.append((roll_no, name, mark))

print(marks)


total_student=len(marks)
total_marks=sum(marks)
maximum_mark=max(marks)
minimum_mark=min(marks)
average_mark=total_marks / total_student

print("Total students are : ",total_student)
print("Total marks of student : ",total_marks)
print("Highest Mark :",maximum_mark)
print("Lowest Mark :",minimum_mark)
print("Average Mark :",average_mark)


#genrate pdf report

pdf = FPDF()
pdf.add_page()
pdf.set_auto_page_break(auto=True, margin=15)


pdf.set_font("Arial", "B", 16)
pdf.cell(0, 10, "Student Marks Report", border=True,ln=True, align="C")
pdf.ln(5)

pdf.set_font("Arial", size=12)

pdf.cell(0, 8, f"1.Total Students: {total_student}", ln=True)
pdf.cell(0, 8, f"2.Average Marks: {average_mark:.2f}", ln=True)
pdf.cell(0, 8, f"3.Highest Marks: {maximum_mark}", ln=True)
pdf.cell(0, 8, f"4.Lowest Marks: {minimum_mark}", ln=True)

pdf.ln(5)


pdf.set_font("Arial", "B", 12)
pdf.cell(0, 8, "Student Details", ln=True)
pdf.ln(3)

pdf.set_font("Arial", "B", 11)
pdf.cell(30, 8, "Roll No", border=1)
pdf.cell(80, 8, "Name", border=1)
pdf.cell(30, 8, "Marks", border=1)
pdf.ln()

pdf.set_font("Arial", size=11)

for roll_no, name, mark in students:
    pdf.cell(30, 8, str(roll_no), border=1)
    pdf.cell(80, 8, name, border=1)
    pdf.cell(30, 8, str(mark), border=1)
    pdf.ln()

pdf.output("report.pdf")
print("PDF report generated successfully.")



