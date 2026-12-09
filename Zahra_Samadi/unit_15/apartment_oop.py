class Apartment:

    def __init__(self, apartment_id, resident, rooms, apartment_list=None):
        self.__apartment_id = apartment_id
        self.__resident = resident
        self.rooms = rooms

        # بررسی داشتن پارکینگ
        has_parking = input(
            f"Does apartment {apartment_id} have parking? (yes/no): "
        )

        if has_parking == "yes":
            self.parking = True

        if has_parking == "no":
            self.parking = False

        # اگر لیستی ارسال نشد، یک لیست خالی ایجاد می‌کنیم
        self.__apartment_list = apartment_list if apartment_list else []

    # نمایش اطلاعات آپارتمان
    def show_apartment(self):
        return f"Apartment(id={self.__apartment_id}, resident={self.__resident}, rooms={self.rooms}, parking={self.parking})"

    # دریافت شماره آپارتمان
    def get_apartment_id(self):
        return self.__apartment_id

    # جلوگیری از تغییر شماره آپارتمان
    def set_apartment_id(self, value):
        print("You cannot change apartment ID")
        return self.__apartment_id

    # دریافت نام ساکن
    def get_resident(self):
        return self.__resident

    # تغییر نام ساکن
    def set_resident(self, value):
        if type(value) == str:
            self.__resident = value
            return value
        else:
            print("Resident name must be a string")

    # ایجاد property برای شماره آپارتمان
    apartment_id = property(get_apartment_id, set_apartment_id)

    # ایجاد property برای نام ساکن
    resident = property(get_resident, set_resident)

    # اضافه کردن آپارتمان به لیست
    def add_apartment(self, apartment):
        self.__apartment_list.append(apartment)
        print("Apartment added successfully")

    # دریافت لیست آپارتمان‌ها
    def get_apartment_list(self, result_list=[]):
        for apartment in self.__apartment_list:
            result_list.append(apartment.show_apartment())

        return result_list

    # جستجوی آپارتمان بر اساس شماره
    def find_apartment(self, apartment_id):
        for apartment in self.__apartment_list:

            if apartment.apartment_id == apartment_id:
                print("Apartment found")
                return apartment.show_apartment()

        print("Apartment not found")

    # محاسبه تعداد آپارتمان‌ها
    def count_apartments(self):
        return len(self.__apartment_list)


# ایجاد دو آپارتمان
apartment_one = Apartment(123, "Etemadi", 3)
apartment_two = Apartment(345, "Alipour", 2)

# دریافت شماره آپارتمان
print(apartment_one.apartment_id)

# تلاش برای تغییر شماره آپارتمان
apartment_one.apartment_id = 11

# نمایش شماره آپارتمان
print(apartment_one.apartment_id)

# دریافت نام ساکن
print(apartment_one.resident)

# تغییر نام ساکن
apartment_one.resident = "Razavi"

# نمایش نام جدید ساکن
print(apartment_one.resident)

# وارد کردن مقدار نامعتبر برای نام ساکن
apartment_one.resident = 12

# نمایش نام ساکن
print(apartment_one.resident)

# اضافه کردن آپارتمان‌ها به لیست
apartment_one.add_apartment(apartment_one)
apartment_one.add_apartment(apartment_two)

# نمایش لیست آپارتمان‌ها
print(apartment_one.get_apartment_list())

# جستجوی آپارتمان با شماره
print(apartment_one.find_apartment(123))

# نمایش تعداد آپارتمان‌ها
print(apartment_one.count_apartments())