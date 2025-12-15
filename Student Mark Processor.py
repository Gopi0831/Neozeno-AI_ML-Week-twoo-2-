import numpy as np

try:
    students = []

    file = open("marks_input.txt", "r")
    for line in file:
        data = line.strip().split(",")
        reg_no = data[0]
        exam = float(data[1])
        course = float(data[2])

        overall = exam * 0.7 + course * 0.3

        if overall >= 75:
            grade = "A"
        elif overall >= 60:
            grade = "B"
        elif overall >= 50:
            grade = "C"
        else:
            grade = "F"

        students.append((reg_no, exam, course, overall, grade))

    file.close()

    dtype = [
        ("RegNo", "U10"),
        ("Exam", "f4"),
        ("Coursework", "f4"),
        ("Overall", "f4"),
        ("Grade", "U1")
    ]

    arr = np.array(students, dtype=dtype)

    arr = np.sort(arr, order="Overall")[::-1]

    out = open("marks_output.txt", "w")
    out.write("RegNo Exam Coursework Overall Grade\n")

    for s in arr:
        out.write(f"{s['RegNo']} {s['Exam']} {s['Coursework']} {s['Overall']:.2f} {s['Grade']}\n")

    out.close()

    print("Grade Statistics:")
    grades = ["A", "B", "C", "F"]
    for g in grades:
        count = np.sum(arr["Grade"] == g)
        print(f"Grade {g}: {count}")

except FileNotFoundError:
    print("Error: Input file not found.")
except ValueError:
    print("Error: Invalid data format in file.")
except Exception as e:
    print("Unexpected error:", e)

