def cal_grade(marks):
    if marks <0 or marks >100:
        raise ValueError ("Marks must be 0-100")
    if marks > 89:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    elif marks <50:
        return "D"
    else:
        return "F"
        
def add_student(roll_no,name,marks):
    if not roll_no and not name and not marks:
        raise ValueError("all field are req")
    
    grade = cal_grade(marks) # already getting invoked
    student = {
        "roll_no" :roll_no,
        "name" : name,
        "marks" : marks,
        "grade" :grade
    }
    return student

add_student(101,"Batman",63)
print(add_student)