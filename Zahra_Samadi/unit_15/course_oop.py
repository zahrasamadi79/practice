class Course:

    # سازنده کلاس برای ایجاد یک درس
    def __init__(self, title, instructor, course_code, credits, course_list=None):
        self.title = title
        self.instructor = instructor
        self.__course_code = course_code
        self.__credits = credits

        # ایجاد لیست درس‌ها در صورت خالی بودن
        self.__course_list = course_list if course_list else []

    # دریافت کد درس
    def get_course_code(self):
        return self.__course_code

    # جلوگیری از تغییر کد درس
    def set_course_code(self, value):
        print("You cannot change the course code")
        return self.__course_code

    # دریافت تعداد واحد
    def get_credits(self):
        return self.__credits

    # تغییر تعداد واحد در صورت معتبر بودن
    def set_credits(self, value):
        if value in [2, 3, 5]:
            self.__credits = value
            return value
        else:
            print("Invalid credits...")

    # ایجاد property برای کد درس و تعداد واحد
    course_code = property(get_course_code, set_course_code)
    credits = property(get_credits, set_credits)

    # نمایش اطلاعات درس
    def show_course(self):
        return f"Course(title={self.title}, instructor={self.instructor}, code={self.__course_code}, credits={self.__credits})"

    # اضافه کردن یک درس به لیست
    def add_course(self, course):
        self.__course_list.append(course)
        print("Course added successfully")

    # دریافت اطلاعات تمام درس‌های موجود در لیست
    def get_course_list(self, result_list=[]):
        for course in self.__course_list:
            result_list.append(course.show_course())

        return result_list

    # جستجوی درس بر اساس نام
    def find_by_title(self, title):
        for course in self.__course_list:

            if course.title == title:
                print("Course found")
                return course.show_course()

        print("Course not found")

    # محاسبه تعداد درس‌های موجود
    def course_count(self):
        return len(self.__course_list)