college="JJ college "
year=3
print("College:",college)
print("Year:",year)
Attendance=100
if(Attendance>=75):
    print("you can write the exam");
else:
    print("Attendance is low",Attendance,"%")
    topics=["library","Exam","buspass"]
    for topics in topics:
        print("Student ask about ", topics)