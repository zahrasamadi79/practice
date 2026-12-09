contacts_list = []

def show_menu():
    print('1) Add contact')
    print('2) Contacts list')
    print('3) Search by phone number')
    print('4) Contact count')
    print('0) Exit')
    print('.' * 50)

    option = int(input('Enter your option: '))
    return option


# دریافت اطلاعات و اضافه کردن مخاطب جدید
def add_contact():
    name = input('Name: ')
    last_name = input('Last name: ')
    phone_number = int(input('Phone number: '))
    title = input('Home_number or mobile_number? ')

    # بررسی نوع شماره وارد شده
    if title not in ['mobile', 'home']:
        print('INVALID')

    contact = {
        'name': name,
        'last_name': last_name,
        'phone_number': phone_number,
        'title': title
    }

    contacts_list.append(contact)

    return contact


# نمایش اطلاعات تمام مخاطبین
def show_contacts_list(contacts_list):
    print('Contacts list\n')

    print(
        f"{'name':10}"
        f"{'last_name':10}"
        f"{'phone_number':15}"
        f"{'title':10}"
    )

    # آماده کردن اطلاعات هر مخاطب برای نمایش مرتب
    def format_contact(contact):
        return "{:^10}{:^10}{:^15}{:^10}".format(
            contact['name'],
            contact['last_name'],
            contact['phone_number'],
            contact['title']
        )

    formatted_contact = map(format_contact, contacts_list)

    # نمایش اطلاعات مخاطبین
    for contact in formatted_contact:
        print(contact)


# جستجوی مخاطب با شماره تلفن
def search_by_phone_number(contacts_list):
    user_phone_number = int(input('Enter your phone number: '))

    # بررسی شماره تلفن هر مخاطب
    def check_phone(contact):
        if contact['phone_number'] == user_phone_number:
            return True
        return False

    found_contact = list(
        filter(check_phone, contacts_list)
    )

    if found_contact:
        print('Found...')
        print('Found contact:', found_contact)
        return found_contact[0]

    print('Not found...')


# محاسبه تعداد مخاطبین
def contact_count(contacts_list):
    count = len(contacts_list)
    return count