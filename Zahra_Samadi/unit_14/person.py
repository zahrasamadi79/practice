class Customer:

    # سازنده کلاس برای دریافت اطلاعات مشتری
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name


    def save_data(self):
        print("Customer saved:", self.first_name)

    # مشخص کردن نحوه نمایش شیء
    def __repr__(self):
        return f"Customer({self.__dict__})"


# ساخت یک شیء از کلاس Customer
# customer = Customer("Reza", "Ahmadi")

# نمایش اطلاعات شیء
# print(customer.__repr__())