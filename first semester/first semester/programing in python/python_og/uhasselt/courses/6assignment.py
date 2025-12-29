def top_student(grades, courses):

    course_weights = {}
    for course, weight in courses:
        course_weights[course] = weight

    student_scores = {}
    for student, course, grade in grades:

        if course in course_weights:
            if student not in student_scores:
                student_scores[student] = {"weighted_sum": 0, "total_weight": 0}
            weight = course_weights[course]
            student_scores[student]["weighted_sum"] += grade * weight
            student_scores[student]["total_weight"] += weight

    top_student = None
    highest_average = 0

    for student, scores in student_scores.items():
        if scores["total_weight"] > 0:
            weighted_average = scores["weighted_sum"] / scores["total_weight"]
            if weighted_average > highest_average:
                highest_average = weighted_average
                top_student = student

    return top_student
