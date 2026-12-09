class Contact:

    # سازنده کلاس برای دریافت اطلاعات مخاطب
    def __init__(self, name, family, phone: int, category=None):
        self.name = name
        self.family = family
        self.phone = phone
        self.category = category

    # نمایش اطلاعات مخاطب
    def save_number(self):
        print(
            "Contact saved:",
            self.name,
            self.family,
            self.phone,
            self.category
        )


# ایجاد یک مخاطب جدید
person = Contact(
    "Zahra",
    "Samadi",
    9356782145,
    "work"
)

# نمایش تمام اطلاعات ذخیره شده در شیء
print(person.__dict__)