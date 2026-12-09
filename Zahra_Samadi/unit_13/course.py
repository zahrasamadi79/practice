class Course:

    # سازنده کلاس برای دریافت اطلاعات دوره
    def __init__(self, name, instructor, course_id: int, hours: int):
        self.name = name
        self.instructor = instructor
        self.course_id = course_id
        self.hours = hours

    # ذخیره و نمایش اطلاعات دوره
    def save_course(self):
        print(
            "Save course:",
            self.name,
            self.instructor,
            self.course_id,
            self.hours
        )


# ایجاد یک شیء از کلاس Course
my_course = Course(
    "Python",
    "Mr. Rezaei",
    35820,
    40
)

# نمایش اطلاعات ذخیره شده در شیء
print(my_course.__dict__)