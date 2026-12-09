class car:

    # سازنده کلاس برای دریافت اطلاعات خودرو
    def __init__(self, brand, year, body_color, license_plate):
        self.brand = brand
        self.year = year
        self.body_color = body_color
        self.license_plate = license_plate

    # نمایش اطلاعات خودرو
    def show_info(self):
        print(
            "car:",
            self.brand,
            self.year,
            self.body_color,
            self.license_plate
        )


# ساخت یک شیء از کلاس Vehicle
my_car = Car(
    "BMW",
    "X5",
    "White",
    "25B456"
)

# نمایش اطلاعات ذخیره شده در شیء
print(my_car.__dict__)