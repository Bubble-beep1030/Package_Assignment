import grade_analyzer as ga

s1 = ga.ScholarshipStudent("Ahmed", [88, 92, 85])
print(s1.get_summary())
print("Eligible for Scholarship:", s1.is_eligible())
