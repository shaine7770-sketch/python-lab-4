# Return the average of the numeric grades, or None for an empty tuple.
def get_average_grade(grades_tuple):
    try:
        return sum(grades_tuple) / len(grades_tuple)
    except ZeroDivisionError:
        return None


if __name__ == "__main__":
    course_grades = {
        "Math": (80, 90, 85, 86, 85),
        "Science": (90, 95, 91),
        "History": (),
    }

    for course, grades in course_grades.items():
        average = get_average_grade(grades)
        # Check for None explicitly because zero is a valid average.
        if average is None:
            print(f"No grades are available for {course}.")
        else:
            print(f"The average grade for {course} is {average:.1f}")
