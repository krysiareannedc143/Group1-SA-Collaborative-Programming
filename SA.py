print("--- GRADE CALCULATOR ---")
print("1ST QUARTER:")
aa1 = float(input("Percentage for alternative assessments: "))
fa1 = float(input("Percentage for formative assessments: "))
print("2ND QUARTER:")
aa2 = float(input("Percentage for alternative assessments: "))
fa2 = float(input("Percentage for formative assessments: "))
print("3RD QUARTER:")
aa3 = float(input("Percentage for alternative assessments: "))
fa3 = float(input("Percentage for formative assessments: "))
print("4TH QUARTER:")
aa4 = float(input("Percentage for alternative assessments: "))
fa4 = float(input("Percentage for formative assessments: "))

def calculate_tentative_grade(aa1, fa1, aa2, fa2, aa3, fa3, aa4, fa4):
    q1 = (aa1 * .70) + (fa1 * .30)
    q2 = (q1 + 2 * ((aa2 * .70) + (fa2 * .30))) / 3
    q3 = (q2 + 2 * ((aa3 * .70) + (fa3 * .30))) / 3
    q4 = (q3 + 2 * ((aa4 * .70) + (fa4 * .30))) / 3

    return q4

final_grade = calculate_tentative_grade(aa1, fa1, aa2, fa2, aa3, fa3, aa4, fa4)
print("Final Grade:", final_grade)
