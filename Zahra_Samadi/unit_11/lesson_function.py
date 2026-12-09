lesson_list = []

def show_menu():
    print('1) Add lesson')
    print('2) Lesson list')
    print('3) Search by name')
    print('4) Unit count')
    print('0) Exit')

    option = int(input('Enter your option: '))
    return option


# دریافت اطلاعات یک درس جدید
def add_lesson():
    name = input('Name: ')
    teacher = input('Teacher: ')
    code = int(input('Code: '))
    unit = int(input('Unit: '))

    # ساخت دیکشنری مربوط به درس
    lesson = {
        'name': name,
        'teacher': teacher,
        'code': code,
        'unit': unit
    }

    lesson_list.append(lesson)
    return lesson


# نمایش لیست درس‌ها
def show_lesson_list(lesson_list):
    print('Lesson list\n')

    print(
        f"{'name':20}"
        f"{'teacher':20}"
        f"{'code':20}"
        f"{'unit':20}"
    )

    # آماده‌سازی اطلاعات هر درس برای نمایش مرتب
    def format_lesson(lesson):
        return "{:^20}{:^20}{:^20}{:^20}".format(
            lesson['name'],
            lesson['teacher'],
            lesson['code'],
            lesson['unit']
        )

    formatted_lesson = map(format_lesson, lesson_list)

    # نمایش درس‌های قالب‌بندی شده
    for lesson in formatted_lesson:
        print(lesson)


# جستجوی درس بر اساس نام
def search_by_name(lesson_list):
    lesson_name = input('Name: ')

    # بررسی یکسان بودن نام درس با مقدار جستجو
    def check_lesson(lesson):
        return lesson['name'] == lesson_name

    found_lesson = list(
        filter(check_lesson, lesson_list)
    )

    if found_lesson:
        print('Found...')
        return found_lesson[0]

    print('Not found...')


# محاسبه مجموع واحدهای تمام درس‌ها
def unit_count(lesson_list, count):
    for lesson in lesson_list:
        count += lesson['unit']

    return count