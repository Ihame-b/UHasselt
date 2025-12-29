def top_student(grades, courses):
    weights_of_courses = {}
    for course, weight in courses:
        weights_of_courses[course] = weight

    student_grades = {}
    for student, course, grade in grades:
        if course in weights_of_courses:
            if student not in student_grades:
                student_grades[student] = {"weighted_sum": 0, "total_weight": 0}
            weight = weights_of_courses[course]
            student_grades[student]["weighted_sum"] += grade * weight
            student_grades[student]["total_weight"] += weight

    top_student = None
    highest_average = 0

    for student, scores in student_grades.items():
        if scores["total_weight"] > 0:
            weighted_average = scores["weighted_sum"] / scores["total_weight"]
            if weighted_average > highest_average:
                highest_average = weighted_average
                top_student = student

    return top_student
