home_list = []

def show_menu():
    print('1) Add Home information')
    print('2) Home list')
    print('3) Search by Home number')
    print('4) Home count')
    print('0) Exit')
    print('.' * 50)

    option = int(input('Enter your option: '))
    return option


# دریافت اطلاعات خانه و اضافه کردن آن به لیست
def add_home():
    home_number = int(input('Home number: '))
    owner = input('Owner: ')
    number_of_rooms = int(input('Number of rooms: '))
    parking = input('Does the home have parking? (yes/no): ')

    # تبدیل مقدار پارکینگ به True یا False
    if parking == 'yes':
        parking = True
    elif parking == 'no':
        parking = False
    else:
        print('INVALID')

    home = {
        'home_number': home_number,
        'owner': owner,
        'number_of_rooms': number_of_rooms,
        'parking': parking
    }

    home_list.append(home)
    return home


# نمایش اطلاعات خانه‌های موجود در لیست
def show_home_list(home_list):
    print('Home list\n')

    print(
        f"{'home_number':15}"
        f"{'owner':10}"
        f"{'number_of_rooms':15}"
        f"{'parking':10}"
    )

    # مرتب کردن اطلاعات هر خانه برای نمایش
    def format_home(home):
        return "{:^15}{:^10}{:^15}{:^10}".format(
            home['home_number'],
            home['owner'],
            home['number_of_rooms'],
            home['parking']
        )

    formatted_home = map(format_home, home_list)

    # نمایش خانه‌های قالب‌بندی شده
    for home in formatted_home:
        print(home)


# جستجوی خانه با شماره آن
def search_by_home_number(home_list):
    user_home_number = int(input('Enter your home number: '))

    # بررسی برابر بودن شماره خانه با مقدار وارد شده
    def check_home(home):
        return home['home_number'] == user_home_number

    found_home = list(
        filter(check_home, home_list)
    )

    if found_home:
        print('Found...')
        print('Home found:', found_home)
        return found_home[0]

    print('Not found...')


# محاسبه تعداد خانه‌های موجود
def home_count(home_list):
    count = len(home_list)
    return count