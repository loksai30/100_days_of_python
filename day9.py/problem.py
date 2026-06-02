student_scores = {
    "harry":87,
    'ron':67,
    'dravo':76,
    'hermonie':99,
}

student_grades={}

for name in student_scores:
    if(90<student_scores[ name ]<=100):
        student_grades[ name ]="excellent"
    if(80<student_scores[ name ]<=90):
        student_grades[ name ]="exceeds expectations"
    if(70<student_scores[ name ]<80):
        student_grades[ name ]="good"
    if(60<student_scores[ name ]<70):
        student_grades[ name ]="better"
print(student_grades)