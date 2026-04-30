print("--- PSHS GRADE CALCULATOR ---")

# 1. INPUT SECTION
print("1ST QUARTER:")
aa1 = float(input("    Percentage for alternative assessments: "))
fa1 = float(input("    Percentage for formative assessments: "))

print("2ND QUARTER:")
aa2 = float(input("    Percentage for alternative assessments: "))
fa2 = float(input("    Percentage for formative assessments: "))

print("3RD QUARTER:")
aa3 = float(input("    Percentage for alternative assessments: "))
fa3 = float(input("    Percentage for formative assessments: "))

print("4TH QUARTER:")
aa4 = float(input("    Percentage for alternative assessments: "))
fa4 = float(input("    Percentage for formative assessments: "))

# 2. COMPUTATION LOGIC
def calculate_final_grade(aa1, fa1, aa2, fa2, aa3, fa3, aa4, fa4):
    t1 = (aa1 * .70) + (fa1 * .30)
    t2 = (aa2 * .70) + (fa2 * .30)
    t3 = (aa3 * .70) + (fa3 * .30)
    t4 = (aa4 * .70) + (fa4 * .30)

    q1 = t1
    q2 = (q1 + 2 * t2) / 3
    q3 = (q2 + 2 * t3) / 3
    q4 = (q3 + 2 * t4) / 3
    
    return q4

# 3. GRADING SCALE
def get_pshs_equivalent(score):
    if score >= 96: return 1.00, "EXCELLENT"
    elif score >= 90: return 1.25, "VERY GOOD"
    elif score >= 84: return 1.50, "VERY GOOD"
    elif score >= 78: return 1.75, "GOOD"
    elif score >= 72: return 2.00, "GOOD"
    elif score >= 66: return 2.25, "SATISFACTORY"
    elif score >= 60: return 2.50, "SATISFACTORY"
    elif score >= 55: return 2.75, "FAIR"
    elif score >= 50: return 3.00, "FAILED"
    elif score >= 40: return 4.00, "FAILED"
    else: return 5.00, "FAILED"

# 4. EXECUTION AND OUTPUT
final_grade = calculate_tentative_grade(aa1, fa1, aa2, fa2, aa3, fa3, aa4, fa4)
equivalent_rating = get_pshs_equivalent(final_percent)

print("Final Grade:", final_grade)
print("Grade Equivalent:", equivalent_rating)

