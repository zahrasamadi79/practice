from persian_tools import national_id

# تعریف تابع برای بررسی کد ملی
def national_id_valid(id_number):

    # بررسی معتبر بودن کد ملی
    if national_id.validate(id_number):

        # دریافت و برگرداندن اطلاعات محل کد ملی
        return national_id.find_place(id_number)

    else:
        print("Invalid National ID")
        return None


# دریافت کد ملی از کاربر
national_code = input("Enter a National Code: ")

result = national_id_valid(national_code)

print(result["city"])