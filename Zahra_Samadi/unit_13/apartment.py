class Apartment:

    # سازنده کلاس برای دریافت اطلاعات آپارتمان
    def __init__(self, location, resident, rooms: int = None, has_parking: bool = False):
        self.location = location
        self.resident = resident
        self.rooms = rooms
        self.has_parking = has_parking

    # ذخیره و نمایش اطلاعات آپارتمان
    def save_apartment(self):
        print(
            "Saving Apartment",
            self.location,
            self.resident,
            self.rooms,
            self.has_parking
        )


# ایجاد یک شیء از کلاس Apartment
my_apartment = Apartment(
    "Tehran Vanak",
    "Ms. Ahmadi",
    2,
    True
)

# نمایش اطلاعات ذخیره شده در شیء
print(my_apartment.__dict__)